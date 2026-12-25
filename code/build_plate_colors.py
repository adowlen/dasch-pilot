#!/usr/bin/env python3
"""Build or extend the shared C15 plate color table (data/plate_colors.csv.gz)
from exposure lists ALREADY ON DISK. Spends no DASCH requests; fetching
new exposure lists is a separate step (held for Davey by ruling cl-24
until January 2027).

    build_plate_colors.py show
        counts: plates in the table, with a term, in/out of range.
    build_plate_colors.py add FILE [FILE ...]
        merge queryexps answers (CSV or CSV.GZ with columns series,
        platenum, solnum, medianColortermApass). Solution-0 rows only.
        A plate that already has a term keeps it; a differing term for
        the same plate stops the merge.
    build_plate_colors.py from-session DIR
        merge a daschlab session's exposures.ecsv (columns series,
        platenum, solnum, median_colorterm_apass).

The merged table is written to the repo's data/plate_colors.csv.gz and,
when the project checkout exists, mirrored to
~/workspace/projects/dasch-pilot/data/plate_colors.csv.gz (the path the
screens read first). Writes are atomic (tmp file + rename).
"""

import csv
import gzip
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plate_colors  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
OUTS = [os.path.join(REPO, "data", "plate_colors.csv.gz")]
if os.path.isdir(os.path.join(PROJECT, "data")):
    OUTS.insert(0, os.path.join(PROJECT, "data", "plate_colors.csv.gz"))

USE = ("series", "platenum", "medianColortermApass")


def read_existing():
    path = plate_colors.table_path()
    return plate_colors.load_plate_colors(path) if path else {}


def read_exposure_csv(path):
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", newline="") as f:
        for row in csv.DictReader(f):
            sol = row.get("solnum")
            if sol not in (None, "") and int(float(sol)) != 0:
                continue
            yield row["series"], row["platenum"], \
                row.get("medianColortermApass")


def read_session(session_dir):
    from astropy.table import Table
    t = Table.read(os.path.join(session_dir, "exposures.ecsv"),
                   format="ascii.ecsv")
    ct = t["median_colorterm_apass"]
    try:
        vals = np.asarray(ct.filled(np.nan), dtype=float)
    except Exception:
        vals = np.asarray(ct, dtype=float)
    try:
        sols = np.asarray(t["solnum"].filled(99), dtype=int)
    except Exception:
        sols = np.asarray(t["solnum"], dtype=int)
    plats = t["platenum"]
    try:
        plats = np.asarray(plats.filled(0), dtype=int)
    except Exception:
        plats = np.asarray(plats, dtype=int)
    for s, p, sol, v in zip(t["series"], plats, sols, vals):
        if int(sol) != 0:
            continue
        yield str(s), int(p), (None if not np.isfinite(v) else float(v))


def merge(table, rows):
    n_new = n_filled = 0
    for series, platenum, raw in rows:
        key = (str(series).strip().lower(), int(platenum))
        val = None
        if raw not in (None, ""):
            v = float(raw)
            val = v if np.isfinite(v) else None
        if key in table:
            old = table[key]
            if old is not None and val is not None and old != val:
                raise SystemExit(
                    f"plate {key} has two color terms: {old} and {val}")
            if old is None and val is not None:
                table[key] = val
                n_filled += 1
        else:
            table[key] = val
            n_new += 1
    return n_new, n_filled


def write_table(table):
    rows = sorted(table.items())
    for out in OUTS:
        tmp = out + ".tmp"
        with gzip.open(tmp, "wt", newline="") as f:
            w = csv.writer(f)
            w.writerow(USE)
            for (series, platenum), val in rows:
                w.writerow([series, platenum,
                            "" if val is None else repr(val)])
        os.replace(tmp, out)
        print(f"wrote {out}")


def describe(table, label="table"):
    vals = np.array([v for v in table.values() if v is not None],
                    dtype=float)
    inr = int(((vals >= plate_colors.C15_LO)
               & (vals <= plate_colors.C15_HI)).sum())
    print(f"{label}: {len(table)} plates, {len(vals)} with a term, "
          f"{inr} in range, {len(vals) - inr} out of range, "
          f"{len(table) - len(vals)} listed without a term")


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    table = read_existing()
    if argv[0] == "show":
        describe(table)
        return 0
    if argv[0] == "add" and len(argv) > 1:
        total_new = total_filled = 0
        for path in argv[1:]:
            n, f = merge(table, read_exposure_csv(path))
            total_new += n
            total_filled += f
            print(f"{path}: +{n} plates, {f} terms filled")
    elif argv[0] == "from-session" and len(argv) == 2:
        n, f = merge(table, read_session(argv[1]))
        print(f"{argv[1]}: +{n} plates, {f} terms filled")
    else:
        print(__doc__)
        return 2
    write_table(table)
    describe(table)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
