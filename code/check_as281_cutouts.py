#!/usr/bin/env python3
"""Cutout + comparison check for the AS 281 candidate (symbiotic screen).

AS 281's DASCH curve sits at ~14.5 mag before 1950 on series a/mf/b,
then at ~12.1 mag on mf and b plates from 1950.32 to 1954.42 (the last
surviving detection). This script, in the star's existing session:
  - fetches cutouts of two load-bearing bright plates (one mf, one b)
    and one pre-1950 control plate at the normal magnitude;
  - measures central concentration vs border for each;
  - reads two comparison stars (similar magnitude neighbors) on the
    deviant plates from their own light curves.
Output: runs/2026-12-21-symbiotic-screen/as281_cutout_check.json
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN = os.path.join(PROJECT, "runs", "2026-12-21-symbiotic-screen")
SESS_DIR = os.path.join(RUN, "worker-a", "sessions", "as_281")
OUT = os.path.join(RUN, "as281_cutout_check.json")

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import run_field_screen as R  # noqa: E402
from daschlab import open_session  # noqa: E402
from astropy.io import fits  # noqa: E402

DEV = [("mf", 40267), ("b", 76742)]          # bright-plate representatives
CTRL = ("mf", None)                          # a pre-1950 mf plate at normal mag


def cutout_stats(path):
    data = fits.getdata(path).astype(float)
    h, w = data.shape
    cy, cx = h // 2, w // 2
    center = float(np.nanmedian(data[cy - 5:cy + 6, cx - 5:cx + 6]))
    peak = float(np.nanmax(data[cy - 10:cy + 11, cx - 10:cx + 11]))
    border = float(np.nanmedian(np.concatenate([
        data[:3, :].ravel(), data[-3:, :].ravel(),
        data[:, :3].ravel(), data[:, -3:].ravel()])))
    return {"center_median": center, "border_median": border,
            "peak_near_center": peak, "contrast": center - border}


def main():
    sess = open_session(SESS_DIR, interactive=False)
    sess.select_target(ra_deg=272.6827, dec_deg=-27.9639)
    sess.select_refcat("apass")
    rc = sess.refcat()
    src = rc[0]
    lc = sess.lightcurve(0)
    try:
        sess._lc_cache.pop(str(src["ref_text"]), None)
    except Exception:
        pass
    ser = R.col_as_str(lc, "series"); plate = R.col_as_int(lc, "platenum")
    mag = R.col_as_float(lc, "magcal_magdep"); expid = R.col_as_int(lc, "exp_local_id")
    t = np.asarray(lc["time"].decimalyear, dtype=float)

    def find(series, platenum=None, trange=None, mrange=None):
        for i in range(len(lc)):
            if str(ser[i]) != series:
                continue
            if platenum is not None and int(plate[i]) != platenum:
                continue
            if trange and not (trange[0] <= t[i] <= trange[1]):
                continue
            if mrange and not (mrange[0] <= mag[i] <= mrange[1]):
                continue
            return i
        return None

    result = {"cutouts": [], "comparisons": []}
    jobs = []
    for s, p in DEV:
        i = find(s, p)
        if i is not None:
            jobs.append((int(expid[i]), f"deviant {s} {p}", float(mag[i]), float(t[i])))
    i = find("mf", None, trange=(1945.0, 1949.9), mrange=(14.2, 15.0))
    if i is not None:
        jobs.append((int(expid[i]), f"control mf {int(plate[i])} pre-1950 normal", float(mag[i]), float(t[i])))
    i = find("b", None, trange=(1953.0, 1953.99), mrange=(11.5, 12.5))
    if i is not None:
        jobs.append((int(expid[i]), f"deviant b {int(plate[i])} (second)", float(mag[i]), float(t[i])))
    for eid, label, mg, tt in jobs:
        entry = {"label": label, "exp_local_id": eid, "lc_mag": mg, "t": tt}
        try:
            rel = sess.cutout(eid)
        except Exception as e:  # noqa: BLE001
            entry["error"] = repr(e); result["cutouts"].append(entry); continue
        entry["cutout"] = rel
        if rel:
            entry["stats"] = cutout_stats(str(sess.path(rel)))
        result["cutouts"].append(entry)
        print(label, entry.get("stats"), flush=True)

    dev_plates = set(DEV)
    seps = np.asarray(src["pos"].separation(rc["pos"]).arcsec, dtype=float)
    order = np.argsort(seps)
    picked = 0
    for idx in order:
        if idx == 0:
            continue
        crow = rc[int(idx)]
        if not (13.5 < float(crow["stdmag"]) < 16.0):
            continue
        try:
            clc = sess.lightcurve(int(crow["local_id"]))
            sess._lc_cache.pop(str(crow["ref_text"]), None)
        except Exception:
            continue
        cser = R.col_as_str(clc, "series"); cplate = R.col_as_int(clc, "platenum")
        cmag = R.col_as_float(clc, "magcal_magdep")
        finite = np.isfinite(cmag)
        if finite.sum() < 20:
            continue
        cmed = float(np.nanmedian(cmag[finite]))
        on = np.array([(str(s), int(p)) in dev_plates for s, p in zip(cser, cplate)])
        pts = [{"series": str(cser[i]), "platenum": int(cplate[i]), "mag": float(cmag[i]),
                "dev_from_own_median": float(cmag[i] - cmed)}
               for i in np.where(on & finite)[0]]
        result["comparisons"].append({
            "ref_text": str(crow["ref_text"]), "stdmag": float(crow["stdmag"]),
            "sep_arcsec": float(seps[idx]), "lc_median": cmed, "points_on_deviant_plates": pts})
        picked += 1
        print("comparison", crow["ref_text"], pts, flush=True)
        if picked >= 2:
            break
    with open(OUT, "w") as f:
        json.dump(result, f, indent=2)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
