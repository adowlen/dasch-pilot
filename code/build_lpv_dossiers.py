#!/usr/bin/env python3
"""Build critique-ready dossiers for the LPV slice's top candidates.

Selection (from runs/2026-12-21-lpv-slice/lpv_summary.json): period
changers first, then candidate new LPVs by folded amplitude, then
known LPVs whose VSX period disagrees with the DASCH full-baseline
period by > 5% (modern-vs-plate-era period evidence), up to --max
dossiers (default 4), one per source.

Each dossier follows the critique-stage.md checklist as far as the
data allows: identity, pre-cut census (refetched from the session
cache), per-cut rejection summary (from the screen's recorded counts,
detections-only), post-cut statistics plus the full Lomb-Scargle and
era-split results, the extreme points (5 brightest + 5 faintest
survivors) with full plate metadata and bit-decoded AFLAGS,
nearest-in-time normal points, cutouts of one bright-phase and one
faint-phase plate (central vs border summary), comparison-star
behavior, VSX cross-match (vsx.aavso.org query.votable route), nearest
refcat neighbor / splitting check, and look-elsewhere accounting.

Outputs: candidates/lpv_<field>_<lid>_<kind>_dossier.md
"""

import argparse
import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-lpv-slice")
SESS_ROOT = os.path.join(RUN_DIR, "sessions")
CAND_DIR = os.path.join(RUN_DIR, "candidates")
OUT_DIR = os.path.join(PROJECT, "candidates")
os.makedirs(OUT_DIR, exist_ok=True)

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
from astropy import units as u  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402

import run_field_screen as R  # noqa: E402
import analyze_lpv as AL  # noqa: E402
from daschlab import open_session  # noqa: E402
from daschlab.photometry import AFlags  # noqa: E402

FLAG_NAMES = {}
for _f in AFlags:
    _v = int(_f)
    if _v > 0 and (_v & (_v - 1)) == 0:
        FLAG_NAMES[_v] = _f.name


def decode_aflags(v):
    names = [name for bit, name in sorted(FLAG_NAMES.items()) if v & bit]
    return "+".join(names) if names else "none"


def fmt(x, nd=3):
    if x is None:
        return "n/a"
    try:
        return f"{float(x):.{nd}f}"
    except Exception:
        return str(x)


def year_to_date(y):
    from astropy.time import Time

    return Time(float(y), format="decimalyear").utc.iso[:10]


def nearest_vsx_entry(ra_deg, dec_deg):
    """Nearest VSX entry at any distance, parsed from the cached cone
    XML that AL.vsx_cone fetched (the service ignores the radius
    parameter and returns its default cone, ~15-20 arcmin)."""
    import math
    import re

    cache = os.path.join(AL.VSX_CACHE, f"{ra_deg:.4f}_{dec_deg:.4f}.xml")
    if not os.path.exists(cache):
        return None
    text = open(cache, encoding="utf-8", errors="ignore").read()
    best = None
    for row in re.findall(r"<TR>(.*?)</TR>", text, re.S):
        cells = re.findall(r"<TD>(.*?)</TD>", row)
        if len(cells) < 12:
            continue
        try:
            cra, cdec = [float(x) for x in cells[3].split(",")]
            period = float(cells[11])
        except Exception:
            continue
        dra = (cra - ra_deg) * math.cos(math.radians(dec_deg)) * 3600.0
        ddec = (cdec - dec_deg) * 3600.0
        sep = math.hypot(dra, ddec)
        if best is None or sep < best["sep_arcsec"]:
            best = {"name": cells[1], "type": cells[4],
                    "period_d": period, "sep_arcsec": sep}
    return best


def load_stats(field):
    stats = {}
    with open(os.path.join(RUN_DIR, f"stats_{field}.jsonl")) as f:
        for line in f:
            if line.strip():
                d = json.loads(line)
                stats[d["local_id"]] = d
    return stats


def pick(summary, max_dossiers):
    """Slot-based selection, amplitude-ranked within each slot:
    up to 2 period changers (post-series-check verdicts), then the
    strongest era-disagreement case whose eras both detect a period
    but which is not a formal changer (alias-flagged cases land here),
    then the best remaining new-LPV candidates, then known-LPV period
    mismatches. Slot logic exists because the raw changer list is
    dominated by era-incoherent semi-regular variables; amplitude is
    the crudest reliability rank available before dossiers."""
    cands = summary["periodic_candidates"]
    by_amp = lambda c: -(c["folded_amplitude_mag"] or 0)  # noqa: E731
    changers = sorted((c for c in cands if c.get("period_changer")),
                      key=by_amp)
    era_dis = sorted(
        (c for c in cands
         if not c.get("period_changer")
         and c.get("era_split") and c["era_split"].get("both_eras_detected")
         and (c["era_split"].get("delta_frac") or 0) > 0.05),
        key=by_amp)
    news = sorted(
        (c for c in cands if c["classification"] == "candidate_new_lpv"),
        key=by_amp)
    mismatch = [
        c for c in cands
        if c["classification"] == "known_lpv_recovered"
        and (c.get("vsx_period_frac_diff") or 0) > 0.05
    ]
    picked = []
    seen = set()

    def take(group, kind, limit):
        n = 0
        for c in group:
            key = (c["field"], c["local_id"])
            if key in seen or len(picked) >= max_dossiers or n >= limit:
                continue
            seen.add(key)
            picked.append((c, kind))
            n += 1

    take(changers, "period_changer", 2)
    take(era_dis, "era_disagreement", 1)
    take(news, "new_lpv", max_dossiers)
    take(mismatch, "known_lpv", max_dossiers)
    take(changers, "period_changer", max_dossiers)
    return picked


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=4)
    ap.add_argument("--only", default=None,
                    help="build one dossier: FIELD:LOCAL_ID:KIND, "
                         "bypassing the slot picker")
    ap.add_argument("--cutouts", action="store_true",
                    help="fetch cutouts for every dossier (default: all)")
    args = ap.parse_args()

    with open(os.path.join(RUN_DIR, "lpv_summary.json")) as f:
        summary = json.load(f)
    window_checks = {}
    wc_path = os.path.join(RUN_DIR, "window_check.json")
    if os.path.exists(wc_path):
        for w in json.load(open(wc_path)):
            window_checks[(w["field"], w["local_id"])] = w
    if args.only:
        f0, l0, k0 = args.only.split(":")
        match = [c for c in summary["periodic_candidates"]
                 if c["field"] == f0 and c["local_id"] == int(l0)]
        picks = [(match[0], k0)]
    else:
        picks = pick(summary, args.max)
    print("dossiers for:", [(c["field"], c["local_id"], k) for c, k in picks])

    sessions = {}
    field_stats = {}
    field_meta = {}
    index = []
    for cand, kind in picks:
        field, lid = cand["field"], cand["local_id"]
        if field not in sessions:
            sess_dir = os.path.join(SESS_ROOT, field)
            try:
                sess = open_session(sess_dir, interactive=False)
            except TypeError:
                sess = open_session(sess_dir)
            meta = json.load(open(os.path.join(RUN_DIR, f"meta_{field}.json")))
            sess.select_target(ra_deg=meta["ra_deg"], dec_deg=meta["dec_deg"])
            sess.select_refcat("apass")
            sessions[field] = sess
            field_stats[field] = load_stats(field)
            field_meta[field] = meta
        meta = field_meta[field]
        sess = sessions[field]
        stats = field_stats[field]
        rec = stats[lid]
        rc = sess.refcat()
        rc_by_id = {int(r["local_id"]): r for r in rc}
        row = rc_by_id[lid]
        exposures = sess.exposures()
        exp_by_id = {int(e["local_id"]): e for e in exposures}

        lc = sess.lightcurve(lid)
        try:
            sess._lc_cache.pop(str(row["ref_text"]), None)
        except Exception:
            pass
        t_all = np.asarray(lc["time"].decimalyear, dtype=float)
        mag_all = R.col_as_float(lc, "magcal_magdep")
        rms_all = R.col_as_float(lc, "magcal_magdep_rms")
        afl_all = R.col_as_int(lc, "aflags")
        ser_all = R.col_as_str(lc, "series")
        plate_all = R.col_as_int(lc, "platenum")
        exp_all = R.col_as_int(lc, "exp_local_id")

        z = np.load(os.path.join(CAND_DIR, f"{field}_src_{lid:03d}.npz"),
                    allow_pickle=True)
        t, m, rr = z["t"], z["mag"], z["rms"]
        med = float(np.median(m))
        order_t = np.argsort(t)

        # extremes: 5 brightest + 5 faintest survivors
        by_mag = np.argsort(m)
        extreme_sorted_idx = list(by_mag[:5]) + list(by_mag[-5:])
        extreme_set = set(int(i) for i in extreme_sorted_idx)

        # map survivor sorted-position -> raw lc index by matching time+mag
        # (survivors were saved sorted by time; rebuild raw indices by
        # recomputing cuts exactly as the screen did)
        det = np.isfinite(mag_all)
        d_idx = np.where(det)[0]
        c1 = (afl_all[d_idx] & R.STANDARD_BAD) != 0
        surv = d_idx[~c1]
        if len(surv):
            pos = lc["pos"][surv]
            mean_pos = SkyCoord(np.nanmean(pos.ra.deg),
                                np.nanmean(pos.dec.deg), unit=u.deg)
            far = np.asarray(mean_pos.separation(pos).arcsec > 15.0)
            surv = surv[~far]
        c3 = (afl_all[surv] & R.DEFECT) != 0
        surv = surv[~c3]
        surv_t = t_all[surv]
        srt = np.argsort(surv_t)
        surv_sorted = surv[srt]

        def raw_of_survivor_pos(k):
            return int(surv_sorted[k])

        # extremes are indices into the time-sorted survivor arrays saved
        # in the npz (t, m sorted by t). by_mag indexes the npz order.
        extreme_raw = {}
        for i in extreme_sorted_idx:
            extreme_raw[int(i)] = raw_of_survivor_pos(int(i))

        normals = set()
        for i in extreme_raw:
            for kk in range(i - 1, -1, -1):
                if abs(m[kk] - med) < 0.3:
                    normals.add(kk)
                    break
            for kk in range(i + 1, len(m)):
                if abs(m[kk] - med) < 0.3:
                    normals.add(kk)
                    break

        def row_line(surv_pos):
            raw = raw_of_survivor_pos(surv_pos)
            e = exp_by_id.get(int(exp_all[raw]))
            cls = str(e["class"]) if e is not None else "?"
            return (
                f"| {t_all[raw]:.2f} ({year_to_date(t_all[raw])}) "
                f"| {mag_all[raw]:.2f} | {fmt(rms_all[raw])} "
                f"| {ser_all[raw]} {int(plate_all[raw])} | exp {int(exp_all[raw])} "
                f"| class {cls} | {decode_aflags(int(afl_all[raw]))} |"
            )

        # comparison stars: quiet, similar magnitude, same field
        screened = [r for r in stats.values() if r.get("status") == "screened"]
        pool = [
            r for r in screened
            if r["local_id"] != lid and r["n_det_post"] >= 60
            and abs(r["mag_median"] - med) <= 0.75
            and os.path.exists(os.path.join(
                CAND_DIR, f"{field}_src_{r['local_id']:03d}.npz"))
        ]
        pool.sort(key=lambda r: r["robust_sigma"])
        comps = []
        extreme_plates = {
            (str(ser_all[raw_of_survivor_pos(i)]),
             int(plate_all[raw_of_survivor_pos(i)])) for i in extreme_raw
        }
        for comp in pool[:2]:
            cz = np.load(os.path.join(
                CAND_DIR, f"{field}_src_{comp['local_id']:03d}.npz"),
                allow_pickle=True)
            on = np.array([(str(s), int(p)) in extreme_plates
                           for s, p in zip(cz["series"], cz["platenum"])])
            comps.append({
                "ref_text": comp["ref_text"], "local_id": comp["local_id"],
                "mag_median": comp["mag_median"],
                "robust_sigma": comp["robust_sigma"],
                "n_on_extreme_plates": int(on.sum()),
                "devs": ([round(float(comp["mag_median"] - x), 2)
                          for x in cz["mag"][on][:10]] if on.sum() else []),
            })

        # nearest refcat neighbor
        pos = row["pos"]
        seps = np.asarray(pos.separation(rc["pos"]).arcsec, dtype=float)
        self_rows = np.where(np.asarray(rc["local_id"]) == lid)[0]
        seps[self_rows] = np.inf
        nn = int(np.argmin(seps))

        # cutouts: brightest + faintest surviving points
        cutout_lines = []
        picks_exp = []
        if len(by_mag):
            picks_exp.append(("brightest survivor", int(by_mag[0])))
            picks_exp.append(("faintest survivor", int(by_mag[-1])))
        for label, i in picks_exp:
            raw = raw_of_survivor_pos(i)
            try:
                rel = sess.cutout(int(exp_all[raw]))
            except Exception as e:  # noqa: BLE001
                cutout_lines.append(
                    f"- {label} (exp {int(exp_all[raw])}, "
                    f"{ser_all[raw]} {int(plate_all[raw])}, "
                    f"{year_to_date(t_all[raw])}, mag {mag_all[raw]:.2f}): "
                    f"cutout call failed: {e!r}")
                continue
            if rel is None:
                cutout_lines.append(
                    f"- {label} (exp {int(exp_all[raw])}): no cutout available.")
                continue
            path = os.path.join(sess_dir, rel)
            try:
                from astropy.io import fits

                data = fits.getdata(path).astype(float)
                h, w = data.shape
                cy, cx = h // 2, w // 2
                center = np.nanmedian(data[cy - 5:cy + 6, cx - 5:cx + 6])
                border = np.nanmedian(np.concatenate([
                    data[:3, :].ravel(), data[-3:, :].ravel(),
                    data[:, :3].ravel(), data[:, -3:].ravel()]))
                peak = np.nanmax(data[cy - 10:cy + 11, cx - 10:cx + 11])
                cutout_lines.append(
                    f"- {label} (exp {int(exp_all[raw])}, "
                    f"{ser_all[raw]} {int(plate_all[raw])}, "
                    f"{year_to_date(t_all[raw])}, mag {mag_all[raw]:.2f}): "
                    f"cutout `{rel}`, {w}x{h} px; central 11x11 median "
                    f"{center:.1f}, border median {border:.1f}, peak near "
                    f"center {peak:.1f} (plate-scan ADU; a real stellar image "
                    f"shows a strong central concentration, a defect "
                    f"typically does not center on the catalog position).")
            except Exception as e:  # noqa: BLE001
                cutout_lines.append(
                    f"- {label}: cutout at `{rel}` but FITS read failed: {e!r}")

        vsx_status, vsx_entries = AL.vsx_cone(rec["ra_deg"], rec["dec_deg"])
        nearest_vsx = nearest_vsx_entry(rec["ra_deg"], rec["dec_deg"])
        ls = cand["ls"]
        es = cand.get("era_split")
        fmeta = summary["fields"][field]

        # Build only the claim for the requested kind: the dict-literal
        # form dereferenced es (None when no era split exists) for the
        # changer strings even on new_lpv builds - crashed cyg 439 on
        # 2026-12-22. Lazy construction avoids that.
        if kind == "period_changer":
            claim = (
                f"secular period change: era-split Lomb-Scargle periods "
                f"{es['era1']['period_d']:.1f} d (era 1) vs "
                f"{es['era2']['period_d']:.1f} d (era 2), a "
                f"{es['delta_frac']*100:.1f}% change at "
                f"{es['delta_sigma']:.1f} sigma (era split on the "
                f"series-demeaned curve: "
                f"{'changer verdict survives' if cand.get('period_changer') else 'see series check'})")
        elif kind == "era_disagreement":
            claim = (
                f"era-split period disagreement with both eras detecting "
                f"a period: {es['era1']['period_d']:.1f} d (era 1) vs "
                f"{es['era2']['period_d']:.1f} d (era 2), a "
                f"{es['delta_frac']*100:.1f}% difference; the full-baseline "
                f"period {ls['period_d']:.1f} d is alias-flagged and the "
                f"formal changer rule does not fire")
        elif kind == "new_lpv":
            claim = (
                f"candidate new long-period variable: period "
                f"{ls['period_d']:.1f} d, folded amplitude "
                f"{fmt(cand['folded_amplitude_mag'], 2)} mag, no VSX entry "
                f"within 20 arcsec")
        elif kind == "known_lpv":
            claim = (
                f"known LPV whose DASCH century period "
                f"({ls['period_d']:.1f} d) disagrees with the VSX catalog "
                f"period by {fmt((cand.get('vsx_period_frac_diff') or 0)*100, 1)}%")
        else:
            raise ValueError(f"unknown dossier kind {kind!r}")

        lines = []
        lines.append(f"# Candidate Dossier: {rec['ref_text']} "
                     f"(field {field}, local_id {lid}) - LPV {kind}")
        lines.append("")
        lines.append(f"**Claim under critique:** {claim}.")
        lines.append("")
        lines.append("## 1. Target identity")
        lines.append(f"- Refcat text: {rec['ref_text']}; APASS ref number "
                     f"{rec['ref_number']}; local_id {lid} in the {field} "
                     f"field session (LPV slice, Dec 21, 2026).")
        lines.append(f"- Coordinates (APASS): RA {rec['ra_deg']:.5f} deg, "
                     f"Dec {rec['dec_deg']:.5f} deg.")
        lines.append(f"- APASS stdmag {fmt(rec['stdmag'], 2)}, color "
                     f"{fmt(rec['color'], 2)} (red-giant band selection: "
                     f"stdmag 9.5-15.5, color >= 0.9 or unclassified).")
        lines.append("- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog.")
        lines.append("")
        lines.append("## 2. Light curve, pre-cut")
        lines.append(f"- Rows returned: {rec['n_rows']}; measured detections "
                     f"(`magcal_magdep` finite): {rec['n_det_raw']}; "
                     f"non-detection (limiting-mag) rows: {rec['n_nondet']}.")
        lines.append(f"- Time span of surviving detections: "
                     f"{rec['t_span'][0]:.2f} to {rec['t_span'][1]:.2f}.")
        lines.append("")
        lines.append("## 3. Rejection summary (counts on detections, in cut order)")
        nd = max(rec["n_det_raw"], 1)
        lines.append(f"- Standard AFLAGS (bits 7/12/13/14/16, 1-based): "
                     f"{rec['rej_standard_aflags_det']} of {rec['n_det_raw']} "
                     f"detections rejected "
                     f"({rec['rej_standard_aflags_det']/nd*100:.1f}%).")
        lines.append(f"- Separation > 15 arcsec from mean position: "
                     f"{rec['rej_sep15_det']} rejected.")
        lines.append(f"- SUSPECTED_DEFECT: {rec['rej_defect_det']} rejected.")
        lines.append(f"- Surviving detections: {rec['n_det_post']} "
                     f"(detection rejection rate "
                     f"{(1 - rec['n_det_post']/nd)*100:.1f}%). Meteor-series "
                     f"points among survivors: {rec.get('n_meteor_points')}.")
        lines.append("")
        lines.append("## 4. Post-cut statistics and periodicity")
        lines.append(f"- Median {rec['mag_median']:.3f} mag; MAD "
                     f"{rec['mag_mad']:.3f}; robust sigma "
                     f"{rec['robust_sigma']:.3f}; IQR {rec['mag_iqr']:.3f}; "
                     f"full range {rec['mag_range'][0]:.2f} to "
                     f"{rec['mag_range'][1]:.2f}.")
        lines.append(f"- Excess scatter vs the {field} field noise model: "
                     f"{fmt(cand['excess_scatter'], 2)}x; reduced chi-square "
                     f"{fmt(rec['chi2_red'], 1)} on {rec['n_err']} "
                     f"error-bearing points; Stetson J "
                     f"{fmt(rec.get('stetson_j'), 2)}.")
        lines.append(f"- Lomb-Scargle (periods 80-2000 d, surviving "
                     f"detections): best period {ls['period_d']:.1f} +/- "
                     f"{ls['sigma_p_d']:.1f} d, power {ls['power']:.3f}, "
                     f"Baluev FAP {ls['fap']:.2e}; folded amplitude "
                     f"{fmt(cand['folded_amplitude_mag'], 2)} mag "
                     f"(12-bin median range).")
        if cand.get("alias_of_d"):
            lines.append(f"- ALIAS WARNING: the best period is within 1% of "
                         f"{cand['alias_of_d']} d, a seasonal-sampling alias.")
        if es:
            lines.append(f"- Era split at {es['t_split']:.1f}: era 1 period "
                         f"{es['era1']['period_d']:.1f} +/- "
                         f"{es['era1']['sigma_p_d']:.1f} d (n="
                         f"{es['era1']['n']}, {es['era1']['span_yr']:.0f} yr); "
                         f"era 2 period {es['era2']['period_d']:.1f} +/- "
                         f"{es['era2']['sigma_p_d']:.1f} d (n="
                         f"{es['era2']['n']}, {es['era2']['span_yr']:.0f} yr); "
                         f"delta {es['delta_p_d']:.1f} d = "
                         f"{es['delta_frac']*100:.1f}% at "
                         f"{es['delta_sigma']:.1f} sigma. Changer rule "
                         f"(>3 sigma, >2%, both eras FAP < 0.05): "
                         f"{'FIRES' if es['changer'] else 'does not fire'}.")
        else:
            lines.append("- Era split not possible (insufficient points or span in one era).")
        if rec.get("trend_nometeor"):
            lines.append(f"- Century trend (context, not the claim): "
                         f"{rec['trend_nometeor']['slope_mag_per_yr']*100:+.2f} "
                         f"mag/century without meteor plates.")
        sc = cand.get("series_check")
        if sc:
            dl = sc["demeaned_ls"]
            lines.append(f"- Series-offset check (per-series medians "
                         f"subtracted, then identical LS): period "
                         f"{dl['period_d']:.1f} d, power {dl['power']:.3f}, "
                         f"FAP {dl['fap']:.2e}; series-explained verdict: "
                         f"{sc['series_explained']}. Per-series medians: "
                         + "; ".join(
                             f"{s}: {v['median_mag']:.2f} (n={v['n']})"
                             for s, v in sc["per_series_medians"].items())
                         + ".")
            des = sc.get("demeaned_era_split")
            if des:
                lines.append(f"- Era split on the demeaned curve: era 1 "
                             f"{des['era1']['period_d']:.1f} d (FAP "
                             f"{des['era1']['fap']:.1e}), era 2 "
                             f"{des['era2']['period_d']:.1f} d (FAP "
                             f"{des['era2']['fap']:.1e}); changer verdict on "
                             f"demeaned data: {des['changer']}.")
        wc = window_checks.get((field, lid))
        if wc:
            lines.append(f"- Window/shuffle check (20 magnitude shuffles at "
                         f"the true observation times): real power "
                         f"{wc['real_power']:.3f}; shuffle best-power mean "
                         f"{wc['shuffle_best_power_mean']:.3f}, max "
                         f"{wc['shuffle_best_power_max']:.3f}; shuffles "
                         f"peaking near this period at >= 80% of real power: "
                         f"{wc['shuffles_with_near_peak_ge_80pct']}/20.")
        lines.append("")
        lines.append("## 5. Extreme points (brightest and faintest survivors)")
        lines.append("| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |")
        lines.append("|---|---|---|---|---|---|---|")
        for i in sorted(extreme_raw, key=lambda k: t[k]):
            lines.append(row_line(i) + (
                " brightest survivor" if i == int(by_mag[0]) else
                " faintest survivor" if i == int(by_mag[-1]) else ""))
        lines.append("")
        lines.append("Nearest-in-time normal points (|dev| < 0.3 mag) for context:")
        lines.append("| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS (decoded) |")
        lines.append("|---|---|---|---|---|---|---|")
        for i in sorted(normals, key=lambda k: t[k]):
            lines.append(row_line(i))
        lines.append("")
        lines.append("Red-emulsion caution: plates whose logbook class contains "
                     "the digit \"2\" used red-sensitive emulsions; the class of "
                     "every extreme plate is in the tables above.")
        lines.append("")
        lines.append("## 6. Plate cutouts")
        lines.extend(cutout_lines if cutout_lines else
                     ["- No cutouts attempted."])
        lines.append("")
        lines.append("## 7. Comparison stars")
        if comps:
            for c in comps:
                lines.append(f"- {c['ref_text']} (local_id {c['local_id']}): "
                             f"median {c['mag_median']:.3f}, robust sigma "
                             f"{c['robust_sigma']:.3f}; points on this "
                             f"candidate's extreme plates: "
                             f"{c['n_on_extreme_plates']}; their deviations "
                             f"from their own median on those plates (mag, "
                             f"positive = brighter): {c['devs']}.")
        else:
            lines.append("- No suitable comparison source (similar magnitude, "
                         ">= 60 points, saved arrays) was available in this field.")
        lines.append("")
        lines.append("## 8. Catalog cross-match")
        lines.append(f"- {vsx_status}")
        for e in vsx_entries:
            lines.append(f"  - {e['name']}: type {e['type']}, period "
                         f"{e['period_d']:.2f} d, sep {e['sep_arcsec']} arcsec, "
                         f"max {e['max_mag']}, min {e['min_mag']}, spectral "
                         f"{e['spec_type']}.")
        if nearest_vsx:
            lines.append(f"- Nearest VSX entry at any distance: "
                         f"{nearest_vsx['name']} (type "
                         f"{nearest_vsx['type']}, period "
                         f"{nearest_vsx['period_d']:.2f} d) at "
                         f"{nearest_vsx['sep_arcsec']:.0f} arcsec. In crowded "
                         f"plane fields, a bright variable within ~30-60 "
                         f"arcsec is a photometric contamination suspect for "
                         f"a faint target; compare its period (and harmonics) "
                         f"with this candidate's before crediting novelty.")
        lines.append("- Gaia DR3 variability tables could not be queried: the "
                     "ESA and AIP TAP services returned 503 from this "
                     "environment on 2026-12-21 (CDS Vizier/SIMBAD 404). "
                     "Novelty statements in this dossier rest on VSX alone.")
        lines.append(f"- Nearest refcat neighbor: {str(rc[nn]['ref_text'])} at "
                     f"{float(seps[nn]):.1f} arcsec. Source-splitting risk is "
                     f"material only if a neighbor sits within ~15-30 arcsec.")
        lines.append(f"- Candidate APASS color {fmt(rec['color'], 2)}; see the "
                     f"red-emulsion note in section 5.")
        lines.append("")
        lines.append("## 9. Look-elsewhere accounting")
        lines.append(f"- Field {field}: {fmeta['n_fetched']} eligible sources "
                     f"fetched (of {meta['refcat_sources']} "
                     f"refcat sources; eligibility in the run report), "
                     f"{fmeta['n_screened']} screened, "
                     f"{fmeta['n_ge_min_det']} with >= 60 surviving detections, "
                     f"{fmeta['n_variable_candidates']} variable candidates "
                     f"period-searched in this field.")
        n_tot = sum(f["n_variable_candidates"]
                    for f in summary["fields"].values())
        lines.append(f"- All fields: {n_tot} variable candidates period-searched; "
                     f"{len(summary['periodic_candidates'])} with FAP < 0.01; "
                     f"this source's classification: "
                     f"{cand['classification']}"
                     f"{', period changer' if cand.get('period_changer') else ''}.")
        lines.append("")
        slug = f"lpv_{field}_{lid:03d}_{kind}"
        path = os.path.join(OUT_DIR, f"{slug}_dossier.md")
        with open(path, "w") as f:
            f.write("\n".join(lines) + "\n")
        print("wrote", path)
        index.append({"field": field, "local_id": lid, "kind": kind,
                      "dossier": path})

    idx_path = os.path.join(RUN_DIR, "dossier_index.json")
    if os.path.exists(idx_path):
        prior = json.load(open(idx_path))
        keys = {(p["field"], p["local_id"]) for p in prior}
        index = prior + [i for i in index
                         if (i["field"], i["local_id"]) not in keys]
    with open(idx_path, "w") as f:
        json.dump(index, f, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
