#!/usr/bin/env python3
"""Post-1942 b-series cutouts for van_lib_110 (critique response).

The per-series split showed the fine b series detected lib 81/197
times before 1942.44 and 0/26 after (plates through 1952). Fetch
cutouts for the deepest post-1942.44 b plates and classify: the
single most probative image-level test for this candidate.
Appends results to runs/2026-12-22-cutout-gate/lib_bseries.json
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
import pandas as pd  # noqa: E402
import check_vanished_cutouts as C  # noqa: E402
from astropy.time import Time  # noqa: E402


def main():
    with open(os.path.join(RUN, "van_lib_110_cutout_check.json")) as f:
        lib = json.load(f)
    tgt = {"ref_text": lib["ref_text"], "ra": lib["ra"], "dec": lib["dec"]}
    df = pd.read_csv(os.path.join(
        SESS_DIR, "lightcurves", f"{tgt['ref_text']}.ecsv"),
        sep=r"\s+", comment="#", header=0, na_values='""',
        usecols=["time", "magcal_magdep", "limiting_mag_local", "pos.ra",
                 "pos.dec", "aflags", "series", "platenum", "exp_local_id"],
        dtype={"series": str})
    a = {"t": Time(df["time"].to_numpy(), format="jd").decimalyear,
         "mag": df["magcal_magdep"].to_numpy(float),
         "lim": df["limiting_mag_local"].to_numpy(float),
         "afl": df["aflags"].fillna(0).to_numpy(np.int64),
         "ser": df["series"].to_numpy(str),
         "plate": df["platenum"].to_numpy(np.int64),
         "expid": df["exp_local_id"].to_numpy(np.int64),
         "ra": df["pos.ra"].to_numpy(float), "dec": df["pos.dec"].to_numpy(float)}
    good = C.good_mask(a)
    deep = np.isfinite(a["lim"]) & (a["lim"] >= 10.67 + 1.0)
    post_b = [(float(a["t"][i]), int(a["plate"][i]), float(a["lim"][i]),
               int(a["expid"][i]))
              for i in range(len(a["t"]))
              if deep[i] and str(a["ser"][i]) == "b" and a["t"][i] >= 1942.44
              and not good[i]]
    post_b.sort(key=lambda r: -r[2])
    print(f"{len(post_b)} deep post-1942 b plates; deepest: {post_b[:3]}")
    sess = C.open_sess(SESS_DIR)
    sess.select_target(ra_deg=tgt["ra"], dec_deg=tgt["dec"])
    sess.select_refcat("apass")
    refcat = sess.refcat()
    stars = [{"ref_text": str(refcat[j]["ref_text"]),
              "ra": float(refcat[j]["pos"].ra.deg),
              "dec": float(refcat[j]["pos"].dec.deg),
              "stdmag": float(refcat[j]["stdmag"]),
              "is_target": int(j) == 0}
             for j in range(len(refcat))
             if float(refcat[j]["stdmag"]) <= 15.5]
    rows = []
    for (yr, platenum, lim, expid) in post_b[:3]:
        try:
            rel = sess.cutout(expid)
            fn = str(sess.path(rel))
        except Exception as ex:  # noqa: BLE001
            rows.append({"plate": f"b {platenum}", "year": yr, "lim": lim,
                         "error": repr(ex)})
            continue
        an = C.analyze_cutout(fn, stars, comp_ok=True)
        t = an["target"]
        rows.append({"plate": f"b {platenum}", "year": round(yr, 2), "lim": lim,
                     "status": t["status"], "peak": t["peak"] is not None,
                     "ap_sig": t["aperture_sig"],
                     "mirror_sig": (t["mirror_test"] or {}).get("excess_sig"),
                     "witness_median_ap_sig": t.get("witness_median_ap_sig"),
                     "n_witnesses": len(t.get("sensitivity_witnesses") or [])})
        print(rows[-1], flush=True)
    with open(os.path.join(RUN, "lib_bseries.json"), "w") as f:
        json.dump(rows, f, indent=2)
    print("wrote lib_bseries.json")


if __name__ == "__main__":
    main()
