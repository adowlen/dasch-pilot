"""Round-trip test for dasch_bulk.py against the synthetic fixture.

Regenerates the fixture from the format spec (make_fixture.py), then
checks that the converter reads back exactly what was planted:
refcat parsing (DynamoDB typed JSON), MagRecord extraction by
refcat offset/count, limiting-mag merge semantics (a limit record whose
plate key matches a detection is suppressed), and CSV + Parquet output.

Prints a light-curve summary for fixture source 1001.

NOTE: the fixture is synthetic (generated from the published spec by
code in this folder), so this test proves the port is internally
consistent. It does not prove byte-level agreement with real DASCH
files; see README.md.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import dasch_bulk as db
import make_fixture

FIX = HERE / "fixture"
FAILURES: list[str] = []


def check(cond: bool, msg: str) -> None:
    print(("PASS  " if cond else "FAIL  ") + msg)
    if not cond:
        FAILURES.append(msg)


def close(a: float, b: float, tol: float = 1e-4) -> bool:
    return abs(a - b) <= tol


def main() -> int:
    make_fixture.main(str(FIX))
    truth = json.loads((FIX / "ground_truth.json").read_text())

    # --- GSC binning self-consistency (totals are from gscbin.rs) ---
    check(db.GscBinning.level2().total_bins == 164_828,
          "GSC level-2 binning totals 164,828 bins")
    check(db.GscBinning.level1().total_bins == 41_164,
          "GSC level-1 binning totals 41,164 bins")

    # --- Refcat parsing ---
    index = db.load_refcat_index(FIX / "apass_refcat_sample.jsonl.gz")
    check(sorted(index) == [1001, 1002, 1003], "refcat yields 3 sources")
    for ref_s, t in truth["sources"].items():
        e = index[int(ref_s)]
        check(close(e.ra, t["ra"]) and close(e.dec, t["dec"]),
              f"ref {ref_s}: position round-trips")
        check(e.phot_count == t["phot_count"] and
              e.phot_offset == t["phot_offset"],
              f"ref {ref_s}: phot count/offset round-trip "
              f"({e.phot_count}, {e.phot_offset})")

    # --- Extraction, incl. limiting-mag merge ---
    results: dict[int, list[db.LightcurvePoint]] = {}
    for ref_s, t in truth["sources"].items():
        ref = int(ref_s)
        pts = db.extract_lightcurve(
            index[ref], FIX / "mags_payload.bin",
            FIX / "lim_aws.idx", FIX / "limiting.dat")
        results[ref] = pts
        dets = [p for p in pts if p.kind == "det"]
        lims = [p for p in pts if p.kind == "lim"]
        check(len(dets) == len(t["detections"]),
              f"ref {ref_s}: {len(dets)} detections "
              f"(expected {len(t['detections'])})")
        check(len(lims) == len(t["upper_limits"]),
              f"ref {ref_s}: {len(lims)} upper limits "
              f"(expected {len(t['upper_limits'])})")
        for got, want in zip(dets, t["detections"]):
            check(close(got.jd, want["jd"]) and
                  close(got.magcal_magdep, want["magcal_magdep"], 1e-3) and
                  got.plate_number == want["plate_number"] and
                  got.series_id == want["series_id"] and
                  got.solution_number == want["solution_number"],
                  f"ref {ref_s}: detection jd={want['jd']} values match")
        for got, want in zip(lims, t["upper_limits"]):
            check(close(got.jd, want["jd"]) and
                  close(got.lim_mag, want["lim_mag"], 1e-3),
                  f"ref {ref_s}: upper limit jd={want['jd']} values match")
        check([p.jd for p in pts] == sorted(p.jd for p in pts),
              f"ref {ref_s}: light curve is JD-sorted")

    # --- Full-record field spot check (binary layout depth) ---
    recs = db.read_detections(FIX / "mags_payload.bin", 0, 1, 1001)
    r0 = recs[0]
    check(r0["iso_areas"] == [1, 2, 3, 4, 5, 6, 7, 8] and
          r0["magdep_bin"] == 3 and r0["exposure_number"] == 1 and
          close(r0["magcal_magdep"], 12.34, 1e-3),
          "MagRecord deep fields (iso_areas/magdep_bin/exposure) parse")

    # --- CLI + CSV/Parquet output ---
    out_csv = FIX / "extracted.csv"
    out_pq = FIX / "extracted.parquet"
    for out in (out_csv, out_pq):
        proc = subprocess.run(
            [sys.executable, str(HERE / "dasch_bulk.py"),
             "--refcat", str(FIX / "apass_refcat_sample.jsonl.gz"),
             "--payload", str(FIX / "mags_payload.bin"),
             "--lim-index", str(FIX / "lim_aws.idx"),
             "--lim-data", str(FIX / "limiting.dat"),
             "--ref", "1001", "--ref", "1002", "--ref", "1003",
             "--out", str(out)],
            capture_output=True, text=True)
        check(proc.returncode == 0 and out.exists(),
              f"CLI writes {out.name} (rc={proc.returncode})")
    import pyarrow.parquet as pq
    n_pq = pq.read_table(out_pq).num_rows
    n_csv = sum(1 for _ in open(out_csv)) - 1
    check(n_pq == n_csv == 9,
          f"CSV and Parquet agree: {n_csv} rows (expected 9: source 1001 "
          f"3 det + 1 lim, source 1002 2 det + 3 lim, source 1003 none)")

    # --- Light-curve summary for source 1001 ---
    pts = results[1001]
    print("\nLight curve summary, fixture source 1001 "
          f"({len(pts)} points):")
    for p in pts:
        if p.kind == "det":
            print(f"  JD {p.jd:.1f}  det  magcal_magdep="
                  f"{p.magcal_magdep:.2f}  series={p.series_id} "
                  f"plate={p.plate_number} sol={p.solution_number}")
        else:
            print(f"  JD {p.jd:.1f}  lim  lim_mag={p.lim_mag:.2f}  "
                  f"series={p.series_id} plate={p.plate_number} "
                  f"sol={p.solution_number}")
    dets = [p.magcal_magdep for p in pts if p.kind == "det"]
    if dets:
        print(f"  detections: n={len(dets)} mag range "
              f"{min(dets):.2f}..{max(dets):.2f}")

    print(f"\n{'ALL CHECKS PASSED' if not FAILURES else 'FAILURES: ' + str(FAILURES)}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
