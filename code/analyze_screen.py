#!/usr/bin/env python3
"""Second pass over the field-screen stats: empirical noise model,
candidate flags by signal type, and rankings.

Reads runs/2026-12-21-field-screen/stats.jsonl (written by
run_field_screen.py), writes screen_summary.json next to it, and prints
the headline numbers. Candidate rules (pilot-design.md Step 2/3):

- scatter:  n_det_post >= 100, excess scatter >= 2.0 vs the field noise
  model at the source's magnitude, chi2_red >= 3 on >= 30 error-bearing
  points.
- eruption: a corroborated brightening group (>=2 points on >=2 distinct
  plates, each >1 mag and >5 sigma above the median).
- trend:    Theil-Sen flag from the screen (both plate sets agree in
  sign, |slope| >= 0.005 mag/yr without meteor plates, 95% CI excludes
  zero). Positive slope = dimming (magnitudes grow), negative =
  brightening.
- faint episode: corroborated group >1.5 mag and >5 sigma below the
  median (counted with the dimming family).
"""

import json
import os
import sys

import numpy as np

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-field-screen")
STATS = os.path.join(RUN_DIR, "stats.jsonl")
OUT = os.path.join(RUN_DIR, "screen_summary.json")

MIN_DET_CANDIDATE = 100


def load_stats():
    recs = []
    with open(STATS) as f:
        for line in f:
            line = line.strip()
            if line:
                recs.append(json.loads(line))
    return recs


def noise_model(screened):
    """Median robust_sigma in 0.5-mag bins of median magnitude."""
    bins = {}
    for r in screened:
        b = round(np.floor(r["mag_median"] * 2) / 2, 1)
        bins.setdefault(b, []).append(r["robust_sigma"])
    model = {b: float(np.median(v)) for b, v in bins.items() if len(v) >= 5}
    return model


def expected_sigma(model, mag):
    if not model:
        return None
    keys = sorted(model)
    b = round(np.floor(mag * 2) / 2, 1)
    if b in model:
        return model[b]
    nearest = min(keys, key=lambda k: abs(k - b))
    return model[nearest]


def main():
    recs = load_stats()
    screened = [r for r in recs if r.get("status") == "screened"]
    eligible = [r for r in screened if r["n_det_post"] >= MIN_DET_CANDIDATE]
    model = noise_model(screened)

    for r in screened:
        exp = expected_sigma(model, r["mag_median"])
        r["expected_sigma"] = exp
        r["excess_scatter"] = (
            float(r["robust_sigma"] / exp) if exp else None
        )

    def is_scatter(r):
        return (
            r["n_det_post"] >= MIN_DET_CANDIDATE
            and r["excess_scatter"] is not None
            and r["excess_scatter"] >= 2.0
            and (r["chi2_red"] or 0) >= 3.0
            and (r["n_err"] or 0) >= 30
        )

    def is_eruption(r):
        e = r.get("eruption")
        return (
            r["n_det_post"] >= MIN_DET_CANDIDATE
            and bool(e and e["corroborated"])
        )

    def is_faint(r):
        f = r.get("faint_episode")
        return (
            r["n_det_post"] >= MIN_DET_CANDIDATE
            and bool(f and f["corroborated"])
        )

    def is_trend(r):
        return r["n_det_post"] >= MIN_DET_CANDIDATE and bool(r.get("trend_flag"))

    scatter = sorted(
        (r for r in screened if is_scatter(r)),
        key=lambda r: -r["excess_scatter"],
    )
    eruption = sorted(
        (r for r in screened if is_eruption(r)),
        key=lambda r: -r["eruption"]["max_dev_mag"],
    )
    trend = sorted(
        (r for r in screened if is_trend(r)),
        key=lambda r: -abs(r["trend_nometeor"]["slope_mag_per_yr"]),
    )
    faint = sorted(
        (r for r in screened if is_faint(r)),
        key=lambda r: -r["faint_episode"]["max_dev_mag"],
    )

    def brief(r):
        return {
            "local_id": r["local_id"],
            "ref_text": r["ref_text"],
            "stdmag": r["stdmag"],
            "mag_median": round(r["mag_median"], 3),
            "n_det_post": r["n_det_post"],
            "robust_sigma": round(r["robust_sigma"], 3),
            "excess_scatter": (
                round(r["excess_scatter"], 2) if r["excess_scatter"] else None
            ),
            "chi2_red": (round(r["chi2_red"], 1) if r["chi2_red"] else None),
            "stetson_j": (round(r["stetson_j"], 2) if r["stetson_j"] is not None else None),
            "eruption": r.get("eruption"),
            "faint_episode": r.get("faint_episode"),
            "trend_nometeor": r.get("trend_nometeor"),
            "trend_all": r.get("trend_all"),
            "brightest_point": r.get("brightest_point"),
        }

    summary = {
        "n_sources_total": len(recs),
        "n_errors": sum(1 for r in recs if r.get("status") == "error"),
        "n_no_detections": sum(1 for r in recs if r.get("status") == "no_detections"),
        "n_below_threshold": sum(1 for r in recs if r.get("status") == "below_screen_threshold"),
        "n_screened": len(screened),
        "n_eligible_ge100": len(eligible),
        "total_rows": int(sum(r.get("n_rows", 0) for r in recs)),
        "total_det_raw": int(sum(r.get("n_det_raw", 0) for r in recs)),
        "total_det_post": int(sum(r.get("n_det_post", 0) for r in screened)),
        "noise_model": {str(k): round(v, 3) for k, v in sorted(model.items())},
        "candidates": {
            "scatter": [brief(r) for r in scatter],
            "eruption": [brief(r) for r in eruption],
            "trend": [brief(r) for r in trend],
            "faint_episode": [brief(r) for r in faint],
        },
        "top_scatter_all": [
            brief(r)
            for r in sorted(
                (r for r in eligible if r["excess_scatter"]),
                key=lambda r: -r["excess_scatter"],
            )[:10]
        ],
    }
    with open(OUT, "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps({k: v for k, v in summary.items() if k != "candidates"}, indent=2))
    for kind in ("scatter", "eruption", "trend", "faint_episode"):
        print(f"{kind}: {len(summary['candidates'][kind])} candidates")
    print("wrote", OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
