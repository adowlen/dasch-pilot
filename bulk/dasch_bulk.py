"""DASCH DR7 bulk-data reader (APASS photometry), ported from the format
specification embodied in pkgw/dasch-bulk-data (Rust, MIT license).

This is an independent Python implementation written from the published
format definitions:

  - src/phot_data.rs        -> MagRecord / LimitsPlateRecord / LimitsIndexRecord
  - src/refcat_dump.rs      -> refcat dump record schema
  - src/gscbin.rs           -> GSC binning used by the limiting-mag files
  - examples/extract_lightcurve.rs -> the extraction algorithm

Binary layout assumptions (from the Rust sample code):
  - Records are packed: fields serialized in declaration order with no
    alignment padding (binary-serde style).
  - Byte order is little-endian (the Rust example deserializes with
    Endianness::Little).
  - MagRecord is 336 bytes; LimitsPlateRecord is 48 bytes;
    LimitsIndexRecord is 16 bytes. These sizes are asserted at import.

STATUS: validated against a synthetic fixture generated from this same
spec (see make_fixture.py / test_roundtrip.py). NOT yet validated against
real DASCH sample data; see README.md for the gap list.
"""

from __future__ import annotations

import csv
import gzip
import json
import math
import struct
import sys
from dataclasses import dataclass, field
from pathlib import Path

# --------------------------------------------------------------------------
# Photometry payload records ("magfiles")
# --------------------------------------------------------------------------

# (name, struct format char(s)) in on-disk order, from phot_data.rs.
_MAG_FIELDS: list[tuple[str, str]] = [
    ("marker", "I"),
    ("version", "I"),
    ("ref_number", "Q"),
    ("x_image", "d"),
    ("y_image", "d"),
    ("mag_iso", "d"),
    ("ra_deg", "d"),
    ("dec_deg", "d"),
    ("date_jd", "d"),
    ("flux_iso", "d"),
    ("mag_aper", "d"),
    ("mag_auto", "d"),
    ("kron_radius", "d"),
    ("background", "d"),
    ("flux_max_adu", "d"),
    ("theta_j2000", "d"),
    ("ellipticity", "d"),
    ("iso_area_sqdeg", "d"),
    ("fwhm_pix", "d"),
    ("fwhm_deg", "d"),
    ("plate_center_dist_deg", "d"),
    ("blended_mag", "d"),
    ("drad_rms2", "d"),
    ("ra_cat_corrected", "d"),
    ("dec_cat_corrected", "d"),
    ("magcal_iso", "f"),
    ("magcal_iso_rms", "f"),
    ("magcal_local", "f"),
    ("magcal_local_rms", "f"),
    ("limiting_mag_local", "f"),
    ("magcal_local_error", "f"),
    ("magcor_local", "f"),
    ("extinction", "f"),
    ("magcal_magdep", "f"),
    ("magcal_magdep_rms", "f"),
    ("pm_ra_masyr", "f"),
    ("pm_dec_masyr", "f"),
    ("time_accuracy_days", "f"),
    ("gsc_bin_index", "I"),
    ("plate_number", "I"),
    ("sextractor_number", "I"),
    ("version_id", "I"),
    ("aflags", "I"),
    ("a2flags", "I"),
    ("bflags", "I"),
    ("b2flags", "I"),
    ("iso_areas", "8I"),
    ("npoints_local", "I"),
    ("reject_flag", "I"),
    ("magdep_bin", "i"),
    ("pass_bits", "H"),
    ("local_bin_index", "H"),
    ("mask_index", "H"),
    ("series_id", "B"),
    ("exposure_number", "b"),
    ("solution_number", "B"),
    ("spatial_bin", "B"),
    ("catalog_number", "B"),
    ("padding", "5s"),
]

_MAG_STRUCT = struct.Struct("<" + "".join(fmt for _, fmt in _MAG_FIELDS))
MAG_RECORD_SIZE = _MAG_STRUCT.size
assert MAG_RECORD_SIZE == 336, MAG_RECORD_SIZE


def parse_mag_record(buf: bytes, offset: int = 0) -> dict:
    """Parse one MagRecord from buf at offset. Returns a dict of fields."""
    vals = _MAG_STRUCT.unpack_from(buf, offset)
    rec = {}
    i = 0
    for name, fmt in _MAG_FIELDS:
        if fmt == "8I":  # iso_areas: struct yields 8 separate values
            rec[name] = list(vals[i:i + 8])
            i += 8
        else:
            rec[name] = vals[i]
            i += 1
    del rec["padding"]
    return rec


def pack_mag_record(rec: dict) -> bytes:
    """Inverse of parse_mag_record (used by the fixture generator/tests)."""
    flat: list = []
    for name, _fmt in _MAG_FIELDS:
        if name == "padding":
            flat.append(b"\x00" * 5)
        elif name == "iso_areas":
            flat.extend(rec.get(name, [0] * 8))
        else:
            flat.append(rec[name])
    return _MAG_STRUCT.pack(*flat)


# --------------------------------------------------------------------------
# Limiting-magnitude files
# --------------------------------------------------------------------------

_LIMIT_PLATE_STRUCT = struct.Struct("<II d d I I I I I I".replace(" ", ""))
# rec_type u32, rec_version u32, limiting_mag_local f64, geo_jd f64,
# series_id u32, plate_number u32, mosaic_number u32, solution_number u32,
# version u32, _unused u32
LIMIT_PLATE_SIZE = _LIMIT_PLATE_STRUCT.size
assert LIMIT_PLATE_SIZE == 48, LIMIT_PLATE_SIZE

_LIMIT_INDEX_STRUCT = struct.Struct("<QQ")
LIMIT_INDEX_SIZE = _LIMIT_INDEX_STRUCT.size
assert LIMIT_INDEX_SIZE == 16, LIMIT_INDEX_SIZE


def parse_limit_plate_record(buf: bytes, offset: int = 0) -> dict:
    (rec_type, rec_version, lim_mag, geo_jd, series_id, plate_number,
     mosaic_number, solution_number, version, _unused) = \
        _LIMIT_PLATE_STRUCT.unpack_from(buf, offset)
    return {
        "rec_type": rec_type,
        "rec_version": rec_version,
        "limiting_mag_local": lim_mag,
        "geo_jd": geo_jd,
        "series_id": series_id,
        "plate_number": plate_number,
        "mosaic_number": mosaic_number,
        "solution_number": solution_number,
        "version": version,
    }


def pack_limit_plate_record(rec: dict) -> bytes:
    return _LIMIT_PLATE_STRUCT.pack(
        rec.get("rec_type", 0), rec.get("rec_version", 0),
        rec["limiting_mag_local"], rec["geo_jd"], rec["series_id"],
        rec["plate_number"], rec.get("mosaic_number", 0),
        rec["solution_number"], rec.get("version", 0), 0)


# --------------------------------------------------------------------------
# GSC binning (port of gscbin.rs)
# --------------------------------------------------------------------------

class GscBinning:
    """Equal-declination-band binning with RA bins scaled by cos(dec)."""

    def __init__(self, bin_size: float, dec_bins: int, total_gsc_bins: int):
        self.bin_size = bin_size
        self.dec_bins = dec_bins
        self._start: list[int] = []
        self._num: list[int] = []
        ra_sum = 0
        for i_bin in range(dec_bins):
            declination = i_bin * bin_size - 90.0
            num_ra = int(360.0 / bin_size *
                         math.cos(math.radians(declination + bin_size / 2.0)))
            self._start.append(ra_sum)
            self._num.append(num_ra)
            ra_sum += num_ra
        if ra_sum != total_gsc_bins:
            raise ValueError(
                f"GSC binning consistency error: {ra_sum} != {total_gsc_bins}")
        self.total_bins = ra_sum

    @classmethod
    def level2(cls) -> "GscBinning":
        """0.5-degree dec bins; used for the limiting-magnitude files."""
        return cls(0.5, 360, 164_828)

    @classmethod
    def level1(cls) -> "GscBinning":
        return cls(1.0, 180, 41_164)

    @classmethod
    def level64(cls) -> "GscBinning":
        return cls(0.015625, 11520, 168_966_386)

    def get_dec_bin(self, dec: float) -> int:
        if dec < -90.0 or dec > 90.0:
            raise ValueError(f"illegal declination {dec}")
        b = int((dec + 90.0) / self.bin_size)
        if b == self.dec_bins:
            b -= 1
        return b

    def get_total_bin(self, dec_bin: int, ra_deg: float) -> int:
        ra = ra_deg
        while ra < 0.0:
            ra += 360.0
        while ra > 360.0:
            ra -= 360.0
        num = self._num[dec_bin]
        delta = int(ra * num / 360.0)
        if delta >= num:
            delta = num - 1
        return self._start[dec_bin] + delta

    def bin_for(self, ra_deg: float, dec_deg: float) -> int:
        return self.get_total_bin(self.get_dec_bin(dec_deg), ra_deg)


# --------------------------------------------------------------------------
# Reference catalog dumps (gzipped JSONL, DynamoDB typed JSON)
# --------------------------------------------------------------------------

def dynamodb_decode(node):
    """Decode one DynamoDB typed-JSON value into plain Python data.

    Handles S, N, B (base64 -> bytes), BOOL, NULL, M, L, SS, NS, BS.
    Plain (already-decoded) values pass through unchanged.
    """
    import base64

    if not isinstance(node, dict):
        return node
    if len(node) != 1:
        return {k: dynamodb_decode(v) for k, v in node.items()}
    (kind, val), = node.items()
    if kind == "S":
        return val
    if kind == "N":
        try:
            return int(val)
        except ValueError:
            return float(val)
    if kind == "B":
        return base64.b64decode(val)
    if kind == "BOOL":
        return bool(val)
    if kind == "NULL":
        return None
    if kind == "M":
        return {k: dynamodb_decode(v) for k, v in val.items()}
    if kind == "L":
        return [dynamodb_decode(v) for v in val]
    if kind == "SS":
        return list(val)
    if kind == "NS":
        return [dynamodb_decode({"N": v}) for v in val]
    if kind == "BS":
        return [base64.b64decode(v) for v in val]
    # Not a typed wrapper: treat as a plain map.
    return {k: dynamodb_decode(v) for k, v in node.items()}


@dataclass
class RefcatEntry:
    gsc_bin_index: int
    ref_number: int
    ra: float
    dec: float
    stdmag: float
    color: float
    ra_pm: float = 0.0
    dec_pm: float = 0.0
    ra_sigma_pm: float = 0.0
    dec_sigma_pm: float = 0.0
    clazz: int = 0
    v_flag: int = 0
    mag_flag: int = 0
    phot_count: int | None = None   # from the optional `phot` sub-record
    phot_offset: int | None = None  # byte offset into the payload file

    @property
    def has_phot(self) -> bool:
        return self.phot_count is not None and self.phot_offset is not None


def _entry_from_decoded(d: dict) -> RefcatEntry:
    phot = d.get("phot") or {}
    return RefcatEntry(
        gsc_bin_index=int(d["gscBinIndex"]),
        ref_number=int(d["refNumber"]),
        ra=float(d["ra"]),
        dec=float(d["dec"]),
        stdmag=float(d["stdmag"]),
        color=float(d["color"]),
        ra_pm=float(d.get("raPM", 0.0)),
        dec_pm=float(d.get("decPM", 0.0)),
        ra_sigma_pm=float(d.get("raSigmaPM", 0.0)),
        dec_sigma_pm=float(d.get("decSigmaPM", 0.0)),
        clazz=int(d.get("class", 0)),
        v_flag=int(d.get("vFlag", 0)),
        mag_flag=int(d.get("magFlag", 0)),
        phot_count=(int(phot["count"]) if "count" in phot else None),
        phot_offset=(int(phot["offset"]) if "offset" in phot else None),
    )


def iter_refcat(path: str | Path):
    """Yield RefcatEntry objects from a refcat dump (.jsonl or .jsonl.gz).

    Accepts both DynamoDB typed JSON lines and plain-JSON lines (the tiny
    public samples are typed; plain JSON is accepted for local fixtures).
    A top-level {"Item": {...}} wrapper, if present, is unwrapped.
    """
    path = Path(path)
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            raw = json.loads(line)
            decoded = dynamodb_decode(raw)
            if isinstance(decoded, dict) and "Item" in decoded and \
                    isinstance(decoded["Item"], dict):
                decoded = decoded["Item"]
            yield _entry_from_decoded(decoded)


def load_refcat_index(path: str | Path) -> dict[int, RefcatEntry]:
    """Load a whole refcat dump into a {ref_number: RefcatEntry} dict.

    Only sensible for samples/slices; the full APASS dump has 287.9M rows
    and must be streamed/filtered, not loaded (see README.md).
    """
    return {e.ref_number: e for e in iter_refcat(path)}


# --------------------------------------------------------------------------
# Light-curve extraction (port of extract_lightcurve.rs)
# --------------------------------------------------------------------------

@dataclass
class LightcurvePoint:
    jd: float
    kind: str                      # "det" or "lim"
    magcal_magdep: float | None = None
    ra_deg: float | None = None
    dec_deg: float | None = None
    lim_mag: float | None = None
    series_id: int = -1
    plate_number: int = -1
    solution_number: int = -1
    record: dict | None = field(default=None, repr=False)


def read_detections(payload_path: str | Path, offset: int, count: int,
                    ref_number: int) -> list[dict]:
    """Read `count` MagRecords at byte `offset` in a mags payload file."""
    recs = []
    with open(payload_path, "rb") as fh:
        fh.seek(offset)
        buf = fh.read(MAG_RECORD_SIZE * count)
    if len(buf) != MAG_RECORD_SIZE * count:
        raise IOError(
            f"short read in {payload_path}: wanted {MAG_RECORD_SIZE * count} "
            f"bytes at offset {offset}, got {len(buf)}")
    for i in range(count):
        rec = parse_mag_record(buf, i * MAG_RECORD_SIZE)
        if rec["ref_number"] != ref_number:
            raise ValueError(
                f"file consistency failure: record {i} has ref_number "
                f"{rec['ref_number']}, expected {ref_number}")
        recs.append(rec)
    return recs


def read_limits_for_source(lim_index_path: str | Path,
                           lim_data_path: str | Path,
                           ra_deg: float, dec_deg: float) -> list[dict]:
    """All limiting-mag plate records in the source's level-2 GSC bin."""
    binning = GscBinning.level2()
    gsc2 = binning.bin_for(ra_deg, dec_deg)
    with open(lim_index_path, "rb") as fh:
        fh.seek(gsc2 * LIMIT_INDEX_SIZE)
        raw = fh.read(LIMIT_INDEX_SIZE)
    if len(raw) != LIMIT_INDEX_SIZE:
        raise IOError(f"limiting-mag index too short for bin {gsc2}")
    byte_offset, byte_length = _LIMIT_INDEX_STRUCT.unpack(raw)
    n = byte_length // LIMIT_PLATE_SIZE
    out = []
    with open(lim_data_path, "rb") as fh:
        fh.seek(byte_offset)
        buf = fh.read(byte_length)
    for i in range(n):
        out.append(parse_limit_plate_record(buf, i * LIMIT_PLATE_SIZE))
    return out


def extract_lightcurve(entry: RefcatEntry,
                       payload_path: str | Path | None,
                       lim_index_path: str | Path | None = None,
                       lim_data_path: str | Path | None = None,
                       include_full_records: bool = False,
                       ) -> list[LightcurvePoint]:
    """Merged, JD-sorted light curve (detections + upper limits).

    Mirrors extract_lightcurve.rs: detections are keyed by
    (series_id, plate_number, solution_number); a limiting-mag record for
    the same key becomes an upper-limit point only if there is no
    detection on that plate/solution.
    """
    points: dict[tuple[int, int, int], LightcurvePoint] = {}

    if entry.has_phot:
        if payload_path is None:
            raise ValueError("entry has phot data but no payload_path given")
        for rec in read_detections(payload_path, entry.phot_offset,
                                   entry.phot_count, entry.ref_number):
            key = (rec["series_id"], rec["plate_number"],
                   rec["solution_number"])
            points[key] = LightcurvePoint(
                jd=rec["date_jd"], kind="det",
                magcal_magdep=rec["magcal_magdep"],
                ra_deg=rec["ra_deg"], dec_deg=rec["dec_deg"],
                series_id=rec["series_id"],
                plate_number=rec["plate_number"],
                solution_number=rec["solution_number"],
                record=rec if include_full_records else None)

    if lim_index_path is not None and lim_data_path is not None:
        for lim in read_limits_for_source(lim_index_path, lim_data_path,
                                          entry.ra, entry.dec):
            key = (lim["series_id"], lim["plate_number"],
                   lim["solution_number"])
            if key not in points:
                points[key] = LightcurvePoint(
                    jd=lim["geo_jd"], kind="lim",
                    lim_mag=lim["limiting_mag_local"],
                    series_id=lim["series_id"],
                    plate_number=lim["plate_number"],
                    solution_number=lim["solution_number"])

    return sorted(points.values(), key=lambda p: p.jd)


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------

_CSV_COLUMNS = ["ref_number", "jd", "kind", "magcal_magdep", "lim_mag",
                "ra_deg", "dec_deg", "series_id", "plate_number",
                "solution_number"]


def write_csv(points_by_ref: dict[int, list[LightcurvePoint]],
              out_path: str | Path) -> None:
    with open(out_path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(_CSV_COLUMNS)
        for ref, points in points_by_ref.items():
            for p in points:
                w.writerow([ref, f"{p.jd:.7f}", p.kind,
                            "" if p.magcal_magdep is None else
                            f"{p.magcal_magdep:.4f}",
                            "" if p.lim_mag is None else f"{p.lim_mag:.4f}",
                            "" if p.ra_deg is None else f"{p.ra_deg:.7f}",
                            "" if p.dec_deg is None else f"{p.dec_deg:.7f}",
                            p.series_id, p.plate_number, p.solution_number])


def write_parquet(points_by_ref: dict[int, list[LightcurvePoint]],
                  out_path: str | Path) -> None:
    import pyarrow as pa
    import pyarrow.parquet as pq

    cols = {c: [] for c in _CSV_COLUMNS}
    for ref, points in points_by_ref.items():
        for p in points:
            cols["ref_number"].append(ref)
            cols["jd"].append(p.jd)
            cols["kind"].append(p.kind)
            cols["magcal_magdep"].append(p.magcal_magdep)
            cols["lim_mag"].append(p.lim_mag)
            cols["ra_deg"].append(p.ra_deg)
            cols["dec_deg"].append(p.dec_deg)
            cols["series_id"].append(p.series_id)
            cols["plate_number"].append(p.plate_number)
            cols["solution_number"].append(p.solution_number)
    table = pa.table({
        "ref_number": pa.array(cols["ref_number"], type=pa.int64()),
        "jd": pa.array(cols["jd"], type=pa.float64()),
        "kind": pa.array(cols["kind"], type=pa.string()),
        "magcal_magdep": pa.array(cols["magcal_magdep"], type=pa.float64()),
        "lim_mag": pa.array(cols["lim_mag"], type=pa.float64()),
        "ra_deg": pa.array(cols["ra_deg"], type=pa.float64()),
        "dec_deg": pa.array(cols["dec_deg"], type=pa.float64()),
        "series_id": pa.array(cols["series_id"], type=pa.int64()),
        "plate_number": pa.array(cols["plate_number"], type=pa.int64()),
        "solution_number": pa.array(cols["solution_number"],
                                   type=pa.int64()),
    })
    pq.write_table(table, out_path)


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    import argparse

    ap = argparse.ArgumentParser(
        description="Extract DASCH DR7 bulk light curves by ref_number.")
    ap.add_argument("--refcat", required=True,
                    help="refcat dump (.jsonl or .jsonl.gz)")
    ap.add_argument("--payload", required=True,
                    help="mags payload file the refcat offsets point into")
    ap.add_argument("--lim-index", help="limiting-mag index file (optional)")
    ap.add_argument("--lim-data", help="limiting-mag data file (optional)")
    ap.add_argument("--ref", type=int, action="append", required=True,
                    dest="refs", help="ref_number to extract (repeatable)")
    ap.add_argument("--out", required=True, help="output file (.csv or "
                                                   ".parquet)")
    args = ap.parse_args(argv)

    index = load_refcat_index(args.refcat)
    out: dict[int, list[LightcurvePoint]] = {}
    for ref in args.refs:
        if ref not in index:
            print(f"ref {ref}: not in refcat", file=sys.stderr)
            continue
        pts = extract_lightcurve(index[ref], args.payload,
                                 args.lim_index, args.lim_data)
        out[ref] = pts
        ndet = sum(1 for p in pts if p.kind == "det")
        nlim = sum(1 for p in pts if p.kind == "lim")
        print(f"ref {ref}: {ndet} detections, {nlim} upper limits")

    if args.out.endswith(".parquet"):
        write_parquet(out, args.out)
    else:
        write_csv(out, args.out)
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
