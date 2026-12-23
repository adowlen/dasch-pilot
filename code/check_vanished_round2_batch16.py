#!/usr/bin/env python3
"""Round 2 of the Program C cutout gate: extra sharp-series plates for
candidates whose round-1 verdict was conflicted or inconclusive.

Round 1 (code/check_vanished_cutouts.py) showed the failure mode: on
the deep trailed patrol plates (ds/dn families) a candidate sitting
inside a brighter neighbor's halo reads inconsistent excesses, while
the sharp telescope plates (rb, ac, am, rh, ax, b, mc) resolve the
pair. Round 2 fetches the remaining late-deep plates from the sharp
series only, in the candidate's existing session, analyzes them with
the same classifier, and appends them to the candidate's
runs/2026-12-22-cutout-gate/<stem>_cutout_check.json as round2_plates
with a recomputed combined verdict.

Usage: check_vanished_round2.py STEM [STEM ...]
Run with the project venv.
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN = os.path.join(PROJECT, "runs", "2026-12-23-cutout-gate-batch16")

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import check_vanished_cutouts_batch16 as C  # noqa: E402
from astropy.table import Table  # noqa: E402

SHARP = {"rb", "ac", "am", "rh", "ax", "b", "mc", "mf", "a", "i", "ay", "bm"}
MAX_R2 = 7


def main():
    C.dasch_fetch.ensure_api_key()
    for stem in (sys.argv[1:] or ["van_lmi_045"]):
        jpath = os.path.join(RUN, f"{stem}_cutout_check.json")
        with open(jpath) as f:
            res = json.load(f)
        ref_text = res["ref_text"]
        sess = C.open_sess(os.path.join(RUN, "sessions", stem))
        sess.select_target(ra_deg=res["ra"], dec_deg=res["dec"])
        sess.select_refcat("apass")
        rc = sess.refcat()
        src = rc[0]
        assert str(src["ref_text"]) == ref_text, stem
        stars = [{"ref_text": str(rc[j]["ref_text"]),
                  "ra": float(rc[j]["pos"].ra.deg),
                  "dec": float(rc[j]["pos"].dec.deg),
                  "stdmag": float(rc[j]["stdmag"]),
                  "is_target": int(j) == 0}
                 for j in range(len(rc)) if float(rc[j]["stdmag"]) <= 15.5]
        lc = sess.lightcurve(0)
        a = C.lc_arrays(lc)
        good = C.good_mask(a)
        m_early, t_last = res["m_early_recomputed"], res["t_last_recomputed"]
        order = C.late_plate_order(a, good, m_early, t_last)
        used = {(p["series"], p["platenum"])
                for p in res.get("late_plates", [])}
        comp_ok = bool(res.get("comparisons_detected_on_late"))
        r2 = []
        for i in order:
            if len(r2) >= MAX_R2:
                break
            key = (str(a["ser"][i]), int(a["plate"][i]))
            if key in used or key[0] not in SHARP:
                continue
            e = {"label": "round2_sharp", "series": key[0],
                 "platenum": key[1], "year": float(a["t"][i]),
                 "lim": float(a["lim"][i]),
                 "lc_mag": None, "exp_local_id": int(a["expid"][i])}
            try:
                rel = sess.cutout(int(a["expid"][i]))
                C.COUNTS["cutout"] += 1
            except Exception as ex:  # noqa: BLE001
                e["cutout_error"] = repr(ex)
                r2.append(e)
                continue
            e["cutout"] = rel
            if rel:
                e["analysis"] = C.analyze_cutout(
                    str(sess.path(rel)),
                    [dict(s) for s in stars], comp_ok=comp_ok)
                e["status"] = e["analysis"]["target"]["status"]
            r2.append(e)
            print(f"  {stem} r2 plate {key[0]} {key[1]} "
                  f"{e['year']:.1f} -> {e.get('status')}", flush=True)
        res["round2_plates"] = r2
        allp = res.get("late_plates", []) + r2
        n_present = sum(1 for p in allp if p.get("status") == "present")
        n_absent = sum(1 for p in allp if p.get("status") == "absent")
        res["combined_counts"] = {"present": n_present, "absent": n_absent,
                                  "n_plates": len(allp)}
        if n_present >= 2:
            verdict = "DIES - star present on late plates (extraction failure)"
        elif n_absent >= 2 and n_present == 0:
            verdict = "SURVIVES - genuinely absent/faint on late deep plates"
        else:
            verdict = "INCONCLUSIVE"
        res["gate_verdict_combined"] = verdict
        with open(jpath, "w") as f:
            json.dump(res, f, indent=2)
        print(stem, "combined:", res["combined_counts"], verdict, flush=True)
    with open(os.path.join(RUN, "api_requests_round2.json"), "w") as f:
        tot = dict(C.COUNTS)
        tot["total"] = sum(C.COUNTS.values())
        json.dump(tot, f, indent=1)
    print("API operation counts (round2):", C.COUNTS)


if __name__ == "__main__":
    main()
