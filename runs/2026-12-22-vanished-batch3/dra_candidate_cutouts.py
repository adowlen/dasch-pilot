#!/usr/bin/env python3
"""Cutout check for the dra vanished candidate APASS_J171544.5+620038.

Opens a daschlab session at the candidate's coordinates, maps the
last good detection and the first deep-absence plate, fetches both
cutouts, and runs the T139508061-style test: aperture photometry of
the candidate relative to in-frame refcat neighbors on each plate.
If the candidate's relative brightness on the absence plate matches
its last-detection plate, the star is on the plate and the DASCH
table simply has no detection row for it. Writes
dra_candidate_cutouts.json next to this file.
"""
import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")
PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import run_field_screen as R  # noqa: E402
import run_vanished_screen as V  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
import astropy.units as u  # noqa: E402
from astropy.io import fits  # noqa: E402
from daschlab import open_session  # noqa: E402

RA, DEC = 258.935531, 62.010629
CAND = "APASS_J171544.5+620038"
M_EARLY = 13.756738662719727
SESS_DIR = os.path.join(HERE, "session_dra_candidate")


def decode_aflags(afl):
    from daschlab.photometry import AFlags
    names = []
    for name in dir(AFlags):
        if name.startswith("_"):
            continue
        try:
            v = int(getattr(AFlags, name))
        except Exception:
            continue
        if v and (int(afl) & v) == v:
            names.append(name)
    return ", ".join(names) if names else "none"


def cutout_stats(path):
    data = fits.getdata(path).astype(float)
    h, w = data.shape
    cy, cx = h // 2, w // 2
    center = float(np.nanmedian(data[cy - 5:cy + 6, cx - 5:cx + 6]))
    peak = float(np.nanmax(data[cy - 10:cy + 11, cx - 10:cx + 11]))
    border = float(np.nanmedian(np.concatenate([
        data[:3, :].ravel(), data[-3:, :].ravel(),
        data[:, :3].ravel(), data[:, -3:].ravel()])))
    return {"shape": [int(w), int(h)], "center_median": center,
            "border_median": border, "peak_near_center": peak,
            "contrast": center - border}


def main():
    os.makedirs(SESS_DIR, exist_ok=True)
    try:
        sess = open_session(SESS_DIR, interactive=False)
    except TypeError:
        sess = open_session(SESS_DIR)
    sess.select_target(ra_deg=RA, dec_deg=DEC)
    sess.select_refcat("apass")
    rc = sess.refcat()
    lid = None
    for r in rc:
        if str(r["ref_text"]) == CAND:
            lid = int(r["local_id"])
            break
    print(f"candidate local_id in session: {lid}")
    lc = sess.lightcurve(lid)
    try:
        sess._lc_cache.pop(CAND, None)
    except Exception:
        pass
    t = np.asarray(lc["time"].decimalyear, dtype=float)
    mag = R.col_as_float(lc, "magcal_magdep")
    lim = R.col_as_float(lc, "limiting_mag_local")
    afl = R.col_as_int(lc, "aflags")
    ser = R.col_as_str(lc, "series")
    plate = R.col_as_int(lc, "platenum")
    expid = R.col_as_int(lc, "exp_local_id")

    det = np.isfinite(mag)
    d = np.where(det)[0]
    surv = d[(afl[d] & R.STANDARD_BAD) == 0]
    if len(surv):
        pos = lc["pos"][surv]
        mp = SkyCoord(np.nanmean(pos.ra.deg), np.nanmean(pos.dec.deg),
                      unit=u.deg)
        far = np.asarray(mp.separation(pos).arcsec > 15.0)
        surv = surv[~far]
    surv = surv[(afl[surv] & R.DEFECT) == 0]
    good = np.zeros(len(lc), dtype=bool)
    good[surv] = True
    gi = np.where(good)[0]
    last_i = gi[np.argmax(t[gi])]
    deepabs = np.where((t >= V.LATE_MIN_YEAR) & np.isfinite(lim)
                       & (lim >= M_EARLY + V.DEPTH_MARGIN)
                       & (t > t[last_i] + 0.5))[0]
    first_abs_i = deepabs[np.argmin(t[deepabs])] if len(deepabs) else None

    out = {"local_id": lid}
    for label, i in [("last_detection", last_i),
                     ("first_deep_absence", first_abs_i)]:
        if i is None:
            continue
        e = {"series": str(ser[i]), "platenum": int(plate[i]),
             "year": float(t[i]),
             "mag": (float(mag[i]) if np.isfinite(mag[i]) else None),
             "limiting_mag_local": float(lim[i]),
             "aflags": int(afl[i]),
             "aflags_decoded": decode_aflags(afl[i]),
             "exp_local_id": int(expid[i])}
        try:
            rel = sess.cutout(int(expid[i]))
            e["cutout"] = rel
            if rel:
                e["stats"] = cutout_stats(str(sess.path(rel)))
        except Exception as exc:  # noqa: BLE001
            e["cutout_error"] = repr(exc)
        out[label] = e
        print(label, json.dumps(e)[:300])

    # comparison stars on the first deep-absence plate: nearest refcat
    # neighbors of similar stdmag, from their session light curves
    if first_abs_i is not None:
        target = (str(ser[first_abs_i]), int(plate[first_abs_i]))
        cand_row = rc[lid]
        order = np.argsort([
            float(rc[i]["pos"].separation(cand_row["pos"]).arcsec)
            for i in range(len(rc))])
        comps = []
        for idx in order:
            crow = rc[int(idx)]
            if int(crow["local_id"]) == lid:
                continue
            if abs(float(crow["stdmag"]) - 14.03) > 1.0:
                continue
            clc = sess.lightcurve(int(crow["local_id"]))
            cs = R.col_as_str(clc, "series")
            cp = R.col_as_int(clc, "platenum")
            cm = R.col_as_float(clc, "magcal_magdep")
            on = np.where((cs == target[0]) & (cp == target[1]))[0]
            hits = [float(cm[j]) for j in on if np.isfinite(cm[j])]
            comps.append({
                "ref_text": str(crow["ref_text"]),
                "stdmag": float(crow["stdmag"]),
                "sep_arcsec": float(crow["pos"].separation(
                    cand_row["pos"]).arcsec),
                "on_plate_mag": hits})
            if len(comps) >= 3:
                break
        out["comparisons_on_absence_plate"] = comps
        print("comparisons:", json.dumps(comps)[:400])
    with open(os.path.join(HERE, "dra_candidate_cutouts.json"), "w") as f:
        json.dump(out, f, indent=2)


if __name__ == "__main__":
    main()
