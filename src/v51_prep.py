"""DASCH v5.1 prep: catalog epoch tables, Ch1 flag set, shared-plate
veto, eligibility. Writes prep_cache.pkl + prep_summary.json under
runs/2026-12-26-v51-ch2/. No Channel 2 statistic is computed here.
"""

import json
import os
import pickle
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5_ch1
import v5_preprocess as pp
import v51_ch2 as c2

SEED = 20261226
T1 = 12.57547396972873
RUN_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                       "runs", "2026-12-26-v51-ch2")


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def main():
    t00 = time.time()
    os.makedirs(RUN_DIR, exist_ok=True)
    paths = pp.iter_array_paths()
    log(f"catalog paths: {len(paths)}")
    records = []
    n_err = 0
    for i, p in enumerate(paths):
        sd, err = pp.load_source(p)
        if err is not None:
            n_err += 1
            log(f"READ ERROR {p}: {err}")
            continue
        groups = c2.extract_groups(sd)
        r1 = v5_ch1.score_source(sd)
        s1 = float(r1.get("S1", 0.0)) if r1 else 0.0
        records.append({
            "star_id": f"{sd.field}_{sd.src}",
            "batch": sd.batch, "field": sd.field, "src": sd.src,
            "path": p,
            "stratum": "ded" if sd.has_ndet else "pool",
            "groups": groups,
            "s1_raw": s1,
            "ch1_flag": bool(s1 >= T1),
        })
        if (i + 1) % 2000 == 0:
            log(f"loaded {i + 1}/{len(paths)} ({time.time() - t00:.0f}s)")
    log(f"loaded {len(records)} records, {n_err} read errors "
        f"({time.time() - t00:.0f}s)")

    n_flag = sum(r["ch1_flag"] for r in records)
    log(f"Ch1-flagged (S1_raw >= T1): {n_flag} (Dec 26 run reported 91)")

    # ---- shared-plate veto (pre-mask stats) ----
    p_bar, mask, masked_inf_epochs, n_keys = c2.veto_stats(records)
    log(f"p_bar={p_bar:.5f}; veto threshold={max(0.15, 5 * p_bar):.4f}; "
        f"masked keys={len(mask)} of {n_keys}; "
        f"masked informative epochs={masked_inf_epochs}")
    stars_masked = 0
    tot_inf_pre = 0
    tot_inf_post = 0
    for r in records:
        pre = sum(int(c2.informative_mask(g).sum()) for g in r["groups"])
        r["groups"] = c2.apply_mask(r, mask)
        post = sum(int(c2.informative_mask(g).sum()) for g in r["groups"])
        tot_inf_pre += pre
        tot_inf_post += post
        if post < pre:
            stars_masked += 1
    log(f"informative epochs pre/post mask: {tot_inf_pre}/{tot_inf_post}; "
        f"stars losing >=1 informative epoch: {stars_masked}")

    # ---- eligibility (post-mask) ----
    n_elig = 0
    elig_by_stratum = {"ded": 0, "pool": 0}
    for r in records:
        r["eligible"] = c2.eligible_from_groups(r["groups"])
        if r["eligible"]:
            n_elig += 1
            elig_by_stratum[r["stratum"]] += 1
    log(f"Ch2-eligible (v5.1 rule): {n_elig} {elig_by_stratum}")

    with open(os.path.join(RUN_DIR, "prep_cache.pkl"), "wb") as fh:
        pickle.dump({"records": records,
                     "mask": sorted([list(k) for k in mask]),
                     "p_bar": p_bar}, fh)
    summary = {
        "seed": SEED, "T1": T1,
        "catalog_size": len(records), "read_errors": n_err,
        "ch1_flagged": n_flag,
        "p_bar": p_bar,
        "veto_threshold": max(0.15, 5.0 * p_bar),
        "n_plate_keys": n_keys, "n_masked_keys": len(mask),
        "masked_informative_epochs": masked_inf_epochs,
        "informative_epochs_pre_mask": tot_inf_pre,
        "informative_epochs_post_mask": tot_inf_post,
        "stars_losing_informative_epochs": stars_masked,
        "n_elig_v51": n_elig, "elig_by_stratum": elig_by_stratum,
        "stratum_counts": {
            s: sum(1 for r in records if r["stratum"] == s)
            for s in ("ded", "pool")},
        "wall_time_s": time.time() - t00,
    }
    with open(os.path.join(RUN_DIR, "prep_summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1, sort_keys=True)
    log(f"prep done; wall {summary['wall_time_s']:.0f}s")
    print(json.dumps(summary, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
