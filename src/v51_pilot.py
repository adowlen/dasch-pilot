"""DASCH v5.1 pilot gate (Amendment 2, Section 6 of the amendment).

Loads the prep cache, fits the full p-hat surface (Ch1-flagged stars
excluded), runs 500 stratified null controls, 50 injections in each
of the 4 key cells, and the half-split dispersion diagnostic. Writes
pilot_summary.json. Runs NO score on real stars beyond the diagnostic
windows (bulk z statistics, not candidate scores) and the p-hat fit
itself, both of which are calibration by design.
"""

import json
import os
import pickle
import sys
import time
from collections import defaultdict

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5_calibrate as vc
import v5_preprocess as pp
import v51_ch2 as c2

SEED = 20261226
RUN_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                       "runs", "2026-12-26-v51-ch2")
KEY_CELLS = [(4.0, 2.0), (4.0, 5.0), (4.0, 10.0), (2.5, 5.0)]
PER_CELL = 50
N_CTRL_PER_STRATUM = 250


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def load_cache():
    with open(os.path.join(RUN_DIR, "prep_cache.pkl"), "rb") as fh:
        cache = pickle.load(fh)
    mask = {(f, s, int(k)) for f, s, k in cache["mask"]}
    return cache["records"], mask


def inject_trial(rec, surface, mask, depth, dur, rng):
    """One injection trial on an eligible host. Returns S2 result dict
    plus overlap flag, or None if the trial could not be placed."""
    sd, err = pp.load_source(rec["path"])
    if err is not None or not sd.series:
        return None
    # target group: most informative-epoch group of the host (masked rec)
    if rec["stratum"] == "ded":
        cand = [(g["series"], int(c2.informative_mask(g).sum()))
                for g in rec["groups"]]
        cand = [(s, n) for s, n in cand if s in sd.series]
        if not cand:
            return None
        sname = max(cand, key=lambda kv: kv[1])[0]
        tgt_t = None
        for g in rec["groups"]:
            if g["series"] == sname:
                tgt_t = g["t"][c2.informative_mask(g)]
        if tgt_t is None or len(tgt_t) == 0:
            return None
    else:
        sname = max(sd.series.items(),
                    key=lambda kv: len(kv[1].night_t))[0]
        if rec["groups"]:
            tgt_t = rec["groups"][0]["t"][c2.informative_mask(
                rec["groups"][0])]
        else:
            return None
        if len(tgt_t) == 0:
            return None
    S = sd.series[sname]
    for _ in range(40):
        t_start = float(rng.uniform(pp.ERA_LO, pp.ERA_HI - dur))
        n_inf = int(((tgt_t >= t_start) & (tgt_t < t_start + dur)).sum())
        n_det = int(((S.night_t >= t_start) &
                     (S.night_t < t_start + dur)).sum())
        if n_inf >= c2.MIN_NW and n_det >= 1:
            break
    else:
        return None
    A, err = pp.read_raw(rec["path"])
    if err is not None:
        return None
    inj = vc.inject_arrays(A, sd, sname, t_start, dur, depth, 1.0, rng)
    if inj is None:
        return None
    A2, win = inj
    sd2 = pp.build_source(sd.batch, sd.field, sd.src, rec["path"], A2)
    rec2 = {"star_id": rec["star_id"], "field": rec["field"],
            "stratum": rec["stratum"], "groups": c2.extract_groups(sd2)}
    rec2["groups"] = c2.apply_mask(rec2, mask)
    prep = c2.prepare_star(rec2, surface)
    if not prep:
        return None
    r = c2.s2_from_prepared(prep)
    r["overlap"] = bool(r["t0"] is not None and r["t0"] < win[1]
                        and win[0] < r["t0"] + r["W"])
    return r


def main():
    t00 = time.time()
    rng = np.random.default_rng(SEED)
    records, mask = load_cache()
    by_id = {r["star_id"]: r for r in records}
    fit_ids = {r["star_id"] for r in records if not r["ch1_flag"]}
    surface = c2.fit_phat(records, fit_ids)
    log(f"p-hat fit on {len(fit_ids)} stars "
        f"({time.time() - t00:.0f}s)")
    for st, S in surface.items():
        log(f"  stratum {st}: global={S['global']:.4f}, "
            f"cells fit={len(S['cell'])}/20")

    elig = [r for r in records if r["eligible"]]
    elig_by = {"ded": [r for r in elig if r["stratum"] == "ded"],
               "pool": [r for r in elig if r["stratum"] == "pool"]}
    log(f"eligible: {len(elig)} (ded {len(elig_by['ded'])}, "
        f"pool {len(elig_by['pool'])})")

    # ---------------- controls ----------------
    ctrl = {}
    for st in ("ded", "pool"):
        pool_recs = elig_by[st]
        replace = len(pool_recs) < N_CTRL_PER_STRATUM
        idx = rng.choice(len(pool_recs),
                         size=min(N_CTRL_PER_STRATUM, len(pool_recs))
                         if not replace else N_CTRL_PER_STRATUM,
                         replace=replace)
        vals = []
        for i in idx:
            rec = pool_recs[int(i)]
            prep = c2.prepare_star(rec, surface)
            if not prep:
                vals.append(0.0)
                continue
            y = c2.draw_null_y(prep, rng)
            vals.append(c2.s2_from_prepared(prep, y)["S2"])
        ctrl[st] = np.array(vals)
        log(f"controls {st}: n={len(vals)} p99="
            f"{np.quantile(vals, 0.99):.3f} ({time.time() - t00:.0f}s)")
    ctrl_all = np.concatenate([ctrl["ded"], ctrl["pool"]])
    p99 = float(np.quantile(ctrl_all, 0.99))
    log(f"pooled control p99 = {p99:.3f}")

    # ---------------- injections ----------------
    cells = {}
    for depth, dur in KEY_CELLS:
        vals = []
        recs = 0
        tries = 0
        while len(vals) < PER_CELL and tries < PER_CELL * 80:
            tries += 1
            rec = elig[int(rng.integers(0, len(elig)))]
            r = inject_trial(rec, surface, mask, depth, dur, rng)
            if r is None:
                continue
            vals.append(r["S2"])
            if r["S2"] >= p99 and r["overlap"]:
                recs += 1
        vals = np.array(vals)
        cells[f"{depth}|{int(dur)}|100"] = {
            "n": len(vals), "median_S2": float(np.median(vals)),
            "recovery_at_p99": recs / len(vals) if len(vals) else None,
            "n_recovered": recs}
        log(f"cell {depth} mag / {dur} yr: median S2="
            f"{np.median(vals):.2f}, recovery={recs}/{len(vals)} "
            f"({time.time() - t00:.0f}s)")

    # ---------------- half-split dispersion diagnostic ----------------
    universe = [r for r in records
                if any(c2.informative_mask(g).any() for g in r["groups"])]
    perm = rng.permutation(len(universe))
    fit_half = {universe[i]["star_id"] for i in perm[:len(perm) // 2]}
    fit_half -= {r["star_id"] for r in records if r["ch1_flag"]}
    held = [universe[i] for i in perm[len(perm) // 2:]]
    surf_h = c2.fit_phat(records, fit_half)
    log(f"half-split: fit on {len(fit_half)}, held-out {len(held)} "
        f"({time.time() - t00:.0f}s)")
    z_data = defaultdict(list)
    z_null = defaultdict(list)
    med_data = defaultdict(list)
    med_null = defaultdict(list)
    for rec in held:
        prep = c2.prepare_star(rec, surf_h)
        if not prep:
            continue
        y_null = c2.draw_null_y(prep, rng)
        for gi, pg in enumerate(prep):
            for yarr, store, medstore in (
                    (pg["y"], z_data, med_data),
                    (y_null[gi], z_null, med_null)):
                _, allw = c2._scan(pg["t"], pg["p"], yarr, want_all=True)
                for (t0, W, n, k, mu) in allw:
                    if mu <= 0:
                        continue
                    z = (k - mu) / mu
                    store[rec["stratum"]].append(z)
                    medstore[(c2.decade_of(np.array([t0]))[0],
                              rec["stratum"])].append(z)
    disp = {}
    disp_pass = True
    for st in ("ded", "pool"):
        zd = np.array(z_data[st])
        zn = np.array(z_null[st])
        def tva(a):
            lo, hi = np.quantile(a, [0.05, 0.95])
            return float(np.var(a[(a >= lo) & (a <= hi)]))
        ratio = tva(zd) / tva(zn) if len(zd) and len(zn) else None
        disp[st] = {"n_windows_data": int(len(zd)),
                    "n_windows_null": int(len(zn)),
                    "var_ratio_trimmed": ratio}
        if ratio is None or not (0.85 <= ratio <= 1.25):
            disp_pass = False
        log(f"dispersion {st}: var ratio={ratio}, n={len(zd)}")
    medians = {}
    for (d, st), zs in sorted(med_data.items()):
        medians[f"{st}|dec{d}"] = {"median_z_data": float(np.median(zs)),
                                   "n_windows": len(zs),
                                   "median_z_null": float(np.median(
                                       med_null[(d, st)]))}
        if abs(np.median(zs)) > 0.15:
            disp_pass = False
    log(f"dispersion medians: {medians}")

    # ---------------- verdict ----------------
    cell_pass = True
    for depth, dur in KEY_CELLS:
        if depth != 4.0:
            continue
        c = cells[f"{depth}|{int(dur)}|100"]
        if not (c["median_S2"] > p99 and
                c["recovery_at_p99"] is not None and
                c["recovery_at_p99"] >= 0.35):
            cell_pass = False
    verdict = bool(cell_pass and disp_pass)
    summary = {
        "seed": SEED, "p99_ctrl": p99,
        "ctrl_quantiles": {
            st: {q: float(np.quantile(ctrl[st], float(q)))
                 for q in ("0.5", "0.9", "0.99", "1.0")} for st in ctrl},
        "cells": cells, "dispersion": disp,
        "dispersion_medians": medians,
        "cell_gate_pass": cell_pass, "dispersion_pass": disp_pass,
        "pilot_verdict": "PASS" if verdict else "FAIL",
        "wall_time_s": time.time() - t00,
    }
    with open(os.path.join(RUN_DIR, "pilot_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    log(f"PILOT VERDICT: {summary['pilot_verdict']} "
        f"(wall {summary['wall_time_s']:.0f}s)")
    print(json.dumps(summary, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
