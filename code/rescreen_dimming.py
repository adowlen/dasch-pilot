#!/usr/bin/env python3
"""Re-screen the dimming slice's saved arrays with detector v2.

Detector v1's plate-depth gate (median in-window limiting mag) was
diagnosed as mis-designed from the injection results (see
run_dimming_screen.detect_dimming). v2 drops that gate and keeps
every other criterion identical. This script recomputes events for
every eligible source from the saved survivor arrays - no API
refetch - and writes stats_v2.jsonl per field, leaving the v1
stats.jsonl untouched as the record of the first pass.

Usage: rescreen_dimming.py FIELD [FIELD ...]
"""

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
from run_dimming_screen import detect_dimming  # noqa: E402


def main():
    for field in sys.argv[1:]:
        out_dir = os.path.join(RUN_DIR, field)
        recs = []
        with open(os.path.join(out_dir, "stats.jsonl")) as f:
            for line in f:
                line = line.strip()
                if line:
                    recs.append(json.loads(line))
        out_path = os.path.join(out_dir, "stats_v2.jsonl")
        n_elig = 0
        n_cand = 0
        with open(out_path, "w") as out:
            for rec in recs:
                rec = dict(rec)
                rec["detector_version"] = "v2"
                if rec.get("eligible"):
                    n_elig += 1
                    z = np.load(os.path.join(
                        out_dir, "arrays",
                        f"src_{rec['src_index']:04d}.npz"),
                        allow_pickle=True)
                    keep = ~z["is_meteor"]
                    events, n_tested = detect_dimming(
                        z["t"][keep], z["mag"][keep], z["series"][keep],
                        z["lim_t"], z["lim_v"], depth_gate="none")
                    rec["n_windows_tested"] = n_tested
                    rec["dimming_events"] = events
                    rec["n_events"] = len(events)
                    rec["n_events_completed"] = int(
                        sum(1 for e in events if e["completed"]))
                    if events:
                        n_cand += 1
                        for e in events:
                            print(f"{field} CANDIDATE {rec['ref_text']} "
                                  f"span {e['span']} depth "
                                  f"{e['depth_mag']} completed "
                                  f"{e['completed']}", flush=True)
                out.write(json.dumps(rec) + "\n")
        print(f"{field}: v2 rescreen done, {n_elig} eligible, "
              f"{n_cand} sources with events", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
