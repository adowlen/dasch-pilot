#!/usr/bin/env python3
"""LPV census slice: fetch + cuts + Step-2 statistics for one field.

Eligibility (decided from the refcat before any fetch, and recorded in
the run's meta file): APASS stdmag in [9.5, 15.5] AND (APASS color
>= 0.9 with |color| < 10, i.e. the red-giant band, OR color is a
sentinel/missing value so the source cannot be classified out). If a
field's eligible set exceeds CAP, the brightest CAP by stdmag are
taken (brightest = most plate detections, typically) and the cap is
recorded. This is the candidate-menu's Candidate 5 target definition:
red sources, B ~10-15, in rich plane fields DASCH never censused.

Cuts and statistics are exactly the field screen's, by construction:
this script imports run_field_screen.process_source, so the cut order
(standard AFLAGS -> separation 15 arcsec -> SUSPECTED_DEFECT), the
detections-only per-cut accounting, and every statistic are identical.

Outputs per field (runs/2026-12-21-lpv-slice/):
    stats_<field>.jsonl        one JSON object per fetched source
    meta_<field>.json          field definition + eligibility accounting
    candidates/<field>_src_<lid>.npz   survivor arrays, n_det_post >= 50
    screen_<field>.log

Usage: run_lpv_screen.py FIELD
Run with the project venv.
"""

import json
import os
import sys
import time as time_mod
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-lpv-slice")
SESS_ROOT = os.path.join(RUN_DIR, "sessions")
CAND_DIR = os.path.join(RUN_DIR, "candidates")
os.makedirs(CAND_DIR, exist_ok=True)

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import run_field_screen as R  # noqa: E402
from daschlab import open_session  # noqa: E402

FIELDS = {
    "cyg": (305.0, 40.0),
    "cas": (20.0, 59.0),
    "per": (56.0, 49.0),
    "aql": (287.5, 6.0),
    "sct": (281.0, -8.0),
    "vul": (297.5, 24.5),
    "cep": (330.0, 58.0),
}
MAG_LO, MAG_HI = 9.5, 15.5
COLOR_MIN = 0.9
CAP = 800
MIN_SAVE = 50


def main():
    field = sys.argv[1]
    ra, dec = FIELDS[field]
    sess_dir = os.path.join(SESS_ROOT, field)
    stats_path = os.path.join(RUN_DIR, f"stats_{field}.jsonl")
    meta_path = os.path.join(RUN_DIR, f"meta_{field}.json")
    log_path = os.path.join(RUN_DIR, f"screen_{field}.log")

    def log(msg):
        line = f"[{time_mod.strftime('%H:%M:%S')}] {msg}"
        print(line, flush=True)
        with open(log_path, "a") as f:
            f.write(line + "\n")

    try:
        sess = open_session(sess_dir, interactive=False)
    except TypeError:
        sess = open_session(sess_dir)
    sess.select_target(ra_deg=ra, dec_deg=dec)
    sess.select_refcat("apass")
    rc = sess.refcat()

    sm = np.asarray(rc["stdmag"], dtype=float)
    col = np.asarray(rc["color"], dtype=float)
    color_ok = np.isfinite(col) & (np.abs(col) < 10.0)
    in_band = (sm >= MAG_LO) & (sm <= MAG_HI)
    eligible_mask = in_band & ((color_ok & (col >= COLOR_MIN)) | ~color_ok)
    elig_idx = np.where(eligible_mask)[0]
    capped = len(elig_idx) > CAP
    if capped:
        order = elig_idx[np.argsort(sm[elig_idx])]
        elig_idx = order[:CAP]
    meta = {
        "field": field, "ra_deg": ra, "dec_deg": dec,
        "refcat_sources": int(len(rc)),
        "n_magband": int(in_band.sum()),
        "n_eligible": int(eligible_mask.sum()),
        "n_fetched_target": int(len(elig_idx)),
        "capped": bool(capped), "cap": CAP,
        "eligibility": f"stdmag in [{MAG_LO}, {MAG_HI}] and (color >= {COLOR_MIN} "
                       "with |color| < 10, or color sentinel/missing)",
    }
    with open(meta_path, "w") as f:
        json.dump(meta, f, indent=2)
    log(f"field {field}: refcat {len(rc)}, eligible {meta['n_eligible']}, "
        f"fetch target {meta['n_fetched_target']} (capped={capped})")

    done = {}
    if os.path.exists(stats_path):
        with open(stats_path) as f:
            for line in f:
                if line.strip():
                    d = json.loads(line)
                    done[d["local_id"]] = d
        log(f"resuming: {len(done)} sources already processed")

    rows = [rc[int(i)] for i in elig_idx]
    out = open(stats_path, "a")
    n_new = 0
    for row in rows:
        lid = int(row["local_id"])
        if lid in done:
            continue
        t0 = time_mod.time()
        try:
            rec, arrays = R.process_source(sess, row)
        except Exception as e:  # noqa: BLE001
            rec = {"local_id": lid, "ref_text": str(row["ref_text"]),
                   "status": "error", "error": repr(e)}
            arrays = None
        rec["field"] = field
        rec["fetch_proc_s"] = round(time_mod.time() - t0, 2)
        out.write(json.dumps(rec) + "\n")
        out.flush()
        done[lid] = rec
        n_new += 1
        if arrays is not None and rec.get("n_det_post", 0) >= MIN_SAVE:
            np.savez_compressed(
                os.path.join(CAND_DIR, f"{field}_src_{lid:03d}.npz"), **arrays
            )
        if n_new % 25 == 0:
            log(f"processed {len(done)}/{len(rows)} eligible sources")
    out.close()
    log(f"done: {len(done)} sources total, {n_new} new this run")


if __name__ == "__main__":
    main()
