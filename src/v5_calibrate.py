"""DASCH v5 Step 4: calibration - controls, injections, threshold lock.

Runs 10,000 within-series date-shuffled controls and the full
injection grids (Ch1: 36 cells x 200; Ch2: 18 cells x 200) through the
FULL pipeline (preprocess + channel scoring + neighbor gate), computes
false-alarm curves, locks thresholds at FAR <= 1e-3, checks the
dead-screen stop rule, and writes calibration_summary.json +
thresholds_locked.json under runs/2026-12-26-v5-calibration/.

No real (unshuffled, uninjected) star is scored by this script.
"""

import json
import os
import sys
import time
from collections import defaultdict

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5_ch1
import v5_ch2
import v5_gate
import v5_preprocess as pp

SEED = 20261226
FAR_CEILING = 1e-3
N_CONTROLS = 10_000
RUN_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                       "runs", "2026-12-26-v5-calibration")
CH1_GRID = [(d, dur, duty) for d in (0.4, 0.7, 1.0, 1.5)
            for dur in (2, 5, 10) for duty in (0.25, 0.50, 1.00)]
CH2_GRID = [(d, dur, duty) for d in (2.5, 4.0)
            for dur in (2, 5, 10) for duty in (0.25, 0.50, 1.00)]
PER_CELL = 200


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


# ---------------------------------------------------------------- meta
def load_meta():
    """(field, src_name) -> (ra, dec, color) from stats.jsonl files."""
    import glob as g
    meta = {}
    for f in g.glob(os.path.join(pp.PROJECTS_ROOT, "runs", "*", "*",
                                 "stats.jsonl")):
        field = f.split(os.sep)[-2]
        with open(f) as fh:
            for line in fh:
                try:
                    r = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if "src_index" not in r:
                    continue
                def _f(x):
                    return float(x) if x is not None else np.nan
                meta[(field, f"src_{int(r['src_index']):04d}")] = (
                    _f(r.get("ra_deg")), _f(r.get("dec_deg")),
                    _f(r.get("color")))
    return meta


# ------------------------------------------------------- pipeline pieces
def gated_scores(sd, gd, field_stars):
    """(gated S1, gated S2, raw result dicts) for one built source."""
    out = {}
    r1 = v5_ch1.score_source(sd)
    if r1.get("series") is not None:
        g = v5_gate.apply_gate(gd, field_stars, r1, 1)
        if g["status"] == "VETO":
            out["S1"] = 0.0
        elif g["dropped_keys"]:
            out["S1"] = v5_ch1.score_source(sd, g["dropped_keys"])["S1"]
        else:
            out["S1"] = r1["S1"]
        out["gate1"] = g["status"]
    else:
        out["S1"] = 0.0
        out["gate1"] = "NONE"
    r2 = v5_ch2.score_source(sd)
    if r2.get("series") is not None:
        g = v5_gate.apply_gate(gd, field_stars, r2, 2)
        if g["status"] == "VETO":
            out["S2"] = 0.0
        elif g["dropped_keys"]:
            out["S2"] = v5_ch2.score_source(sd, g["dropped_keys"])["S2"]
        else:
            out["S2"] = r2["S2"]
        out["gate2"] = g["status"]
    else:
        out["S2"] = 0.0
        out["gate2"] = "NONE"
    out["r1"], out["r2"] = r1, r2
    return out


def shuffle_arrays(A, rng):
    """Within-series date shuffle of era detection rows and of
    non-detection epochs (the control null)."""
    A = {k: (v.copy() if isinstance(v, np.ndarray) else v)
         for k, v in A.items()}
    era = (A["t"] >= pp.ERA_LO) & (A["t"] < pp.ERA_HI) & ~A["is_meteor"]
    idx = np.where(era)[0]
    for s in np.unique(A["series"][idx]):
        m = idx[A["series"][idx] == s]
        A["t"][m] = rng.permutation(A["t"][m])
    if A["has_ndet"]:
        em = (A["n_t"] >= pp.ERA_LO) & (A["n_t"] < pp.ERA_HI)
        nidx = np.where(em)[0]
        for s in np.unique(A["n_series"][nidx]):
            m = nidx[A["n_series"][nidx] == s]
            A["n_t"][m] = rng.permutation(A["n_t"][m])
    else:
        A["lim_t"] = rng.permutation(A["lim_t"])
    return A


def inject_arrays(A, sd, series_name, t_start, dur, depth, duty, rng):
    """Inject a fade of given depth/duration/duty into one series of a
    raw arrays dict. Returns (A2, (t_start, t_start+dur)) or None."""
    A = {k: (v.copy() if isinstance(v, np.ndarray) else v)
         for k, v in A.items()}
    S = sd.series[series_name]
    inwin = (S.night_t >= t_start) & (S.night_t < t_start + dur)
    nights = S.night_t[inwin]
    if len(nights) == 0:
        return None
    n_aff = max(1, int(round(duty * len(nights))))
    aff = rng.choice(nights, size=n_aff, replace=False)
    aff_keys = set(np.round(aff * 365.25).astype(int).tolist())
    era = (A["t"] >= pp.ERA_LO) & (A["t"] < pp.ERA_HI)
    rows = np.where(era & (A["series"] == series_name))[0]
    keys = np.round(A["t"][rows] * 365.25).astype(int)
    sel = np.array([int(k) in aff_keys for k in keys])
    rows = rows[sel]
    if len(rows) == 0:
        return None
    limmap = {}
    for lt, lv in zip(A["lim_t"], A["lim_v"]):
        kk = round(float(lt), 6)
        if kk not in limmap or lv > limmap[kk]:
            limmap[kk] = float(lv)
    keep = []
    new_nd = []
    for r in rows:
        nm = A["mag"][r] + depth
        lim = limmap.get(round(float(A["t"][r]), 6))
        if lim is not None and nm > lim:
            new_nd.append((float(A["t"][r]), lim, series_name))
        else:
            A["mag"][r] = nm
            keep.append(r)
    if new_nd:
        drop = set(rows.tolist()) - set(keep)
        mask = np.ones(len(A["t"]), bool)
        mask[list(drop)] = False
        for k in ("t", "mag", "rms", "series", "platenum", "is_meteor",
                  "aflags"):
            if k in A:
                A[k] = A[k][mask]
        if A["has_ndet"]:
            A["n_t"] = np.concatenate(
                [A["n_t"], np.array([x[0] for x in new_nd])])
            A["n_lim"] = np.concatenate(
                [A["n_lim"], np.array([x[1] for x in new_nd])])
            A["n_series"] = np.concatenate(
                [A["n_series"], np.array([x[2] for x in new_nd])])
    return A, (t_start, t_start + dur)


# ---------------------------------------------------------------- main
def main():
    t00 = time.time()
    rng = np.random.default_rng(SEED)
    meta = load_meta()
    paths = pp.iter_array_paths()
    log(f"catalog paths: {len(paths)}; meta entries: {len(meta)}")

    stars = []            # dicts: sd, gd, path, tier, elig1, elig2
    field_stars = defaultdict(list)
    for i, p in enumerate(paths):
        sd, err = pp.load_source(p)
        if err is not None:
            log(f"READ ERROR {p}: {err}")
            continue
        ra, dec, color = meta.get((sd.field, sd.src), (np.nan, np.nan,
                                                       np.nan))
        gd = v5_gate.StarGateData(sd, ra, dec, color)
        tier_n = sum(S.n_plates for S in sd.series.values())
        tier = ("low" if tier_n < 40 else "mid" if tier_n < 100
                else "high")
        rec = {"sd": sd, "gd": gd, "path": p, "tier": tier,
               "elig1": pp.ch1_eligible(sd), "elig2": pp.ch2_eligible(sd)}
        stars.append(rec)
        field_stars[sd.field].append(gd)
        if (i + 1) % 2000 == 0:
            log(f"loaded {i + 1}/{len(paths)}")
    elig = [s for s in stars if s["elig1"] or s["elig2"]]
    log(f"loaded {len(stars)} stars; eligible {len(elig)} "
        f"({time.time() - t00:.0f}s)")

    # ---------------- controls ----------------
    tiers = np.array([s["tier"] for s in elig])
    tier_names, tier_counts = np.unique(tiers, return_counts=True)
    probs = tier_counts / tier_counts.sum()
    ctrl_idx = []
    for tn, pr in zip(tier_names, probs):
        pool = np.where(tiers == tn)[0]
        n = int(round(pr * N_CONTROLS))
        ctrl_idx.extend(rng.choice(pool, size=n, replace=True).tolist())
    rng.shuffle(ctrl_idx)
    ctrl_idx = ctrl_idx[:N_CONTROLS]
    log(f"controls: {len(ctrl_idx)} stratified "
        f"{dict(zip(tier_names, tier_counts))}")

    cS1 = np.zeros(len(ctrl_idx))
    cS2 = np.zeros(len(ctrl_idx))
    for j, ei in enumerate(ctrl_idx):
        rec = elig[ei]
        A, err = pp.read_raw(rec["path"])
        if err is not None:
            continue
        A2 = shuffle_arrays(A, rng)
        sd2 = pp.build_source(rec["sd"].batch, rec["sd"].field,
                              rec["sd"].src, rec["path"], A2)
        gd2 = v5_gate.StarGateData(sd2, rec["gd"].ra, rec["gd"].dec,
                                   rec["gd"].color)
        sc = gated_scores(sd2, gd2, field_stars[rec["sd"].field])
        cS1[j], cS2[j] = sc["S1"], sc["S2"]
        if (j + 1) % 2000 == 0:
            log(f"controls {j + 1}/{len(ctrl_idx)} "
                f"({time.time() - t00:.0f}s)")

    def lock_T(scores):
        """Lowest T with FAR(T) = P(score >= T) <= FAR_CEILING.
        FAR is non-increasing in T, so the compliant candidates form a
        suffix of the sorted unique scores; take its first element."""
        cand = np.unique(scores[scores > 0])  # ascending
        if len(cand) == 0:
            return float("inf"), 0.0
        far = np.array([np.mean(scores >= T) for T in cand])
        ok = far <= FAR_CEILING
        if not ok.any():
            return float(cand[-1]), float(far[-1])
        T = float(cand[int(np.argmax(ok))])
        return T, float(np.mean(scores >= T))

    T1, far1 = lock_T(cS1)
    T2, far2 = lock_T(cS2)
    log(f"locked T1={T1:.3f} (FAR {far1:.2e}); T2={T2:.3f} (FAR {far2:.2e})")

    # ---------------- injections ----------------
    def run_cell(grid, channel):
        table = {}
        for (depth, dur, duty) in grid:
            rec_count = 0
            tries = 0
            done = 0
            while done < PER_CELL and tries < PER_CELL * 60:
                tries += 1
                ei = int(rng.integers(0, len(elig)))
                rec = elig[ei]
                if channel == 1 and not rec["elig1"]:
                    continue
                if channel == 2 and not rec["elig2"]:
                    continue
                sd = rec["sd"]
                if channel == 1:
                    series_pool = list(sd.series.items())
                else:
                    series_pool = list(sd.series.items())
                    if sd.pool_series is not None:
                        series_pool.append((sd.pool_series.name,
                                            sd.pool_series))
                if not series_pool:
                    continue
                sname, S = max(series_pool,
                               key=lambda kv: len(kv[1].night_t)
                               if channel == 1 else len(kv[1].ep_t))
                t_start = float(rng.uniform(pp.ERA_LO, pp.ERA_HI - dur))
                if channel == 1:
                    occ = int(((S.night_t >= t_start) &
                               (S.night_t < t_start + dur)).sum())
                    if occ < v5_ch1.MIN_OCC[float(dur)]:
                        continue
                else:
                    tt, _ = v5_ch2.informative(S)
                    occ = int(((tt >= t_start) &
                               (tt < t_start + dur)).sum())
                    if occ < v5_ch2.MIN_OCC:
                        continue
                if sname == pp.POOL:
                    continue  # cannot inject into the pooled pseudo-series
                A, err = pp.read_raw(rec["path"])
                if err is not None:
                    continue
                inj = inject_arrays(A, sd, sname, t_start, dur, depth,
                                    duty, rng)
                if inj is None:
                    continue
                A2, win = inj
                sd2 = pp.build_source(sd.batch, sd.field, sd.src,
                                      rec["path"], A2)
                gd2 = v5_gate.StarGateData(sd2, rec["gd"].ra,
                                           rec["gd"].dec, rec["gd"].color)
                sc = gated_scores(sd2, gd2, field_stars[sd.field])
                if channel == 1:
                    r, T = sc["r1"], T1
                    got = sc["S1"]
                else:
                    r, T = sc["r2"], T2
                    got = sc["S2"]
                done += 1
                if r.get("series") is not None and got >= T and \
                        r["t0"] < win[1] and win[0] < r["t1"]:
                    rec_count += 1
            table[f"{depth}|{dur}|{int(duty * 100)}"] = {
                "recovered": rec_count, "n": done,
                "R_net": rec_count / done if done else None}
            log(f"ch{channel} cell depth={depth} dur={dur} duty={duty}: "
                f"R_net={rec_count}/{done} ({time.time() - t00:.0f}s)")
        return table

    tab1 = run_cell(CH1_GRID, 1)
    tab2 = run_cell(CH2_GRID, 2)

    # ---------------- dead-screen rule ----------------
    def cell_R(tab, depth, dur, duty):
        v = tab.get(f"{depth}|{dur}|{int(duty * 100)}")
        return v["R_net"] if v and v["R_net"] is not None else 0.0

    dead1 = all(cell_R(tab1, d, dur, 1.0) < 0.25
                for d in (1.0, 1.5) for dur in (2, 5, 10))
    dead2 = all(cell_R(tab2, 4.0, dur, 1.0) < 0.25 for dur in (2, 5, 10))
    dead = bool(dead1 or dead2)
    log(f"dead-screen: ch1_dead={dead1} ch2_dead={dead2} -> "
        f"{'STOP' if dead else 'screen is live'}")

    summary = {
        "seed": SEED, "far_ceiling": FAR_CEILING,
        "n_controls": len(ctrl_idx),
        "catalog_size": len(stars), "n_eligible": len(elig),
        "T1": T1, "far1_at_T1": far1, "T2": T2, "far2_at_T2": far2,
        "control_score_quantiles": {
            "S1": {q: float(np.quantile(cS1, float(q))) for q in
                   ("0.9", "0.99", "0.999", "1.0")},
            "S2": {q: float(np.quantile(cS2, float(q))) for q in
                   ("0.9", "0.99", "0.999", "1.0")}},
        "injections_ch1": tab1, "injections_ch2": tab2,
        "dead_screen": {"ch1": bool(dead1), "ch2": bool(dead2),
                        "stop": dead},
        "headline_cells": {
            "ch1_1.0mag_5yr_100": cell_R(tab1, 1.0, 5, 1.0),
            "ch1_0.4mag_5yr_25": cell_R(tab1, 0.4, 5, 0.25),
            "ch2_4.0mag_5yr_100": cell_R(tab2, 4.0, 5, 1.0),
            "ch2_2.5mag_5yr_50": cell_R(tab2, 2.5, 5, 0.5)},
        "wall_time_s": time.time() - t00,
    }
    os.makedirs(RUN_DIR, exist_ok=True)
    with open(os.path.join(RUN_DIR, "calibration_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    np.savez(os.path.join(RUN_DIR, "control_scores.npz"),
             S1=cS1, S2=cS2)
    log(f"summary written; wall {summary['wall_time_s']:.0f}s")
    print(json.dumps(summary["headline_cells"], indent=1))


if __name__ == "__main__":
    main()
