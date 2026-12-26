"""DASCH v5 Step 7: unblinded Channel 1 screen + Stage 5.1 triage.

Authorized by Alex's decision of 2026-12-26 (sync ruling da-9;
docs/PREREGISTRATION_v5.md Amendment 1). Channel 1 runs EXACTLY as
locked: T1 read only from runs/2026-12-26-v5-calibration/
thresholds_locked.json; candidacy = raw S1* >= T1 with f1* >= 0.20;
then the neighbor gate (vetoed candidates removed; plate-affected
nights dropped and the star re-scored, as in calibration's
gated_scores); survivors keep gated S1 >= T1.

Stop Rule 3: if raw Channel 1 candidates (pre-gate) exceed 50, the
run HALTS before triage and writes only the manifest plus a
neighbor-distribution diagnostic.

Channel 2 is DEFERRED_TO_V5.1 (Amendment 1) and is not scored here.

Stage 5.1 triage is cache-only (zero network / Starglass calls):
  - Gaia RUWE from the cached 2026-12-25 star-types cross-match
    (parts/*.csv, keyed by APASS name); NOT_RUN if the star is absent.
  - Blend: reference-catalog neighbors (stats.jsonl) within 15 arcsec
    with stdmag <= target stdmag + 2.5. (Cache-only version of the
    spec's Gaia-neighborhood check; the catalog is APASS-based, the
    same source the DASCH apertures were built from.)
  - Known-variable cross-match: NOT_RUN (no VSX/GCVS/SIMBAD catalog
    exists on disk for the catalog at large; fetching is out of scope
    for December).
  - Edge/batch: platenum concentration of the anomalous plates
    (single platenum, or a <=10-wide platenum run, covering >= 70%).
    The plate-radius sub-check (r > 0.85 R_plate) is NOT_RUN: no plate
    geometry (centers/radii) exists in the cache.
  - Color-slope audit (mandatory for UNDERPOPULATED survivors; run
    for all): pooled neighbor residuals vs catalog color on the
    anomalous nights; COLOR_TERM_SHIFT if the fit predicts a residual
    at the target's color >= 0.5 x the target's median anomalous
    residual.
  - Cross-series corroboration matrix + label on the final window.

Dispositions: REJECTED_ARTIFACT (cross-series CONTRADICTED_MULTI),
KNOWN_VARIABLE (unreachable while the catalog check is NOT_RUN),
AMBIGUOUS_HOLD (default for unresolved survivors), ESCALATE_TO_ALEX
(gate PASS + CONFIRMED_MULTI + no positive triage flag; NOT_RUN
checks are noted in the dossier but do not block escalation, since
plate inspection in January is the next gate). No candidate is
declared a discovery or a confirmed fade by this script.

Outputs under runs/2026-12-26-v5-run/: run_manifest.json,
candidates.jsonl, candidates.csv, limits_ch1.csv, limits_ch1.md,
candidates/<field>_<src>_dossier.md per gated survivor, SUMMARY.md.
"""

import csv
import glob
import json
import os
import subprocess
import sys
import time
from collections import defaultdict

import numpy as np
from scipy.stats import chi2 as chi2_dist

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5_ch1
import v5_gate
import v5_preprocess as pp

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAL_DIR = os.path.join(REPO, "runs", "2026-12-26-v5-calibration")
RUN_DIR = os.path.join(REPO, "runs", "2026-12-26-v5-run")
GAIA_PARTS = os.path.join(REPO, "runs", "2026-12-25-star-types", "parts")
STOP_RULE_3_MAX_RAW = 50
MU95_NULL = 2.9957  # -ln(0.05), one-sided Poisson 95% CL for n = 0


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def jclean(o):
    if isinstance(o, dict):
        return {k: jclean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [jclean(v) for v in o]
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return o


# ------------------------------------------------------------------ meta
def load_meta_full():
    """(field, src) -> stats record, from the stats.jsonl sitting in
    each array field dir. Also returns field -> [records] catalog."""
    by_key = {}
    by_field = defaultdict(list)
    seen_dirs = set()
    for p in pp.iter_array_paths():
        fdir = os.path.dirname(os.path.dirname(p))
        if fdir in seen_dirs:
            continue
        seen_dirs.add(fdir)
        sp = os.path.join(fdir, "stats.jsonl")
        if not os.path.exists(sp):
            continue
        with open(sp) as fh:
            for line in fh:
                try:
                    r = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if "src_index" not in r:
                    continue
                for k in ("ra_deg", "dec_deg", "stdmag", "color"):
                    r[k] = _f(r.get(k))
                src = f"src_{int(r['src_index']):04d}"
                by_key[(r["field"], src)] = r
                by_field[r["field"]].append(r)
    return by_key, by_field


def load_gaia():
    """APASS name -> Gaia row from the cached star-types cross-match."""
    out = {}
    for f in glob.glob(os.path.join(GAIA_PARTS, "*.csv")):
        with open(f) as fh:
            for row in csv.DictReader(fh):
                out[row["star"]] = row
    return out


def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return np.nan


# ---------------------------------------------------------------- triage
def platenum_concentration(path, series_name, anom_keys):
    """Anomalous-plate platenum concentration for one source.
    Returns dict with n_plates, top single-platenum share, top
    <=10-wide platenum-run share, flag."""
    z = np.load(path)
    t = np.asarray(z["t"], dtype=float)
    series = np.asarray(z["series"]).astype(str)
    plat = np.asarray(z["platenum"])
    is_met = np.asarray(z["is_meteor"], dtype=bool)
    era = (t >= pp.ERA_LO) & (t < pp.ERA_HI) & (~is_met) & \
        (series == series_name)
    keys = pp.night_key(t[era])
    sel = np.array([int(k) in anom_keys for k in keys])
    plats = plat[era][sel]
    if len(plats) == 0:
        return {"status": "NOT_RUN", "reason": "no anomalous plates found"}
    vals, counts = np.unique(plats, return_counts=True)
    top_single = counts.max() / len(plats)
    order = np.argsort(vals)
    vals_s, counts_s = vals[order], counts[order]
    top_run = 0.0
    j = 0
    run_sum = 0
    for i in range(len(vals_s)):
        run_sum += counts_s[i]
        while vals_s[i] - vals_s[j] > 10:
            run_sum -= counts_s[j]
            j += 1
        top_run = max(top_run, run_sum / len(plats))
    return {"status": "RUN", "n_anom_plates": int(len(plats)),
            "n_unique_platenums": int(len(vals)),
            "top_platenum": int(vals[int(np.argmax(counts))]),
            "top_single_share": float(top_single),
            "top_run10_share": float(top_run),
            "flag": bool(max(top_single, top_run) >= 0.70)}


def color_slope_audit(target, field_stars, anom_keys, target_resid_med):
    """Pooled neighbor residual-vs-color fit on anomalous nights."""
    cands = []
    for st in field_stars:
        if st is target or not np.isfinite(st.color):
            continue
        dra = (st.ra - target.ra) * np.cos(np.radians(target.dec))
        d = float(np.hypot(dra, st.dec - target.dec))
        cands.append((d, st))
    cands.sort(key=lambda x: x[0])
    neigh = [st for _, st in cands[:10]]
    xs, ys = [], []
    for st in neigh:
        for k in anom_keys:
            v = v5_gate._lookup(st.nk, st.nres, int(k))
            if v is not None:
                xs.append(st.color)
                ys.append(v)
    if len(xs) < 20 or (xs and max(xs) - min(xs) < 0.5):
        return {"status": "NOT_RUN",
                "reason": f"insufficient neighbor-color points ({len(xs)})"}
    x = np.array(xs) - target.color
    y = np.array(ys)
    slope, intercept = np.polyfit(x, y, 1)
    pred = float(intercept)  # predicted residual at the target's color
    return {"status": "RUN", "n_points": len(xs), "n_neighbors": len(neigh),
            "slope_mag_per_mag": float(slope),
            "pred_resid_at_target_color": pred,
            "target_resid_median": float(target_resid_med),
            "flag": bool(pred >= 0.5 * target_resid_med)}


def corroboration_matrix(sd, t0, t1):
    rows = []
    for name, S in sd.series.items():
        m = (S.night_t >= t0) & (S.night_t < t1)
        if m.sum() == 0:
            rows.append({"series": name, "n_nights": 0, "n_faint": 0,
                         "median_resid": None, "max_resid": None})
            continue
        rows.append({"series": name, "n_nights": int(m.sum()),
                     "n_faint": int((S.faint & m).sum()),
                     "median_resid": float(np.median(S.night_resid[m])),
                     "max_resid": float(np.max(S.night_resid[m]))})
    return rows


def triage(rec, meta_rec, gaia, field_catalog):
    """Stage 5.1 triage for one gated survivor. Mutates/returns rec."""
    sd = rec["_sd"]
    fin = rec["final"]
    t = {"checks": {}}
    ref = meta_rec.get("ref_text") if meta_rec else None
    # --- Gaia RUWE ---
    grow = gaia.get(ref) if ref else None
    if grow is not None:
        ruwe = _f(grow.get("ruwe"))
        t["checks"]["ruwe"] = {
            "status": "RUN", "ruwe": ruwe,
            "gaia_source_id": grow.get("source_id"),
            "phot_g_mean_mag": _f(grow.get("phot_g_mean_mag")),
            "bp_rp": _f(grow.get("bp_rp")),
            "flag_HIGH_RUWE": bool(np.isfinite(ruwe) and ruwe > 1.4)}
    else:
        t["checks"]["ruwe"] = {"status": "NOT_RUN",
                               "reason": "star absent from cached "
                                         "star-types Gaia cross-match"}
    # --- blend (reference catalog, cache-only) ---
    if meta_rec and np.isfinite(meta_rec.get("ra_deg", np.nan)) and \
            np.isfinite(meta_rec.get("stdmag", np.nan)):
        ra0, dec0 = meta_rec["ra_deg"], meta_rec["dec_deg"]
        m0 = meta_rec["stdmag"]
        hits = []
        for o in field_catalog:
            if o is meta_rec:
                continue
            if not (np.isfinite(o.get("ra_deg", np.nan)) and
                    np.isfinite(o.get("stdmag", np.nan))):
                continue
            dra = (o["ra_deg"] - ra0) * np.cos(np.radians(dec0))
            sep = float(np.hypot(dra, o["dec_deg"] - dec0)) * 3600.0
            if sep <= 15.0 and o["stdmag"] <= m0 + 2.5:
                hits.append({"ref_text": o["ref_text"], "sep_arcsec": sep,
                             "stdmag": o["stdmag"]})
        t["checks"]["blend"] = {
            "status": "RUN", "n_hits": len(hits), "hits": hits,
            "flag_BLENDED_APERTURE": bool(hits),
            "note": "reference-catalog (APASS) neighbors, cache-only"}
    else:
        t["checks"]["blend"] = {"status": "NOT_RUN",
                                "reason": "no catalog position"}
    # --- known variable ---
    t["checks"]["known_variable"] = {
        "status": "NOT_RUN",
        "reason": "no VSX/GCVS/SIMBAD catalog on disk for the catalog "
                  "at large; fetching out of scope (December)"}
    # --- edge / batch ---
    anom_keys = set(int(k) for k in
                    np.round(fin["anom_t"] * 365.25).astype(np.int64))
    pc = platenum_concentration(rec["_path"], fin["series"], anom_keys)
    t["checks"]["edge_batch"] = pc
    t["checks"]["plate_radius"] = {
        "status": "NOT_RUN",
        "reason": "no plate geometry (centers/radii) in cache"}
    # --- color-slope audit ---
    resid_med = float(np.median(fin["anom_resid"]))
    cs = color_slope_audit(rec["_gd"], rec["_field_stars"], anom_keys,
                           resid_med)
    t["checks"]["color_slope"] = cs
    # --- corroboration ---
    t["matrix"] = corroboration_matrix(sd, fin["t0"], fin["t1"])
    # --- disposition ---
    flags = []
    if t["checks"]["ruwe"].get("flag_HIGH_RUWE"):
        flags.append("HIGH_RUWE")
    if t["checks"]["blend"].get("flag_BLENDED_APERTURE"):
        flags.append("BLENDED_APERTURE")
    if pc.get("flag"):
        flags.append("EDGE_OR_BATCH_RISK")
    if cs.get("flag"):
        flags.append("COLOR_TERM_SHIFT")
    t["flags"] = flags
    if rec["label"] == "CONTRADICTED_MULTI":
        disp = "REJECTED_ARTIFACT"
        why = "cross-series label CONTRADICTED_MULTI: another series " \
              "covers the window with normal brightness"
    elif rec["gate_status"] == "PASS" and \
            rec["label"] == "CONFIRMED_MULTI" and not flags:
        disp = "ESCALATE_TO_ALEX"
        why = "gate PASS, CONFIRMED_MULTI, no positive triage flag " \
              "(NOT_RUN checks noted; January plate inspection is " \
              "the next gate)"
    else:
        disp = "AMBIGUOUS_HOLD"
        why = "unresolved after automated triage (see flags/labels)"
    if rec["label"] == "SINGLE_SERIES_HOLD" and \
            ("EDGE_OR_BATCH_RISK" in flags or "COLOR_TERM_SHIFT" in flags):
        t["january_priority"] = "LOW_PRIORITY_HOLD"
    elif rec["label"] == "CONFIRMED_MULTI" and rec["gate_status"] == "PASS":
        t["january_priority"] = "1_CONFIRMED_MULTI_PASS"
    elif rec["label"] == "SINGLE_SERIES_HOLD" and \
            rec["gate_status"] == "PASS":
        t["january_priority"] = "2_SINGLE_SERIES_PASS"
    elif rec["gate_status"] == "UNDERPOPULATED":
        t["january_priority"] = "3_UNDERPOPULATED"
    else:
        t["january_priority"] = "HOLD"
    rec["triage"] = t
    rec["disposition"] = disp
    rec["disposition_reason"] = why
    return rec


# ---------------------------------------------------------------- dossier
def write_dossier(rec, meta_rec):
    sd = rec["_sd"]
    fin = rec["final"]
    t = rec["triage"]
    ref = meta_rec.get("ref_text") if meta_rec else "(unknown)"
    lines = []
    lines.append(f"# DASCH v5 candidate dossier: {rec['star_id']}")
    lines.append("")
    lines.append(f"- Star: {ref} (field {rec['field']}, {rec['src']}, "
                 f"batch {rec['batch']})")
    if meta_rec:
        lines.append(f"- Position: RA {meta_rec['ra_deg']:.5f}, "
                     f"Dec {meta_rec['dec_deg']:.5f}; catalog mag "
                     f"{meta_rec['stdmag']:.2f}, catalog color "
                     f"{meta_rec['color']:.2f}")
    lines.append(f"- Baseline (median of series baselines): "
                 f"{sd.baseline:.3f} mag; pooled sigma0 {sd.sigma0_all:.3f}")
    lines.append("")
    lines.append("## Channel 1 result (locked v5, T1 from "
                 "thresholds_locked.json)")
    lines.append(f"- Raw S1* = {rec['S1_raw']:.3f}; gated S1 = "
                 f"{rec['S1_gated']:.3f}; T1 = {rec['T1']:.3f}")
    lines.append(f"- Best series {fin['series']}, window "
                 f"{fin['t0']:.2f} to {fin['t1']:.2f} (W = {fin['W']:.0f} "
                 f"yr): {fin['k']} faint nights of {fin['n']} "
                 f"(f = {fin['f']:.2f}), null rate p0 = {fin['p0']:.3f}")
    lines.append(f"- Median anomalous-night residual: "
                 f"{float(np.median(fin['anom_resid'])):.2f} mag")
    lines.append(f"- Anomalous nights (decimal year, residual mag):")
    for tt, rr in zip(fin["anom_t"], fin["anom_resid"]):
        lines.append(f"  - {tt:.3f}, {rr:+.2f}")
    lines.append("")
    lines.append("## Neighbor gate")
    lines.append(f"- Status: {rec['gate_status']}"
                 + (f" (color tier +-{rec['gate_tier']})"
                    if rec.get("gate_tier") else "")
                 + f"; tested anomalous nights: {rec['gate_n_tested']}; "
                 f"fraction plate-affected: {rec['gate_frac']:.2f}")
    lines.append(f"- Cross-series label: {rec['label']}")
    lines.append("")
    lines.append("## Stage 5.1 triage (cache-only, 2026-12-26)")
    for name, chk in t["checks"].items():
        lines.append(f"- {name}: {json.dumps(jclean(chk), default=str)}")
    lines.append(f"- Positive flags: {t['flags'] or 'none'}")
    lines.append(f"- January queue priority: {t['january_priority']}")
    lines.append("")
    lines.append("## Cross-series corroboration matrix")
    lines.append("| series | nights in window | faint | median resid | "
                 "max resid |")
    lines.append("|---|---|---|---|---|")
    for r in t["matrix"]:
        mr = f"{r['median_resid']:+.2f}" if r["median_resid"] is not None \
            else "-"
        xr = f"{r['max_resid']:+.2f}" if r["max_resid"] is not None \
            else "-"
        lines.append(f"| {r['series']} | {r['n_nights']} | "
                     f"{r['n_faint']} | {mr} | {xr} |")
    lines.append("")
    lines.append("## Null hypotheses to kill in January (Stage 5.2/5.3)")
    lines.append("- Emulsion / plate-series zero-point shift in the best "
                 "series (plate-image blink vs color-matched neighbors).")
    lines.append("- Aperture blend: a neighbor brightening/fading inside "
                 "the plate aperture (blend check above is catalog-only).")
    lines.append("- Known variable class (VSX/GCVS cross-match NOT_RUN "
                 "in December; required before any claim).")
    lines.append("- Plate defects concentrated in one platenum run "
                 "(concentration check above; plate images decide).")
    lines.append("")
    lines.append(f"## Disposition: {rec['disposition']}")
    lines.append(rec["disposition_reason"] + ".")
    lines.append("")
    lines.append("No discovery or confirmed-fade claim is made by this "
                 "dossier. Plate-image inspection (Stage 5.2, January, "
                 "<= 150 Starglass requests, separate approval) and "
                 "independent Davey + Neon critique (Stage 5.3) come "
                 "first; any claim requires Alex's explicit call.")
    path = os.path.join(RUN_DIR, "candidates",
                        f"{rec['star_id']}_dossier.md")
    with open(path, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    return path


# ----------------------------------------------------------------- limits
def wilson_lower(p, n, z=1.0):
    if n <= 0:
        return 0.0
    d = 1.0 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return float(max(0.0, c - h))


def limit_tables(n_elig, n_hold):
    cal = json.load(open(os.path.join(CAL_DIR, "calibration_summary.json")))
    tab = cal["injections_ch1"]
    mus = {"clean_null": MU95_NULL}
    if n_hold > 0:
        mus["hold_inclusive"] = float(
            0.5 * chi2_dist.ppf(0.95, 2 * (n_hold + 1)))
    rows = []
    for key, cell in sorted(tab.items()):
        depth, dur, duty = key.split("|")
        depth, dur, duty = float(depth), int(dur), int(duty) / 100.0
        R = cell["R_net"]
        n = cell["n"]
        Rlo = wilson_lower(R, n)
        row = {"depth_mag": depth, "duration_yr": dur, "duty": duty,
               "R_net": R, "n_inj": n, "R_net_wilson_lo_1sig": Rlo,
               "status": "OK" if R >= 0.10 else "UNCONSTRAINED"}
        for name, mu in mus.items():
            if R >= 0.10:
                f95 = mu / (n_elig * R)
                row[f"f95_{name}"] = f95
                row[f"gamma95_{name}"] = f95 / (50.0 - dur)
            else:
                row[f"f95_{name}"] = None
                row[f"gamma95_{name}"] = None
            if Rlo > 0 and R >= 0.10:
                f95c = mu / (n_elig * Rlo)
                row[f"f95_{name}_cons"] = f95c
                row[f"gamma95_{name}_cons"] = f95c / (50.0 - dur)
            else:
                row[f"f95_{name}_cons"] = None
                row[f"gamma95_{name}_cons"] = None
        rows.append(row)
    return rows, mus


def write_limits(rows, mus, n_elig, n_hold, counts):
    os.makedirs(RUN_DIR, exist_ok=True)
    cols = list(rows[0].keys())
    with open(os.path.join(RUN_DIR, "limits_ch1.csv"), "w", newline="") \
            as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    hl = {(r["depth_mag"], r["duration_yr"], r["duty"]): r for r in rows}
    a = hl[(1.0, 5, 1.0)]
    b = hl[(0.4, 5, 0.25)]
    L = []
    L.append("# DASCH v5 Channel 1: 95% CL upper limits (2026-12-26)")
    L.append("")
    L.append(f"Eligible stars N_elig,1 = {n_elig}. Zero confirmed novel "
             f"fades. Clean-null Poisson bound mu_95(0) = {MU95_NULL}.")
    if n_hold > 0:
        L.append(f"Unresolved survivors (AMBIGUOUS_HOLD + "
                 f"ESCALATE_TO_ALEX) = {n_hold}; hold-inclusive Garwood "
                 f"bound mu_95({n_hold}) = {mus['hold_inclusive']:.3f} "
                 f"is tabulated alongside.")
    L.append("")
    L.append("f_95 = mu_95 / (N_elig x R_net); Gamma_95 = f_95 / "
             "(50 - W) per star per year. Conservative columns use the "
             "1-sigma Wilson lower bound of R_net (n_inj = 200/cell). "
             "Cells with R_net < 0.10 are UNCONSTRAINED.")
    L.append("")
    L.append("Headline cells (nominal R_net):")
    for name, r in (("1.0 mag, 5 yr, 100% duty", a),
                    ("0.4 mag, 5 yr, 25% duty", b)):
        L.append(f"- {name}: R_net = {r['R_net']:.3f}; "
                 f"f_95 < {r['f95_clean_null'] * 100:.3f}% "
                 f"(Gamma_95 < {r['gamma95_clean_null']:.3e} "
                 f"star^-1 yr^-1); conservative f_95 < "
                 f"{r['f95_clean_null_cons'] * 100:.3f}%.")
        if n_hold > 0:
            L.append(f"  Hold-inclusive: f_95 < "
                     f"{r['f95_hold_inclusive'] * 100:.3f}% "
                     f"(Gamma_95 < {r['gamma95_hold_inclusive']:.3e}).")
    L.append("")
    L.append("Statement (Branch A, Channel 1 only; Channel 2 deferred "
             "to v5.1, no limit claimed): across "
             f"{n_elig} eligible off-plane DASCH DR7 stars (1900-1950), "
             "Channel 1 found zero confirmed novel shallow/intermittent "
             f"fades at FAR <= 1e-3, placing a 95% CL upper limit of "
             f"f_95 < {a['f95_clean_null'] * 100:.3f}% for reference "
             "events of depth 1.0 mag, duration 5 yr, 100% duty cycle "
             f"(R_net = {a['R_net']:.3f}). Full per-cell table: "
             "limits_ch1.csv.")
    with open(os.path.join(RUN_DIR, "limits_ch1.md"), "w") as fh:
        fh.write("\n".join(L) + "\n")


# -------------------------------------------------------------------- main
def main():
    t00 = time.time()
    os.makedirs(os.path.join(RUN_DIR, "candidates"), exist_ok=True)
    lock = json.load(open(os.path.join(CAL_DIR, "thresholds_locked.json")))
    T1 = float(lock["T1"])
    log(f"T1 = {T1:.4f} (locked, commit {lock['git_sha'][:7]})")

    meta, by_field = load_meta_full()
    gaia = load_gaia()
    log(f"meta records: {len(meta)}; gaia rows: {len(gaia)}")

    paths = pp.iter_array_paths()
    stars = []
    field_stars = defaultdict(list)
    for i, p in enumerate(paths):
        sd, err = pp.load_source(p)
        if err is not None:
            log(f"READ ERROR {p}: {err}")
            continue
        m = meta.get((sd.field, sd.src), {})
        gd = v5_gate.StarGateData(sd, _f(m.get("ra_deg")),
                                  _f(m.get("dec_deg")), _f(m.get("color")))
        rec = {"sd": sd, "gd": gd, "path": p,
               "elig1": pp.ch1_eligible(sd)}
        stars.append(rec)
        field_stars[sd.field].append(gd)
        if (i + 1) % 3000 == 0:
            log(f"loaded {i + 1}/{len(paths)}")
    elig = [s for s in stars if s["elig1"]]
    log(f"loaded {len(stars)} stars; Ch1-eligible {len(elig)} "
        f"({time.time() - t00:.0f}s)")

    # ---------------- Step 7: raw screen ----------------
    raw_cands = []
    n_ge_T_only = 0
    for rec in elig:
        r = v5_ch1.score_source(rec["sd"])
        if r.get("series") is None:
            continue
        if r["S1"] >= T1:
            n_ge_T_only += 1
            if r["f"] >= 0.20:
                raw_cands.append((rec, r))
    log(f"raw candidates (S1 >= T1 and f >= 0.20): {len(raw_cands)}; "
        f"S1 >= T1 regardless of f: {n_ge_T_only}")

    sha = subprocess.run(["git", "-C", REPO, "rev-parse", "HEAD"],
                         capture_output=True, text=True).stdout.strip()
    manifest = {
        "run": "v5 Step 7 Channel 1 unblinded screen + Stage 5.1 triage",
        "date": "2026-12-26", "git_sha_at_run": sha,
        "authority": "Alex decision 2026-12-26 (sync ruling da-9); "
                     "PREREGISTRATION_v5.md Amendment 1",
        "T1": T1, "T1_source": "runs/2026-12-26-v5-calibration/"
                               "thresholds_locked.json",
        "channel2": "DEFERRED_TO_V5.1 (not scored)",
        "catalog_size": len(stars), "n_elig_ch1": len(elig),
        "n_raw_ge_T1_any_f": n_ge_T_only,
        "n_raw_candidates": len(raw_cands),
        "stop_rule_3_limit": STOP_RULE_3_MAX_RAW,
        "stop_rule_3_fired": len(raw_cands) > STOP_RULE_3_MAX_RAW,
        "network_calls": 0,
    }

    if len(raw_cands) > STOP_RULE_3_MAX_RAW:
        # ---- Stop Rule 3: halt, neighbor-distribution diagnostic ----
        log("STOP RULE 3 FIRED: raw candidates > 50; halting before "
            "gate/triage")
        rng = np.random.default_rng(20261226)

        def nb_profile(recs):
            prof = {"n": 0, "underpopulated": 0, "tiers": {},
                    "counts": []}
            for rc, _r in recs:
                nb, tier = v5_gate.select_neighbors(
                    rc["gd"], field_stars[rc["sd"].field])
                prof["n"] += 1
                if nb is None:
                    prof["underpopulated"] += 1
                else:
                    prof["counts"].append(len(nb))
                    k = f"{tier:.2f}"
                    prof["tiers"][k] = prof["tiers"].get(k, 0) + 1
            if prof["counts"]:
                prof["median_neighbors"] = float(
                    np.median(prof["counts"]))
            return prof

        cand_prof = nb_profile(raw_cands)
        pool = [rc for rc in elig
                if all(rc is not c[0] for c in raw_cands)]
        sample = [pool[i] for i in
                  rng.choice(len(pool), size=min(300, len(pool)),
                             replace=False)]
        base_prof = nb_profile([(rc, None) for rc in sample])
        manifest["stop_rule_3_diagnostic"] = {
            "candidates_neighbor_profile": cand_prof,
            "baseline_eligible_sample_profile": base_prof,
            "note": "Compare candidate neighbor availability vs the "
                    "eligible-star baseline: a flood concentrated in "
                    "UNDERSPOPULATED / wide-tier stars points at "
                    "gate-starved systematics; a flood with normal "
                    "neighbor profiles points at a score-null "
                    "misestimate. Diagnosis required before any v5.1 "
                    "redesign; no triage was run."}
        manifest["wall_time_s"] = time.time() - t00
        with open(os.path.join(RUN_DIR, "run_manifest.json"), "w") as fh:
            json.dump(jclean(manifest), fh, indent=1, sort_keys=True)
        log(f"manifest written; wall {manifest['wall_time_s']:.0f}s")
        print("STOP_RULE_3_FIRED")
        return

    # ---------------- gate ----------------
    survivors = []
    n_veto = 0
    n_below = 0
    for rec, r in raw_cands:
        gd = rec["gd"]
        g = v5_gate.apply_gate(gd, field_stars[rec["sd"].field], r, 1)
        if g["status"] == "VETO":
            n_veto += 1
            continue
        if g["dropped_keys"]:
            r2 = v5_ch1.score_source(rec["sd"], g["dropped_keys"])
            gated = r2["S1"]
            fin = r2
        else:
            gated = r["S1"]
            fin = r
        if fin.get("series") is None or gated < T1:
            n_below += 1
            continue
        label = v5_gate.cross_series_label(rec["sd"], fin, 1)
        m = meta.get((rec["sd"].field, rec["sd"].src), {})
        out = {
            "star_id": f"{rec['sd'].field}_{rec['sd'].src}",
            "batch": rec["sd"].batch, "field": rec["sd"].field,
            "src": rec["sd"].src, "ref_text": m.get("ref_text"),
            "ra_deg": _f(m.get("ra_deg")), "dec_deg": _f(m.get("dec_deg")),
            "stdmag": _f(m.get("stdmag")), "color": _f(m.get("color")),
            "S1_raw": r["S1"], "S1_gated": gated, "T1": T1,
            "gate_status": g["status"], "gate_tier": g.get("tier"),
            "gate_frac": g["frac_affected"],
            "gate_n_tested": g["n_tested"],
            "label": label,
            "final": {k: fin[k] for k in
                      ("series", "t0", "t1", "W", "n", "k", "f", "p0")},
            "final_anom_t": [float(x) for x in fin["anom_t"]],
            "final_anom_resid": [float(x) for x in fin["anom_resid"]],
            "_sd": rec["sd"], "_gd": gd, "_path": rec["path"],
            "_field_stars": field_stars[rec["sd"].field],
        }
        out["final"]["anom_t"] = fin["anom_t"]
        out["final"]["anom_resid"] = fin["anom_resid"]
        survivors.append(out)
    log(f"gate: vetoed {n_veto}, dropped below T1 {n_below}, "
        f"survivors {len(survivors)}")

    # ---------------- Stage 5.1 triage ----------------
    for out in survivors:
        m = meta.get((out["field"], out["src"]), {})
        triage(out, m, gaia, by_field[out["field"]])
        dp = write_dossier(out, m)
        out["dossier"] = os.path.relpath(dp, REPO)
        log(f"triage {out['star_id']}: {out['disposition']} "
            f"flags={out['triage']['flags']}")

    disp_counts = defaultdict(int)
    for out in survivors:
        disp_counts[out["disposition"]] += 1
    n_hold = sum(1 for out in survivors
                 if out["disposition"] in ("AMBIGUOUS_HOLD",
                                           "ESCALATE_TO_ALEX"))

    # ---------------- limits ----------------
    rows, mus = limit_tables(len(elig), n_hold)
    write_limits(rows, mus, len(elig), n_hold, disp_counts)

    # ---------------- outputs ----------------
    pub = []
    for out in survivors:
        o = {k: v for k, v in out.items() if not k.startswith("_")}
        o["final"] = {k: v for k, v in o["final"].items()
                      if k not in ("anom_t", "anom_resid")}
        pub.append(o)
    with open(os.path.join(RUN_DIR, "candidates.jsonl"), "w") as fh:
        for o in pub:
            fh.write(json.dumps(jclean(o), default=str) + "\n")
    with open(os.path.join(RUN_DIR, "candidates.csv"), "w", newline="") \
            as fh:
        w = csv.writer(fh)
        w.writerow(["star_id", "ref_text", "field", "src", "S1_raw",
                    "S1_gated", "series", "t0", "t1", "W", "n", "k", "f",
                    "gate_status", "label", "disposition", "flags",
                    "january_priority"])
        for out in survivors:
            f = out["final"]
            w.writerow([out["star_id"], out["ref_text"], out["field"],
                        out["src"], f"{out['S1_raw']:.3f}",
                        f"{out['S1_gated']:.3f}", f["series"],
                        f"{f['t0']:.2f}", f"{f['t1']:.2f}", f["W"],
                        f["n"], f["k"],
                        f"{f['f']:.2f}", out["gate_status"], out["label"],
                        out["disposition"],
                        ";".join(out["triage"]["flags"]),
                        out["triage"]["january_priority"]])
    manifest.update({
        "n_gate_vetoed": n_veto, "n_gate_dropped_below_T1": n_below,
        "n_survivors": len(survivors),
        "dispositions": dict(disp_counts),
        "n_unresolved_holds": n_hold,
        "wall_time_s": time.time() - t00,
    })
    with open(os.path.join(RUN_DIR, "run_manifest.json"), "w") as fh:
        json.dump(jclean(manifest), fh, indent=1, sort_keys=True)

    hl = {(r["depth_mag"], r["duration_yr"], r["duty"]): r for r in rows}
    S = ["# DASCH v5 run summary (Step 7 Ch1 + Stage 5.1 triage)",
         "", f"Date: 2026-12-26. Authority: Alex decision 2026-12-26 "
         "(da-9), PREREGISTRATION_v5.md Amendment 1.",
         f"Catalog {len(stars)}; Ch1-eligible {len(elig)}; raw "
         f"candidates {len(raw_cands)} (Stop Rule 3 limit "
         f"{STOP_RULE_3_MAX_RAW}, not fired); gate vetoed {n_veto}; "
         f"dropped below T1 after night-drop {n_below}; survivors "
         f"{len(survivors)}.",
         f"Dispositions: {dict(disp_counts)}.",
         ""]
    for out in survivors:
        f = out["final"]
        S.append(f"- {out['star_id']} ({out['ref_text']}): "
                 f"{out['disposition']}; series {f['series']}, window "
                 f"{f['t0']:.1f}-{f['t1']:.1f}, f={f['f']:.2f}, gate "
                 f"{out['gate_status']}, label {out['label']}, flags "
                 f"{out['triage']['flags'] or 'none'}.")
    S += ["",
          f"Limits: limits_ch1.md / limits_ch1.csv (headline 1.0/5/100: "
          f"f95 < {hl[(1.0, 5, 1.0)]['f95_clean_null'] * 100:.3f}%; "
          f"0.4/5/25: f95 < "
          f"{hl[(0.4, 5, 0.25)]['f95_clean_null'] * 100:.3f}%).",
          "Channel 2: DEFERRED_TO_V5.1, not scored, no limit claimed.",
          "No discovery or confirmed-fade claim is made. Next step is "
          "January Stage 5.2 plate inspection (<= 150 requests, "
          "separate approval) for unresolved survivors."]
    with open(os.path.join(RUN_DIR, "SUMMARY.md"), "w") as fh:
        fh.write("\n".join(S) + "\n")
    log(f"done; wall {time.time() - t00:.0f}s")
    print(json.dumps(jclean(manifest), indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
