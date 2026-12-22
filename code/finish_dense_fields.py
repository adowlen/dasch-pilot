#!/usr/bin/env python3
"""Finish the 3 targets whose daschlab sessions fail deterministically.

Gaia DR3 4110050502732551936, Gaia DR3 5961863761694763392 and
Gaia DR3 4041457817735344000 sit in dense bulge fields whose APASS
refcat extracts hold 8.5k-21.5k sources; the session flow dies with a
JSONDecodeError on those extracts (reproduced twice). This script
screens them through the direct Starglass API endpoints (querycat +
lightcurve, no session), applying the identical cuts, masking and
corroboration rules as code/run_symbiotic_screen.py, and appends
schema-identical records to worker-a/stats.jsonl. No session is
created, so if one of these stars ever needs cutouts, a session must
be built for it first (noted in the run report).
"""

import csv
import json
import os
import sys
import warnings

import numpy as np

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_SHARED = os.path.join(PROJECT, "runs", "2026-12-21-symbiotic-screen")
RUN = os.path.join(RUN_SHARED, "worker-a")
sys.path.insert(0, os.path.join(PROJECT, "code"))

import astropy.units as u  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
from daschlab.apiclient import ApiClient  # noqa: E402
from daschlab.lightcurves import _query_lc  # noqa: E402
from daschlab.photometry import AFlags  # noqa: E402
from daschlab.refcat import _query_refcat  # noqa: E402
import run_field_screen as R  # noqa: E402
from run_symbiotic_screen import group_episodes, load_masks  # noqa: E402

NAMES = ["Gaia DR3 4110050502732551936", "Gaia DR3 5961863761694763392",
         "Gaia DR3 4041457817735344000"]
ARTIFACT_SIG = int(AFlags.LARGE_DRAD) | int(AFlags.BAD_PLATE_QUALITY)


def process(row, masks, client):
    name = row["name"]
    ra, dec = float(row["ra"]), float(row["dec"])
    coord = SkyCoord(ra, dec, unit=u.deg)
    rc = _query_refcat(client, "apass", coord, 850 * u.arcsec)
    seps = coord.separation(rc["pos"]).arcsec
    i = int(np.argmin(seps))
    src = rc[i]
    sep0 = float(seps[i])

    def _f(v):
        try:
            x = float(v)
            return x if np.isfinite(x) else None
        except Exception:
            return None

    rec = {"name": name, "category": row.get("tier"), "slug": row["slug"],
           "ra_deg": ra, "dec_deg": dec,
           "nodsv_outbursts": row.get("outbursts") or None,
           "nodsv_outburst_type": row.get("outburst_type") or None,
           "ref_text": str(src["ref_text"]),
           "ref_number": int(src["ref_number"]),
           "stdmag": _f(src["stdmag"]), "color": _f(src["color"]),
           "sep_target_arcsec": round(sep0, 2), "n_refcat": int(len(rc)),
           "fetch_route": "direct API (session flow fails on this extract size)"}
    if sep0 > 10.0:
        rec["status"] = "no_close_refcat_match"
        return rec, None
    lc = _query_lc(client, "apass", int(src["gsc_bin_index"]),
                   int(src["ref_number"]))
    t_all = np.asarray(lc["time"].decimalyear, dtype=float)
    mag_all = R.col_as_float(lc, "magcal_magdep")
    rms_all = R.col_as_float(lc, "magcal_magdep_rms")
    afl_all = R.col_as_int(lc, "aflags")
    ser_all = R.col_as_str(lc, "series")
    plate_all = R.col_as_int(lc, "platenum")
    exp_all = np.full(len(lc), -1)
    det = np.isfinite(mag_all)
    n_det = int(det.sum())
    rec.update({"n_rows": int(len(lc)), "n_det_raw": n_det,
                "n_nondet": int(len(lc) - n_det)})
    if n_det == 0:
        rec["status"] = "no_detections"
        return rec, None
    d_idx = np.where(det)[0]
    afl = afl_all[d_idx]
    cut1 = (afl & R.STANDARD_BAD) != 0
    surv = d_idx[~cut1]
    rec["rej_standard_aflags_det"] = int(cut1.sum())
    cut2_n = 0
    if len(surv) > 0:
        pos = lc["pos"][surv]
        mean_pos = SkyCoord(np.nanmean(pos.ra.deg), np.nanmean(pos.dec.deg),
                            unit=u.deg)
        far = np.asarray(mean_pos.separation(pos).arcsec > 15.0)
        cut2_n = int(far.sum())
        surv = surv[~far]
    rec["rej_sep15_det"] = cut2_n
    cut3 = (afl_all[surv] & R.DEFECT) != 0
    rec["rej_defect_det"] = int(cut3.sum())
    surv = surv[~cut3]
    n_post = len(surv)
    rec["n_det_post"] = int(n_post)
    rec["rej_rate_det"] = float(n_det - n_post) / n_det if n_det else None
    if n_post < 20:
        rec["status"] = "below_screen_threshold"
        return rec, None
    t = t_all[surv]; m = mag_all[surv]; r = rms_all[surv]
    afl_s = afl_all[surv]; ser = ser_all[surv]; plate = plate_all[surv]
    exp_s = exp_all[surv]
    order = np.argsort(t)
    t, m, r, afl_s, ser, plate, exp_s = (t[order], m[order], r[order],
                                         afl_s[order], ser[order],
                                         plate[order], exp_s[order])
    med = float(np.median(m)); mad = float(np.median(np.abs(m - med)))
    rsig = 1.4826 * mad
    rec.update({"status": "screened",
                "t_span": [float(t.min()), float(t.max())],
                "mag_median": med, "mag_mad": mad,
                "robust_sigma": float(rsig),
                "mag_range": [float(m.min()), float(m.max())],
                "bright_regime": bool(rec["stdmag"] is not None
                                      and rec["stdmag"] < 9.0)})
    ok_err = np.isfinite(r) & (r > 0)
    rec["n_err"] = int(ok_err.sum())
    if rec["n_err"] >= 10:
        z = (m[ok_err] - med) / r[ok_err]
        rec["chi2_red"] = float(np.sum(z ** 2) / max(rec["n_err"] - 1, 1))
    else:
        rec["chi2_red"] = None
    windows = masks.get(name, [])
    in_mask = np.zeros(len(t), dtype=bool)
    for (y0, y1) in windows:
        in_mask |= (t >= y0) & (t <= y1)
    rec["n_mask_windows"] = len(windows)
    rec["n_points_masked"] = int(in_mask.sum())
    dev_b = med - m
    sig_e = np.maximum(np.where(np.isfinite(r), r, rsig), 0.03)
    flag_b = (dev_b > 1.0) & (dev_b > 5 * sig_e) & (~in_mask)
    flag_idx = np.where(flag_b)[0]
    rec["n_flagged_points"] = int(len(flag_idx))
    groups = []
    for g in group_episodes(t, flag_idx):
        series_set = sorted({str(ser[j]) for j in g})
        nights = sorted({round(float(t[j]) * 365.25) for j in g})
        dn = 0; last = None
        for d in nights:
            if last is None or d - last > 1:
                dn += 1
            last = d
        plates = sorted({(str(ser[j]), int(plate[j])) for j in g})
        groups.append({
            "n_points": int(len(g)), "n_plates": len(plates),
            "n_series": len(series_set), "series": series_set,
            "n_distinct_nights": int(dn),
            "max_dev_mag": float(dev_b[g].max()),
            "t_start": float(t[g].min()), "t_end": float(t[g].max()),
            "corroborated": bool(len(series_set) >= 2 and dn >= 2),
            "points": [{"t": float(t[j]), "mag": float(m[j]),
                        "rms": (float(r[j]) if np.isfinite(r[j]) else None),
                        "series": str(ser[j]), "platenum": int(plate[j]),
                        "exp_local_id": int(exp_s[j]),
                        "aflags": int(afl_s[j]),
                        "artifact_signature": bool(
                            (afl_s[j] & ARTIFACT_SIG) == ARTIFACT_SIG)}
                       for j in g]})
    groups.sort(key=lambda g: (-g["corroborated"], -g["max_dev_mag"]))
    rec["eruption_groups"] = groups
    rec["n_corroborated_groups"] = int(sum(1 for g in groups
                                           if g["corroborated"]))
    arrays = {"t": t, "mag": m, "rms": r, "aflags": afl_s, "series": ser,
              "platenum": plate, "exp_local_id": exp_s, "in_mask": in_mask}
    return rec, arrays


def main():
    targets = {r["name"]: r for r in
               csv.DictReader(open(os.path.join(RUN_SHARED, "targets.csv")))}
    masks = load_masks()
    client = ApiClient()
    out = open(os.path.join(RUN, "stats.jsonl"), "a")
    for name in NAMES:
        rec, arrays = process(targets[name], masks, client)
        out.write(json.dumps(rec) + "\n")
        out.flush()
        if arrays is not None:
            np.savez_compressed(os.path.join(RUN, "arrays",
                                             f"{rec['slug']}.npz"), **arrays)
        print(name, rec["status"], rec.get("n_det_post"),
              rec.get("n_corroborated_groups"))
    out.close()


if __name__ == "__main__":
    main()
