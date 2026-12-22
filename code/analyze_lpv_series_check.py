#!/usr/bin/env python3
"""Series-offset diagnostic for the LPV slice's periodic candidates.

Motivation (from the first full pass): the Cygnus field produced 31
variable candidates of 74 screened (vs 2/85 in Cassiopeia), and the
significant periods cluster field-wide (~131 d in six sources,
~1230-1310 d in six, 138.6 d and ~177 d in pairs). Identical periods
across unrelated sources are the signature of a field-wide systematic,
and the known mechanism is plate-series zero-point offsets: red
sources measure differently on different plate series/emulsions (the
field screen's Damon North Red/Blue lesson), so a series whose
coverage cycles in time imprints the same false period on every red
source in the field.

Test: for each periodic candidate, subtract the per-series median
(series with >= 5 surviving points) from the surviving light curve and
rerun the identical Lomb-Scargle. If the signal was a series offset,
the demeaned periodogram collapses. Era-split period comparison is
also rerun on the demeaned curve, because a change in series coverage
between eras manufactures false period changes the same way.

Verdicts written back into lpv_summary.json per candidate:
- series_check.demeaned_ls / .demeaned_era_split
- series_explained: demeaned FAP > 0.05 or demeaned power < 50% of
  the original power
- classification is updated: a candidate whose signal is
  series-explained is reclassified series_artifact_suspect, and its
  period_changer flag is replaced by the demeaned era-split verdict.
The original values are preserved under series_check.original_*.
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-lpv-slice")
CAND_DIR = os.path.join(RUN_DIR, "candidates")

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import analyze_lpv as AL  # noqa: E402


def demean_by_series(m, series, min_n=5):
    out = m.astype(float).copy()
    med_all = np.median(m)
    for s in np.unique(series):
        sel = series == s
        if sel.sum() >= min_n:
            out[sel] = m[sel] - np.median(m[sel]) + med_all
    return out


def main():
    with open(os.path.join(RUN_DIR, "lpv_summary.json")) as f:
        summary = json.load(f)
    for e in summary["periodic_candidates"]:
        field, lid = e["field"], e["local_id"]
        z = np.load(os.path.join(CAND_DIR, f"{field}_src_{lid:03d}.npz"),
                    allow_pickle=True)
        t, m, rr, series = z["t"], z["mag"], z["rms"], z["series"]
        m_dm = demean_by_series(m, series)
        t_d, dy = AL.prepare(t, m_dm, rr, e["robust_sigma"])
        fit = AL.ls_fit(t_d, m_dm, dy)
        es = AL.era_split(t, m_dm, rr, e["robust_sigma"])
        orig_power = e["ls"]["power"]
        explained = bool(
            (fit["fap"] is not None and fit["fap"] > 0.05)
            or fit["power"] < 0.5 * orig_power
        )
        per_series = {}
        for s in np.unique(series):
            sel = series == s
            if sel.sum() >= 5:
                per_series[str(s)] = {
                    "n": int(sel.sum()),
                    "median_mag": float(np.median(m[sel])),
                }
        e["series_check"] = {
            "original_ls": e["ls"],
            "original_period_changer": e.get("period_changer", False),
            "demeaned_ls": fit,
            "demeaned_folded_amplitude_mag": AL.folded_amplitude(
                t_d, m_dm, fit["period_d"]),
            "demeaned_era_split": es,
            "series_explained": explained,
            "per_series_medians": per_series,
        }
        if explained:
            e["classification"] = "series_artifact_suspect"
            e["period_changer"] = False
        else:
            # signal survives demeaning: the changer verdict must also
            # be re-earned on the demeaned curve
            e["period_changer"] = bool(es and es.get("changer"))
        print(f"{field} {lid}: P {e['ls']['period_d']:.1f} power "
              f"{orig_power:.3f} -> demeaned P {fit['period_d']:.1f} "
              f"power {fit['power']:.3f} FAP {fit['fap']:.2e} "
              f"explained={explained} changer_now={e['period_changer']}",
              flush=True)
    with open(os.path.join(RUN_DIR, "lpv_summary.json"), "w") as f:
        json.dump(summary, f, indent=2, default=str)
    pc = summary["periodic_candidates"]
    from collections import Counter
    print(Counter(e["classification"] for e in pc))
    print("changers after check:", sum(1 for e in pc if e["period_changer"]))


if __name__ == "__main__":
    main()
