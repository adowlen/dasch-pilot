#!/usr/bin/env python3
"""First real DASCH field screen: RY Cnc field (APASS refcat extract).

Fetches the light curve of every source in the existing pilot session's
517-source refcat extract, applies the pilot's quality cuts with per-cut
accounting (rejection rates computed on detections only, per the dry-run
correction), computes the Step-2 anomaly statistics from pilot-design.md,
and writes per-source stats incrementally to runs/ so the run is
resumable and its progress is inspectable.

Cuts, in order (detections only for the rates; totals also recorded):
  1. DASCH standard AFLAGS (HIGH_BACKGROUND | LARGE_ISO_RMS |
     LARGE_LOCAL_SMOOTH_RMS | CLOSE_TO_LIMITING | BIN_DRAD_UNKNOWN) -
     the same mask daschlab.apply_standard_rejections() uses.
  2. Separation > 15 arcsec from the mean position of surviving detections.
  3. AFLAGS SUSPECTED_DEFECT.

Statistics per source on surviving detections: robust scatter (MAD-based)
vs an empirical per-magnitude-bin noise model (second pass), chi-square
vs constant on error-bearing points, Stetson J/K on <=5-day pairs,
sliding-group eruption search (brightenings >1 mag and >5 sigma, grouped
within 1 yr, corroboration = >=2 points on >=2 distinct plates), faint
episodes (>1.5 mag, >5 sigma, same grouping), and Theil-Sen century
trends computed with all plates and with meteor-series plates excluded.

Run with the project venv:
    venv/bin/python code/run_field_screen.py
Outputs:
    runs/2026-12-21-field-screen/stats.jsonl   one JSON object per source
    runs/2026-12-21-field-screen/candidates/  survivor arrays (.npz) for
                                              candidate sources
    runs/2026-12-21-field-screen/screen.log
"""

import json
import os
import sys
import time as time_mod
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
SESSION_ROOT = os.path.join(PROJECT, "session")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-field-screen")
CAND_DIR = os.path.join(RUN_DIR, "candidates")
os.makedirs(CAND_DIR, exist_ok=True)

import numpy as np  # noqa: E402
from astropy import units as u  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
from scipy import stats as sstats  # noqa: E402

from daschlab import open_session  # noqa: E402
from daschlab.photometry import AFlags  # noqa: E402
from daschlab.series import SERIES, SeriesKind  # noqa: E402

TARGET = "V* RY Cnc"
REFCAT = "apass"
MIN_DET_SCREEN = 20      # compute stats at/above this many surviving detections
MIN_DET_CANDIDATE = 100  # candidacy threshold (the run's stated target)

STANDARD_BAD = int(
    AFlags.HIGH_BACKGROUND
    | AFlags.LARGE_ISO_RMS
    | AFlags.LARGE_LOCAL_SMOOTH_RMS
    | AFlags.CLOSE_TO_LIMITING
    | AFlags.BIN_DRAD_UNKNOWN
)
DEFECT = int(AFlags.SUSPECTED_DEFECT)
METEOR_SERIES = {k for k, v in SERIES.items() if v.kind == SeriesKind.METEOR}

STATS_PATH = os.path.join(RUN_DIR, "stats.jsonl")
LOG_PATH = os.path.join(RUN_DIR, "screen.log")


def log(msg):
    line = f"[{time_mod.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG_PATH, "a") as f:
        f.write(line + "\n")


def col_as_float(table, name):
    c = table[name]
    try:
        arr = np.asarray(c.filled(np.nan), dtype=float)
    except Exception:
        arr = np.asarray(c, dtype=float)
    return arr


def col_as_int(table, name):
    c = table[name]
    try:
        arr = np.asarray(c.filled(0), dtype=np.int64)
    except Exception:
        arr = np.asarray(c, dtype=np.int64)
    return arr


def col_as_str(table, name):
    return np.asarray([str(x) for x in table[name]])


def group_episodes(times, mags, idx, max_gap_yr=1.0):
    """Group flagged point indices (sorted by time) into episodes whose
    consecutive gaps are <= max_gap_yr. Returns list of index arrays."""
    if len(idx) == 0:
        return []
    order = idx[np.argsort(times[idx])]
    groups = [[order[0]]]
    for j in order[1:]:
        if times[j] - times[groups[-1][-1]] <= max_gap_yr:
            groups[-1].append(j)
        else:
            groups.append([j])
    return [np.array(g) for g in groups]


def process_source(sess, row):
    lid = int(row["local_id"])
    ref_text = str(row["ref_text"])
    lc = sess.lightcurve(lid)
    # Free the in-memory cache entry; the table is cached on disk by daschlab.
    try:
        sess._lc_cache.pop(ref_text, None)
    except Exception:
        pass

    n_rows = len(lc)
    t_all = np.asarray(lc["time"].decimalyear, dtype=float)
    mag_all = col_as_float(lc, "magcal_magdep")
    rms_all = col_as_float(lc, "magcal_magdep_rms")
    afl_all = col_as_int(lc, "aflags")
    ser_all = col_as_str(lc, "series")
    plate_all = col_as_int(lc, "platenum")

    det = np.isfinite(mag_all)
    n_det = int(det.sum())

    def _f(v):
        try:
            x = float(v)
            return x if np.isfinite(x) else None
        except Exception:
            return None

    rec = {
        "local_id": lid,
        "ref_text": ref_text,
        "ref_number": int(row["ref_number"]),
        "stdmag": _f(row["stdmag"]),
        "color": _f(row["color"]),
        "ra_deg": float(row["pos"].ra.deg),
        "dec_deg": float(row["pos"].dec.deg),
        "n_rows": int(n_rows),
        "n_det_raw": n_det,
        "n_nondet": int(n_rows - n_det),
    }
    if n_det == 0:
        rec["status"] = "no_detections"
        return rec, None

    # --- cuts, applied in order, counted on detections ---
    d_idx = np.where(det)[0]
    afl = afl_all[d_idx]
    cut1 = (afl & STANDARD_BAD) != 0
    surv = d_idx[~cut1]
    rec["rej_standard_aflags_det"] = int(cut1.sum())
    rec["rej_standard_aflags_rows"] = int(((afl_all & STANDARD_BAD) != 0).sum())

    # separation cut: distance from mean position of cut-1 survivors
    cut2_n = 0
    if len(surv) > 0:
        pos = lc["pos"][surv]
        try:
            mean_pos = SkyCoord(
                np.nanmean(pos.ra.deg), np.nanmean(pos.dec.deg), unit=u.deg
            )
            seps = mean_pos.separation(pos).arcsec
            far = np.asarray(seps > 15.0)
            cut2_n = int(far.sum())
            surv = surv[~far]
        except Exception as e:  # noqa: BLE001
            rec["sep_cut_error"] = repr(e)
    rec["rej_sep15_det"] = cut2_n

    cut3 = (afl_all[surv] & DEFECT) != 0
    rec["rej_defect_det"] = int(cut3.sum())
    surv = surv[~cut3]

    n_post = len(surv)
    rec["n_det_post"] = int(n_post)
    rec["rej_rate_det"] = (
        float(n_det - n_post) / n_det if n_det else None
    )
    if n_post < MIN_DET_SCREEN:
        rec["status"] = "below_screen_threshold"
        return rec, None

    t = t_all[surv]
    m = mag_all[surv]
    r = rms_all[surv]
    afl_s = afl_all[surv]
    ser = ser_all[surv]
    plate = plate_all[surv]
    order = np.argsort(t)
    t, m, r, afl_s, ser, plate = t[order], m[order], r[order], afl_s[order], ser[order], plate[order]

    med = float(np.median(m))
    mad = float(np.median(np.abs(m - med)))
    rsig = 1.4826 * mad
    q1, q3 = np.percentile(m, [25, 75])
    rec.update({
        "status": "screened",
        "t_span": [float(t.min()), float(t.max())],
        "mag_median": med,
        "mag_mad": mad,
        "robust_sigma": float(rsig),
        "mag_iqr": float(q3 - q1),
        "mag_range": [float(m.min()), float(m.max())],
    })

    # chi-square vs constant on error-bearing points
    ok_err = np.isfinite(r) & (r > 0)
    rec["n_err"] = int(ok_err.sum())
    if rec["n_err"] >= 10:
        z = (m[ok_err] - med) / r[ok_err]
        rec["chi2_red"] = float(np.sum(z ** 2) / max(rec["n_err"] - 1, 1))
    else:
        rec["chi2_red"] = None

    # Stetson J/K: normalized residuals, pairs <= 5 days apart
    sig_i = np.where(ok_err, np.maximum(r, 0.03), max(rsig, 0.03))
    delta = np.sqrt(n_post / max(n_post - 1, 1)) * (m - med) / sig_i
    dt_days = np.diff(t) * 365.25
    pair = dt_days <= 5.0
    rec["n_pairs_le5d"] = int(pair.sum())
    if pair.sum() >= 3:
        P = delta[:-1][pair] * delta[1:][pair]
        rec["stetson_j"] = float(np.sum(np.sign(P) * np.sqrt(np.abs(P))) / len(P))
        rec["stetson_k"] = float(
            np.mean(np.abs(delta)) / np.sqrt(np.mean(delta ** 2))
        )
    else:
        rec["stetson_j"] = None
        rec["stetson_k"] = None

    # eruption search: brightenings >1 mag AND >5 sigma, grouped within 1 yr
    dev_b = med - m  # positive = brighter than median
    sig_e = np.maximum(np.where(np.isfinite(r), r, rsig), 0.03)
    flag_b = (dev_b > 1.0) & (dev_b > 5 * sig_e)
    groups_b = group_episodes(t, m, np.where(flag_b)[0])
    best_eruption = None
    for g in groups_b:
        plates = {(str(ser[i]), int(plate[i])) for i in g}
        cand = {
            "n_points": int(len(g)),
            "n_plates": int(len(plates)),
            "max_dev_mag": float(dev_b[g].max()),
            "t_start": float(t[g].min()),
            "t_end": float(t[g].max()),
            "corroborated": bool(len(g) >= 2 and len(plates) >= 2),
            "points_idx": [int(i) for i in g],
        }
        if best_eruption is None or (
            cand["corroborated"], cand["max_dev_mag"]
        ) > (best_eruption["corroborated"], best_eruption["max_dev_mag"]):
            best_eruption = cand
    rec["eruption"] = best_eruption
    imax = int(np.argmax(dev_b))
    rec["brightest_point"] = {
        "t": float(t[imax]), "mag": float(m[imax]),
        "dev_mag": float(dev_b[imax]), "series": str(ser[imax]),
        "platenum": int(plate[imax]), "aflags": int(afl_s[imax]),
    }

    # faint episodes: >1.5 mag and >5 sigma fainter than median
    dev_f = m - med
    flag_f = (dev_f > 1.5) & (dev_f > 5 * sig_e)
    groups_f = group_episodes(t, m, np.where(flag_f)[0])
    best_faint = None
    for g in groups_f:
        plates = {(str(ser[i]), int(plate[i])) for i in g}
        cand = {
            "n_points": int(len(g)),
            "n_plates": int(len(plates)),
            "max_dev_mag": float(dev_f[g].max()),
            "t_start": float(t[g].min()),
            "t_end": float(t[g].max()),
            "corroborated": bool(len(g) >= 2 and len(plates) >= 2),
            "points_idx": [int(i) for i in g],
        }
        if best_faint is None or (
            cand["corroborated"], cand["max_dev_mag"]
        ) > (best_faint["corroborated"], best_faint["max_dev_mag"]):
            best_faint = cand
    rec["faint_episode"] = best_faint

    # Theil-Sen trends: all plates, and meteor-series plates excluded
    def theil(t_, m_):
        if len(t_) < 30 or (t_.max() - t_.min()) < 20:
            return None
        res = sstats.theilslopes(m_, t_, alpha=0.95)
        return {
            "slope_mag_per_yr": float(res[0]),
            "ci_lo": float(res[2]),
            "ci_hi": float(res[3]),
            "n": int(len(t_)),
        }

    is_meteor = np.array([s in METEOR_SERIES for s in ser])
    rec["n_meteor_points"] = int(is_meteor.sum())
    tr_all = theil(t, m)
    tr_nm = theil(t[~is_meteor], m[~is_meteor])
    rec["trend_all"] = tr_all
    rec["trend_nometeor"] = tr_nm
    trend_flag = False
    if tr_all and tr_nm:
        same_sign = np.sign(tr_all["slope_mag_per_yr"]) == np.sign(
            tr_nm["slope_mag_per_yr"]
        )
        ci_excl = tr_nm["ci_lo"] > 0 or tr_nm["ci_hi"] < 0
        trend_flag = bool(
            same_sign
            and abs(tr_nm["slope_mag_per_yr"]) >= 0.005
            and ci_excl
            and tr_nm["n"] >= 50
        )
    rec["trend_flag"] = trend_flag

    arrays = {
        "t": t, "mag": m, "rms": r, "aflags": afl_s,
        "series": ser, "platenum": plate,
        "is_meteor": is_meteor,
    }
    return rec, arrays


def main():
    done = {}
    if os.path.exists(STATS_PATH):
        with open(STATS_PATH) as f:
            for line in f:
                line = line.strip()
                if line:
                    d = json.loads(line)
                    done[d["local_id"]] = d
        log(f"resuming: {len(done)} sources already in stats.jsonl")

    try:
        sess = open_session(SESSION_ROOT, interactive=False)
    except TypeError:
        sess = open_session(SESSION_ROOT)
    sess.select_target(TARGET)
    sess.select_refcat(REFCAT)
    rc = sess.refcat()
    log(f"refcat sources: {len(rc)}")

    out = open(STATS_PATH, "a")
    n_new = 0
    for row in rc:
        lid = int(row["local_id"])
        if lid in done:
            continue
        t0 = time_mod.time()
        try:
            rec, arrays = process_source(sess, row)
        except Exception as e:  # noqa: BLE001
            rec = {"local_id": lid, "ref_text": str(row["ref_text"]),
                   "status": "error", "error": repr(e)}
            arrays = None
        rec["fetch_proc_s"] = round(time_mod.time() - t0, 2)
        out.write(json.dumps(rec) + "\n")
        out.flush()
        done[lid] = rec
        n_new += 1
        if arrays is not None and rec.get("n_det_post", 0) >= MIN_DET_CANDIDATE:
            np.savez_compressed(
                os.path.join(CAND_DIR, f"src_{lid:03d}.npz"), **arrays
            )
        if n_new % 25 == 0:
            log(f"processed {len(done)}/{len(rc)} sources")
    out.close()
    log(f"done: {len(done)} sources total, {n_new} new this run")


if __name__ == "__main__":
    main()
