#!/usr/bin/env python3
"""Symbiotic-star eruption archaeology screen over DASCH DR7.

For each target in runs/2026-12-21-symbiotic-screen/targets.csv: open a
per-star daschlab session centered on the NODSV coordinates, take the
APASS refcat source closest to the target (local_id 0, verified by
separation), fetch its light curve, apply the pilot's cuts with
detections-only per-cut accounting, mask documented outburst epochs
(masking_epochs.json, built BEFORE flagging), and search for eruption
groups with the field screen's upgraded corroboration rule:

  - every flagged point is recorded (no best-group-only reporting);
  - a group is corroborated only if its points span >= 2 distinct
    plate SERIES and >= 2 distinct nights (same-night points count
    once), each point > 1 mag and > 5 sigma above the source median;
  - points carrying the field screen's artifact signature
    (LARGE_DRAD + BAD_PLATE_QUALITY) are recorded per point;
  - sources with APASS stdmag < 9 are the bright-end regime: screened
    but flagged separately, never primary candidates (field-screen
    observation 4).

Resumable: one JSON line per star appended to stats.jsonl; surviving
detection arrays saved per star as .npz for dossier building.

Usage: venv/bin/python code/run_symbiotic_screen.py [--limit N] [--cats confirmed,likely]
"""

import argparse
import csv
import json
import os
import sys
import time as time_mod
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_SHARED = os.path.join(PROJECT, "runs", "2026-12-21-symbiotic-screen")
WORKER = os.environ.get("SYMB_WORKER", "worker-a")
RUN = os.path.join(RUN_SHARED, WORKER)
SESS_ROOT = os.path.join(RUN, "sessions")
ARR_DIR = os.path.join(RUN, "arrays")
os.makedirs(SESS_ROOT, exist_ok=True)
os.makedirs(ARR_DIR, exist_ok=True)

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
from astropy import units as u  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402

from daschlab import open_session  # noqa: E402
from daschlab.photometry import AFlags  # noqa: E402
import run_field_screen as R  # noqa: E402  (column helpers + cut constants)

STATS_PATH = os.path.join(RUN, "stats.jsonl")
LOG_PATH = os.path.join(RUN, "screen.log")
MASK_PATH = os.path.join(RUN_SHARED, "known_epochs.json")

STANDARD_BAD = R.STANDARD_BAD
DEFECT = R.DEFECT
LARGE_DRAD = int(AFlags.LARGE_DRAD)
BAD_PLATE_QUALITY = int(AFlags.BAD_PLATE_QUALITY)
ARTIFACT_SIG = LARGE_DRAD | BAD_PLATE_QUALITY

MIN_DET_SCREEN = 20


def log(msg):
    line = f"[{time_mod.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(LOG_PATH, "a") as f:
        f.write(line + "\n")


def load_masks():
    if os.path.exists(MASK_PATH):
        with open(MASK_PATH) as f:
            data = json.load(f)
        return {k: [tuple(w) for w in v["windows"]] for k, v in data.get("masks", {}).items()}
    return {}


def group_episodes(times, idx, max_gap_yr=1.0):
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


def process_target(row, masks):
    name = row["name"]
    ra = float(row["ra"]); dec = float(row["dec"])
    slug = row.get("slug") or re_slug(name)
    sess_dir = os.path.join(SESS_ROOT, slug)
    os.makedirs(sess_dir, exist_ok=True)
    try:
        sess = open_session(sess_dir, interactive=False)
    except TypeError:
        sess = open_session(sess_dir)
    sess.select_target(ra_deg=ra, dec_deg=dec)
    sess.select_refcat("apass")
    rc = sess.refcat()
    if len(rc) == 0:
        return {"name": name, "status": "no_refcat_sources"}
    src = rc[0]
    target_pos = SkyCoord(ra, dec, unit=u.deg)
    sep0 = float(target_pos.separation(src["pos"]).arcsec)
    lc = sess.lightcurve(0)
    try:
        sess._lc_cache.pop(str(src["ref_text"]), None)
    except Exception:
        pass

    def _f(v):
        try:
            x = float(v)
            return x if np.isfinite(x) else None
        except Exception:
            return None

    rec = {
        "name": name, "category": row.get("tier"), "slug": slug,
        "ra_deg": ra, "dec_deg": dec,
        "nodsv_outbursts": row.get("outbursts") or None,
        "nodsv_outburst_type": row.get("outburst_type") or None,
        "ref_text": str(src["ref_text"]), "ref_number": int(src["ref_number"]),
        "stdmag": _f(src["stdmag"]), "color": _f(src["color"]),
        "sep_target_arcsec": round(sep0, 2),
        "n_refcat": int(len(rc)),
    }
    if sep0 > 10.0:
        rec["status"] = "no_close_refcat_match"
        return rec, None

    t_all = np.asarray(lc["time"].decimalyear, dtype=float)
    mag_all = R.col_as_float(lc, "magcal_magdep")
    rms_all = R.col_as_float(lc, "magcal_magdep_rms")
    afl_all = R.col_as_int(lc, "aflags")
    ser_all = R.col_as_str(lc, "series")
    plate_all = R.col_as_int(lc, "platenum")
    exp_all = R.col_as_int(lc, "exp_local_id")

    det = np.isfinite(mag_all)
    n_det = int(det.sum())
    rec.update({"n_rows": int(len(lc)), "n_det_raw": n_det,
                "n_nondet": int(len(lc) - n_det)})
    if n_det == 0:
        rec["status"] = "no_detections"
        return rec, None

    d_idx = np.where(det)[0]
    afl = afl_all[d_idx]
    cut1 = (afl & STANDARD_BAD) != 0
    surv = d_idx[~cut1]
    rec["rej_standard_aflags_det"] = int(cut1.sum())
    cut2_n = 0
    if len(surv) > 0:
        pos = lc["pos"][surv]
        try:
            mean_pos = SkyCoord(np.nanmean(pos.ra.deg), np.nanmean(pos.dec.deg), unit=u.deg)
            far = np.asarray(mean_pos.separation(pos).arcsec > 15.0)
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
    rec["rej_rate_det"] = float(n_det - n_post) / n_det if n_det else None
    if n_post < MIN_DET_SCREEN:
        rec["status"] = "below_screen_threshold"
        return rec, None

    t = t_all[surv]; m = mag_all[surv]; r = rms_all[surv]
    afl_s = afl_all[surv]; ser = ser_all[surv]; plate = plate_all[surv]
    exp_s = exp_all[surv]
    order = np.argsort(t)
    t, m, r, afl_s, ser, plate, exp_s = (t[order], m[order], r[order], afl_s[order],
                                         ser[order], plate[order], exp_s[order])
    med = float(np.median(m))
    mad = float(np.median(np.abs(m - med)))
    rsig = 1.4826 * mad
    rec.update({
        "status": "screened",
        "t_span": [float(t.min()), float(t.max())],
        "mag_median": med, "mag_mad": mad, "robust_sigma": float(rsig),
        "mag_range": [float(m.min()), float(m.max())],
        "bright_regime": bool(rec["stdmag"] is not None and rec["stdmag"] < 9.0),
    })
    ok_err = np.isfinite(r) & (r > 0)
    rec["n_err"] = int(ok_err.sum())
    if rec["n_err"] >= 10:
        z = (m[ok_err] - med) / r[ok_err]
        rec["chi2_red"] = float(np.sum(z ** 2) / max(rec["n_err"] - 1, 1))
    else:
        rec["chi2_red"] = None

    # --- masking FIRST: documented outburst windows removed from flagging ---
    windows = masks.get(name, [])
    in_mask = np.zeros(len(t), dtype=bool)
    for (y0, y1) in windows:
        in_mask |= (t >= y0) & (t <= y1)
    rec["n_mask_windows"] = len(windows)
    rec["n_points_masked"] = int(in_mask.sum())

    # --- eruption search on unmasked points ---
    dev_b = med - m
    sig_e = np.maximum(np.where(np.isfinite(r), r, rsig), 0.03)
    flag_b = (dev_b > 1.0) & (dev_b > 5 * sig_e) & (~in_mask)
    flag_idx = np.where(flag_b)[0]
    rec["n_flagged_points"] = int(len(flag_idx))
    groups = []
    for g in group_episodes(t, flag_idx):
        series_set = sorted({str(ser[i]) for i in g})
        nights = sorted({round(float(t[i]) * 365.25) for i in g})
        # distinct nights: collapse points within 1 day
        dn = 0; last = None
        for d in nights:
            if last is None or d - last > 1:
                dn += 1
            last = d
        plates = sorted({(str(ser[i]), int(plate[i])) for i in g})
        groups.append({
            "n_points": int(len(g)),
            "n_plates": len(plates),
            "n_series": len(series_set), "series": series_set,
            "n_distinct_nights": int(dn),
            "max_dev_mag": float(dev_b[g].max()),
            "t_start": float(t[g].min()), "t_end": float(t[g].max()),
            "corroborated": bool(len(series_set) >= 2 and dn >= 2),
            "points": [{
                "t": float(t[i]), "mag": float(m[i]),
                "rms": (float(r[i]) if np.isfinite(r[i]) else None),
                "series": str(ser[i]), "platenum": int(plate[i]),
                "exp_local_id": int(exp_s[i]), "aflags": int(afl_s[i]),
                "artifact_signature": bool((afl_s[i] & ARTIFACT_SIG) == ARTIFACT_SIG),
            } for i in g],
        })
    groups.sort(key=lambda g: (-g["corroborated"], -g["max_dev_mag"]))
    rec["eruption_groups"] = groups
    rec["n_corroborated_groups"] = int(sum(1 for g in groups if g["corroborated"]))
    # brightest unmasked point overall (context, dossier completeness)
    if len(flag_idx):
        imax = int(flag_idx[np.argmax(dev_b[flag_idx])])
    else:
        imax = int(np.argmax(np.where(in_mask, -np.inf, dev_b)))
    rec["brightest_unmasked_point"] = {
        "t": float(t[imax]), "mag": float(m[imax]), "dev_mag": float(dev_b[imax]),
        "series": str(ser[imax]), "platenum": int(plate[imax]),
        "aflags": int(afl_s[imax]),
    }
    arrays = {"t": t, "mag": m, "rms": r, "aflags": afl_s, "series": ser,
              "platenum": plate, "exp_local_id": exp_s, "in_mask": in_mask}
    return rec, arrays


def re_slug(name):
    return "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--cats", type=str, default=None)
    ap.add_argument("--names", type=str, default=None,
                    help="comma-separated exact names to run (subset)")
    ap.add_argument("--shard", type=int, default=None)
    ap.add_argument("--nshards", type=int, default=1)
    args = ap.parse_args()

    with open(os.path.join(RUN_SHARED, "targets.csv")) as f:
        targets = list(csv.DictReader(f))
    if args.cats:
        cats = set(args.cats.split(","))
        targets = [t for t in targets if t["tier"] in cats]
    if args.names:
        names = set(args.names.split(","))
        targets = [t for t in targets if t["name"] in names]
    if args.shard is not None:
        global STATS_PATH
        STATS_PATH = os.path.join(RUN, f"stats_shard{args.shard}.jsonl")
        tier_order = {"confirmed": 0, "likely": 1, "possible": 2, "suspected": 3}
        targets.sort(key=lambda t: (tier_order.get(t["tier"], 9), t["name"]))
        targets = [t for i, t in enumerate(targets) if i % args.nshards == args.shard]
    masks = load_masks()
    log(f"masking table: {len(masks)} stars with documented windows")

    done = {}
    if os.path.exists(STATS_PATH):
        with open(STATS_PATH) as f:
            for line in f:
                if line.strip():
                    d = json.loads(line)
                    done[d["name"]] = d
    log(f"targets: {len(targets)}; already done: {len(done)}")

    out = open(STATS_PATH, "a")
    n_new = 0
    for row in targets:
        if row["name"] in done:
            continue
        if args.limit and n_new >= args.limit:
            break
        t0 = time_mod.time()
        try:
            rec, arrays = process_target(row, masks)
        except Exception as e:  # noqa: BLE001
            rec = {"name": row["name"], "category": row.get("tier"),
                   "status": "error", "error": repr(e)}
            arrays = None
        rec["fetch_proc_s"] = round(time_mod.time() - t0, 2)
        out.write(json.dumps(rec) + "\n")
        out.flush()
        done[row["name"]] = rec
        n_new += 1
        if arrays is not None:
            np.savez_compressed(os.path.join(ARR_DIR, f"{rec['slug']}.npz"), **arrays)
        if n_new % 10 == 0:
            log(f"processed {n_new} new ({len(done)} total)")
    out.close()
    log(f"done: {n_new} new this run, {len(done)} total")


if __name__ == "__main__":
    main()
