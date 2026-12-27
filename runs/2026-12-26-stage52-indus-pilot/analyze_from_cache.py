#!/usr/bin/env python3
"""Offline re-analysis of the already-fetched ind_src_0028 cutouts.

Zero API requests: reads the session's cached refcat.ecsv and the four
FITS cutouts downloaded by fetch_and_measure.py, and writes
results_ind_src_0028.json with the aperture-photometry analysis.
(The first analysis pass was poisoned by NaN fluxes from masked pixels;
fetch_and_measure.analyze now filters non-finite fluxes.)
"""
import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import fetch_and_measure as F  # noqa: E402

SESS = os.path.join(HERE, "sessions", "ind_src_0028")
PLAN = {28516: ("faint", 0.39, 1901.696, 14.21),
        36406: ("faint", 0.71, 1905.527, 14.53),
        40557: ("faint", 0.89, 1909.497, 14.70),
        29777: ("bracket", 0.00, 1902.376, 13.82)}


def main():
    rc = pd.read_csv(os.path.join(SESS, "refcat.ecsv"),
                     sep=r"\s+", comment="#", header=0)
    stars = []
    for _, row in rc.iterrows():
        if float(row["stdmag"]) > 15.5:
            continue
        stars.append({"ref_text": str(row["ref_text"]),
                      "ra": float(row["pos.ra"]), "dec": float(row["pos.dec"]),
                      "stdmag": float(row["stdmag"]),
                      "color": float(row["color"]),
                      "is_target": str(row["ref_text"]) == F.REF_TEXT})
    results = {"target": F.REF_TEXT, "ra": F.RA, "dec": F.DEC,
               "catalog_stdmag": 13.89, "catalog_color": 0.66,
               "api_counts": {"querycat": 2, "lightcurve": 1, "cutout": 4},
               "plates": []}
    for pn, (label, exp_resid, year, lc_mag) in PLAN.items():
        files = glob.glob(os.path.join(SESS, "cutouts", f"*_b{pn}*.fits"))
        e = {"platenum": pn, "label": label, "series": "b", "year": year,
             "lc_mag": lc_mag, "expected_resid": exp_resid,
             "cutout": os.path.basename(files[0]) if files else None}
        if files:
            e["analysis"] = F.analyze(files[0], stars, f"b{pn}_{label}_{year}")
        results["plates"].append(e)
        a = e.get("analysis") or {}
        print(f"b{pn} {label} {year} target_resid={a.get('target_resid_mag')} "
              f"neigh_med={a.get('neighbor_resid_median')} "
              f"neigh_mad={a.get('neighbor_resid_mad')} "
              f"cm_med={a.get('color_matched_resid_median')} "
              f"n={a.get('n_neighbors_used')} err={a.get('error')}")
    with open(os.path.join(HERE, "results_ind_src_0028.json"), "w") as f:
        json.dump(results, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
