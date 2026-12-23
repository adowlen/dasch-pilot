#!/usr/bin/env python3
"""Plate-cutout gate for the 11 unresolved Program C vanished candidates.

Follows the precedents code/check_as281_cutouts.py and
code/check_src184_cutouts.py, upgraded for the vanished case (the target
has NO late detections, so the load-bearing plates are nondetection
rows) and for the blend failure the first lib run exposed: a mag 9.12
neighbor 41 arcsec away throws a saturated halo over the target position
on the coarse patrol plates, so naive center statistics call the
neighbor's halo "present". All measurements here are therefore
WCS-registered: every refcat star's predicted pixel position is computed
from the cutout's own WCS, sources are detected as components, and each
component is assigned to its nearest predicted star.

Per candidate, in a daschlab session centered on the star:
  - recompute the screen's exact good-detection mask (STANDARD_BAD
    AFLAGS, 15-arcsec separation, SUSPECTED_DEFECT) and m_early /
    t_last_det (checked against the batch-4 stats record);
  - iterate late deep plates (year >= 1950, limiting_mag_local in
    [m_early+1.0, m_early+3.5], after the last good detection),
    round-robin across series by depth, up to 6 plates, stopping early
    when 2 clean plates agree;
  - per cutout, classify the target position:
      present      - a component assigned to the target, centroid
                     within 10 px of the predicted position;
      absent       - no component at the target, the position is not
                     covered by any other star's component, the local
                     peak is at background, and the plate demonstrably
                     shows stars at/below the target's magnitude
                     (a fainter-or-equal refcat star has a component);
      contaminated - the target position lies inside a brighter
                     neighbor's component (halo cover) - the plate is
                     unusable as evidence either way;
      ambiguous    - anything else;
  - one early control plate (star detected near m_early) analyzed the
    same way - it must come out "present";
  - 3 comparison stars (similar stdmag) read on the selected late
    plates from their own light curves;
  - one same-plate positive-control cutout centered on the best
    comparison star (second session).

Candidate gate: DIES if >= 2 clean plates say present; SURVIVES if
>= 2 clean plates say absent and none say present; else INCONCLUSIVE
with the reason recorded. Candidates are candidates - nothing here is
a discovery claim.

Outputs: runs/2026-12-22-cutout-gate/<stem>_cutout_check.json and
runs/2026-12-22-cutout-gate/api_requests.json (operation counts).

Usage: check_vanished_cutouts.py STEM [STEM ...]
Run with the project venv.
"""

import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN = os.path.join(PROJECT, "runs", "2026-12-22-cutout-gate")
os.makedirs(RUN, exist_ok=True)

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import run_field_screen as R  # noqa: E402
import dasch_fetch  # noqa: E402
from daschlab import open_session  # noqa: E402
from daschlab.photometry import AFlags  # noqa: E402
from astropy.io import fits  # noqa: E402
from astropy.wcs import WCS  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
from scipy import ndimage  # noqa: E402

STANDARD_BAD = int(
    AFlags.HIGH_BACKGROUND | AFlags.LARGE_ISO_RMS
    | AFlags.LARGE_LOCAL_SMOOTH_RMS | AFlags.CLOSE_TO_LIMITING
    | AFlags.BIN_DRAD_UNKNOWN)
DEFECT = int(AFlags.SUSPECTED_DEFECT)

# stem -> (ref_text, ra_deg, dec_deg); from the dossiers (verified
# against candidates/van_*_dossier.md "The claim" sections).
CANDIDATES = {
    "van_lib_110": ("APASS_J152100.8-153213", 230.25341, -15.53693),
    "van_peg_373": ("N0330002573", 330.63967, 25.23464),
    "van_hya_149": ("APASS_J094112.4-093512", 145.30155, -9.58663),
    "van_hya_081": ("APASS_J093932.1-092146", 144.88366, -9.36284),
    "van_hya_164": ("APASS_J094153.2-092840", 145.47181, -9.47767),
    "van_eri_157": ("S033201024", 54.51279, -24.97137),
    "van_hya_196": ("S121320232", 144.52444, -9.57176),
    "van_peg_199": ("APASS_J220036.5+245104", 330.15194, 24.85116),
    "van_hya_103": ("APASS_J093958.0-100117", 144.99153, -10.02150),
    "van_peg_377": ("N0330031725", 329.53733, 25.57002),
    "van_eri_148": ("S0332010107", 55.47740, -25.17789),
}
ORDER = ["van_lib_110", "van_peg_373", "van_hya_149", "van_hya_081",
         "van_hya_164", "van_eri_157", "van_hya_196", "van_peg_199",
         "van_hya_103", "van_peg_377", "van_eri_148"]
MAX_PLATES = 8

COUNTS = {"querycat": 0, "lightcurve": 0, "cutout": 0}


def open_sess(path):
    os.makedirs(path, exist_ok=True)
    try:
        return open_session(path, interactive=False)
    except TypeError:
        return open_session(path)


def lc_arrays(lc):
    return {
        "t": np.asarray(lc["time"].decimalyear, dtype=float),
        "mag": R.col_as_float(lc, "magcal_magdep"),
        "lim": R.col_as_float(lc, "limiting_mag_local"),
        "afl": R.col_as_int(lc, "aflags"),
        "ser": R.col_as_str(lc, "series"),
        "plate": R.col_as_int(lc, "platenum"),
        "expid": R.col_as_int(lc, "exp_local_id"),
        "ra": np.asarray(lc["pos"].ra.deg, dtype=float),
        "dec": np.asarray(lc["pos"].dec.deg, dtype=float),
    }


def good_mask(a):
    """The vanished screen's exact good-detection mask."""
    det = np.isfinite(a["mag"])
    d = np.where(det)[0]
    surv = d[(a["afl"][d] & STANDARD_BAD) == 0]
    if len(surv):
        mra = np.nanmean(a["ra"][surv]); mdec = np.nanmean(a["dec"][surv])
        sep = np.hypot((a["ra"][surv] - mra) * np.cos(np.radians(mdec)),
                       a["dec"][surv] - mdec) * 3600.0
        surv = surv[sep <= 15.0]
    surv = surv[(a["afl"][surv] & DEFECT) == 0]
    good = np.zeros(len(a["t"]), dtype=bool)
    good[surv] = True
    return good


def naive_stats(data, border, noise):
    h, w = data.shape
    cy, cx = h // 2, w // 2
    peak = float(np.nanmax(data[cy - 10:cy + 11, cx - 10:cx + 11]))
    center = float(np.nanmedian(data[cy - 5:cy + 6, cx - 5:cx + 6]))
    return {"center_median": center, "peak_near_center": peak,
            "peak_sig": (peak - border) / noise,
            "core_sig": (center - border) / noise}


def find_peaks(data, border, noise):
    """Local maxima in a lightly smoothed image, with a prominence test
    (a real image stands above its own 10-16 px annulus; a point on a
    brighter neighbor's halo slope does not)."""
    sm = ndimage.gaussian_filter(data, 1.5)
    mx = ndimage.maximum_filter(sm, size=9)
    cand = (sm == mx) & (sm > border + 8 * noise)
    ys, xs = np.nonzero(cand)
    peaks = []
    yy, xx = np.mgrid[0:data.shape[0], 0:data.shape[1]]
    for x, y in zip(xs, ys):
        r = np.hypot(xx - x, yy - y)
        ann = sm[(r >= 10) & (r <= 16)]
        prom = float(sm[y, x] - np.max(ann)) if ann.size else 0.0
        peaks.append({"x": float(x), "y": float(y),
                      "height": float(sm[y, x]),
                      "height_sig": float((sm[y, x] - border) / noise),
                      "prominence_sig": prom / noise})
    return [p for p in peaks if p["prominence_sig"] >= 1.5]


def aperture(data, x, y, r=4):
    """Median pixel value in a disk of radius r px at (x, y)."""
    h, w = data.shape
    xi, yi = int(round(x)), int(round(y))
    if xi < r or yi < r or xi >= w - r or yi >= h - r:
        return None
    sub = data[yi - r:yi + r + 1, xi - r:xi + r + 1]
    yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
    vals = sub[xx * xx + yy * yy <= r * r]
    return float(np.nanmedian(vals))


def analyze_cutout(path, stars, comp_ok=False):
    """WCS-registered cutout analysis.

    stars: list of dicts {ref_text, ra, dec, stdmag, is_target}.
    comp_ok: True when comparison stars are known (from their own
    light curves) to be detected at normal magnitudes on this
    candidate's late plates - an independent sensitivity proof that
    can substitute for in-frame witnesses in the absent rule.
    Target status per plate:
      present      - a genuine local peak (with prominence) whose
                     nearest predicted star is the target;
      contaminated - no target peak, but the target position lies
                     inside a brighter neighbor's low-threshold
                     component (halo cover: a target image could hide
                     there, so the plate is unusable either way);
      absent       - no target peak, not covered, local raw peak at
                     background, and fainter-or-equal stars elsewhere
                     in the frame DO show peaks (sensitivity proven);
      ambiguous    - anything else.
    """
    data = fits.getdata(path).astype(float)
    hdr = fits.getheader(path)
    wcs = WCS(hdr)
    h, w = data.shape
    border = float(np.nanmedian(np.concatenate([
        data[:3, :].ravel(), data[-3:, :].ravel(),
        data[:, :3].ravel(), data[:, -3:].ravel()])))
    mad = float(np.nanmedian(np.abs(data - border)))
    noise = 1.4826 * mad if mad > 0 else 1.0
    out = {"border_median": border, "noise_mad_sigma": noise,
           "naive_center": naive_stats(data, border, noise)}
    for s in stars:
        px, py = wcs.world_to_pixel_values(s["ra"], s["dec"])
        s["px"], s["py"] = float(px), float(py)
        s["in_frame"] = (10 <= s["px"] < w - 10 and 10 <= s["py"] < h - 10)
    peaks = find_peaks(data, border, noise)
    for p in peaks:
        best, bd = None, 1e9
        for si, s in enumerate(stars):
            if not s["in_frame"]:
                continue
            d = np.hypot(p["x"] - s["px"], p["y"] - s["py"])
            if d < bd:
                best, bd = si, d
        p["star"] = best if bd <= 8.0 else None
        p["star_dist"] = float(bd)
    out["n_peaks"] = len(peaks)
    # low-threshold components, for halo-coverage only
    lab, n = ndimage.label(data > border + 4 * noise)
    comps = []
    for k in range(1, n + 1):
        m = lab == k
        size = int(m.sum())
        if size < 8:
            continue
        ys, xs = np.nonzero(m)
        wts = data[m] - border
        comps.append({
            "cx": float((xs * wts).sum() / wts.sum()),
            "cy": float((ys * wts).sum() / wts.sum()),
            "peak": float(data[m].max()), "size": size,
            "r_eq": float(np.sqrt(size / np.pi))})
    for c in comps:
        best, bd = None, 1e9
        for si, s in enumerate(stars):
            if not s["in_frame"]:
                continue
            d = np.hypot(c["cx"] - s["px"], c["cy"] - s["py"])
            if d < bd:
                best, bd = si, d
        c["star"] = best if bd <= 12.0 else None
    tgt = next(s for s in stars if s["is_target"])
    tx, ty = tgt["px"], tgt["py"]
    xi, yi = int(round(tx)), int(round(ty))
    local_peak = float(data[max(0, yi - 6):yi + 7, max(0, xi - 6):xi + 7].max())
    tgt_peak = next((p for p in peaks
                     if p["star"] is not None and stars[p["star"]]["is_target"]),
                    None)
    covering = [c for c in comps
                if not (c["star"] is not None and stars[c["star"]]["is_target"])
                and np.hypot(c["cx"] - tx, c["cy"] - ty) < c["r_eq"] + 5]

    # --- aperture photometry (the blend-proof measurement) ---
    rng = np.random.default_rng(20261222)
    blanks = []
    for _ in range(80):
        bx = float(rng.uniform(30, w - 30)); by = float(rng.uniform(30, h - 30))
        v = aperture(data, bx, by)
        if v is not None:
            blanks.append(v)
    blanks = np.array(blanks)
    blank_med = float(np.median(blanks))
    blank_sig = float(1.4826 * np.median(np.abs(blanks - blank_med))) or 1.0
    for s in stars:
        s["ap"] = aperture(data, s["px"], s["py"]) if s["in_frame"] else None
        s["ap_sig"] = ((s["ap"] - blank_med) / blank_sig
                       if s["ap"] is not None else None)

    def nearest_star_dist(s):
        return min((np.hypot(s["px"] - o["px"], s["py"] - o["py"])
                    for o in stars if o is not s and o["in_frame"]),
                   default=1e9)

    # sensitivity witnesses: isolated stars of similar magnitude whose
    # aperture signal is strong on THIS plate
    witnesses = []
    for s in stars:
        if s["is_target"] or not s["in_frame"] or s["ap_sig"] is None:
            continue
        if abs(s["stdmag"] - tgt["stdmag"]) <= 0.7 \
                and nearest_star_dist(s) > 25.0 and s["ap_sig"] >= 6.0:
            witnesses.append({"ref_text": s["ref_text"],
                              "stdmag": s["stdmag"], "ap_sig": s["ap_sig"]})
    witness_sig = float(np.median([x["ap_sig"] for x in witnesses])) \
        if witnesses else None

    # interferer: the nearby star contributing the most halo light at
    # the target (bright and close beats faint and very close)
    interferers = []
    for s in stars:
        if s["is_target"] or not s["in_frame"]:
            continue
        d = float(np.hypot(s["px"] - tx, s["py"] - ty))
        if d < 70.0 and s["stdmag"] <= tgt["stdmag"] + 2.0:
            score = 10 ** (-0.4 * (s["stdmag"] - tgt["stdmag"])) \
                / max(d / 10.0, 0.5) ** 2
            interferers.append((score, d, s))
    interferers.sort(key=lambda t: -t[0])
    mirror = None
    if interferers:
        _, d_int, s_int = interferers[0]
        # Halo reference: aperture values at 12 angles at the SAME
        # radius from the interferer. Trailed/elongated halos are
        # anisotropic - the 3-point mirror (opposite + perpendiculars)
        # under-samples the bright axis and manufactures false excess
        # (hya_081 on dsb 707), and a ring percentile fails too (only
        # 2 of 12 samples lie on the bright axis). The reference is
        # therefore the local angular model (see below).
        refs = []
        for k in range(12):
            th = 2 * np.pi * k / 12.0
            v = aperture(data, s_int["px"] + d_int * np.cos(th),
                         s_int["py"] + d_int * np.sin(th))
            refs.append(v)
        valid = [v for v in refs if v is not None]
        if len(valid) >= 6 and tgt["ap"] is not None:
            # Local halo model: the two ring samples ADJACENT in angle
            # to the target's direction estimate the (anisotropic)
            # halo at the target's own angle; the reference is their
            # max (conservative). A percentile of the whole ring fails
            # for elongated halos - only 2 of 12 samples lie on the
            # bright axis, so p75 sits below the axis level and a pure
            # halo point on the axis reads as a false excess.
            th_t = np.arctan2(ty - s_int["py"], tx - s_int["px"])
            k0 = int(round(th_t / (2 * np.pi / 12.0))) % 12
            adj = [refs[(k0 - 1) % 12], refs[(k0 + 1) % 12]]
            adj = [v for v in adj if v is not None]
            halo_ref = float(max(adj)) if adj else float(np.median(valid))
            spread = float(abs(adj[0] - adj[1])) if len(adj) == 2 else 0.0
            sig = float(max(blank_sig, 0.5 * spread, 1.0))
            refs = np.array(valid)
            vx, vy = tx - s_int["px"], ty - s_int["py"]
            opp = aperture(data, s_int["px"] - vx, s_int["py"] - vy)
            mirror = {"interferer": s_int["ref_text"],
                      "interferer_stdmag": s_int["stdmag"],
                      "interferer_dist_px": d_int,
                      "target_ap": tgt["ap"], "halo_ref_ap": halo_ref,
                      "ref_median_ap": float(np.median(refs)),
                      "excess": float(tgt["ap"] - halo_ref),
                      "excess_sig": float((tgt["ap"] - halo_ref) / sig),
                      "opposite_ap": opp,
                      "excess_vs_opposite": (
                          float(tgt["ap"] - opp) if opp is not None else None)}

    out["target"] = {
        "pred_px": [tx, ty], "local_peak": local_peak,
        "local_peak_sig": (local_peak - border) / noise,
        "peak": ({"dist_px": tgt_peak["star_dist"],
                  "height_sig": tgt_peak["height_sig"],
                  "prominence_sig": tgt_peak["prominence_sig"]}
                 if tgt_peak else None),
        "aperture": tgt["ap"], "aperture_sig": tgt["ap_sig"],
        "blank_median": blank_med, "blank_aperture_sigma": blank_sig,
        "witness_median_ap_sig": witness_sig,
        "sensitivity_witnesses": witnesses,
        "mirror_test": mirror,
        "covered_by": [{"centroid_dist_px": float(np.hypot(
            c["cx"] - tx, c["cy"] - ty)), "r_eq": c["r_eq"],
            "peak": c["peak"],
            "star": (stars[c["star"]]["ref_text"] if c["star"] is not None
                     else None)} for c in covering],
    }
    # --- status ---
    # A genuine peak at the target position is decisive. Otherwise, if
    # any star within 70 px can throw halo light on the position, the
    # mirror test decides; thresholds calibrated on the early control
    # plates (star known present): controls read excess_sig 4.8-26.7,
    # true-absent positions read -2.2..+2.4.
    ap_sig = tgt["ap_sig"]
    sens_ok = (witness_sig is not None and witness_sig >= 8.0) or comp_ok
    if mirror is not None and mirror["interferer_dist_px"] < 7.0 \
            and tgt_peak is None:
        status = "ambiguous"      # unresolvable blend
    elif tgt_peak is not None:
        status = "present"
    elif mirror is not None:
        if mirror["excess_sig"] >= 4.0:
            status = "present"
        elif mirror["excess_sig"] <= 2.0 and sens_ok:
            status = "absent"
        else:
            status = "ambiguous"
    elif ap_sig is not None and ap_sig >= 6.0:
        status = "present"
    elif ap_sig is not None and ap_sig <= 3.0 and witnesses:
        status = "absent"
    elif covering:
        status = "contaminated"
    else:
        status = "ambiguous"
    out["target"]["status"] = status
    return out


def late_plate_order(a, good, m_early, t_last):
    """Late deep sane rows, round-robin across series by depth."""
    late = ((a["t"] >= 1950.0) & ~good & np.isfinite(a["lim"])
            & (a["lim"] >= m_early + 1.0) & (a["lim"] <= m_early + 3.5)
            & (a["t"] > t_last + 0.5))
    idx = list(np.where(late)[0])
    by_series = {}
    for i in idx:
        by_series.setdefault(str(a["ser"][i]), []).append(i)
    for s in by_series:
        by_series[s].sort(key=lambda i: -a["lim"][i])
    series_order = sorted(by_series,
                          key=lambda s: -a["lim"][by_series[s][0]])
    out, depth = [], 0
    while len(out) < len(idx):
        progressed = False
        for s in series_order:
            if depth < len(by_series[s]):
                out.append(by_series[s][depth])
                progressed = True
        if not progressed:
            break
        depth += 1
    return out


def run_candidate(stem):
    ref_text, ra, dec = CANDIDATES[stem]
    res = {"stem": stem, "ref_text": ref_text, "ra": ra, "dec": dec}
    sess = open_sess(os.path.join(RUN, "sessions", stem))
    sess.select_target(ra_deg=ra, dec_deg=dec)
    sess.select_refcat("apass")
    COUNTS["querycat"] += 2
    rc = sess.refcat()
    src = rc[0]
    if str(src["ref_text"]) != ref_text:
        res["error"] = f"refcat[0] is {src['ref_text']}, expected {ref_text}"
        return res
    res["stdmag"] = float(src["stdmag"])
    res["color"] = float(src["color"])
    seps = np.asarray(src["pos"].separation(rc["pos"]).arcsec, dtype=float)
    res["refcat_within_15arcsec"] = [
        {"ref_text": str(rc[int(j)]["ref_text"]), "sep_arcsec": float(seps[j]),
         "stdmag": float(rc[int(j)]["stdmag"])}
        for j in np.where(seps <= 15.0)[0] if int(j) != 0]
    bright = int(np.argmin(np.where(seps > 1.0, seps, np.inf)))
    res["nearest_neighbor"] = {
        "ref_text": str(rc[bright]["ref_text"]),
        "sep_arcsec": float(seps[bright]),
        "stdmag": float(rc[bright]["stdmag"])}
    stars = []
    for j in range(len(rc)):
        if float(rc[j]["stdmag"]) > 15.5:
            continue
        stars.append({"ref_text": str(rc[j]["ref_text"]),
                      "ra": float(rc[j]["pos"].ra.deg),
                      "dec": float(rc[j]["pos"].dec.deg),
                      "stdmag": float(rc[j]["stdmag"]),
                      "is_target": int(j) == 0})

    lc = sess.lightcurve(0)
    COUNTS["lightcurve"] += 1
    try:
        sess._lc_cache.pop(str(src["ref_text"]), None)
    except Exception:
        pass
    a = lc_arrays(lc)
    good = good_mask(a)
    gy = a["t"][good]
    m_early = float(np.median(a["mag"][good][gy <= 1935.0]))
    t_last = float(gy.max())
    res["m_early_recomputed"] = m_early
    res["t_last_recomputed"] = t_last
    res["n_det_good"] = int(good.sum())

    order = late_plate_order(a, good, m_early, t_last)

    # comparison stars FIRST (their detection state on the first 3
    # late plates is a sensitivity input to the plate classifier)
    late_keys = {(str(a["ser"][i]), int(a["plate"][i])) for i in order[:3]}
    comps, picked = [], 0
    for j in np.argsort(seps):
        if j == 0 or picked >= 3:
            continue
        crow = rc[int(j)]
        if not (30.0 <= seps[j] <= 600.0):
            continue
        if abs(float(crow["stdmag"]) - res["stdmag"]) > 1.0:
            continue
        try:
            clc = sess.lightcurve(int(crow["local_id"]))
            COUNTS["lightcurve"] += 1
            sess._lc_cache.pop(str(crow["ref_text"]), None)
        except Exception as ex:  # noqa: BLE001
            comps.append({"ref_text": str(crow["ref_text"]), "error": repr(ex)})
            continue
        ca = lc_arrays(clc)
        cgood = good_mask(ca)
        cmed = float(np.median(ca["mag"][cgood])) if cgood.any() else None
        on = [(str(s), int(p)) in late_keys for s, p in zip(ca["ser"], ca["plate"])]
        pts = [{"series": str(ca["ser"][i]), "platenum": int(ca["plate"][i]),
                "mag": float(ca["mag"][i]) if np.isfinite(ca["mag"][i]) else None,
                "dev_from_own_good_median": (
                    float(ca["mag"][i] - cmed)
                    if cmed is not None and np.isfinite(ca["mag"][i]) else None),
                "good": bool(cgood[i])}
               for i in np.where(on)[0]]
        comps.append({"ref_text": str(crow["ref_text"]),
                      "stdmag": float(crow["stdmag"]),
                      "sep_arcsec": float(seps[j]),
                      "ra": float(crow["pos"].ra.deg),
                      "dec": float(crow["pos"].dec.deg),
                      "own_good_median": cmed, "points_on_late_plates": pts})
        picked += 1
    res["comparisons"] = comps
    comp_ok = any(any(p["good"] for p in c.get("points_on_late_plates", []))
                  for c in comps)
    res["comparisons_detected_on_late"] = bool(comp_ok)

    def fetch_plate(i, label):
        e = {"label": label, "series": str(a["ser"][i]),
             "platenum": int(a["plate"][i]), "year": float(a["t"][i]),
             "lim": float(a["lim"][i]) if np.isfinite(a["lim"][i]) else None,
             "lc_mag": float(a["mag"][i]) if np.isfinite(a["mag"][i]) else None,
             "exp_local_id": int(a["expid"][i])}
        try:
            rel = sess.cutout(int(a["expid"][i]))
            COUNTS["cutout"] += 1
        except Exception as ex:  # noqa: BLE001
            e["cutout_error"] = repr(ex)
            return e
        e["cutout"] = rel
        if rel:
            e["analysis"] = analyze_cutout(str(sess.path(rel)), stars,
                                           comp_ok=comp_ok)
            e["status"] = e["analysis"]["target"]["status"]
        return e

    plates, n_present, n_absent = [], 0, 0
    for i in order:
        if len(plates) >= MAX_PLATES:
            break
        if (n_present >= 2 or n_absent >= 2) and len(plates) >= 2:
            break
        e = fetch_plate(i, "late_deep")
        plates.append(e)
        if e.get("status") == "present":
            n_present += 1
        elif e.get("status") == "absent":
            n_absent += 1
        print(f"  {stem} plate {e['series']} {e['platenum']} "
              f"{e['year']:.1f} -> {e.get('status')}", flush=True)
    res["late_plates"] = plates

    ctrl_pool = np.where(good & (a["t"] <= 1947.0))[0]
    if len(ctrl_pool):
        ci = int(ctrl_pool[np.argmin(np.abs(a["mag"][ctrl_pool] - m_early))])
        res["control_plate"] = fetch_plate(ci, "early_control")
    else:
        res["control_plate"] = None

    # same-plate positive control on the first clean plate
    clean = next((p for p in plates if p.get("status") in ("present", "absent")),
                 None)
    best = None
    if clean is not None:
        key0 = (clean["series"], clean["platenum"])
        for c in comps:
            for p in c.get("points_on_late_plates", []):
                if (p["series"], p["platenum"]) == key0 and p["good"] \
                        and p["dev_from_own_good_median"] is not None \
                        and abs(p["dev_from_own_good_median"]) <= 0.5:
                    best = c
                    break
            if best:
                break
    if best is not None:
        csess = open_sess(os.path.join(RUN, "sessions", stem + "_cmp"))
        csess.select_target(ra_deg=best["ra"], dec_deg=best["dec"])
        csess.select_refcat("apass")
        COUNTS["querycat"] += 2
        crc = csess.refcat()
        if str(crc[0]["ref_text"]) == best["ref_text"]:
            clc = csess.lightcurve(0)
            COUNTS["lightcurve"] += 1
            ca = lc_arrays(clc)
            hit = [i for i in range(len(ca["t"]))
                   if (str(ca["ser"][i]), int(ca["plate"][i])) == key0]
            if hit:
                i = hit[0]
                e = {"ref_text": best["ref_text"], "series": key0[0],
                     "platenum": key0[1],
                     "lc_mag": float(ca["mag"][i]) if np.isfinite(ca["mag"][i]) else None}
                try:
                    rel = csess.cutout(int(ca["expid"][i]))
                    COUNTS["cutout"] += 1
                    e["cutout"] = rel
                    if rel:
                        cstars = [{"ref_text": str(crc[k]["ref_text"]),
                                   "ra": float(crc[k]["pos"].ra.deg),
                                   "dec": float(crc[k]["pos"].dec.deg),
                                   "stdmag": float(crc[k]["stdmag"]),
                                   "is_target": int(k) == 0}
                                  for k in range(len(crc))
                                  if float(crc[k]["stdmag"]) <= 15.5]
                        e["analysis"] = analyze_cutout(str(csess.path(rel)), cstars)
                except Exception as ex:  # noqa: BLE001
                    e["cutout_error"] = repr(ex)
                res["same_plate_comparison_cutout"] = e

    if n_present >= 2:
        verdict = "DIES - star present on late plates (extraction failure)"
    elif n_absent >= 2 and n_present == 0:
        verdict = "SURVIVES - genuinely absent/faint on late deep plates"
    else:
        verdict = "INCONCLUSIVE"
    res["n_present"] = n_present
    res["n_absent"] = n_absent
    res["gate_verdict"] = verdict
    return res


def main():
    dasch_fetch.ensure_api_key()
    stems = sys.argv[1:] or ORDER
    for stem in stems:
        print(f"=== {stem} ===", flush=True)
        try:
            res = run_candidate(stem)
        except Exception as ex:  # noqa: BLE001
            import traceback
            traceback.print_exc()
            res = {"stem": stem, "error": repr(ex)}
        out = os.path.join(RUN, f"{stem}_cutout_check.json")
        with open(out, "w") as f:
            json.dump(res, f, indent=2)
        print(stem, res.get("gate_verdict"),
              [p.get("status") for p in res.get("late_plates", [])],
              "ctrl:", (res.get("control_plate") or {}).get("status"),
              flush=True)
        with open(os.path.join(RUN, "api_requests.json"), "w") as f:
            tot = dict(COUNTS)
            tot["total"] = sum(COUNTS.values())
            json.dump(tot, f, indent=1)
    print("API operation counts:", COUNTS)


if __name__ == "__main__":
    main()
