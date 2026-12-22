"""Generate a synthetic DASCH bulk-data fixture from the published format
specification (pkgw/dasch-bulk-data), with known planted values.

The real DASCH tiny sample dumps could not be downloaded in the build
environment (see README.md), so this fixture is the validation target:
every byte is written by code in this folder from the format definitions,
and test_roundtrip.py checks that dasch_bulk.py reads back exactly what
was planted. This validates internal consistency of the port, NOT
byte-level agreement with real DASCH files.

Fixture contents (in ./fixture/ by default):
  - apass_refcat_sample.jsonl.gz : 3 refcat rows, DynamoDB typed JSON
  - mags_payload.bin             : 5 MagRecords (3 for ref 1001, 2 for 1002)
  - lim_aws.idx                  : full-size sparse limiting-mag index
  - limiting.dat                 : 3 LimitsPlateRecords for one GSC bin
  - ground_truth.json            : the planted values, for the test
"""

from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import dasch_bulk as db


def _n(x) -> dict:
    return {"N": repr(x) if isinstance(x, float) else str(x)}


def refcat_line(entry: dict) -> str:
    item = {
        "gscBinIndex": _n(entry["gsc_bin_index"]),
        "refNumber": _n(entry["ref_number"]),
        "ra": _n(entry["ra"]),
        "dec": _n(entry["dec"]),
        "stdmag": _n(entry["stdmag"]),
        "color": _n(entry["color"]),
        "raPM": _n(entry.get("ra_pm", 0.0)),
        "decPM": _n(entry.get("dec_pm", 0.0)),
        "raSigmaPM": _n(entry.get("ra_sigma_pm", 0.0)),
        "decSigmaPM": _n(entry.get("dec_sigma_pm", 0.0)),
        "class": _n(entry.get("clazz", 0)),
        "vFlag": _n(entry.get("v_flag", 0)),
        "magFlag": _n(entry.get("mag_flag", 0)),
    }
    if "phot" in entry:
        item["phot"] = {"M": {
            "count": _n(entry["phot"]["count"]),
            "offset": _n(entry["phot"]["offset"]),
        }}
    return json.dumps(item)


def mag_record(ref_number: int, jd: float, mag: float, ra: float, dec: float,
               series_id: int, plate_number: int, solution_number: int,
               **overrides) -> dict:
    rec = {
        "marker": 0, "version": 1, "ref_number": ref_number,
        "x_image": 100.0, "y_image": 200.0, "mag_iso": mag + 0.3,
        "ra_deg": ra, "dec_deg": dec, "date_jd": jd,
        "flux_iso": 12345.0, "mag_aper": mag + 0.2, "mag_auto": mag + 0.1,
        "kron_radius": 2.5, "background": 100.0, "flux_max_adu": 5000.0,
        "theta_j2000": 0.5, "ellipticity": 0.1, "iso_area_sqdeg": 1e-6,
        "fwhm_pix": 3.0, "fwhm_deg": 0.001,
        "plate_center_dist_deg": 1.0, "blended_mag": mag + 0.05,
        "drad_rms2": 0.01, "ra_cat_corrected": ra, "dec_cat_corrected": dec,
        "magcal_iso": mag + 0.02, "magcal_iso_rms": 0.05,
        "magcal_local": mag + 0.01, "magcal_local_rms": 0.04,
        "limiting_mag_local": 16.0, "magcal_local_error": 0.03,
        "magcor_local": 0.0, "extinction": 0.1,
        "magcal_magdep": mag, "magcal_magdep_rms": 0.06,
        "pm_ra_masyr": 1.0, "pm_dec_masyr": -1.0, "time_accuracy_days": 0.5,
        "gsc_bin_index": 42, "plate_number": plate_number,
        "sextractor_number": 7, "version_id": 1,
        "aflags": 0, "a2flags": 0, "bflags": 0, "b2flags": 0,
        "iso_areas": [1, 2, 3, 4, 5, 6, 7, 8],
        "npoints_local": 50, "reject_flag": 0, "magdep_bin": 3,
        "pass_bits": 1, "local_bin_index": 9, "mask_index": 0,
        "series_id": series_id, "exposure_number": 1,
        "solution_number": solution_number, "spatial_bin": 2,
        "catalog_number": 1,
    }
    rec.update(overrides)
    return rec


def main(out_dir: str = "fixture") -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    binning = db.GscBinning.level2()

    src_a = {"gsc_bin_index": 12345, "ref_number": 1001, "ra": 150.0,
             "dec": 20.0, "stdmag": 12.5, "color": 0.8,
             "phot": {"count": 3, "offset": 0}}
    src_b = {"gsc_bin_index": 12346, "ref_number": 1002, "ra": 150.01,
             "dec": 20.01, "stdmag": 14.2, "color": 1.1,
             "phot": {"count": 2, "offset": 3 * db.MAG_RECORD_SIZE}}
    src_c = {"gsc_bin_index": 12347, "ref_number": 1003, "ra": 151.0,
             "dec": 21.0, "stdmag": 15.0, "color": 0.5}  # no phot record

    with gzip.open(out / "apass_refcat_sample.jsonl.gz", "wt") as fh:
        for s in (src_a, src_b, src_c):
            fh.write(refcat_line(s) + "\n")

    dets_a = [
        mag_record(1001, 2412345.5, 12.34, 150.0, 20.0, 3, 111, 1),
        mag_record(1001, 2423456.5, 12.87, 150.0, 20.0, 3, 222, 1),
        mag_record(1001, 2434567.5, 11.98, 150.0, 20.0, 5, 333, 2),
    ]
    dets_b = [
        mag_record(1002, 2415000.5, 14.10, 150.01, 20.01, 3, 444, 1),
        mag_record(1002, 2425000.5, 14.55, 150.01, 20.01, 3, 555, 1),
    ]
    with open(out / "mags_payload.bin", "wb") as fh:
        for rec in dets_a + dets_b:
            fh.write(db.pack_mag_record(rec))

    # Limiting-mag data for the level-2 GSC bin containing source A (and B).
    gsc2 = binning.bin_for(src_a["ra"], src_a["dec"])
    assert binning.bin_for(src_b["ra"], src_b["dec"]) == gsc2
    lim_records = [
        # Same key as A's first detection -> must NOT become an upper limit.
        {"rec_type": 1, "rec_version": 1, "limiting_mag_local": 15.5,
         "geo_jd": 2412345.5, "series_id": 3, "plate_number": 111,
         "mosaic_number": 1, "solution_number": 1, "version": 1},
        # Same key as A's second detection -> also suppressed.
        {"rec_type": 1, "rec_version": 1, "limiting_mag_local": 15.9,
         "geo_jd": 2423456.5, "series_id": 3, "plate_number": 222,
         "mosaic_number": 1, "solution_number": 1, "version": 1},
        # A plate with no detection for either source -> upper limit.
        {"rec_type": 1, "rec_version": 1, "limiting_mag_local": 16.25,
         "geo_jd": 2440000.5, "series_id": 7, "plate_number": 999,
         "mosaic_number": 2, "solution_number": 1, "version": 1},
    ]
    lim_payload = b"".join(db.pack_limit_plate_record(r) for r in lim_records)
    with open(out / "limiting.dat", "wb") as fh:
        fh.write(lim_payload)
    # Sparse index at full real-world size (164,828 bins * 16 B).
    with open(out / "lim_aws.idx", "wb") as fh:
        fh.truncate(binning.total_bins * db.LIMIT_INDEX_SIZE)
        fh.seek(gsc2 * db.LIMIT_INDEX_SIZE)
        fh.write(db._LIMIT_INDEX_STRUCT.pack(0, len(lim_payload)))

    truth = {
        "gsc2_bin": gsc2,
        "sources": {
            "1001": {"ra": 150.0, "dec": 20.0, "phot_count": 3,
                     "phot_offset": 0,
                     "detections": [
                         {"jd": d["date_jd"], "magcal_magdep": d["magcal_magdep"],
                          "series_id": d["series_id"],
                          "plate_number": d["plate_number"],
                          "solution_number": d["solution_number"]}
                         for d in dets_a],
                     "upper_limits": [
                         {"jd": 2440000.5, "lim_mag": 16.25, "series_id": 7,
                          "plate_number": 999, "solution_number": 1}]},
            "1002": {"ra": 150.01, "dec": 20.01, "phot_count": 2,
                     "phot_offset": 3 * db.MAG_RECORD_SIZE,
                     "detections": [
                         {"jd": d["date_jd"], "magcal_magdep": d["magcal_magdep"],
                          "series_id": d["series_id"],
                          "plate_number": d["plate_number"],
                          "solution_number": d["solution_number"]}
                         for d in dets_b],
                     # 1002 shares a limiting-mag bin with 1001 but was
                     # not detected on plates 111/222, so those plates'
                     # limits are upper limits for 1002 (correct DASCH
                     # semantics, per extract_lightcurve.rs).
                     "upper_limits": [
                         {"jd": 2412345.5, "lim_mag": 15.5, "series_id": 3,
                          "plate_number": 111, "solution_number": 1},
                         {"jd": 2423456.5, "lim_mag": 15.9, "series_id": 3,
                          "plate_number": 222, "solution_number": 1},
                         {"jd": 2440000.5, "lim_mag": 16.25, "series_id": 7,
                          "plate_number": 999, "solution_number": 1}]},
            "1003": {"ra": 151.0, "dec": 21.0, "phot_count": None,
                     "phot_offset": None, "detections": [],
                     "upper_limits": []},
        },
    }
    with open(out / "ground_truth.json", "w") as fh:
        json.dump(truth, fh, indent=2)
    print(f"fixture written to {out} (gsc2 bin {gsc2})")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "fixture")
