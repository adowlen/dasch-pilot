"""DASCH v5 Step 1: cache audit over the full array cache.

Writes runs/2026-12-26-v5-calibration/cache_audit.json with the branch,
the audited catalog size, per-channel eligible counts, per-field counts
and the read-error count. Read-only against the projects-copy cache.
"""

import json
import os
import sys
from collections import Counter, defaultdict

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5_preprocess as pp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                   "runs", "2026-12-26-v5-calibration", "cache_audit.json")


def main():
    import glob as _glob
    all_paths = _glob.glob(os.path.join(pp.PROJECTS_ROOT, "runs", "*", "*",
                                        "arrays", "*.npz"))
    paths = pp.iter_array_paths()
    n_excluded = len(all_paths) - len(paths)
    errors = []
    per_field = defaultdict(lambda: {"arrays": 0, "elig1": 0, "elig2": 0,
                                     "with_ndet_arrays": 0})
    n_elig1 = n_elig2 = n_nd = 0
    tier_counts = Counter()
    for p in paths:
        sd, err = pp.load_source(p)
        f = per_field[sd.field]
        f["arrays"] += 1
        if err is not None:
            errors.append({"path": p, "error": err})
            continue
        if sd.has_ndet:
            n_nd += 1
            f["with_ndet_arrays"] += 1
        e1 = pp.ch1_eligible(sd)
        e2 = pp.ch2_eligible(sd)
        n_elig1 += int(e1)
        n_elig2 += int(e2)
        f["elig1"] += int(e1)
        f["elig2"] += int(e2)
        nplates = sum(S.n_plates for S in sd.series.values())
        tier = ("low" if nplates < 40 else "mid" if nplates < 100
                else "high")
        if e1 or e2:
            tier_counts[tier] += 1
    audit = {
        "branch": "A",
        "branch_basis": "per-plate limiting magnitudes preserved in the "
                        "cache (lim_t/lim_v on every array; dedicated "
                        "n_t/n_lim/n_series non-detection arrays on "
                        f"{n_nd} of {len(paths)} arrays)",
        "data_root": pp.PROJECTS_ROOT,
        "era_window": [pp.ERA_LO, pp.ERA_HI],
        "catalog_size": len(paths),
        "excluded_out_of_scope": n_excluded,
        "excluded_note": "symbiotic-screen arrays: a different program "
                         "(targeted symbiotic stars) with a different "
                         "schema (no is_meteor key); not part of the "
                         "57-field dimming catalog",
        "read_errors": len(errors),
        "read_error_detail": errors[:20],
        "arrays_with_ndet_arrays": n_nd,
        "n_elig_ch1": n_elig1,
        "n_elig_ch2": n_elig2,
        "cadence_tier_counts_eligible": dict(tier_counts),
        "per_field": {k: per_field[k] for k in sorted(per_field)},
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as fh:
        json.dump(audit, fh, indent=1, sort_keys=True)
    print(json.dumps({k: audit[k] for k in
                      ("branch", "catalog_size", "read_errors",
                       "arrays_with_ndet_arrays", "n_elig_ch1",
                       "n_elig_ch2", "cadence_tier_counts_eligible")},
                     indent=1))
    print("fields:", len(per_field))


if __name__ == "__main__":
    main()
