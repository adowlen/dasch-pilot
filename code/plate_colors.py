#!/usr/bin/env python3
"""Rule C15 (plate color), shared by the screens. In force 2026-12-23
(ruling cl-11, from runs/2026-12-23-shallow-fade-search/report.md):
a plate counts only if its DASCH color term, medianColortermApass from
queryexps, lies between -0.6 and 0.6.

The color term belongs to the plate, not the sky position (13,406
plates seen from more than one position, none differed), so one saved
table serves every field. The table lives at data/plate_colors.csv.gz
(columns: series, platenum, medianColortermApass; solution-0 plates
only) and is built from exposure lists already on disk by
code/build_plate_colors.py - building it spends no DASCH requests.

Semantics match the red giant survey's version 4 (measure.py, selftest
R2): a plate with NO known color term fails C15, exactly like a plate
whose term is out of range. The two losses are tallied separately
everywhere (rej_c15_red vs rej_c15_nocolor) so a thin table shows up
as its own number instead of silently eating the search.

If no table file exists at all, load_plate_colors() raises: a screen
that cannot apply a rule in force must stop, not run without it.
"""

import csv
import gzip
import os

import numpy as np

C15_LO, C15_HI = -0.6, 0.6

_REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")

TABLE_CANDIDATES = [
    os.path.join(_PROJECT, "data", "plate_colors.csv.gz"),
    os.path.join(_PROJECT, "data", "plate_colors.csv"),
    os.path.join(_REPO, "data", "plate_colors.csv.gz"),
    os.path.join(_REPO, "data", "plate_colors.csv"),
]


def table_path():
    for p in TABLE_CANDIDATES:
        if os.path.exists(p):
            return p
    return None


def _rows(path):
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", newline="") as f:
        yield from csv.DictReader(f)


def load_plate_colors(path=None):
    """Return {(series_lower, platenum): color term or None}.

    A plate listed in the table without a value maps to None (DASCH
    lists it but gives no term); a plate absent from the table is
    simply not a key. Both fail C15; callers tally them the same way
    (no color) - the distinction is kept here for table builders.
    Raises FileNotFoundError when no table exists.
    """
    path = path or table_path()
    if path is None:
        raise FileNotFoundError(
            "no plate color table (data/plate_colors.csv[.gz]); "
            "build one with code/build_plate_colors.py before running "
            "a screen - rule C15 is in force and cannot be skipped")
    out = {}
    for row in _rows(path):
        key = (row["series"].strip().lower(), int(row["platenum"]))
        raw = (row.get("medianColortermApass") or "").strip()
        val = None
        if raw:
            try:
                v = float(raw)
                val = v if np.isfinite(v) else None
            except ValueError:
                val = None
        if key in out and out[key] is not None and val is not None \
                and out[key] != val:
            raise ValueError(f"plate {key} has two color terms: "
                             f"{out[key]} and {val}")
        if val is not None or key not in out:
            out[key] = val
    return out


def color_terms(table, series, plates):
    """Color term per row as a float array, NaN where unknown."""
    return np.array([table.get((str(s).strip().lower(), int(p)), None)
                     for s, p in zip(series, plates)],
                    dtype=object).astype(float)


def c15_split(series, plates, table):
    """Split rows by C15. Returns (keep, is_red, is_nocolor) bool arrays:
    keep = known term in [-0.6, 0.6]; is_red = known term out of range;
    is_nocolor = no known term (absent from the table or listed blank).
    """
    ct = color_terms(table, series, plates)
    known = np.isfinite(ct)
    keep = known & (ct >= C15_LO) & (ct <= C15_HI)
    is_red = known & ~keep
    is_nocolor = ~known
    return keep, is_red, is_nocolor
