#!/usr/bin/env python3
"""DASCH-native vanished-star screen: RY Cnc field (cached session data).

The first field screen (runs/2026-12-21-field-screen.md) never ran the
non-detection analysis: its faint screen used detections only, so a real
disappearance - which lives in the limiting-magnitude rows - was
invisible to it. This screen implements candidate 3 of
candidate-menu.md on the data already fetched for that field (517
sources, session/lightcurves/*.ecsv, read directly - no new API calls).

Statistic (per source):
  - Good detections: finite magcal_magdep surviving the pilot's cuts in
    the design's order (DASCH standard AFLAGS mask, 15-arcsec
    separation cut, SUSPECTED_DEFECT), counted on detections only.
  - Established early brightness: median of good detections in the
    early window (year <= 1935), requiring >= 8 detections spanning
    >= 4 yr ("strong multi-epoch").
  - Late deep opportunities: rows in the late window (year >= 1950)
    whose limiting_mag_local is at least 1.0 mag deeper (numerically
    larger) than the established brightness. A source counts as
    vanished only if those plates should have seen it and did not:
    zero good detections anywhere in the late window.
  - Deep-limit sanity (pilot-design.md cut 5): single odd limits do
    not count - candidacy requires >= 8 deep opportunities on
    >= 5 distinct plates from >= 3 distinct series spanning >= 10 yr,
    with >= 5 of them after the last detection. Isolated deep limits
    far below the source brightness are exactly the failure mode the
    guide warns about, so depth is also capped: opportunities deeper
    than M_early + 3.5 are counted separately and never required.
  - Faded class (secondary): >= 3 late good detections, all
    >= 1.5 mag fainter than the early median. Not vanishing, but the
    same statistic's other tail, recorded for the report.
  - Regimes/caveats recorded per candidate: bright end (APASS
    stdmag < 9, the field screen's unreliable regime), total proper
    motion from the refcat, nearest refcat neighbor (splitting check).
  - Rule C15 (in force 2026-12-23): rows on plates whose color term
    is outside -0.6..0.6, or with no known term, are dropped before
    any accounting (tallied as rej_c15_red / rej_c15_nocolor).
  - Camera-by-camera expectation (added 2026-12-24, request cl-4,
    method of runs/2026-12-23-camera-aware-vanish/): the late-window
    expectation is no longer a count of deep plates. For each camera
    series, the chance a plate lists the star is learned from the
    pooled record of the field's screenable stars, binned by how far
    the plate's limit goes below the star's early brightness. Series
    where the star itself was listed early are calibrated on the
    star's own early rate (the exact conditional chance of no late
    listing is recorded as p0_vanish_cam); series with no early
    plates borrow the pooled rate, scaled by the star's overall
    early listing level. Candidacy requires exp_late_cam >= 8 on top
    of the deep-coverage conditions. Simplification vs the cross-field
    version: similar stars are the field's own screenable stars,
    pooled without the sharpness-group split.

Outputs (runs/2026-12-21-vanished-screen/):
    stats.jsonl     one JSON object per source (all 517)
    screen_summary.json
    vanished_screen.log

Run with the project venv:
    venv/bin/python code/run_vanished_screen.py
"""

import glob
import json
import os
import sys
import time as time_mod
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
SESSION_ROOT = os.path.join(PROJECT, "session")
LC_DIR = os.path.join(SESSION_ROOT, "lightcurves")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-vanished-screen")
os.makedirs(RUN_DIR, exist_ok=True)

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from astropy.table import Table  # noqa: E402
from astropy.time import Time  # noqa: E402

sys.path.insert(0, os.path.join(PROJECT, "code"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dasch_fetch  # noqa: E402  (wrong-date plate flags)
import plate_colors  # noqa: E402  (rule C15, in force 2026-12-23)
from daschlab.photometry import AFlags  # noqa: E402

STANDARD_BAD = int(
    AFlags.HIGH_BACKGROUND
    | AFlags.LARGE_ISO_RMS
    | AFlags.LARGE_LOCAL_SMOOTH_RMS
    | AFlags.CLOSE_TO_LIMITING
    | AFlags.BIN_DRAD_UNKNOWN
)
DEFECT = int(AFlags.SUSPECTED_DEFECT)

EARLY_MAX_YEAR = 1935.0     # early window: year <= this
LATE_MIN_YEAR = 1950.0      # late window: year >= this
MIN_EARLY_DET = 8           # strong multi-epoch early detections
MIN_EARLY_SPAN_YR = 4.0
DEPTH_MARGIN = 1.0          # late limits must reach M_early + this
MIN_LATE_DEEP_OPP = 8
MIN_DEEP_PLATES = 5
MIN_DEEP_SERIES = 3
MIN_DEEP_SPAN_YR = 10.0
MIN_DEEP_AFTER_LAST = 5     # deep opportunities after last detection
BRIGHT_END_STDMAG = 9.0     # field screen observation 4
FADED_MIN_LATE_DET = 3
FADED_MIN_DROP = 1.5

# camera-by-camera expectation (cl-4): margin bins match the
# cross-field version's EDGE; a bin's pooled rate is trusted at >= 20
# rows, else the series-wide rate, else the field-wide rate.
CAM_EDGE = np.arange(-0.5, 4.01, 0.25)
CAM_MIN_BIN_ROWS = 20
CAM_MIN_EXP = 8.0           # candidacy needs at least this many expected
CAM_OWN_MIN_EN = 3.0        # star-level calibration needs this much
                            # pooled expectation on the near side

STATS_PATH = os.path.join(RUN_DIR, "stats.jsonl")
SUMMARY_PATH = os.path.join(RUN_DIR, "screen_summary.json")
LOG_PATH = os.path.join(RUN_DIR, "vanished_screen.log")

USECOLS = ["time", "magcal_magdep", "magcal_magdep_rms", "limiting_mag_local",
           "pos.ra", "pos.dec", "aflags", "series", "platenum", "exp_local_id"]


def log(msg):
    line = f"[{time_mod.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG_PATH, "a") as f:
        f.write(line + "\n")


def load_refcat():
    rc = Table.read(os.path.join(SESSION_ROOT, "refcat.ecsv"),
                    format="ascii.ecsv")
    out = {}
    for row in rc:
        pos = row["pos"]
        try:
            pm = float(np.hypot(pos.pm_ra_cosdec.value, pos.pm_dec.value))
        except Exception:
            pm = None
        out[str(row["ref_text"])] = {
            "local_id": int(row["local_id"]),
            "ref_number": int(row["ref_number"]),
            "ra_deg": float(pos.ra.deg),
            "dec_deg": float(pos.dec.deg),
            "stdmag": float(row["stdmag"]),
            "color": float(row["color"]),
            "pm_mas_yr": pm,
        }
    # nearest-neighbor distances (splitting check), brute force on 517
    keys = list(out)
    ras = np.array([out[k]["ra_deg"] for k in keys])
    decs = np.array([out[k]["dec_deg"] for k in keys])
    cosd = np.cos(np.radians(decs))
    for i, k in enumerate(keys):
        dra = (ras - ras[i]) * cosd[i] * 3600.0
        ddec = (decs - decs[i]) * 3600.0
        d = np.hypot(dra, ddec)
        d[i] = np.inf
        j = int(np.argmin(d))
        out[k]["nn_arcsec"] = float(d[j])
        out[k]["nn_ref_text"] = keys[j]
    return out


def read_lightcurve(path):
    df = pd.read_csv(path, sep=r"\s+", comment="#", header=0,
                     usecols=USECOLS, na_values='""',
                     dtype={"series": str})
    return df


def process_source(ref_text, meta, df, color_table):
    # --- C15 first: rows on red/yellow plates, or plates with no known
    # color term, never enter any count below ---
    keep15, is_red, is_nocolor = plate_colors.c15_split(
        df["series"].fillna("").to_numpy(dtype=str),
        df["platenum"].fillna(0).to_numpy(dtype=np.int64), color_table)
    det_raw = np.isfinite(df["magcal_magdep"].to_numpy(dtype=float))
    c15_counts = {
        "n_rows_raw": int(len(df)),
        "rej_c15_red_rows": int(is_red.sum()),
        "rej_c15_nocolor_rows": int(is_nocolor.sum()),
        "rej_c15_red_det": int((is_red & det_raw).sum()),
        "rej_c15_nocolor_det": int((is_nocolor & det_raw).sum()),
        "n_rows_post_c15": int(keep15.sum()),
    }
    df = df[keep15]
    jd = df["time"].to_numpy(dtype=float)
    year = Time(jd, format="jd").decimalyear
    mag = df["magcal_magdep"].to_numpy(dtype=float)
    lim = df["limiting_mag_local"].to_numpy(dtype=float)
    afl = df["aflags"].fillna(0).to_numpy(dtype=np.int64)
    ser = df["series"].fillna("").to_numpy(dtype=str)
    plate = df["platenum"].fillna(0).to_numpy(dtype=np.int64)
    ra = df["pos.ra"].to_numpy(dtype=float)
    dec = df["pos.dec"].to_numpy(dtype=float)

    det = np.isfinite(mag)
    rec = dict(meta)
    rec["ref_text"] = ref_text
    rec.update(c15_counts)
    rec["n_rows"] = int(len(df))
    rec["n_det_raw"] = int(det.sum())
    rec["n_nondet"] = int((~det).sum())
    rec["n_nondet_with_lim"] = int((~det & np.isfinite(lim)).sum())

    # --- cuts on detections, in the design's order ---
    d = np.where(det)[0]
    c1 = (afl[d] & STANDARD_BAD) != 0
    surv = d[~c1]
    rec["rej_standard_aflags_det"] = int(c1.sum())
    c2n = 0
    if len(surv):
        mra, mdec = np.nanmean(ra[surv]), np.nanmean(dec[surv])
        sep = np.hypot((ra[surv] - mra) * np.cos(np.radians(mdec)),
                       dec[surv] - mdec) * 3600.0
        far = sep > 15.0
        c2n = int(far.sum())
        surv = surv[~far]
    rec["rej_sep15_det"] = c2n
    c3 = (afl[surv] & DEFECT) != 0
    rec["rej_defect_det"] = int(c3.sum())
    surv = surv[~c3]
    rec["n_det_good"] = int(len(surv))
    wd_raw_n, _ = dasch_fetch.wrong_date_flags(ser[d], plate[d])
    wd_post_n, wd_post = dasch_fetch.wrong_date_flags(ser[surv], plate[surv])
    rec["n_det_wrongdate_raw"] = int(wd_raw_n)
    rec["n_det_wrongdate_post"] = int(wd_post_n)
    rec["wrongdate_post"] = wd_post

    good = np.zeros(len(df), dtype=bool)
    good[surv] = True
    gy = year[good]
    gm = mag[good]

    rec["t_first_det"] = float(gy.min()) if len(gy) else None
    rec["t_last_det"] = float(gy.max()) if len(gy) else None

    # --- early window: established brightness ---
    early = gy <= EARLY_MAX_YEAR
    n_early = int(early.sum())
    rec["n_early_det"] = n_early
    rec["early_span_yr"] = (float(gy[early].max() - gy[early].min())
                            if n_early >= 2 else 0.0)
    screenable = (n_early >= MIN_EARLY_DET
                  and rec["early_span_yr"] >= MIN_EARLY_SPAN_YR)
    rec["screenable_early"] = bool(screenable)
    if not screenable:
        rec["status"] = "not_screenable"
        return rec, None
    m_early = float(np.median(gm[early]))
    rec["m_early"] = m_early
    rec["m_early_mad"] = float(np.median(np.abs(gm[early] - m_early)))

    # sanity: early-era detection fraction on plates deep enough
    e_rows = year <= EARLY_MAX_YEAR
    e_deep = e_rows & np.isfinite(lim) & (lim >= m_early + 0.5)
    rec["early_deep_rows"] = int(e_deep.sum())
    rec["early_det_frac_deep"] = (
        float(good[e_deep].sum() / e_deep.sum()) if e_deep.sum() else None)

    # --- late window: deep opportunities and detections ---
    late = year >= LATE_MIN_YEAR
    deep = late & np.isfinite(lim) & (lim >= m_early + DEPTH_MARGIN)
    deep_sane = deep & (lim <= m_early + 3.5)   # cut-5 sanity band
    rec["n_late_rows"] = int(late.sum())
    rec["n_late_deep_opp"] = int(deep.sum())
    rec["n_late_deep_opp_sane"] = int(deep_sane.sum())
    for label, mask in (("deep", deep), ("deep_sane", deep_sane)):
        if mask.sum():
            rec[f"{label}_span_yr"] = float(year[mask].max() - year[mask].min())
            rec[f"{label}_n_plates"] = int(len(set(
                zip(ser[mask], plate[mask]))))
            rec[f"{label}_n_series"] = int(len(set(ser[mask])))
        else:
            rec[f"{label}_span_yr"] = 0.0
            rec[f"{label}_n_plates"] = 0
            rec[f"{label}_n_series"] = 0

    late_good = good & late
    rec["n_late_det"] = int(late_good.sum())
    lm = mag[late_good]
    rec["n_late_det_bright"] = int((lm <= m_early + 1.0).sum())
    rec["n_late_det_faint"] = int((lm > m_early + 1.0).sum())
    rec["late_det_median"] = float(np.median(lm)) if len(lm) else None
    rec["late_det_years"] = ([float(y) for y in sorted(year[late_good])]
                             if len(lm) else [])

    t_last = rec["t_last_det"]
    after = deep & (year > t_last + 0.5)
    rec["n_deep_after_last"] = int(after.sum())

    # per-decade era table (rows / good dets / deep opps / dets on deep)
    decades = {}
    for d0 in range(1880, 2000, 10):
        m_dec = (year >= d0) & (year < d0 + 10)
        if not m_dec.any():
            continue
        dd = m_dec & np.isfinite(lim) & (lim >= m_early + DEPTH_MARGIN)
        decades[str(d0)] = {
            "n_rows": int(m_dec.sum()),
            "n_det_good": int((good & m_dec).sum()),
            "n_deep_opp": int(dd.sum()),
            "n_det_on_deep": int((good & dd).sum()),
        }
    rec["decades"] = decades

    # --- classification ---
    deep_ok = (
        rec["n_late_deep_opp"] >= MIN_LATE_DEEP_OPP
        and rec["deep_n_plates"] >= MIN_DEEP_PLATES
        and rec["deep_n_series"] >= MIN_DEEP_SERIES
        and rec["deep_span_yr"] >= MIN_DEEP_SPAN_YR
        and rec["n_deep_after_last"] >= MIN_DEEP_AFTER_LAST
    )
    rec["deep_coverage_ok"] = bool(deep_ok)
    rec["bright_end_regime"] = bool(meta["stdmag"] < BRIGHT_END_STDMAG)
    if deep_ok and rec["n_late_det"] == 0:
        rec["status"] = ("candidate_vanished_bright_end"
                         if rec["bright_end_regime"]
                         else "candidate_vanished")
    elif (rec["n_late_det"] >= FADED_MIN_LATE_DET
          and rec["n_late_det_bright"] == 0
          and rec["late_det_median"] is not None
          and rec["late_det_median"] >= m_early + FADED_MIN_DROP):
        rec["status"] = "candidate_faded"
    else:
        rec["status"] = "screened_no_flag"
    aux = {"year": year, "good": good, "lim": lim, "ser": ser,
           "m_early": m_early}
    return rec, aux


def build_camera_model(auxes):
    """Pooled listing rates g(series, margin bin) from screenable stars.

    margin = plate limit - the star's own early median, so stars of
    different brightness pool onto one scale. Returns (rates, series_rate,
    global_rate): rates[(series, bin)] = (listed, rows).
    """
    rates = {}
    series_tot = {}
    glob = [0, 0]
    for aux in auxes:
        margin = aux["lim"] - aux["m_early"]
        ok = np.isfinite(margin)
        bins = np.digitize(margin[ok], CAM_EDGE)
        for s, b, listed in zip(aux["ser"][ok], bins, aux["good"][ok]):
            key = (str(s), int(b))
            cell = rates.setdefault(key, [0, 0])
            cell[1] += 1
            cell[0] += int(listed)
            st = series_tot.setdefault(str(s), [0, 0])
            st[1] += 1
            st[0] += int(listed)
            glob[1] += 1
            glob[0] += int(listed)
    return rates, series_tot, (glob[0] / glob[1] if glob[1] else 0.0)


def _g(model, series, margin):
    rates, series_tot, glob_rate = model
    b = int(np.digitize(margin, CAM_EDGE))
    cell = rates.get((series, b))
    if cell is not None and cell[1] >= CAM_MIN_BIN_ROWS:
        return cell[0] / cell[1]
    st = series_tot.get(series)
    if st is not None and st[1] >= CAM_MIN_BIN_ROWS:
        return st[0] / st[1]
    return glob_rate


def add_camera_expectation(rec, aux, model):
    """Camera-by-camera expected late detections for one screenable star.

    Fills exp_late_cam (+ own/pooled split), p0_vanish_cam, and applies
    the candidacy gate: a vanished flag also needs exp_late_cam >= 8.
    """
    year, good, lim, ser = aux["year"], aux["good"], aux["lim"], aux["ser"]
    margin = lim - aux["m_early"]
    ok = np.isfinite(margin)
    g = np.array([_g(model, str(s), m) if o else 0.0
                  for s, m, o in zip(ser, margin, ok)])
    near = ok & (year <= EARLY_MAX_YEAR)
    far = ok & (year >= LATE_MIN_YEAR)
    exp_own = exp_pool = 0.0
    logp = 0.0
    k_tot = e_near_tot = 0.0
    per_series = {}
    for c in np.unique(ser[near | far]):
        n_c = near & (ser == c)
        f_c = far & (ser == c)
        e_n = float(g[n_c].sum())
        e_f = float(g[f_c].sum())
        k_n = int(good[n_c].sum())
        per_series[str(c)] = (e_n, e_f, k_n)
        k_tot += k_n
        e_near_tot += e_n
    r_star = (k_tot / e_near_tot) if e_near_tot >= CAM_OWN_MIN_EN else 1.0
    n_own = n_pool = 0
    for c, (e_n, e_f, k_n) in per_series.items():
        if e_f <= 0:
            continue
        if e_n > 0:
            exp_own += (k_n / e_n) * e_f
            if e_n + e_f > 0 and k_n > 0:
                logp += k_n * np.log(e_n / (e_n + e_f))
            n_own += 1
        else:
            exp_pool += r_star * e_f
            n_pool += 1
    logp -= exp_pool
    rec["exp_late_cam"] = float(exp_own + exp_pool)
    rec["exp_late_cam_own"] = float(exp_own)
    rec["exp_late_cam_pooled"] = float(exp_pool)
    rec["p0_vanish_cam"] = float(np.exp(logp)) if logp > -700 else 0.0
    rec["cam_series_own"] = int(n_own)
    rec["cam_series_pooled_only"] = int(n_pool)
    rec["deep_coverage_ok_cam"] = bool(
        rec.get("deep_coverage_ok") and rec["exp_late_cam"] >= CAM_MIN_EXP)
    if rec.get("status") in ("candidate_vanished",
                             "candidate_vanished_bright_end") \
            and not rec["deep_coverage_ok_cam"]:
        rec["status_pre_cam_gate"] = rec["status"]
        rec["status"] = "screened_no_flag"
    return rec


def main():
    refcat = load_refcat()
    log(f"refcat sources: {len(refcat)}")
    files = {os.path.splitext(os.path.basename(p))[0]: p
             for p in glob.glob(os.path.join(LC_DIR, "*.ecsv"))}
    log(f"cached light curves: {len(files)}")
    color_table = plate_colors.load_plate_colors()
    log(f"C15 plate color table: {len(color_table)} plates "
        f"({sum(1 for v in color_table.values() if v is not None)} "
        f"with a term)")

    done = {}
    if os.path.exists(STATS_PATH):
        with open(STATS_PATH) as f:
            for line in f:
                line = line.strip()
                if line:
                    d = json.loads(line)
                    done[d["ref_text"]] = d
        log(f"resuming: {len(done)} sources already processed")
    stale = [r for r in done.values()
             if r.get("screenable_early") and "exp_late_cam" not in r]
    if stale:
        log(f"{len(stale)} stored records predate C15 / the camera "
            f"expectation; recomputing all sources")
        done = {}

    pending = []
    for ref_text, meta in sorted(refcat.items()):
        if ref_text in done:
            continue
        path = files.get(ref_text)
        if path is None:
            rec = dict(meta, ref_text=ref_text, status="no_cached_lc")
            pending.append((rec, None))
            continue
        try:
            df = read_lightcurve(path)
            rec, aux = process_source(ref_text, meta, df, color_table)
        except Exception as e:  # noqa: BLE001
            rec = dict(meta, ref_text=ref_text, status="error",
                       error=repr(e))
            aux = None
        pending.append((rec, aux))

    model = build_camera_model([a for _, a in pending if a is not None])
    for rec, aux in pending:
        if aux is not None:
            add_camera_expectation(rec, aux, model)
        done[rec["ref_text"]] = rec
    log(f"processed {len(pending)} sources "
        f"({sum(1 for _, a in pending if a is not None)} screenable)")

    out = open(STATS_PATH, "w" if stale else "a")
    for rec, _ in pending:
        out.write(json.dumps(rec) + "\n")
    out.close()

    recs = list(done.values())
    summary = {
        "field": "RY Cnc (cached pilot session)",
        "n_sources": len(recs),
        "n_screenable_early": sum(1 for r in recs
                                  if r.get("screenable_early")),
        "total_rows": sum(r.get("n_rows", 0) for r in recs),
        "total_det_raw": sum(r.get("n_det_raw", 0) for r in recs),
        "total_nondet_with_lim": sum(r.get("n_nondet_with_lim", 0)
                                     for r in recs),
        "status_counts": {},
        "candidates_vanished": sorted(
            [r["local_id"] for r in recs
             if r.get("status") == "candidate_vanished"]),
        "candidates_vanished_bright_end": sorted(
            [r["local_id"] for r in recs
             if r.get("status") == "candidate_vanished_bright_end"]),
        "candidates_faded": sorted(
            [r["local_id"] for r in recs
             if r.get("status") == "candidate_faded"]),
    }
    for r in recs:
        s = r.get("status", "?")
        summary["status_counts"][s] = summary["status_counts"].get(s, 0) + 1
    # aggregate era table over screenable sources
    agg = {}
    for r in recs:
        for d0, dd in (r.get("decades") or {}).items():
            a = agg.setdefault(d0, {"n_rows": 0, "n_det_good": 0,
                                    "n_deep_opp": 0, "n_det_on_deep": 0})
            for k in a:
                a[k] += dd[k]
    summary["era_table_screenable"] = agg
    summary["c15"] = {
        "rej_red_rows": sum(r.get("rej_c15_red_rows", 0) for r in recs),
        "rej_nocolor_rows": sum(r.get("rej_c15_nocolor_rows", 0)
                                for r in recs),
        "rej_red_det": sum(r.get("rej_c15_red_det", 0) for r in recs),
        "rej_nocolor_det": sum(r.get("rej_c15_nocolor_det", 0)
                               for r in recs),
    }
    exps = [r["exp_late_cam"] for r in recs if "exp_late_cam" in r]
    summary["camera_expectation"] = {
        "min_exp_for_candidacy": CAM_MIN_EXP,
        "n_screenable": len(exps),
        "exp_late_cam_median": float(np.median(exps)) if exps else None,
        "n_passing_cam_gate": sum(1 for r in recs
                                  if r.get("deep_coverage_ok_cam")),
    }
    with open(SUMMARY_PATH, "w") as f:
        json.dump(summary, f, indent=2)
    log(f"done: {json.dumps(summary['status_counts'])}")
    log(f"vanished candidates: {summary['candidates_vanished']}; "
        f"bright-end: {summary['candidates_vanished_bright_end']}; "
        f"faded: {summary['candidates_faded']}")


if __name__ == "__main__":
    main()
