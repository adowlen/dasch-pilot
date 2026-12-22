#!/usr/bin/env python3
"""Side errand: plate cutouts for T139508061 (field-screen source 184).

The field screen flagged a faint episode: two consecutive h plates
(3971, 3972) on 1932-12-01 reading the star 1.88 / 1.57 mag below its
median. This script opens a NEW daschlab session centered on the star
itself (RA 130.04770, Dec +19.97128, from the field-screen dossier),
fetches the cutouts of both plates plus a same-series control plate,
and measures the stellar image at the catalog position vs comparison
stars on the same plates. It also pulls the light curves of the two
comparison stars used in the dossier (local ids 423 and 353 in the
RY Cnc session) - no: comparisons here are chosen fresh from this
session's refcat (bright, non-variable-looking neighbors), and their
measurements ON h 3971/3972 are read from their own light curves.

Outputs: runs/2026-12-21-symbiotic-screen/src184_cutout_check.json
and prints a summary.
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
OUT = os.path.join(PROJECT, "runs", "2026-12-21-symbiotic-screen", "src184_cutout_check.json")
SESS_DIR = os.path.join(PROJECT, "runs", "2026-12-21-symbiotic-screen", "session_src184")
os.makedirs(SESS_DIR, exist_ok=True)

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import run_field_screen as R  # noqa: E402
from daschlab import open_session  # noqa: E402
from astropy.io import fits  # noqa: E402

RA, DEC = 130.04770, 19.97128
TARGET_PLATES = {("h", 3971), ("h", 3972)}


def cutout_stats(path):
    data = fits.getdata(path).astype(float)
    h, w = data.shape
    cy, cx = h // 2, w // 2
    center = float(np.nanmedian(data[cy - 5:cy + 6, cx - 5:cx + 6]))
    peak = float(np.nanmax(data[cy - 10:cy + 11, cx - 10:cx + 11]))
    border = float(np.nanmedian(np.concatenate([
        data[:3, :].ravel(), data[-3:, :].ravel(),
        data[:, :3].ravel(), data[:, -3:].ravel()])))
    # centroid of flux above border+3*MAD within central 41x41
    sub = data[cy - 20:cy + 21, cx - 20:cx + 21].copy()
    bg = border
    mad = float(np.nanmedian(np.abs(data - bg))) or 1.0
    wts = np.clip(sub - (bg + 2 * mad), 0, None)
    if wts.sum() > 0:
        yy, xx = np.mgrid[0:41, 0:41]
        cen_x = float((wts * xx).sum() / wts.sum()) - 20
        cen_y = float((wts * yy).sum() / wts.sum()) - 20
    else:
        cen_x = cen_y = None
    return {"shape": [int(w), int(h)], "center_median": center, "border_median": border,
            "peak_near_center": peak, "contrast_center_minus_border": center - border,
            "centroid_offset_px": [cen_x, cen_y]}


def main():
    try:
        sess = open_session(SESS_DIR, interactive=False)
    except TypeError:
        sess = open_session(SESS_DIR)
    sess.select_target(ra_deg=RA, dec_deg=DEC)
    sess.select_refcat("apass")
    rc = sess.refcat()
    src = rc[0]
    result = {"target_ref_text": str(src["ref_text"]),
              "target_stdmag": float(src["stdmag"]),
              "target_sep_arcsec": float(
                  __import__("astropy.coordinates", fromlist=["SkyCoord"]).SkyCoord(
                      RA, DEC, unit="deg").separation(src["pos"]).arcsec)}
    lc = sess.lightcurve(0)
    try:
        sess._lc_cache.pop(str(src["ref_text"]), None)
    except Exception:
        pass
    ser = R.col_as_str(lc, "series"); plate = R.col_as_int(lc, "platenum")
    mag = R.col_as_float(lc, "magcal_magdep"); expid = R.col_as_int(lc, "exp_local_id")
    t = np.asarray(lc["time"].decimalyear, dtype=float)
    on = np.array([(str(s), int(p)) in TARGET_PLATES for s, p in zip(ser, plate)])
    result["target_points_on_plates"] = [
        {"series": str(ser[i]), "platenum": int(plate[i]), "t": float(t[i]),
         "mag": float(mag[i]), "exp_local_id": int(expid[i])} for i in np.where(on)[0]]

    exposures = sess.exposures()
    exp_by_id = {int(e["local_id"]): e for e in exposures}

    # cutouts for the two deviant exposures + one control h plate near in time
    cut_info = []
    dev_exps = [int(expid[i]) for i in np.where(on)[0]]
    # control: another h-series exposure from the target LC within +-2 yr, normal mag
    med = float(np.nanmedian(mag[np.isfinite(mag)]))
    ctrl = None
    for i in np.where(np.isfinite(mag))[0]:
        if str(ser[i]) == "h" and abs(mag[i] - med) < 0.3 and 1930 < t[i] < 1936 and int(expid[i]) not in dev_exps:
            ctrl = int(expid[i]); ctrl_plate = int(plate[i]); break
    for eid, label in [(e, "deviant") for e in dev_exps] + ([(ctrl, "control")] if ctrl else []):
        e = exp_by_id.get(eid)
        entry = {"exp_local_id": eid, "label": label,
                 "series": str(e["series"]) if e is not None else None,
                 "platenum": int(e["platenum"]) if e is not None else None}
        try:
            rel = sess.cutout(eid)
        except Exception as ex:  # noqa: BLE001
            entry["cutout_error"] = repr(ex); cut_info.append(entry); continue
        if rel is None:
            entry["cutout"] = None; cut_info.append(entry); continue
        entry["cutout"] = rel
        entry["stats"] = cutout_stats(str(sess.path(rel)))
        cut_info.append(entry)
    result["cutouts"] = cut_info

    # comparison stars: 3 nearest bright refcat neighbors; check their mags on the two plates
    comps = []
    order = np.argsort([float(rc[i]["pos"].separation(src["pos"]).arcsec) for i in range(len(rc))])
    picked = 0
    for idx in order:
        if idx == 0:
            continue
        crow = rc[int(idx)]
        if not (6.0 < float(crow["stdmag"]) < 10.5):
            continue
        clc = sess.lightcurve(int(crow["local_id"]))
        try:
            sess._lc_cache.pop(str(crow["ref_text"]), None)
        except Exception:
            pass
        cser = R.col_as_str(clc, "series"); cplate = R.col_as_int(clc, "platenum")
        cmag = R.col_as_float(clc, "magcal_magdep")
        con = np.array([(str(s), int(p)) in TARGET_PLATES for s, p in zip(cser, cplate)])
        cmed = float(np.nanmedian(cmag[np.isfinite(cmag)])) if np.isfinite(cmag).any() else None
        comps.append({"ref_text": str(crow["ref_text"]), "stdmag": float(crow["stdmag"]),
                      "lc_median": cmed,
                      "points_on_target_plates": [
                          {"series": str(cser[i]), "platenum": int(cplate[i]),
                           "mag": float(cmag[i]), "dev_from_own_median": float(cmag[i] - cmed)}
                          for i in np.where(con)[0]]})
        picked += 1
        if picked >= 3:
            break
    result["comparisons"] = comps
    with open(OUT, "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
