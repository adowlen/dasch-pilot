#!/usr/bin/env python3
"""Build critique-ready dossiers for the field screen's top candidates.

Selection: the #1 candidate of each non-empty signal type from
screen_summary.json first, then further candidates by type rank, up to
--max dossiers (default 5), one dossier per source (a source flagged by
two types gets one dossier naming both claims).

Each dossier follows the critique-stage.md checklist as far as the data
allows: identity, pre-cut census, per-cut rejection summary, post-cut
statistics (plus a Lomb-Scargle run for scatter candidates), the deviant
points with full plate metadata and nearest-in-time normal points,
comparison-star behavior on the same plates, refcat nearest-neighbor /
splitting check, VSX cross-match via Vizier (astroquery), the
red-emulsion check from the exposures logbook class, and
look-elsewhere accounting. Cutouts are attempted for the first
--cutout-dossiers dossiers (default 2): the FITS cutout of each
load-bearing plate is fetched through the session and summarized
(central concentration vs border), and its session-relative path is
recorded.

Outputs: candidates/src_<id>_<types>_dossier.md in the project folder,
plus a machine-readable candidates/index.json in the run folder.
"""

import argparse
import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-field-screen")
CAND_OUT = os.path.join(PROJECT, "candidates")
os.makedirs(CAND_OUT, exist_ok=True)

import numpy as np  # noqa: E402
from astropy import units as u  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
from astropy.timeseries import LombScargle  # noqa: E402

sys.path.insert(0, os.path.join(PROJECT, "code"))
import run_field_screen as R  # noqa: E402  (cut constants + helpers)
from daschlab import open_session  # noqa: E402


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


def survivor_indices(lc):
    """Recompute the screen's cuts; return (survivor raw indices, counts)."""
    mag = R.col_as_float(lc, "magcal_magdep")
    afl = R.col_as_int(lc, "aflags")
    det = np.isfinite(mag)
    d = np.where(det)[0]
    c1 = (afl[d] & R.STANDARD_BAD) != 0
    surv = d[~c1]
    counts = {"standard_aflags_det": int(c1.sum())}
    if len(surv):
        pos = lc["pos"][surv]
        mean_pos = SkyCoord(np.nanmean(pos.ra.deg), np.nanmean(pos.dec.deg), unit=u.deg)
        far = np.asarray(mean_pos.separation(pos).arcsec > 15.0)
        counts["sep15_det"] = int(far.sum())
        surv = surv[~far]
    c3 = (afl[surv] & R.DEFECT) != 0
    counts["defect_det"] = int(c3.sum())
    surv = surv[~c3]
    return surv, counts, det


def pick_candidates(summary, max_dossiers):
    cand = summary["candidates"]
    picked = {}  # local_id -> [types]
    order = []
    for kind in ("eruption", "scatter", "trend", "faint_episode"):
        if cand.get(kind):
            lid = cand[kind][0]["local_id"]
            if lid not in picked:
                picked[lid] = []
                order.append(lid)
            picked[lid].append(kind)
    # fill by rank across types
    rank = 1
    while len(order) < max_dossiers:
        added = False
        for kind in ("eruption", "scatter", "trend", "faint_episode"):
            lst = cand.get(kind) or []
            if rank < len(lst):
                lid = lst[rank]["local_id"]
                if lid not in picked:
                    picked[lid] = []
                    order.append(lid)
                if kind not in picked[lid]:
                    picked[lid].append(kind)
                added = True
                if len(order) >= max_dossiers:
                    break
        rank += 1
        if not added:
            break
    return [(lid, picked[lid]) for lid in order[:max_dossiers]]


def vsx_query(ra_deg, dec_deg, radius_arcsec=30):
    """VSX cross-match via Vizier (catalog B/vsx/vsx). Returns text."""
    try:
        from astroquery.vizier import Vizier

        v = Vizier(columns=["all"], row_limit=20)
        coord = SkyCoord(ra_deg, dec_deg, unit=u.deg)
        res = v.query_region(coord, radius=radius_arcsec * u.arcsec,
                             catalog="B/vsx/vsx")
        if not res or len(res) == 0:
            return "VSX (Vizier B/vsx/vsx): query returned no table."
        tab = res[0]
        if len(tab) == 0:
            return f"VSX (Vizier B/vsx/vsx): no entry within {radius_arcsec} arcsec."
        lines = [f"VSX (Vizier B/vsx/vsx): {len(tab)} entr(ies) within {radius_arcsec} arcsec:"]
        for row in tab:
            keep = {c: str(row[c]) for c in tab.colnames
                    if c.lower() in ("name", "type", "max", "min", "period", "epoch", "ra", "de")}
            lines.append(f"  - {keep}")
        return "\n".join(lines)
    except Exception as e:  # noqa: BLE001
        return f"VSX cross-match attempt failed: {e!r}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=5)
    ap.add_argument("--cutout-dossiers", type=int, default=2)
    ap.add_argument("--ids", type=str, default=None,
                    help="comma-separated local_ids to dossier instead of "
                         "the automatic picks; kinds are taken from each "
                         "source's candidate memberships in the summary")
    args = ap.parse_args()

    with open(os.path.join(RUN_DIR, "screen_summary.json")) as f:
        summary = json.load(f)
    stats = {}
    with open(os.path.join(RUN_DIR, "stats.jsonl")) as f:
        for line in f:
            if line.strip():
                d = json.loads(line)
                stats[d["local_id"]] = d

    if args.ids:
        picks = []
        for tok in args.ids.split(","):
            lid = int(tok)
            kinds = [k for k, lst in summary["candidates"].items()
                     if any(c["local_id"] == lid for c in lst)]
            picks.append((lid, kinds))
    else:
        picks = pick_candidates(summary, args.max)

    # stats.jsonl has no noise-model fields; recompute them exactly as
    # analyze_screen.py does so dossiers can quote excess scatter.
    import analyze_screen as A

    _screened = [r for r in stats.values() if r.get("status") == "screened"]
    _model = A.noise_model(_screened)
    for r in _screened:
        exp = A.expected_sigma(_model, r["mag_median"])
        r["expected_sigma"] = exp
        r["excess_scatter"] = (r["robust_sigma"] / exp) if exp else None
    print("dossiers for:", picks)

    try:
        sess = open_session(R.SESSION_ROOT, interactive=False)
    except TypeError:
        sess = open_session(R.SESSION_ROOT)
    sess.select_target(R.TARGET)
    sess.select_refcat(R.REFCAT)
    rc = sess.refcat()
    rc_by_id = {int(r["local_id"]): r for r in rc}
    exposures = sess.exposures()
    exp_by_id = {int(e["local_id"]): e for e in exposures}

    # comparison-star pool: quiet sources of similar brightness
    screened = [r for r in stats.values() if r.get("status") == "screened"]

    index = []
    for di, (lid, kinds) in enumerate(picks):
        rec = stats[lid]
        row = rc_by_id[lid]
        lc = sess.lightcurve(lid)
        try:
            sess._lc_cache.pop(str(row["ref_text"]), None)
        except Exception:
            pass
        surv, counts, det = survivor_indices(lc)
        t_all = np.asarray(lc["time"].decimalyear, dtype=float)
        mag_all = R.col_as_float(lc, "magcal_magdep")
        rms_all = R.col_as_float(lc, "magcal_magdep_rms")
        afl_all = R.col_as_int(lc, "aflags")
        ser_all = R.col_as_str(lc, "series")
        plate_all = R.col_as_int(lc, "platenum")
        exp_all = R.col_as_int(lc, "exp_local_id")
        lim_all = R.col_as_float(lc, "limiting_mag_local")

        t = t_all[surv]
        m = mag_all[surv]
        med = float(np.median(m))
        order_t = np.argsort(t)
        t_s, m_s = t[order_t], m[order_t]

        # --- deviant points per claim type ---
        deviant = {}  # raw index -> reason
        if "eruption" in kinds and rec.get("eruption"):
            for i in rec["eruption"]["points_idx"]:
                deviant[int(surv[order_t[i]])] = "eruption group point"
        if "faint_episode" in kinds and rec.get("faint_episode"):
            for i in rec["faint_episode"]["points_idx"]:
                deviant[int(surv[order_t[i]])] = "faint-episode point"
        if "scatter" in kinds:
            resid = np.abs(m - med)
            for j in np.argsort(resid)[-8:]:
                deviant[int(surv[j])] = "largest |residual| (scatter claim)"
        if "trend" in kinds:
            for j in list(order_t[:4]) + list(order_t[-4:]):
                deviant[int(surv[j])] = "trend endpoint sample (earliest/latest)"

        # nearest-in-time normal points for context
        normals = set()
        surv_sorted_raw = surv[order_t]
        pos_in_sorted = {int(raw): k for k, raw in enumerate(surv_sorted_raw)}
        for raw in deviant:
            k = pos_in_sorted[raw]
            for kk in range(k - 1, -1, -1):
                if abs(m_s[kk] - med) < 0.3:
                    normals.add(int(surv_sorted_raw[kk]))
                    break
            for kk in range(k + 1, len(m_s)):
                if abs(m_s[kk] - med) < 0.3:
                    normals.add(int(surv_sorted_raw[kk]))
                    break

        def row_line(raw):
            e = exp_by_id.get(int(exp_all[raw]))
            cls = str(e["class"]) if e is not None else "?"
            return (
                f"| {t_all[raw]:.2f} ({year_to_date(t_all[raw])}) "
                f"| {mag_all[raw]:.2f} | {fmt(rms_all[raw])} "
                f"| {ser_all[raw]} {int(plate_all[raw])} | exp {int(exp_all[raw])} "
                f"| class {cls} | {int(afl_all[raw])} |"
            )

        # --- comparison stars on the deviant plates ---
        dev_plates = {(str(ser_all[r]), int(plate_all[r])) for r in deviant}
        comps = []
        pool = [
            r for r in screened
            if r["local_id"] != lid
            and r["n_det_post"] >= 100
            and abs(r["mag_median"] - med) <= 0.75
        ]
        # quietness proxy: low robust_sigma for their magnitude handled in
        # the report via expected sigma from the summary noise model
        pool.sort(key=lambda r: r["robust_sigma"])
        for comp in pool[:2]:
            npz = np.load(os.path.join(R.RUN_DIR, "candidates", f"src_{comp['local_id']:03d}.npz"))
            c_ser, c_plate, c_mag = npz["series"], npz["platenum"], npz["mag"]
            on = np.array([(str(s), int(p)) in dev_plates for s, p in zip(c_ser, c_plate)])
            entry = {
                "local_id": comp["local_id"], "ref_text": comp["ref_text"],
                "mag_median": comp["mag_median"], "robust_sigma": comp["robust_sigma"],
                "n_on_deviant_plates": int(on.sum()),
                "devs_on_deviant_plates": (
                    [round(float(comp["mag_median"] - x), 2) for x in c_mag[on][:10]]
                    if on.sum() else []
                ),
            }
            comps.append(entry)

        # --- nearest neighbor (splitting check) ---
        pos = row["pos"]
        seps = np.asarray(pos.separation(rc["pos"]).arcsec, dtype=float)
        self_rows = np.where(np.asarray(rc["local_id"]) == lid)[0]
        seps[self_rows] = np.inf  # mask the source itself
        nn = int(np.argmin(seps))
        nn_sep = float(seps[nn])
        nn_text = str(rc[nn]["ref_text"])

        # --- Lomb-Scargle for scatter claims ---
        ls_text = "Not run (not a scatter candidate)."
        if "scatter" in kinds:
            try:
                ls = LombScargle(t_s, m_s, dy=np.where(np.isfinite(rms_all[surv][order_t]), rms_all[surv][order_t], rec["robust_sigma"]))
                freq, power = ls.autopower(minimum_frequency=1 / 30000.0, maximum_frequency=1 / 30.0, samples_per_peak=5)
                best = int(np.argmax(power))
                period = 1 / freq[best]
                fap = ls.false_alarm_probability(power[best])
                ls_text = (
                    f"Lomb-Scargle on surviving points: strongest period "
                    f"{period:.1f} d ({period/365.25:.2f} yr), power "
                    f"{power[best]:.3f}, analytic FAP {fap:.2e}. (Periods "
                    f"searched: 30 d to ~82 yr.)"
                )
            except Exception as e:  # noqa: BLE001
                ls_text = f"Lomb-Scargle failed: {e!r}"

        # --- cutouts for the first N dossiers ---
        cutout_lines = []
        if di < args.cutout_dossiers:
            tried = 0
            for raw in list(deviant)[:2]:
                tried += 1
                try:
                    rel = sess.cutout(int(exp_all[raw]))
                except Exception as e:  # noqa: BLE001
                    cutout_lines.append(f"- exp {int(exp_all[raw])} ({ser_all[raw]} {int(plate_all[raw])}): cutout call failed: {e!r}")
                    continue
                if rel is None:
                    cutout_lines.append(f"- exp {int(exp_all[raw])} ({ser_all[raw]} {int(plate_all[raw])}): no cutout available.")
                    continue
                path = os.path.join(R.SESSION_ROOT, rel)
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
                        f"- exp {int(exp_all[raw])} ({ser_all[raw]} {int(plate_all[raw])}, "
                        f"{year_to_date(t_all[raw])}): cutout `{rel}`, {w}x{h} px; "
                        f"central 11x11 median {center:.1f}, border median {border:.1f}, "
                        f"peak near center {peak:.1f} (plate-scan ADU; a real stellar "
                        f"image shows a strong central concentration, a defect "
                        f"typically does not center on the catalog position)."
                    )
                except Exception as e:  # noqa: BLE001
                    cutout_lines.append(f"- exp {int(exp_all[raw])}: cutout at `{rel}` but FITS read failed: {e!r}")
            if not cutout_lines:
                cutout_lines.append("- No deviant plates to cut out.")
        else:
            cutout_lines.append("- Not attempted for this dossier in this run (cutouts were fetched for the top dossiers only); plate references are in the deviant-points table.")

        claims = []
        if "eruption" in kinds:
            e = rec["eruption"]
            claims.append(f"eruption: {e['n_points']} points on {e['n_plates']} plates, max +{e['max_dev_mag']:.2f} mag above median, {e['t_start']:.2f}-{e['t_end']:.2f}")
        if "scatter" in kinds:
            claims.append(f"high scatter: robust sigma {rec['robust_sigma']:.3f} mag = {fmt(rec.get('excess_scatter'), 2)}x the field noise model at this magnitude; chi2_red {fmt(rec.get('chi2_red'), 1)} on {rec.get('n_err')} error-bearing points; Stetson J {fmt(rec.get('stetson_j'), 2)}")
        if "trend" in kinds:
            tn = rec["trend_nometeor"]
            direction = "dimming" if tn["slope_mag_per_yr"] > 0 else "brightening"
            claims.append(f"century trend ({direction}): Theil-Sen slope {tn['slope_mag_per_yr']*100:+.2f} mag/century without meteor plates (95% CI {tn['ci_lo']*100:+.2f} to {tn['ci_hi']*100:+.2f}), all-plates slope {rec['trend_all']['slope_mag_per_yr']*100:+.2f} mag/century")
        if "faint_episode" in kinds:
            f = rec["faint_episode"]
            claims.append(f"faint episode: {f['n_points']} points on {f['n_plates']} plates, max {f['max_dev_mag']:.2f} mag below median, {f['t_start']:.2f}-{f['t_end']:.2f}")

        rank_lines = []
        for kind in kinds:
            lst = summary["candidates"][kind]
            rnk = [c["local_id"] for c in lst].index(lid) + 1
            rank_lines.append(f"{kind}: rank {rnk} of {len(lst)} candidates")

        vsx = vsx_query(rec["ra_deg"], rec["dec_deg"])

        lines = []
        lines.append(f"# Candidate Dossier: {rec['ref_text']} (local_id {lid})")
        lines.append("")
        lines.append(f"**Claims under critique** ({'; '.join(kinds)}):")
        for c in claims:
            lines.append(f"- {c}")
        lines.append("")
        lines.append("## 1. Target identity")
        lines.append(f"- Refcat text: {rec['ref_text']}; APASS ref number {rec['ref_number']}; local_id {lid} in the RY Cnc field session (field center V* RY Cnc; refcat extract 517 sources).")
        lines.append(f"- Coordinates (APASS): RA {rec['ra_deg']:.5f} deg, Dec {rec['dec_deg']:.5f} deg.")
        lines.append(f"- APASS stdmag {fmt(rec['stdmag'], 2)}, color {fmt(rec['color'], 2)}.")
        lines.append(f"- Data: DASCH DR7 via daschlab 1.1.2, fetched 2026-12-21, APASS reference catalog.")
        lines.append("")
        lines.append("## 2. Light curve, pre-cut")
        lines.append(f"- Rows returned: {rec['n_rows']}; measured detections (`magcal_magdep` finite): {rec['n_det_raw']}; non-detection (limiting-mag) rows: {rec['n_nondet']}.")
        lines.append(f"- Time span of surviving detections: {rec['t_span'][0]:.2f} to {rec['t_span'][1]:.2f}.")
        lines.append("")
        lines.append("## 3. Rejection summary (counts on detections, in cut order)")
        lines.append(f"- Standard AFLAGS (bits 7/12/13/14/16, 1-based): {counts['standard_aflags_det']} of {rec['n_det_raw']} detections rejected ({counts['standard_aflags_det']/max(rec['n_det_raw'],1)*100:.1f}%).")
        lines.append(f"- Separation > 15 arcsec from mean position: {counts.get('sep15_det', 0)} rejected.")
        lines.append(f"- SUSPECTED_DEFECT: {counts.get('defect_det', 0)} rejected.")
        lines.append(f"- Surviving detections: {rec['n_det_post']} (detection rejection rate {(1 - rec['n_det_post']/max(rec['n_det_raw'],1))*100:.1f}%). Meteor-series points among survivors: {rec.get('n_meteor_points')}.")
        lines.append("")
        lines.append("## 4. Post-cut statistics")
        lines.append(f"- Median {rec['mag_median']:.3f} mag; MAD {rec['mag_mad']:.3f}; robust sigma {rec['robust_sigma']:.3f}; IQR {rec['mag_iqr']:.3f}; full range {rec['mag_range'][0]:.2f} to {rec['mag_range'][1]:.2f}.")
        lines.append(f"- Field noise model at this magnitude: expected sigma {fmt(rec.get('expected_sigma'))}; excess scatter {fmt(rec.get('excess_scatter'), 2)}x.")
        lines.append(f"- Chi-square vs constant: reduced chi2 {fmt(rec.get('chi2_red'), 1)} on {rec.get('n_err')} error-bearing points (of {rec['n_det_post']} survivors).")
        lines.append(f"- Stetson J {fmt(rec.get('stetson_j'), 2)}, K {fmt(rec.get('stetson_k'), 2)} on {rec.get('n_pairs_le5d')} pairs <= 5 d apart.")
        lines.append(f"- {ls_text}")
        if rec.get("trend_all"):
            lines.append(f"- Trends: all plates {rec['trend_all']['slope_mag_per_yr']*100:+.2f} mag/century; without meteor plates {rec['trend_nometeor']['slope_mag_per_yr']*100:+.2f} mag/century (95% CI {rec['trend_nometeor']['ci_lo']*100:+.2f} to {rec['trend_nometeor']['ci_hi']*100:+.2f}).")
        lines.append("")
        lines.append("## 5. Deviant points")
        lines.append("| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |")
        lines.append("|---|---|---|---|---|---|---|")
        for raw in sorted(deviant, key=lambda r_: t_all[r_]):
            lines.append(row_line(raw) + f" {deviant[raw]}")
        lines.append("")
        lines.append("Nearest-in-time normal points (|dev| < 0.3 mag) for context:")
        lines.append("| year (date) | mag | rms | plate | exposure | logbook class | AFLAGS |")
        lines.append("|---|---|---|---|---|---|---|")
        for raw in sorted(normals, key=lambda r_: t_all[r_]):
            lines.append(row_line(raw))
        lines.append("")
        lines.append("Red-emulsion caution: plates whose logbook class contains the digit \"2\" used red-sensitive emulsions; the class of every deviant plate is in the table above.")
        lines.append("")
        lines.append("## 6. Plate cutouts")
        lines.extend(cutout_lines)
        lines.append("")
        lines.append("## 7. Comparison stars")
        if comps:
            for c in comps:
                lines.append(f"- {c['ref_text']} (local_id {c['local_id']}): median {c['mag_median']:.3f}, robust sigma {c['robust_sigma']:.3f}; points on this candidate's deviant plates: {c['n_on_deviant_plates']}; their deviations from their own median on those plates (mag, positive = brighter): {c['devs_on_deviant_plates']}.")
        else:
            lines.append("- No suitable comparison source (similar magnitude, >=100 points) was available in the screened set.")
        lines.append("")
        lines.append("## 8. Catalog cross-match")
        lines.append(f"- {vsx}")
        lines.append(f"- Nearest refcat neighbor: {nn_text} at {nn_sep:.1f} arcsec. Source-splitting risk is material only if a neighbor sits within ~15-30 arcsec.")
        lines.append(f"- Candidate color (APASS) {fmt(rec['color'], 2)}; see the red-emulsion note in section 5.")
        lines.append("")
        lines.append("## 9. Look-elsewhere accounting")
        lines.append(f"- Screen population: {summary['n_sources_total']} refcat sources fetched; {summary['n_screened']} with >= 20 surviving detections got statistics; {summary['n_eligible_ge100']} with >= 100 surviving detections were candidate-eligible.")
        for rl in rank_lines:
            lines.append(f"- {rl}.")
        lines.append("")
        slug = f"src_{lid:03d}_" + "-".join(kinds)
        path = os.path.join(CAND_OUT, f"{slug}_dossier.md")
        with open(path, "w") as f:
            f.write("\n".join(lines) + "\n")
        print("wrote", path)
        index.append({"local_id": lid, "kinds": kinds, "dossier": path})

    with open(os.path.join(RUN_DIR, "dossier_index.json"), "w") as f:
        json.dump(index, f, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
