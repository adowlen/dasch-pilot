#!/usr/bin/env python3
"""Near-miss analysis for the dimming slice.

For every eligible source, finds the sliding window with the largest
measured depth (among windows with >= 8 in-window points) regardless
of the acceptance gates, and records that window's gate values. This
shows whether the slice's null is "nothing remotely close" or
"several near misses killed by a named gate", which the run report
must state honestly.

Usage: dimming_near_miss.py FIELD [FIELD ...]
Output: runs/2026-12-21-dimming-slice/<field>/near_miss.json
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
import run_dimming_screen as D  # noqa: E402


def best_window(t, m, ser):
    n = len(t)
    best = None
    t0, t1 = float(t[0]), float(t[-1])
    for L in D.DURATIONS:
        start = np.floor(t0 * 2) / 2.0
        while start + L <= t1 + 1e-9:
            end = start + L
            i0 = int(np.searchsorted(t, start))
            i1 = int(np.searchsorted(t, end))
            nw = i1 - i0
            if nw >= D.MIN_WIN_POINTS and (n - nw) >= 20:
                win_m = m[i0:i1]
                out_m = np.concatenate([m[:i0], m[i1:]])
                depth = float(np.median(win_m) - np.median(out_m))
                if best is None or depth > best["depth"]:
                    win_t, win_s = t[i0:i1], ser[i0:i1]
                    med_out = float(np.median(out_m))
                    yrs = np.unique(np.floor(win_t).astype(int))
                    gaps = np.diff(win_t)
                    ok_series = 0
                    for u_s in np.unique(win_s):
                        mm = win_m[win_s == u_s]
                        if len(mm) >= 2 and float(
                                np.median(mm) - med_out) >= 0.7:
                            ok_series += 1
                    best = {
                        "start": round(float(start), 2),
                        "end": round(float(end), 2),
                        "duration_yr": L,
                        "depth": round(depth, 3),
                        "n_in": int(nw),
                        "cover": round(len(yrs) / L, 2),
                        "maxgap": round(float(gaps.max()), 2)
                        if len(gaps) else L,
                        "frac_faint": round(float(np.mean(
                            win_m > med_out + 0.5)), 2),
                        "ok_series": int(ok_series),
                    }
            start += D.STEP
    return best


def main():
    for field in sys.argv[1:]:
        out_dir = os.path.join(RUN_DIR, field)
        recs = []
        with open(os.path.join(out_dir, "stats_v2.jsonl")) as f:
            for line in f:
                line = line.strip()
                if line:
                    recs.append(json.loads(line))
        rows = []
        for rec in recs:
            if not rec.get("eligible"):
                continue
            z = np.load(os.path.join(
                out_dir, "arrays", f"src_{rec['src_index']:04d}.npz"),
                allow_pickle=True)
            keep = ~z["is_meteor"]
            bw = best_window(z["t"][keep], z["mag"][keep],
                             z["series"][keep])
            if bw:
                bw["ref_text"] = rec["ref_text"]
                bw["stdmag"] = rec["stdmag"]
                rows.append(bw)
        rows.sort(key=lambda r: -r["depth"])
        with open(os.path.join(out_dir, "near_miss.json"), "w") as f:
            json.dump({"field": field, "n_eligible": len(rows),
                       "top": rows[:10]}, f, indent=2)
        top = rows[0] if rows else None
        print(field, "top near-miss:", json.dumps(top), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
