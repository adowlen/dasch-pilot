#!/usr/bin/env python3
"""Off-plane dimming-search slice (candidate 1, first slice).

Replicates Liu 2026's experiment (arXiv:2612.10405: |b| < 10 deg,
B 10-13.5, 12-20 yr dimmings) in the gap he left: |b| > 20 deg.
Screens every eligible source (APASS stdmag 10-14, >= 100 surviving
detections, >= 50 yr span) for completed, sustained dimmings: a
sliding-window median >= 1.0 mag fainter than the out-of-window
baseline, lasting >= 5 yr, corroborated across >= 2 plate series, on
plates deep enough to detect the star at its dimmed level
(limiting-mag check). Windows used: durations 5, 8, 12, 16, 20 yr,
stepped 0.5 yr. (Liu's window was 12-20 yr; the slice widens to
>= 5 yr and records the windows used - see the run report.)

Fields are daschlab refcat patches (850 arcsec radius, the API's
session default) tiled 3x3 per field at 1600 arcsec spacing, fetched
through the DASCH API directly (daschlab's _query_refcat/_query_lc).
Only sources with stdmag in the fetch band 9.9-14.1 are fetched;
eligibility (10-14) is applied at the screen stage. The RY Cnc / M44
field (b = +32.6 deg, the pilot's verified field) is a single patch.

Cuts, in the pilot's order, counted on detections only (the dry-run
accounting): DASCH standard AFLAGS (bits 7/12/13/14/16, 1-based),
separation > 15 arcsec, SUSPECTED_DEFECT. The primary detector runs
on non-meteor-series points (pilot-design cut 3: meteor plates
manufacture false long-term behavior). Row-level rules applied at
fetch time, before any accounting: C14 (solution number 0 only, no
blind plates) and C15 (plate color term between -0.6 and 0.6; a plate
with no known term fails, tallied separately as rej_c15_nocolor).

Outputs per field under runs/2026-12-21-dimming-slice/<field>/:
    stats.jsonl    one JSON record per fetched source
    census.json    field census (patch counts, unique sources, band)
    arrays/        survivor arrays (.npz) per screened source,
                   including limiting-mag arrays for the depth check
    screen.log

Usage:
    run_dimming_screen.py FIELD [FIELD ...]
Fields: rycnc, virgo, coma, leo, sgp. Resumable per field: sources
already in stats.jsonl are skipped.
"""

import csv
import json
import os
import sys
import threading
import time as time_mod
import warnings
from concurrent.futures import ThreadPoolExecutor

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.environ.get(
    "DASCH_RUN_DIR",
    os.path.join(PROJECT, "runs", "2026-12-21-dimming-slice"))
os.makedirs(RUN_DIR, exist_ok=True)

import numpy as np  # noqa: E402

sys.path.insert(0, os.path.join(PROJECT, "code"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_field_screen as R  # noqa: E402  (cut constants + col helpers)
import dasch_fetch  # noqa: E402  (API key loading, request counting, backoff)
import plate_colors  # noqa: E402  (rule C15, in force 2026-12-23)


def _load_blind_plates():
    """C14 (Claude's blind-plate census, in force 2026-12-23): plates that
    list no stars where at least 5 were expected, keyed by field.
    data/blind_plates.csv comes from runs/2026-12-23-blind-plates/."""
    path = os.path.join(PROJECT, "data", "blind_plates.csv")
    out = {}
    try:
        with open(path, newline="") as f:
            for row in csv.DictReader(f):
                out.setdefault(row["field"], set()).add(
                    (row["series"], int(row["plate"])))
    except OSError:
        pass
    return out


BLIND_PLATES = _load_blind_plates()

from astropy import units as u  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
from daschlab.apiclient import ApiClient  # noqa: E402
from daschlab.refcat import _query_refcat  # noqa: E402
from daschlab.lightcurves import _query_lc  # noqa: E402
from daschlab.series import SERIES, SeriesKind  # noqa: E402

METEOR_SERIES = {k for k, v in SERIES.items() if v.kind == SeriesKind.METEOR}

# API request counting + thread-local clients for the parallel fetch mode
# (added 2026-12-22, campaign phase; see code/dasch_fetch.py).
COUNTER = dasch_fetch.RequestCounter()
_tls = threading.local()


def get_client():
    c = getattr(_tls, "client", None)
    if c is None:
        c = ApiClient()
        _tls.client = c
    return c

PATCH_RADIUS = 850.0 * u.arcsec
SPACING_ARCSEC = 1600.0

# name -> (ra_deg, dec_deg, grid_n) ; grid_n=1 is a single patch
FIELDS = {
    "rycnc": (130.05, 19.85, 1),
    "virgo": (187.0, 12.3, 3),
    "coma": (194.9, 28.0, 3),
    "leo": (152.5, 11.9, 3),
    "sgp": (13.4, -27.6, 3),
    # batch 2 (2026-12-22 nightly): b = +55.2, +69.5, +34.8 deg
    "uma": (165.0, 55.5, 3),
    "boo": (215.0, 35.0, 3),
    "her": (257.0, 32.0, 3),
    # batch 3 (2026-12-22 daytime): b = +34.4, +34.3, +71.8 deg
    "dra": (260.0, 62.0, 3),
    "lyn": (125.0, 48.0, 3),
    "cvn": (197.0, 45.0, 3),
    # batch 4 (2026-12-22 campaign phase): b = -23.5, -47.8, -71.1,
    # -52.3, +30.6, +34.6, -30.8, +50.5, +51.9, +67.7 deg
    "peg": (330.0, 25.0, 3),
    "psc": (10.0, 15.0, 3),
    "cet": (25.0, -12.0, 3),
    "eri": (55.0, -25.0, 3),
    "hya": (145.0, -10.0, 3),
    "lib": (230.0, -15.0, 3),
    "aqr": (315.0, -5.0, 3),
    "um2": (175.0, 65.0, 3),
    "um3": (200.0, 65.0, 3),
    "vi2": (205.0, 8.0, 3),
    # batch 5 (2026-12-22 high-gear): b = -29.8, -69.1, +26.2, +42.4,
    # -32.5, -27.0 deg
    "tri": (25.0, 32.0, 3),
    "phe": (15.0, -48.0, 3),
    "cnc": (125.0, 15.0, 3),
    "crt": (170.0, -15.0, 3),
    "cap": (310.0, -20.0, 3),
    "lep": (82.0, -20.0, 3),
    # batch 6 (2026-12-22 nightly): b = +44.6, -66.0, -40.0 deg; all
    # >= 12 deg from any screened field center
    "sex": (155.0, 0.0, 3),
    "for": (40.0, -30.0, 3),
    "ari": (45.0, 12.0, 3),
    # batch 7 (2026-12-23, Davey): b = -51.3, -56.1, -31.0 deg; all
    # >= 22 deg from any screened field center
    "hor": (50.0, -55.0, 3),
    "gru": (340.0, -50.0, 3),
    "pic": (85.0, -45.0, 3),
    # Tier 1 field plan (2026-12-23-program-a-field-plan.md), batches 8-12
    "lmi": (163.9, 26.2, 3),
    "psa": (344.1, -35.2, 3),
    "eri2": (30.6, -49.2, 3),
    "crb": (230.7, 26.8, 3),
    "ser": (228.8, 19.2, 3),
    "ind": (330.1, -54.8, 3),
    "crv": (192.9, -14.8, 3),
    "dor": (62.1, -52.2, 3),
    "cae": (66.5, -46.2, 3),
    "tau": (52.0, -0.2, 3),
    "mic": (318.4, -43.8, 3),
    "and": (4.9, 22.8, 3),
    "cam": (181.5, 77.8, 3),
    "tel": (302.6, -55.2, 3),
    "equ": (318.7, 3.8, 3),
    "hya2": (191.3, -25.2, 3),
    # Tier 2 check-tier (2026-12-23, Alex 11:38): far-south coverage
    # judged from these fetches' real plate counts
    "tuc": (0.0, -59.8, 3),
    "hyi": (23.8, -59.8, 3),
    "pav": (315.6, -59.8, 3),
    "oct": (353.4, -77.2, 3),
    "men": (56.6, -77.8, 3),
    "vol": (101.8, -73.8, 3),
    "aps": (256.4, -81.2, 3),
    "cha": (114.9, -82.8, 3),
}

FETCH_LO, FETCH_HI = 9.9, 14.1
STDMAG_LO, STDMAG_HI = 10.0, 14.0
MIN_DET_ELIGIBLE = 100
MIN_SPAN_YR = 50.0
MIN_DET_SAVE = 20

DURATIONS = (5.0, 8.0, 12.0, 16.0, 20.0)
STEP = 0.5
MIN_DEPTH = 1.0
MIN_SIG = 8.0
MIN_FRAC_FAINT = 0.70
MIN_COVER = 0.50
MAX_GAP = 2.5
MIN_WIN_POINTS = 8


def detect_dimming(t, m, ser, lim_t, lim_v, depth_gate="median"):
    """Sliding-window completed-dimming detector on non-meteor points.

    t, m, ser: surviving detections with meteor-series points already
    removed, sorted by t. lim_t/lim_v: times and limiting mags of all
    post-standard-cut rows (detections + non-detections) for the
    plate-depth check. Returns (events, n_windows_tested); events are
    merged candidate intervals with their best window's statistics.

    depth_gate="median" is detector v1 (as first run): the median
    in-window limiting mag must reach the dimmed level. The injection
    diagnosis showed this gate is mis-designed - the median limit
    over all plates in a window is dominated by shallow patrol
    plates (typically ~1.9 mag shallower than the dimmed level) and
    it was the first failing gate for 117 of 195 unrecovered
    injections. depth_gate="none" is detector v2: no limiting-mag
    gate (the detections the window is built from are themselves
    measurements on plates that reached the dimmed level, and the
    per-point CLOSE_TO_LIMITING rejection is in the standard cuts);
    the limiting-mag values are still recorded per event for
    dossier scrutiny.
    """
    n = len(t)
    if n < MIN_DET_ELIGIBLE:
        return [], 0
    raw = []
    n_tested = 0
    t0, t1 = float(t[0]), float(t[-1])
    for L in DURATIONS:
        start = np.floor(t0 * 2) / 2.0
        while start + L <= t1 + 1e-9:
            end = start + L
            i0 = int(np.searchsorted(t, start))
            i1 = int(np.searchsorted(t, end))
            nw = i1 - i0
            if nw >= MIN_WIN_POINTS and (n - nw) >= 20:
                n_tested += 1
                win_t, win_m, win_s = t[i0:i1], m[i0:i1], ser[i0:i1]
                out_m = np.concatenate([m[:i0], m[i1:]])
                med_out = float(np.median(out_m))
                med_win = float(np.median(win_m))
                depth = med_win - med_out
                if depth >= MIN_DEPTH:
                    yrs = np.unique(np.floor(win_t).astype(int))
                    cover = len(yrs) / L
                    gaps = np.diff(win_t)
                    maxgap = float(gaps.max()) if len(gaps) else L
                    frac_faint = float(np.mean(win_m > med_out + 0.5))
                    s_out = 1.4826 * float(np.median(np.abs(out_m - med_out)))
                    s_win = 1.4826 * float(np.median(np.abs(win_m - med_win)))
                    se = np.sqrt((1.2533 * s_win) ** 2 / nw
                                 + (1.2533 * s_out) ** 2 / len(out_m))
                    sig = depth / max(se, 0.02)
                    series_depths = {}
                    ok_series = 0
                    for u_s in np.unique(win_s):
                        mm = win_m[win_s == u_s]
                        if len(mm) >= 2:
                            d_s = float(np.median(mm) - med_out)
                            series_depths[str(u_s)] = round(d_s, 3)
                            if d_s >= 0.7:
                                ok_series += 1
                    j0 = int(np.searchsorted(lim_t, start))
                    j1 = int(np.searchsorted(lim_t, end))
                    med_lim = (float(np.median(lim_v[j0:j1]))
                               if j1 > j0 else float("nan"))
                    if depth_gate == "median":
                        deep_enough = bool(np.isfinite(med_lim)
                                           and med_lim >= med_win - 0.3)
                    else:
                        deep_enough = True
                    pre_t, pre_m = t[:i0], m[:i0]
                    post_t, post_m = t[i1:], m[i1:]
                    completed = False
                    if (len(pre_m) >= 5 and len(post_m) >= 5
                            and (start - float(pre_t[0])) >= 2.0
                            and (float(post_t[-1]) - end) >= 2.0):
                        completed = bool(
                            abs(float(np.median(pre_m))
                                - float(np.median(post_m))) <= 0.35)
                    if (cover >= MIN_COVER and maxgap <= MAX_GAP
                            and frac_faint >= MIN_FRAC_FAINT
                            and sig >= MIN_SIG and ok_series >= 2
                            and deep_enough):
                        raw.append({
                            "start": round(float(start), 2),
                            "end": round(float(end), 2),
                            "duration_yr": L,
                            "depth_mag": round(depth, 3),
                            "median_in": round(med_win, 3),
                            "median_out": round(med_out, 3),
                            "n_in": int(nw),
                            "sig": round(float(sig), 1),
                            "cover_frac": round(float(cover), 2),
                            "max_gap_yr": round(maxgap, 2),
                            "frac_faint": round(frac_faint, 2),
                            "series_depths": series_depths,
                            "median_lim_in": (round(med_lim, 2)
                                              if np.isfinite(med_lim)
                                              else None),
                            "completed": completed,
                        })
            start += STEP
    if not raw:
        return [], n_tested
    raw.sort(key=lambda e: (e["start"], e["end"]))
    merged = []
    cur = dict(raw[0])
    cur["windows"] = [raw[0]]
    for e in raw[1:]:
        if e["start"] < cur["end"]:
            cur["end"] = max(cur["end"], e["end"])
            cur["windows"].append(e)
            if e["depth_mag"] > cur["depth_mag"]:
                for k in ("depth_mag", "median_in", "median_out", "n_in",
                          "sig", "duration_yr", "median_lim_in",
                          "series_depths", "cover_frac", "frac_faint",
                          "max_gap_yr"):
                    cur[k] = e[k]
                cur["best_window"] = [e["start"], e["end"]]
            cur["completed"] = cur["completed"] or e["completed"]
        else:
            merged.append(cur)
            cur = dict(e)
            cur["windows"] = [e]
    merged.append(cur)
    for ev in merged:
        ev["span"] = [ev["windows"][0]["start"], ev["end"]]
        ev["n_windows"] = len(ev["windows"])
        ev["window_starts"] = [w["start"] for w in ev.pop("windows")]
        if "best_window" not in ev:
            ev["best_window"] = [ev["start"],
                                 ev["start"] + ev["duration_yr"]]
    return merged, n_tested


def patch_centers(ra, dec, grid_n):
    if grid_n == 1:
        return [(ra, dec)]
    d_deg = SPACING_ARCSEC / 3600.0
    r_deg = d_deg / max(np.cos(np.radians(dec)), 0.2)
    offs = [-(grid_n // 2) + i for i in range(grid_n)]
    return [(ra + i * r_deg, dec + j * d_deg) for j in offs for i in offs]


def field_sources(client, ra, dec, grid_n, log):
    """Collect the deduplicated refcat census for a field's patches."""
    srcs = {}
    n_patch_rows = 0
    for (pra, pdec) in patch_centers(ra, dec, grid_n):
        center = SkyCoord(pra, pdec, unit=u.deg)
        rc = dasch_fetch.call_with_backoff(
            lambda: _query_refcat(client, "apass", center, PATCH_RADIUS),
            COUNTER, "querycat")
        n_patch_rows += len(rc)
        for row in rc:
            rt = str(row["ref_text"])
            if rt in srcs:
                continue

            def _f(v):
                try:
                    x = float(v)
                    return x if np.isfinite(x) else None
                except Exception:
                    return None

            srcs[rt] = {
                "ref_text": rt,
                "ref_number": int(row["ref_number"]),
                "gsc_bin_index": int(row["gsc_bin_index"]),
                "stdmag": _f(row["stdmag"]),
                "color": _f(row["color"]),
                "ra_deg": float(row["pos"].ra.deg),
                "dec_deg": float(row["pos"].dec.deg),
            }
        log(f"patch ({pra:.3f},{pdec:.3f}): {len(rc)} rows, "
            f"{len(srcs)} unique so far")
    return srcs, n_patch_rows


def process_source(client, src, blind_plates=None, color_table=None):
    lc = dasch_fetch.call_with_backoff(
        lambda: _query_lc(client, "apass", src["gsc_bin_index"],
                          src["ref_number"]),
        COUNTER, "lightcurve")
    n_rows_fetched = int(len(lc))
    # C14 (in force 2026-12-23, Alex via Claude): drop alternate-solution
    # rows (solnum > 0 never list a star: 0 of 21,648 in the census) and
    # rows on this field's blind plates, before any accounting. n_rows in
    # the record stays the fetched count; the drops are tallied alongside.
    rej_solnum = 0
    if "solnum" in lc.colnames:
        sol = np.asarray(lc["solnum"], dtype=int)
        rej_solnum = int((sol > 0).sum())
        if rej_solnum:
            lc = lc[sol <= 0]
    rej_blind = 0
    if blind_plates:
        ser_c = np.asarray(lc["series"])
        plate_c = np.asarray(lc["platenum"], dtype=int)
        blind_mask = np.array([(s, p) in blind_plates
                               for s, p in zip(ser_c, plate_c)])
        rej_blind = int(blind_mask.sum())
        if rej_blind:
            lc = lc[~blind_mask]
    # C15 (in force 2026-12-23, ruling cl-11): drop rows on plates whose
    # color term is outside -0.6..0.6, and rows on plates with no known
    # term (a plate without a color term fails C15, as in the red giant
    # survey's version 4). The two losses are tallied separately.
    if color_table is None:
        raise RuntimeError(
            "C15 is in force but no plate color table was loaded; "
            "build one with code/build_plate_colors.py")
    keep15, is_red, is_nocolor = plate_colors.c15_split(
        np.asarray(lc["series"]), np.asarray(lc["platenum"], dtype=int),
        color_table)
    rej_c15_red = int(is_red.sum())
    rej_c15_nocolor = int(is_nocolor.sum())
    if rej_c15_red or rej_c15_nocolor:
        lc = lc[keep15]

    def _f(v):
        try:
            x = float(v)
            return x if np.isfinite(x) else None
        except Exception:
            return None

    rec = {
        "ref_text": src["ref_text"],
        "ref_number": src["ref_number"],
        "gsc_bin_index": src["gsc_bin_index"],
        "stdmag": src["stdmag"],
        "color": src["color"],
        "ra_deg": src["ra_deg"],
        "dec_deg": src["dec_deg"],
        "n_rows": n_rows_fetched,
        "n_rows_post_c14": int(len(lc)) + rej_c15_red + rej_c15_nocolor,
        "rej_solnum_rows": rej_solnum,
        "rej_blindplate_rows": rej_blind,
        "n_rows_post_c15": int(len(lc)),
        "rej_c15_red_rows": rej_c15_red,
        "rej_c15_nocolor_rows": rej_c15_nocolor,
    }
    t_all = np.asarray(lc["time"].decimalyear, dtype=float)
    mag_all = R.col_as_float(lc, "magcal_magdep")
    rms_all = R.col_as_float(lc, "magcal_magdep_rms")
    afl_all = R.col_as_int(lc, "aflags")
    ser_all = R.col_as_str(lc, "series")
    plate_all = R.col_as_int(lc, "platenum")
    lim_all = R.col_as_float(lc, "limiting_mag_local")

    det = np.isfinite(mag_all)
    n_det = int(det.sum())
    rec["n_det_raw"] = n_det
    rec["n_nondet"] = int(len(lc) - n_det)
    if n_det == 0:
        rec["status"] = "no_detections"
        return rec, None

    lim_ok = ((afl_all & R.STANDARD_BAD) == 0) & np.isfinite(lim_all)
    lim_t = t_all[lim_ok]
    lim_v = lim_all[lim_ok]
    o = np.argsort(lim_t)
    lim_t, lim_v = lim_t[o], lim_v[o]

    d_idx = np.where(det)[0]
    afl = afl_all[d_idx]
    cut1 = (afl & R.STANDARD_BAD) != 0
    surv = d_idx[~cut1]
    rec["rej_standard_aflags_det"] = int(cut1.sum())
    rec["rej_standard_aflags_rows"] = int(
        ((afl_all & R.STANDARD_BAD) != 0).sum())
    cut2_n = 0
    if len(surv) > 0:
        pos = lc["pos"][surv]
        try:
            mean_pos = SkyCoord(np.nanmean(pos.ra.deg),
                                np.nanmean(pos.dec.deg), unit=u.deg)
            far = np.asarray(mean_pos.separation(pos).arcsec > 15.0)
            cut2_n = int(far.sum())
            surv = surv[~far]
        except Exception as e:  # noqa: BLE001
            rec["sep_cut_error"] = repr(e)
    rec["rej_sep15_det"] = cut2_n
    cut3 = (afl_all[surv] & R.DEFECT) != 0
    rec["rej_defect_det"] = int(cut3.sum())
    surv = surv[~cut3]

    n_post = len(surv)
    rec["n_det_post"] = int(n_post)
    wd_raw_n, _ = dasch_fetch.wrong_date_flags(ser_all[d_idx],
                                               plate_all[d_idx])
    wd_post_n, wd_post = dasch_fetch.wrong_date_flags(ser_all[surv],
                                                      plate_all[surv])
    rec["n_det_wrongdate_raw"] = int(wd_raw_n)
    rec["n_det_wrongdate_post"] = int(wd_post_n)
    rec["wrongdate_post"] = wd_post
    rec["rej_rate_det"] = float(n_det - n_post) / n_det if n_det else None
    # C12 (Claude's request; rule approved by Alex 2026-12-23): the offset
    # from the catalog position to the median position of the surviving
    # detections. run_missing_plate_batch.py skips entries whose
    # offset_arcsec exceeds 12. RA medians wrap at 0h: shift the low half
    # past 360 before taking the median when the spread straddles it.
    if n_post > 0:
        try:
            pos_s = lc["pos"][surv]
            ra_v = np.asarray(pos_s.ra.deg, dtype=float)
            dec_v = np.asarray(pos_s.dec.deg, dtype=float)
            if ra_v.max() - ra_v.min() > 180.0:
                ra_v = np.where(ra_v < 180.0, ra_v + 360.0, ra_v)
            med_pos = SkyCoord(float(np.median(ra_v)) % 360.0,
                               float(np.median(dec_v)), unit=u.deg)
            cat_pos = SkyCoord(src["ra_deg"], src["dec_deg"], unit=u.deg)
            rec["offset_arcsec"] = float(cat_pos.separation(med_pos).arcsec)
        except Exception as e:  # noqa: BLE001
            rec["offset_error"] = repr(e)
    else:
        rec["offset_arcsec"] = None
    if n_post < MIN_DET_SAVE:
        rec["status"] = "below_save_threshold"
        return rec, None

    t = t_all[surv]
    m = mag_all[surv]
    r = rms_all[surv]
    afl_s = afl_all[surv]
    ser = ser_all[surv]
    plate = plate_all[surv]
    order = np.argsort(t)
    t, m, r, afl_s, ser, plate = (t[order], m[order], r[order],
                                  afl_s[order], ser[order], plate[order])
    is_meteor = np.array([s in METEOR_SERIES for s in ser])
    rec["n_meteor_post"] = int(is_meteor.sum())
    rec["t_span"] = [float(t.min()), float(t.max())]
    rec["mag_median"] = float(np.median(m))
    rec["mag_mad"] = float(np.median(np.abs(m - rec["mag_median"])))

    sm = rec["stdmag"]
    rec["eligible"] = bool(
        sm is not None and STDMAG_LO <= sm <= STDMAG_HI
        and n_post >= MIN_DET_ELIGIBLE
        and (t.max() - t.min()) >= MIN_SPAN_YR
        and int((~is_meteor).sum()) >= MIN_DET_ELIGIBLE)
    rec["status"] = "screened" if rec["eligible"] else "not_eligible"
    if rec["eligible"]:
        keep = ~is_meteor
        events, n_tested = detect_dimming(t[keep], m[keep], ser[keep],
                                          lim_t, lim_v)
        rec["n_windows_tested"] = n_tested
        rec["dimming_events"] = events
        rec["n_events"] = len(events)
        rec["n_events_completed"] = int(sum(1 for e in events
                                            if e["completed"]))

    # Non-detection plate rows, saved per plate since 2026-12-23 for the
    # missing-plate search (Claude's C3): series, plate number and the
    # plate's limiting magnitude for every row that has a finite limit
    # but no detection. The pooled lim_t/lim_v curve above cannot answer
    # per-camera questions; these arrays can.
    nd = (~det) & np.isfinite(lim_all)
    n_t = t_all[nd]
    n_lim = lim_all[nd]
    n_ser = ser_all[nd]
    n_plate = plate_all[nd]
    o2 = np.argsort(n_t)
    n_t, n_lim, n_ser, n_plate = (n_t[o2], n_lim[o2], n_ser[o2],
                                  n_plate[o2])
    rec["n_nondet_saved"] = int(nd.sum())

    arrays = {"t": t, "mag": m, "rms": r, "aflags": afl_s, "series": ser,
              "platenum": plate, "is_meteor": is_meteor,
              "lim_t": lim_t, "lim_v": lim_v,
              "n_t": n_t, "n_lim": n_lim, "n_series": n_ser,
              "n_platenum": n_plate}
    return rec, arrays


def run_field(field, workers=1):
    req_start = COUNTER.snapshot()
    ra, dec, grid_n = FIELDS[field]
    out_dir = os.path.join(RUN_DIR, field)
    arr_dir = os.path.join(out_dir, "arrays")
    os.makedirs(arr_dir, exist_ok=True)
    stats_path = os.path.join(out_dir, "stats.jsonl")
    log_path = os.path.join(out_dir, "screen.log")

    def log(msg):
        line = f"[{time_mod.strftime('%H:%M:%S')}] {field}: {msg}"
        print(line, flush=True)
        with open(log_path, "a") as f:
            f.write(line + "\n")

    client = ApiClient()
    census_path = os.path.join(out_dir, "census.json")
    if os.path.exists(census_path):
        with open(census_path) as f:
            census = json.load(f)
        srcs = census["sources"]
        log(f"census loaded: {len(srcs)} unique sources")
    else:
        src_list, n_patch_rows = field_sources(client, ra, dec, grid_n, log)
        srcs = {s["ref_text"]: s for s in src_list.values()}
        census = {"field": field, "center": [ra, dec], "grid_n": grid_n,
                  "n_patch_rows": n_patch_rows,
                  "n_unique_sources": len(srcs),
                  "sources": srcs}
        with open(census_path, "w") as f:
            json.dump(census, f)
        log(f"census: {n_patch_rows} patch rows, {len(srcs)} unique")

    band = [s for s in srcs.values()
            if s["stdmag"] is not None
            and FETCH_LO <= s["stdmag"] <= FETCH_HI]
    band.sort(key=lambda s: s["ref_text"])
    log(f"fetch band {FETCH_LO}-{FETCH_HI}: {len(band)} sources")

    done = {}
    if os.path.exists(stats_path):
        with open(stats_path) as f:
            for line in f:
                line = line.strip()
                if line:
                    d = json.loads(line)
                    done[d["ref_text"]] = d
        log(f"resuming: {len(done)} already done")

    todo = [(i, src) for i, src in enumerate(band)
            if src["ref_text"] not in done]

    color_table = plate_colors.load_plate_colors()
    log(f"C15 plate color table: {len(color_table)} plates "
        f"({sum(1 for v in color_table.values() if v is not None)} "
        f"with a term)")

    def _work(item):
        i, src = item
        t0 = time_mod.time()
        try:
            rec, arrays = process_source(
                get_client() if workers > 1 else client, src,
                blind_plates=BLIND_PLATES.get(field),
                color_table=color_table)
        except Exception as e:  # noqa: BLE001
            rec = {"ref_text": src["ref_text"], "status": "error",
                   "error": repr(e)}
            arrays = None
        rec["field"] = field
        rec["src_index"] = i
        rec["fetch_proc_s"] = round(time_mod.time() - t0, 2)
        return rec, arrays

    out = open(stats_path, "a")
    n_new = 0
    if workers > 1 and len(todo) > 1:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            results = list(pool.map(_work, todo))
    else:
        results = [_work(item) for item in todo]
    for rec, arrays in results:
        rt = rec["ref_text"]
        out.write(json.dumps(rec) + "\n")
        out.flush()
        done[rt] = rec
        n_new += 1
        if arrays is not None and rec.get("n_det_post", 0) >= MIN_DET_SAVE:
            np.savez_compressed(
                os.path.join(arr_dir, f"src_{rec['src_index']:04d}.npz"),
                **arrays)
        if n_new % 25 == 0:
            log(f"processed {len(done)}/{len(band)} band sources")
    out.close()
    log(f"done: {len(done)} band sources, {n_new} new")
    req_end = COUNTER.snapshot()
    field_reqs = {k: req_end.get(k, 0) - req_start.get(k, 0)
                  for k in set(req_start) | set(req_end) if k != "total"}
    field_reqs["total"] = sum(field_reqs.values())
    field_reqs["field"] = field
    field_reqs["workers"] = workers
    with open(os.path.join(out_dir, "api_requests.json"), "w") as f:
        json.dump(field_reqs, f, indent=1)
    log(f"API requests this field: {field_reqs}")


def main():
    args = sys.argv[1:]
    workers = 1
    if "--workers" in args:
        k = args.index("--workers")
        workers = int(args[k + 1])
        del args[k:k + 2]
    fields = args
    if not fields:
        print("usage: run_dimming_screen.py FIELD [FIELD ...] [--workers N]")
        return 2
    key = dasch_fetch.ensure_api_key()
    print(f"DASCH API key active: {key} "
          f"({'full' if key else 'public'} API); workers={workers}",
          flush=True)
    for field in fields:
        run_field(field, workers=workers)
    print(f"API requests this run: {COUNTER.snapshot()}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
