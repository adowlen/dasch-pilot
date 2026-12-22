#!/usr/bin/env python3
"""Injection-recovery for the off-plane dimming slice.

For each field, takes eligible sources with no detected event (the
null pool), injects synthetic completed dimmings of known duration
(5-20 yr) and depth (1.0-2.5 mag) into copies of their surviving
detections, and re-runs the exact detector from
run_dimming_screen.detect_dimming. Recovery = a returned event whose
span overlaps the injected interval by >= 50% of the injected
duration. This measures the slice's completeness the way Liu 2026
reported his (43-59% for 1.0-2.5 mag, 12-20 yr injections), instead
of asserting it.

Approximation, stated plainly: injection shifts detection magnitudes
only. A real dimming also turns some in-window detections into
non-detections (plates whose limit sits between the normal and
dimmed brightness); the saved arrays carry no per-detection plate
limit for detections, so dropout is not simulated and recovery at
the faint/deep corner is optimistic. The limiting-mag arrays are
left unchanged, so the detector's depth check sees the true plates.

Usage: run_dimming_injections.py FIELD [FIELD ...] [--trials 60]
Outputs: runs/2026-12-21-dimming-slice/<field>/injections.json
"""

import argparse
import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.environ.get(
    "DASCH_RUN_DIR",
    os.path.join(PROJECT, "runs", "2026-12-21-dimming-slice"))

import numpy as np  # noqa: E402

sys.path.insert(0, os.path.join(PROJECT, "code"))
from run_dimming_screen import detect_dimming, DURATIONS  # noqa: E402

DEPTHS = (1.0, 1.25, 1.5, 2.0, 2.5)


def load_pool(field, stats_name="stats.jsonl"):
    out_dir = os.path.join(RUN_DIR, field)
    stats = {}
    with open(os.path.join(out_dir, stats_name)) as f:
        for line in f:
            line = line.strip()
            if line:
                d = json.loads(line)
                stats[d["ref_text"]] = d
    pool = []
    for rt, rec in stats.items():
        if not rec.get("eligible") or rec.get("n_events", 0) != 0:
            continue
        arr_path = os.path.join(out_dir, "arrays",
                                f"src_{rec['src_index']:04d}.npz")
        if not os.path.exists(arr_path):
            continue
        z = np.load(arr_path, allow_pickle=True)
        keep = ~z["is_meteor"]
        n_nm = int(keep.sum())
        t = z["t"]
        if n_nm >= 150 and (t.max() - t.min()) >= 70:
            pool.append((rt, rec, z))
    return pool


def run_field(field, trials, seed, detector="v1"):
    rng = np.random.default_rng(seed)
    stats_name = "stats_v2.jsonl" if detector == "v2" else "stats.jsonl"
    depth_gate = "none" if detector == "v2" else "median"
    out_name = ("injections_v2.json" if detector == "v2"
                else "injections.json")
    pool = load_pool(field, stats_name)
    results = []
    if not pool:
        return {"field": field, "pool_size": 0, "trials": 0,
                "note": "empty null pool"}
    for k in range(trials):
        rt, rec, z = pool[int(rng.integers(len(pool)))]
        keep = ~z["is_meteor"]
        t = z["t"][keep]
        m = z["mag"][keep].copy()
        ser = z["series"][keep]
        lim_t, lim_v = z["lim_t"], z["lim_v"]
        L = float(rng.choice(DURATIONS))
        depth = float(rng.choice(DEPTHS))
        lo = float(t[0]) + 3.0
        hi = float(t[-1]) - 3.0 - L
        if hi <= lo:
            continue
        start = float(np.floor(rng.uniform(lo, hi) * 2) / 2.0)
        end = start + L
        inj = (t >= start) & (t < end)
        if inj.sum() < 8:
            results.append({"ref_text": rt, "duration": L, "depth": depth,
                            "start": start, "n_injected_pts": int(inj.sum()),
                            "recovered": False,
                            "note": "too few points in window to inject"})
            continue
        m[inj] += depth
        events, _ = detect_dimming(t, m, ser, lim_t, lim_v,
                                   depth_gate=depth_gate)
        best_ov = 0.0
        best_ev = None
        for ev in events:
            ov = min(end, ev["span"][1]) - max(start, ev["span"][0])
            if ov > best_ov:
                best_ov = ov
                best_ev = ev
        results.append({
            "ref_text": rt, "duration": L, "depth": depth,
            "start": start, "end": end,
            "n_injected_pts": int(inj.sum()),
            "recovered": bool(best_ov >= 0.5 * L),
            "overlap_yr": round(float(best_ov), 2),
            "recovered_completed": (bool(best_ev["completed"])
                                    if best_ev else None),
            "recovered_depth": (best_ev["depth_mag"] if best_ev else None),
        })
    valid = [r for r in results if r.get("n_injected_pts", 0) >= 8]
    by_dl = {}
    for r in valid:
        key = f"{r['duration']:.0f}yr/{r['depth']:.2f}mag"
        a = by_dl.setdefault(key, [0, 0])
        a[1] += 1
        a[0] += int(r["recovered"])
    out = {"field": field, "detector": detector,
           "pool_size": len(pool), "trials": len(results),
           "valid_trials": len(valid),
           "recovered": int(sum(r["recovered"] for r in valid)),
           "by_duration_depth": {k: {"recovered": v[0], "trials": v[1]}
                                 for k, v in sorted(by_dl.items())},
           "results": results}
    with open(os.path.join(RUN_DIR, field, out_name), "w") as f:
        json.dump(out, f, indent=2)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fields", nargs="+")
    ap.add_argument("--trials", type=int, default=60)
    ap.add_argument("--detector", choices=("v1", "v2"), default="v1")
    args = ap.parse_args()
    for i, field in enumerate(args.fields):
        out = run_field(field, args.trials, 20261221 + 101 * i,
                        detector=args.detector)
        print(json.dumps({k: out[k] for k in
                          ("field", "pool_size", "trials", "valid_trials",
                           "recovered")}), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
