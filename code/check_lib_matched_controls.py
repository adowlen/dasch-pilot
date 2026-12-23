#!/usr/bin/env python3
"""Matched-geometry controls for the lib cutout gate (critique response).

The Helium critique of van_lib_110 argued the gate is uncalibrated
for its exact geometry: a stdmag 10.70 target 41 arcsec from a
4.3x brighter neighbor (APASS_J152101.4-153253, stdmag 9.12), on
coarse patrol plates. Decisive test: take OTHER stars in the same
field with the same geometry (stdmag 10.2-11.2, a >= 1.2 mag
brighter neighbor 30-55 arcsec away, inside the lib cutout frame)
that DASCH itself DETECTED on the same late plates where lib read
absent (dsb 84, dsy 74, dsr 59, dnb 3001, ac 41568), and run the
gate classifier on their positions in the already-fetched
lib-centered cutouts. If known-present stars in this geometry
classify "present", the gate sees them and lib's absence stands;
if they classify "absent/ambiguous", the gate is blind in this
geometry and lib's gate result collapses.

No new API calls: uses the cached lib session refcat + cutouts and
fetches control light curves only to confirm DASCH detections on
the plates (session-cached where possible).

Output: runs/2026-12-22-cutout-gate/lib_matched_controls.json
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
from astropy.table import Table  # noqa: E402

PLATES = [("dsb", 84), ("dsy", 74), ("dsr", 59), ("dnb", 3001), ("ac", 41568)]


def main():
    with open(os.path.join(RUN, "van_lib_110_cutout_check.json")) as f:
        lib = json.load(f)
    cutouts = {}
    for p in lib["late_plates"]:
        if p.get("cutout"):
            cutouts[(p["series"], p["platenum"])] = os.path.join(SESS_DIR, p["cutout"])
    rc = Table.read(os.path.join(SESS_DIR, "refcat.ecsv"), format="ascii.ecsv")
    tgt = rc[0]
    seps_all = np.asarray(tgt["pos"].separation(rc["pos"]).arcsec, dtype=float)

    # candidate controls: in-frame (< 480 arcsec from lib), right
    # magnitude, with a much brighter neighbor at 30-55 arcsec
    controls = []
    for j in range(1, len(rc)):
        row = rc[j]
        mag = float(row["stdmag"])
        if not (10.2 <= mag <= 11.2) or seps_all[j] > 480:
            continue
        seps = np.asarray(row["pos"].separation(rc["pos"]).arcsec, dtype=float)
        for k in range(len(rc)):
            if k == j:
                continue
            nm = float(rc[k]["stdmag"])
            if nm <= mag - 1.2 and 30.0 <= seps[k] <= 55.0:
                controls.append({"idx": int(j), "ref_text": str(row["ref_text"]),
                                 "stdmag": mag,
                                 "neighbor": str(rc[k]["ref_text"]),
                                 "neighbor_stdmag": nm,
                                 "neighbor_sep": float(seps[k]),
                                 "sep_from_lib": float(seps_all[j])})
                break
    print(f"{len(controls)} matched-geometry control candidates")
    sess = C.open_sess(SESS_DIR)
    sess.select_target(ra_deg=230.25341, dec_deg=-15.53693)
    sess.select_refcat("apass")
    results = []
    for c in controls[:6]:
        row = rc[c["idx"]]
        try:
            lc = sess.lightcurve(int(row["local_id"]))
        except Exception as ex:  # noqa: BLE001
            c["error"] = repr(ex)
            results.append(c)
            continue
        a = C.lc_arrays(lc)
        good = C.good_mask(a)
        on = {}
        for (s, p) in PLATES:
            hit = [i for i in range(len(a["t"]))
                   if str(a["ser"][i]) == s and int(a["plate"][i]) == p]
            if hit:
                i = hit[0]
                on[f"{s} {p}"] = {"good_det": bool(good[i]),
                                  "mag": float(a["mag"][i]) if np.isfinite(a["mag"][i]) else None}
        c["on_plates"] = on
        # classify on the plates where DASCH detected it
        cls = {}
        for (s, p), info in on.items():
            if not info["good_det"] or (s, p) not in cutouts:
                continue
            stars = [{"ref_text": str(rc[k]["ref_text"]),
                      "ra": float(rc[k]["pos"].ra.deg),
                      "dec": float(rc[k]["pos"].dec.deg),
                      "stdmag": float(rc[k]["stdmag"]),
                      "is_target": int(k) == c["idx"]}
                     for k in range(len(rc)) if float(rc[k]["stdmag"]) <= 15.5]
            an = C.analyze_cutout(cutouts[(s, p)], stars, comp_ok=True)
            cls[f"{s} {p}"] = {"status": an["target"]["status"],
                               "peak": an["target"]["peak"],
                               "ap_sig": an["target"]["aperture_sig"],
                               "mirror_sig": (an["target"]["mirror_test"] or {}).get("excess_sig")}
        c["classifications"] = cls
        results.append(c)
        print(c["ref_text"], "stdmag", c["stdmag"], "nb", c["neighbor_stdmag"],
              f"@{c['neighbor_sep']:.0f}in", cls, flush=True)
    with open(os.path.join(RUN, "lib_matched_controls.json"), "w") as f:
        json.dump(results, f, indent=2)
    print("wrote lib_matched_controls.json")


if __name__ == "__main__":
    main()
