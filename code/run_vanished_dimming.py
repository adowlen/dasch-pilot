#!/usr/bin/env python3
"""Program C piggyback: vanished-star screen on the dimming batch fields.

The Dec 21 vanished screen (code/run_vanished_screen.py) ran on the
RY Cnc field's cached daschlab session. The dimming batch fields have
no session cache - the dimming screen fetches through the API client
and keeps only post-cut arrays - so this script re-fetches the full
light curves for each field's dimming fetch band (APASS stdmag
9.9-14.1, the sources the dimming screen fetched) and runs the exact
process_source() statistic from run_vanished_screen.py on them.

Scope note (stated in the run report): unlike the Dec 21 run, which
covered all 517 refcat sources of its field, this piggyback covers
only the dimming fetch band. A vanished star outside B 9.9-14.1 is
invisible to it by construction.

Usage: run_vanished_dimming.py FIELD [FIELD ...]
Env:   DASCH_RUN_DIR  dimming batch dir holding <field>/census.json
                      (default runs/2026-12-21-dimming-slice)
Outputs: runs/2026-12-22-vanished-batch2/<field>/stats.jsonl and
         runs/2026-12-22-vanished-batch2/summary.json
"""

import json
import os
import sys
import time as time_mod
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
DIMMING_DIR = os.environ.get(
    "DASCH_RUN_DIR",
    os.path.join(PROJECT, "runs", "2026-12-21-dimming-slice"))
RUN_DIR = os.environ.get(
    "DASCH_VANISHED_DIR",
    os.path.join(PROJECT, "runs", "2026-12-22-vanished-batch2"))
os.makedirs(RUN_DIR, exist_ok=True)

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, os.path.join(PROJECT, "code"))
import run_field_screen as R  # noqa: E402
import run_vanished_screen as V  # noqa: E402

from daschlab.apiclient import ApiClient  # noqa: E402
from daschlab.lightcurves import _query_lc  # noqa: E402

FETCH_LO, FETCH_HI = 9.9, 14.1


def log(msg):
    line = f"[{time_mod.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    with open(os.path.join(RUN_DIR, "vanished_batch2.log"), "a") as f:
        f.write(line + "\n")


def fetch_df(client, src):
    lc = _query_lc(client, "apass", src["gsc_bin_index"],
                   src["ref_number"])
    pos = lc["pos"]
    df = pd.DataFrame({
        "time": np.asarray(lc["time"].jd, dtype=float),
        "magcal_magdep": R.col_as_float(lc, "magcal_magdep"),
        "magcal_magdep_rms": R.col_as_float(lc, "magcal_magdep_rms"),
        "limiting_mag_local": R.col_as_float(lc, "limiting_mag_local"),
        "pos.ra": np.asarray(pos.ra.deg, dtype=float),
        "pos.dec": np.asarray(pos.dec.deg, dtype=float),
        "aflags": R.col_as_int(lc, "aflags"),
        "series": R.col_as_str(lc, "series"),
        "platenum": R.col_as_int(lc, "platenum"),
        # NB: the _query_lc table has no exp_local_id column, and
        # run_vanished_screen.process_source does not use it.
    })
    return df


def run_field(client, field):
    with open(os.path.join(DIMMING_DIR, field, "census.json")) as f:
        census = json.load(f)
    srcs = census["sources"]
    # nearest-neighbour distances over the full census (splitting check)
    keys = sorted(srcs)
    ras = np.array([srcs[k]["ra_deg"] for k in keys])
    decs = np.array([srcs[k]["dec_deg"] for k in keys])
    cosd = np.cos(np.radians(decs))
    nn = {}
    for i, k in enumerate(keys):
        d = np.hypot((ras - ras[i]) * cosd[i], decs - decs[i]) * 3600.0
        d[i] = np.inf
        j = int(np.argmin(d))
        nn[k] = (float(d[j]), keys[j])

    band = [srcs[k] for k in keys
            if srcs[k]["stdmag"] is not None
            and FETCH_LO <= srcs[k]["stdmag"] <= FETCH_HI]
    log(f"{field}: census {len(srcs)}, band {len(band)}")

    out_dir = os.path.join(RUN_DIR, field)
    os.makedirs(out_dir, exist_ok=True)
    stats_path = os.path.join(out_dir, "stats.jsonl")
    done = {}
    if os.path.exists(stats_path):
        with open(stats_path) as f:
            for line in f:
                line = line.strip()
                if line:
                    d = json.loads(line)
                    done[d["ref_text"]] = d
        log(f"{field}: resuming, {len(done)} done")

    out = open(stats_path, "a")
    for i, src in enumerate(band):
        rt = src["ref_text"]
        if rt in done:
            continue
        meta = {
            "local_id": i,
            "ref_number": src["ref_number"],
            "ra_deg": src["ra_deg"],
            "dec_deg": src["dec_deg"],
            "stdmag": src["stdmag"],
            "color": src["color"],
            "pm_mas_yr": None,
            "nn_arcsec": nn[rt][0],
            "nn_ref_text": nn[rt][1],
        }
        try:
            df = fetch_df(client, src)
            rec = V.process_source(rt, meta, df)
        except Exception as e:  # noqa: BLE001
            rec = dict(meta, ref_text=rt, status="error", error=repr(e))
        out.write(json.dumps(rec) + "\n")
        out.flush()
        done[rt] = rec
        if (i + 1) % 50 == 0:
            log(f"{field}: {len(done)}/{len(band)}")
    out.close()
    log(f"{field}: done, {len(done)} sources")
    return list(done.values())


def main():
    fields = sys.argv[1:]
    if not fields:
        print("usage: run_vanished_dimming.py FIELD [FIELD ...]")
        return 2
    client = ApiClient()
    summary = {}
    for field in fields:
        recs = run_field(client, field)
        counts = {}
        for r in recs:
            counts[r.get("status", "?")] = counts.get(r.get("status", "?"), 0) + 1
        summary[field] = {
            "n_sources": len(recs),
            "n_screenable_early": sum(1 for r in recs
                                      if r.get("screenable_early")),
            "total_rows": sum(r.get("n_rows", 0) for r in recs),
            "status_counts": counts,
            "candidates": [r["ref_text"] for r in recs
                           if str(r.get("status", "")).startswith("candidate")],
        }
        log(f"{field}: {json.dumps(summary[field])}")
    with open(os.path.join(RUN_DIR, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
