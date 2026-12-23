#!/usr/bin/env python3
"""Generic synthetic-injection calibration for a cutout-gate session.

Usage: check_injection_generic.py STEM NEIGHBOR_TEXT COMP_TEXT \
         TARGET_MAG PLATE:SERIES:PLATENUM:COMP_MAG_ON_PLATE [...]

Injects the comparison star's own image, scaled to TARGET_MAG, at
empty positions at the same radius from NEIGHBOR as the target, on
each listed (already cached) cutout, and classifies with the gate
classifier. Output: runs/2026-12-22-cutout-gate/<stem>_injection.json
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN = os.path.join(PROJECT, "runs", "2026-12-22-cutout-gate-batch6")

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import check_vanished_cutouts_batch6 as C  # noqa: E402
from astropy.io import fits  # noqa: E402
from astropy.table import Table  # noqa: E402
from astropy.wcs import WCS  # noqa: E402


def main():
    stem, nb_text, comp_text = sys.argv[1], sys.argv[2], sys.argv[3]
    target_mag = float(sys.argv[4])
    plates = []
    for spec in sys.argv[5:]:
        _, series, platenum, comp_mag = spec.split(":")
        plates.append((series, int(platenum), float(comp_mag)))
    sess_dir = os.path.join(RUN, "sessions", stem)
    with open(os.path.join(RUN, f"{stem}_cutout_check.json")) as f:
        chk = json.load(f)
    cutouts = {(p["series"], p["platenum"]): os.path.join(sess_dir, p["cutout"])
               for p in chk["late_plates"] if p.get("cutout")}
    for p in (chk.get("round2_plates") or []):
        if p.get("cutout"):
            cutouts[(p["series"], p["platenum"])] = os.path.join(sess_dir, p["cutout"])
    if chk.get("control_plate"):
        cp = chk["control_plate"]
        cutouts[(cp["series"], cp["platenum"])] = os.path.join(sess_dir, cp["cutout"])
    rc = Table.read(os.path.join(sess_dir, "refcat.ecsv"), format="ascii.ecsv")
    by_text = {str(rc[j]["ref_text"]): rc[j] for j in range(len(rc))}
    tgt_row = rc[0]
    results = []
    for (series, platenum, comp_mag) in plates:
        path = cutouts[(series, platenum)]
        data = fits.getdata(path).astype(float)
        hdr = fits.getheader(path)
        wcs = WCS(hdr)
        nb = by_text[nb_text]
        nx, ny = wcs.world_to_pixel_values(float(nb["pos"].ra.deg),
                                           float(nb["pos"].dec.deg))
        cx, cy = wcs.world_to_pixel_values(
            float(by_text[comp_text]["pos"].ra.deg),
            float(by_text[comp_text]["pos"].dec.deg))
        cx, cy = int(round(float(cx))), int(round(float(cy)))
        stamp = data[cy - 30:cy + 31, cx - 30:cx + 31].copy()
        bg = float(np.nanmedian(np.concatenate([
            stamp[:3, :].ravel(), stamp[-3:, :].ravel(),
            stamp[:, :3].ravel(), stamp[:, -3:].ravel()])))
        psf = stamp - bg
        factor = 10 ** (0.4 * (comp_mag - target_mag))
        tx, ty = wcs.world_to_pixel_values(float(tgt_row["pos"].ra.deg),
                                           float(tgt_row["pos"].dec.deg))
        r_px = float(np.hypot(float(tx) - float(nx), float(ty) - float(ny)))
        th_t = np.arctan2(float(ty) - float(ny), float(tx) - float(nx))
        allpx = []
        for j in range(len(rc)):
            if float(rc[j]["stdmag"]) > 15.0:
                continue
            px, py = wcs.world_to_pixel_values(float(rc[j]["pos"].ra.deg),
                                               float(rc[j]["pos"].dec.deg))
            allpx.append((float(px), float(py)))
        for dtheta in (60.0, 100.0, 140.0, 180.0, 220.0, 260.0, 300.0):
            th = th_t + np.radians(dtheta)
            ix = float(nx) + r_px * np.cos(th)
            iy = float(ny) + r_px * np.sin(th)
            if not (45 <= ix < data.shape[1] - 45 and 45 <= iy < data.shape[0] - 45):
                continue
            if min(np.hypot(ix - px, iy - py) for (px, py) in allpx) < 12:
                print(series, platenum, dtheta, "skipped (not empty)")
                continue
            doc = data.copy()
            xi, yi = int(round(ix)), int(round(iy))
            doc[yi - 30:yi + 31, xi - 30:xi + 31] += psf * factor
            tmp = f"/tmp/inj_{stem}_{series}{platenum}_{int(dtheta)}.fits"
            fits.writeto(tmp, doc, hdr, overwrite=True)
            inj_sky = wcs.pixel_to_world_values(ix, iy)
            stars = [{"ref_text": str(rc[j]["ref_text"]),
                      "ra": float(rc[j]["pos"].ra.deg),
                      "dec": float(rc[j]["pos"].dec.deg),
                      "stdmag": float(rc[j]["stdmag"]),
                      "is_target": False}
                     for j in range(len(rc)) if float(rc[j]["stdmag"]) <= 15.5]
            stars.append({"ref_text": "INJECTED",
                          "ra": float(inj_sky[0]), "dec": float(inj_sky[1]),
                          "stdmag": target_mag, "is_target": True})
            an = C.analyze_cutout(tmp, stars, comp_ok=True)
            t = an["target"]
            rec = {"plate": f"{series} {platenum}", "angle_offset_deg": dtheta,
                   "status": t["status"], "peak": t["peak"] is not None,
                   "ap_sig": t["aperture_sig"],
                   "mirror_sig": (t["mirror_test"] or {}).get("excess_sig")}
            results.append(rec)
            print(rec, flush=True)
    with open(os.path.join(RUN, f"{stem}_injection.json"), "w") as f:
        json.dump(results, f, indent=2)
    print(f"wrote {stem}_injection.json")


if __name__ == "__main__":
    main()
