#!/usr/bin/env python3
"""DASCH pilot verification query.

Fetches the DASCH DR7 light curve (APASS refcat) for RY Cancri - the target
used in DASCH's own daschlab tutorial - via the daschlab Python package,
saves the raw table, and prints a summary of what came back.

Run with the project venv:
    ~/workspace/projects/dasch-pilot/venv/bin/python fetch_ry_cnc.py
"""
import json
import os
import sys

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
SESSION_ROOT = os.path.join(PROJECT, "session")
DATA_DIR = os.path.join(PROJECT, "data")
os.makedirs(SESSION_ROOT, exist_ok=True)
os.makedirs(DATA_DIR, exist_ok=True)

TARGET = "V* RY Cnc"   # RY Cancri, DASCH's own tutorial variable star
REFCAT = "apass"       # DR7 primary lightcurve database is APASS-referenced

from daschlab import open_session  # noqa: E402

try:
    sess = open_session(SESSION_ROOT, interactive=False)
except TypeError:
    sess = open_session(SESSION_ROOT)

sess.select_target(TARGET)
sess.select_refcat(REFCAT)

refcat = sess.refcat()
print(f"refcat rows near target: {len(refcat)}")
print(f"refcat columns: {list(refcat.colnames)}")

lc = sess.lightcurve(0)  # local ID 0 = catalog source closest to target
print(f"lightcurve rows (raw): {len(lc)}")
print(f"lightcurve columns: {list(lc.colnames)}")

# Save the raw returned table exactly as fetched (ECSV preserves metadata).
raw_path = os.path.join(DATA_DIR, "ry_cnc_lightcurve_raw.ecsv")
lc.write(raw_path, overwrite=True)
csv_path = os.path.join(DATA_DIR, "ry_cnc_lightcurve_raw.csv")
lc.write(csv_path, overwrite=True)

summary = {"target": TARGET, "refcat": REFCAT,
           "refcat_rows_near_target": int(len(refcat)),
           "lightcurve_rows_raw": int(len(lc)),
           "lightcurve_columns": list(lc.colnames)}

# Time span: daschlab lightcurves carry a `date` column (astropy Time).
for tcol in ("date", "time", "mjd", "jd"):
    if tcol in lc.colnames:
        t = lc[tcol]
        try:
            yrs = t.decimalyear
        except Exception:
            from astropy.time import Time
            yrs = Time(t).decimalyear
        summary["time_column"] = tcol
        summary["time_span_years"] = [float(yrs.min()), float(yrs.max())]
        break

# Magnitude stats on the calibrated mag column, if present.
for mcol in ("magcal_magdep", "magcal", "mag"):
    if mcol in lc.colnames:
        import numpy as np
        m = np.asarray(lc[mcol], dtype=float)
        good = np.isfinite(m)
        summary["mag_column"] = mcol
        summary["mag_min"] = float(m[good].min())
        summary["mag_max"] = float(m[good].max())
        summary["mag_median"] = float(np.median(m[good]))
        break

# Apply DASCH's own standard rejections and count survivors.
try:
    lc.apply_standard_rejections()
    kept = int((lc["reject"] == 0).sum())
    summary["rows_after_standard_rejections"] = kept
    summary["rows_rejected_by_standard_rejections"] = int(len(lc) - kept)
except Exception as e:  # noqa: BLE001
    summary["standard_rejections_error"] = repr(e)

clean_path = os.path.join(DATA_DIR, "ry_cnc_lightcurve_standard_rejections.ecsv")
try:
    lc.write(clean_path, overwrite=True)
except Exception as e:  # noqa: BLE001
    print(f"could not save post-rejection table: {e!r}", file=sys.stderr)

print(json.dumps(summary, indent=2))
with open(os.path.join(DATA_DIR, "ry_cnc_query_summary.json"), "w") as f:
    json.dump(summary, f, indent=2)
print("saved:", raw_path)
print("saved:", csv_path)
print("saved:", os.path.join(DATA_DIR, "ry_cnc_query_summary.json"))
