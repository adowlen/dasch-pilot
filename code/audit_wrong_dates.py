#!/usr/bin/env python3
"""Audit saved screen arrays for detections on wrong-date plates.

Loads data/plate-dates/wrong_dates.csv (series, plate, archive vs
proposed dates) and scans every field folder under runs/ that holds
arrays/src_*.npz plus a stats.jsonl. For each source it reports any
post-cut detection whose (series, platenum) is on the list, with the
archive epoch and the proposed year, so dossiers and near-miss watch
items can be checked for date-driven artifacts.

Usage: python3 code/audit_wrong_dates.py [runs_dir ...]
Writes runs/wrongdate-audit-<date>.json and prints a summary.
Read-only against the arrays; makes no API calls.
"""
import csv
import glob
import json
import os
import sys
from datetime import date

import numpy as np

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_wrong():
    wrong = {}
    path = os.path.join(PROJECT, "data", "plate-dates", "wrong_dates.csv")
    with open(path) as f:
        for row in csv.DictReader(f):
            wrong[(row["series"].strip().lower(), int(row["plate"]))] = {
                "archive_utc": row["archive_utc"],
                "proposed_utc": row["proposed_utc"],
                "pattern": row["pattern"],
            }
    return wrong


def main():
    wrong = load_wrong()
    run_dirs = sys.argv[1:] or sorted(
        glob.glob(os.path.join(PROJECT, "runs", "20*")))
    findings = []
    fields_scanned = 0
    sources_scanned = 0
    for run_dir in run_dirs:
        for stats_path in glob.glob(os.path.join(run_dir, "*", "stats.jsonl")):
            field_dir = os.path.dirname(stats_path)
            arrays_dir = os.path.join(field_dir, "arrays")
            if not os.path.isdir(arrays_dir):
                continue
            fields_scanned += 1
            with open(stats_path) as f:
                stats = [json.loads(line) for line in f]
            for s in stats:
                idx = s.get("src_index")
                if idx is None:
                    continue
                arr = os.path.join(arrays_dir, f"src_{idx:04d}.npz")
                if not os.path.exists(arr):
                    continue
                sources_scanned += 1
                d = np.load(arr)
                t, series, plate = d["t"], d["series"], d["platenum"]
                for i in range(len(t)):
                    key = (str(series[i]).lower(), int(plate[i]))
                    if key in wrong:
                        findings.append({
                            "run": os.path.basename(run_dir),
                            "field": os.path.basename(field_dir),
                            "ref_text": s.get("ref_text"),
                            "src_index": idx,
                            "series": str(series[i]),
                            "plate": int(plate[i]),
                            "t_archive": float(t[i]),
                            "mag": float(d["mag"][i]),
                            "proposed_utc": wrong[key]["proposed_utc"],
                            "pattern": wrong[key]["pattern"],
                        })
    out = os.path.join(PROJECT, "runs",
                       f"wrongdate-audit-{date.today().isoformat()}.json")
    with open(out, "w") as f:
        json.dump({"wrong_plates": len(wrong),
                   "fields_scanned": fields_scanned,
                   "sources_scanned": sources_scanned,
                   "findings": findings}, f, indent=1)
    print(f"wrong-date plates: {len(wrong)}")
    print(f"fields scanned: {fields_scanned}, sources scanned: "
          f"{sources_scanned}")
    print(f"detections on wrong-date plates: {len(findings)}")
    for fd in findings:
        print(f"  {fd['run']}/{fd['field']} {fd['ref_text']} "
              f"{fd['series']} {fd['plate']} t={fd['t_archive']:.2f} "
              f"mag={fd['mag']:.2f} proposed {fd['proposed_utc'][:4]} "
              f"({fd['pattern']})")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
