#!/usr/bin/env python3
"""Synthetic-injection calibration of the lib cutout gate.

The Helium critique of van_lib_110 demanded: prove a real 10.7 mag
star sitting 41 arcsec from the mag 9.12 neighbor would be caught
by the gate on the patrol plates. No natural matched control exists
in the field (the target is the only star with that geometry), so:
take the comparison star's own image on each plate (APASS_J152121.3-
153249, detected at ~11.5), scale it to 10.70 mag, inject it at
empty positions at the SAME 41-arcsec radius from the neighbor at
other angles, and run the gate classifier on the doctored cutouts.

If injections classify "present", the gate is sensitive in this
geometry and lib's absent readings stand. If they classify
"absent/ambiguous", the gate is blind here and lib's gate result
collapses. Output: runs/2026-12-22-cutout-gate/lib_injection.json
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN = os.path.join(PROJECT, "runs", "2026-12-22-cutout-gate")
SESS_DIR = os.path.join(RUN, "sessions", "van_lib_110")

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import check_vanished_cutouts as C  # noqa: E402
from astropy.io import fits  # noqa: E402
from astropy.table import Table  # noqa: E402
from astropy.wcs import WCS  # noqa: E402

NB_TEXT = "APASS_J152101.4-153253"     # the mag 9.12 neighbor
COMP_TEXT = "APASS_J152121.3-153249"   # comparison, stdmag 11.43
TARGET_MAG = 10.70
PLATES = [("dsb", 84, 11.46), ("dsy", 74, 11.59), ("dsr", 59, 11.55)]


def main():
    with open(os.path.join(RUN, "van_lib_110_cutout_check.json")) as f:
        lib = json.load(f)
    cutouts = {(p["series"], p["platenum"]): os.path.join(SESS_DIR, p["cutout"])
               for p in lib["late_plates"] if p.get("cutout")}
    rc = Table.read(os.path.join(SESS_DIR, "refcat.ecsv"), format="ascii.ecsv")
    by_text = {str(rc[j]["ref_text"]): rc[j] for j in range(len(rc))}
    results = []
    for (series, platenum, comp_mag) in PLATES:
        path = cutouts[(series, platenum)]
        data = fits.getdata(path).astype(float)
        wcs = WCS(fits.getheader(path))
        nb = by_text[NB_TEXT]
        nx, ny = wcs.world_to_pixel_values(float(nb["pos"].ra.deg),
                                           float(nb["pos"].dec.deg))
        cx, cy = wcs.world_to_pixel_values(
            float(by_text[COMP_TEXT]["pos"].ra.deg),
            float(by_text[COMP_TEXT]["pos"].dec.deg))
        cx, cy = int(round(float(cx))), int(round(float(cy)))
        stamp = data[cy - 30:cy + 31, cx - 30:cx + 31].copy()
        bg = float(np.nanmedian(np.concatenate([
            stamp[:3, :].ravel(), stamp[-3:, :].ravel(),
            stamp[:, :3].ravel(), stamp[:, -3:].ravel()])))
        psf = stamp - bg
        factor = 10 ** (0.4 * (comp_mag - TARGET_MAG))
        tx, ty = wcs.world_to_pixel_values(
            float(by_text["APASS_J152100.8-153213"]["pos"].ra.deg),
            float(by_text["APASS_J152100.8-153213"]["pos"].dec.deg))
        r_px = float(np.hypot(float(tx) - float(nx), float(ty) - float(ny)))
        th_t = np.arctan2(float(ty) - float(ny), float(tx) - float(nx))
        # all refcat positions in px, for empty-sky checks
        allpx = []
        for j in range(len(rc)):
            px, py = wcs.world_to_pixel_values(float(rc[j]["pos"].ra.deg),
                                               float(rc[j]["pos"].dec.deg))
            allpx.append((float(px), float(py)))
        for dtheta in (100.0, 180.0, 260.0):
            th = th_t + np.radians(dtheta)
            ix = float(nx) + r_px * np.cos(th)
            iy = float(ny) + r_px * np.sin(th)
            if not (45 <= ix < 790 and 45 <= iy < 790):
                continue
            if min(np.hypot(ix - px, iy - py) for (px, py) in allpx) < 18:
                print(series, platenum, dtheta, "skipped (not empty)")
                continue
            doc = data.copy()
            xi, yi = int(round(ix)), int(round(iy))
            doc[yi - 30:yi + 31, xi - 30:xi + 31] += psf * factor
            tmp = f"/tmp/inj_{series}{platenum}_{int(dtheta)}.fits"
            fits.writeto(tmp, doc, fits.getheader(path), overwrite=True)
            inj_sky = wcs.pixel_to_world_values(ix, iy)
            stars = [{"ref_text": str(rc[j]["ref_text"]),
                      "ra": float(rc[j]["pos"].ra.deg),
                      "dec": float(rc[j]["pos"].dec.deg),
                      "stdmag": float(rc[j]["stdmag"]),
                      "is_target": False}
                     for j in range(len(rc)) if float(rc[j]["stdmag"]) <= 15.5]
            stars.append({"ref_text": "INJECTED_10.70",
                          "ra": float(inj_sky[0]), "dec": float(inj_sky[1]),
                          "stdmag": TARGET_MAG, "is_target": True})
            an = C.analyze_cutout(tmp, stars, comp_ok=True)
            t = an["target"]
            rec = {"plate": f"{series} {platenum}", "angle_offset_deg": dtheta,
                   "status": t["status"], "peak": t["peak"],
                   "ap_sig": t["aperture_sig"],
                   "mirror_sig": (t["mirror_test"] or {}).get("excess_sig")}
            results.append(rec)
            print(rec, flush=True)
    with open(os.path.join(RUN, "lib_injection.json"), "w") as f:
        json.dump(results, f, indent=2)
    print("wrote lib_injection.json")


if __name__ == "__main__":
    main()
