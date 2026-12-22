#!/usr/bin/env python3
"""Diagnose which detector gates kill injected dimmings.

For every valid-but-unrecovered injection in a field's injections.json,
re-injects the event and evaluates the detector's criteria at the
exact injected window (for the injected duration), reporting each
gate's value. Aggregates the first failing gate per trial (in the
detector's evaluation order) so the run report can state, with
numbers, what the slice's completeness is limited by.

Usage: diagnose_injections.py FIELD [FIELD ...]
Output: runs/2026-12-21-dimming-slice/<field>/injection_diagnosis.json
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-dimming-slice")

import numpy as np  # noqa: E402

sys.path.insert(0, os.path.join(PROJECT, "code"))
import run_dimming_screen as D  # noqa: E402


def eval_window(t, m, ser, lim_t, lim_v, start, L):
    end = start + L
    i0 = int(np.searchsorted(t, start))
    i1 = int(np.searchsorted(t, end))
    nw = i1 - i0
    out = {"n_in": int(nw)}
    if nw < D.MIN_WIN_POINTS or (len(t) - nw) < 20:
        out["first_fail"] = "n_points"
        return out
    win_t, win_m, win_s = t[i0:i1], m[i0:i1], ser[i0:i1]
    out_m = np.concatenate([m[:i0], m[i1:]])
    med_out = float(np.median(out_m))
    med_win = float(np.median(win_m))
    depth = med_win - med_out
    out["depth"] = round(depth, 3)
    if depth < D.MIN_DEPTH:
        out["first_fail"] = "depth"
        return out
    yrs = np.unique(np.floor(win_t).astype(int))
    cover = len(yrs) / L
    gaps = np.diff(win_t)
    maxgap = float(gaps.max()) if len(gaps) else L
    frac_faint = float(np.mean(win_m > med_out + 0.5))
    s_out = 1.4826 * float(np.median(np.abs(out_m - med_out)))
    s_win = 1.4826 * float(np.median(np.abs(win_m - med_win)))
    se = np.sqrt((1.2533 * s_win) ** 2 / nw + (1.2533 * s_out) ** 2 / len(out_m))
    sig = depth / max(se, 0.02)
    ok_series = 0
    for u_s in np.unique(win_s):
        mm = win_m[win_s == u_s]
        if len(mm) >= 2 and float(np.median(mm) - med_out) >= 0.7:
            ok_series += 1
    j0 = int(np.searchsorted(lim_t, start))
    j1 = int(np.searchsorted(lim_t, end))
    med_lim = float(np.median(lim_v[j0:j1])) if j1 > j0 else float("nan")
    lim90 = float(np.percentile(lim_v[j0:j1], 90)) if j1 > j0 else float("nan")
    out.update({"cover": round(float(cover), 2), "maxgap": round(maxgap, 2),
                "frac_faint": round(frac_faint, 2), "sig": round(float(sig), 1),
                "ok_series": int(ok_series),
                "med_lim": round(med_lim, 2) if np.isfinite(med_lim) else None,
                "lim_p90": round(lim90, 2) if np.isfinite(lim90) else None,
                "med_win": round(med_win, 2)})
    for name, bad in (("cover", cover < D.MIN_COVER),
                      ("maxgap", maxgap > D.MAX_GAP),
                      ("frac_faint", frac_faint < D.MIN_FRAC_FAINT),
                      ("sig", sig < D.MIN_SIG),
                      ("series", ok_series < 2),
                      ("depth_check", not (np.isfinite(med_lim)
                                           and med_lim >= med_win - 0.3))):
        if bad:
            out["first_fail"] = name
            return out
    out["first_fail"] = None  # exact window passes; merging/step lost it
    return out


def main():
    for field in sys.argv[1:]:
        out_dir = os.path.join(RUN_DIR, field)
        with open(os.path.join(out_dir, "injections.json")) as f:
            inj = json.load(f)
        stats = {}
        with open(os.path.join(out_dir, "stats.jsonl")) as f:
            for line in f:
                line = line.strip()
                if line:
                    d = json.loads(line)
                    stats[d["ref_text"]] = d
        diags = []
        for r in inj["results"]:
            if r.get("n_injected_pts", 0) < 8 or r["recovered"]:
                continue
            rec = stats[r["ref_text"]]
            z = np.load(os.path.join(
                out_dir, "arrays", f"src_{rec['src_index']:04d}.npz"),
                allow_pickle=True)
            keep = ~z["is_meteor"]
            t, m, ser = z["t"][keep], z["mag"][keep].copy(), z["series"][keep]
            inj_mask = (t >= r["start"]) & (t < r["end"])
            m[inj_mask] += r["depth"]
            d = eval_window(t, m, ser, z["lim_t"], z["lim_v"],
                            r["start"], r["duration"])
            d.update({"ref_text": r["ref_text"], "duration": r["duration"],
                      "depth_injected": r["depth"], "start": r["start"]})
            diags.append(d)
        from collections import Counter
        counts = Counter(d["first_fail"] for d in diags)
        out = {"field": field, "n_unrecovered_valid": len(diags),
               "first_fail_counts": dict(counts), "trials": diags}
        with open(os.path.join(out_dir, "injection_diagnosis.json"),
                  "w") as f:
            json.dump(out, f, indent=2)
        print(field, dict(counts), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
