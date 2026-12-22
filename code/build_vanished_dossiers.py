#!/usr/bin/env python3
"""Build critique-ready dossiers for vanished-screen survivors.

Selection: candidates from runs/2026-12-21-vanished-screen/crossmatch.json
whose crossmatch_verdict is SURVIVES (UNRESOLVED included with
--include-unresolved). For each survivor this builder:

  - reopens the cached daschlab session and maps the load-bearing
    exposures: the last good detection, and the first deep-absence
    plate (earliest late row with limiting_mag_local >= M_early + 1
    after the last detection);
  - fetches both plate cutouts through the session and summarizes
    them (central concentration vs border, centroid offset - the
    src184 checker pattern);
  - checks comparison stars (nearest refcat neighbors of similar
    APASS magnitude) on the deep-absence plate from their cached
    light curves: a plate that detected them but not the candidate
    is evidence the absence is the star, not the plate;
  - writes a dossier following the critique-stage.md checklist,
    adapted to a vanishing claim.

Outputs: candidates/src_<id>_vanished_dossier.md and
runs/2026-12-21-vanished-screen/cutouts_<id>.json.
"""

import argparse
import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
SESSION_ROOT = os.path.join(PROJECT, "session")
RUN_DIR = os.path.join(PROJECT, "runs", "2026-12-21-vanished-screen")
CAND_OUT = os.path.join(PROJECT, "candidates")
os.makedirs(CAND_OUT, exist_ok=True)

import numpy as np  # noqa: E402
from astropy.io import fits  # noqa: E402
from astropy.time import Time  # noqa: E402

sys.path.insert(0, os.path.join(PROJECT, "code"))
import run_field_screen as R  # noqa: E402
import run_vanished_screen as V  # noqa: E402
from daschlab import open_session  # noqa: E402


def fmt(x, nd=3):
    if x is None:
        return "n/a"
    try:
        return f"{float(x):.{nd}f}"
    except Exception:
        return str(x)


def decode_aflags(afl):
    from daschlab.photometry import AFlags
    names = []
    for name in dir(AFlags):
        if name.startswith("_"):
            continue
        try:
            v = int(getattr(AFlags, name))
        except Exception:
            continue
        if v and (int(afl) & v) == v:
            names.append(name)
    return ", ".join(names) if names else "none"


def cutout_stats(path):
    data = fits.getdata(path).astype(float)
    h, w = data.shape
    cy, cx = h // 2, w // 2
    center = float(np.nanmedian(data[cy - 5:cy + 6, cx - 5:cx + 6]))
    peak = float(np.nanmax(data[cy - 10:cy + 11, cx - 10:cx + 11]))
    border = float(np.nanmedian(np.concatenate([
        data[:3, :].ravel(), data[-3:, :].ravel(),
        data[:, :3].ravel(), data[:, -3:].ravel()])))
    sub = data[cy - 20:cy + 21, cx - 20:cx + 21].copy()
    mad = float(np.nanmedian(np.abs(data - border))) or 1.0
    wts = np.clip(sub - (border + 2 * mad), 0, None)
    if wts.sum() > 0:
        yy, xx = np.mgrid[0:41, 0:41]
        cen_x = float((wts * xx).sum() / wts.sum()) - 20
        cen_y = float((wts * yy).sum() / wts.sum()) - 20
    else:
        cen_x = cen_y = None
    return {"shape": [int(w), int(h)], "center_median": center,
            "border_median": border, "peak_near_center": peak,
            "contrast_center_minus_border": center - border,
            "centroid_offset_px": [cen_x, cen_y]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--include-unresolved", action="store_true")
    ap.add_argument("--include-killed", action="store_true",
                    help="also dossier cross-match-KILLED candidates "
                         "(calibration exercise; the kill evidence is "
                         "included in the dossier)")
    args = ap.parse_args()

    stats = {}
    with open(os.path.join(RUN_DIR, "stats.jsonl")) as f:
        for line in f:
            line = line.strip()
            if line:
                d = json.loads(line)
                stats[d["local_id"]] = d
    with open(os.path.join(RUN_DIR, "screen_summary.json")) as f:
        summary = json.load(f)
    with open(os.path.join(RUN_DIR, "crossmatch.json")) as f:
        cross = {c["local_id"]: c for c in json.load(f)}

    wanted = ["SURVIVES"]
    if args.include_unresolved:
        wanted.append("UNRESOLVED")
    if args.include_killed:
        wanted.append("KILLED")
    wanted = tuple(wanted)
    survivors = [c for c in cross.values()
                 if c.get("crossmatch_verdict") in wanted]
    print(f"survivors to dossier: {[c['local_id'] for c in survivors]}")
    if not survivors:
        return

    try:
        sess = open_session(SESSION_ROOT, interactive=False)
    except TypeError:
        sess = open_session(SESSION_ROOT)
    sess.select_target("V* RY Cnc")
    sess.select_refcat("apass")
    rc = sess.refcat()
    rc_by_id = {int(r["local_id"]): r for r in rc}

    for centry in survivors:
        lid = centry["local_id"]
        rec = stats[lid]
        m_early = rec["m_early"]
        lc = sess.lightcurve(lid)
        try:
            sess._lc_cache.pop(rec["ref_text"], None)
        except Exception:
            pass
        t = np.asarray(lc["time"].decimalyear, dtype=float)
        mag = R.col_as_float(lc, "magcal_magdep")
        lim = R.col_as_float(lc, "limiting_mag_local")
        afl = R.col_as_int(lc, "aflags")
        ser = R.col_as_str(lc, "series")
        plate = R.col_as_int(lc, "platenum")
        expid = R.col_as_int(lc, "exp_local_id")

        det = np.isfinite(mag)
        d = np.where(det)[0]
        c1 = (afl[d] & R.STANDARD_BAD) != 0
        surv = d[~c1]
        if len(surv):
            pos = lc["pos"][surv]
            from astropy.coordinates import SkyCoord
            import astropy.units as u
            mp = SkyCoord(np.nanmean(pos.ra.deg), np.nanmean(pos.dec.deg),
                          unit=u.deg)
            far = np.asarray(mp.separation(pos).arcsec > 15.0)
            surv = surv[~far]
        c3 = (afl[surv] & R.DEFECT) != 0
        surv = surv[~c3]
        good = np.zeros(len(lc), dtype=bool)
        good[surv] = True

        # last good detection
        gi = np.where(good)[0]
        last_i = gi[np.argmax(t[gi])]
        # first deep absence after last detection
        deepabs = np.where((t >= V.LATE_MIN_YEAR)
                           & np.isfinite(lim)
                           & (lim >= m_early + V.DEPTH_MARGIN)
                           & (t > t[last_i] + 0.5))[0]
        first_abs_i = deepabs[np.argmin(t[deepabs])] if len(deepabs) \
            else None

        cut_info = {"local_id": lid}
        plates_to_fetch = [("last_detection", last_i)]
        if first_abs_i is not None:
            plates_to_fetch.append(("first_deep_absence", first_abs_i))
        for label, i in plates_to_fetch:
            entry = {"label": label, "series": str(ser[i]),
                     "platenum": int(plate[i]), "year": float(t[i]),
                     "exp_local_id": int(expid[i]),
                     "mag": (float(mag[i]) if np.isfinite(mag[i]) else None),
                     "limiting_mag_local": float(lim[i]),
                     "aflags": int(afl[i]),
                     "aflags_decoded": decode_aflags(afl[i])}
            try:
                rel = sess.cutout(int(expid[i]))
                entry["cutout"] = rel
                if rel:
                    entry["stats"] = cutout_stats(str(sess.path(rel)))
            except Exception as e:  # noqa: BLE001
                entry["cutout_error"] = repr(e)
            cut_info[label] = entry
        with open(os.path.join(RUN_DIR, f"cutouts_{lid}.json"), "w") as f:
            json.dump(cut_info, f, indent=2)

        # per-cut autopsy of the late window (raw detections by cut stage)
        autopsy = {}
        try:
            from astropy.coordinates import SkyCoord
            import astropy.units as u
            cdf_all = V.read_lightcurve(os.path.join(
                SESSION_ROOT, "lightcurves", rec["ref_text"] + ".ecsv"))
            ay = Time(cdf_all["time"].to_numpy(dtype=float),
                      format="jd").decimalyear
            amag = cdf_all["magcal_magdep"].to_numpy(dtype=float)
            aafl = cdf_all["aflags"].fillna(0).to_numpy(dtype=np.int64)
            ara = cdf_all["pos.ra"].to_numpy(dtype=float)
            adec = cdf_all["pos.dec"].to_numpy(dtype=float)
            adet = np.isfinite(amag)
            alate = ay >= V.LATE_MIN_YEAR
            ad = np.where(adet)[0]
            ac1 = (aafl[ad] & R.STANDARD_BAD) != 0
            asurv = ad[~ac1]
            autopsy["raw_late_det"] = int((adet & alate).sum())
            autopsy["late_after_standard"] = int(alate[asurv].sum())
            if len(asurv):
                amp = SkyCoord(np.nanmean(ara[asurv]),
                               np.nanmean(adec[asurv]), unit=u.deg)
                apos = SkyCoord(ara[asurv], adec[asurv], unit=u.deg)
                afar = np.asarray(amp.separation(apos).arcsec > 15.0)
                autopsy["late_removed_by_sep"] = int(
                    (afar & alate[asurv]).sum())
                asurv = asurv[~afar]
            ac3 = (aafl[asurv] & R.DEFECT) != 0
            autopsy["late_after_all_cuts"] = int(alate[asurv[~ac3]].sum())
            lm = amag[adet & alate]
            autopsy["raw_late_det_mag_median"] = (
                float(np.median(lm)) if len(lm) else None)
        except Exception as e:  # noqa: BLE001
            autopsy["error"] = repr(e)

        # comparison stars on the first deep-absence plate
        comp_lines = []
        if first_abs_i is not None:
            target_plate = (str(ser[first_abs_i]), int(plate[first_abs_i]))
            src_row = rc_by_id[lid]
            order = np.argsort([
                float(rc[i]["pos"].separation(src_row["pos"]).arcsec)
                for i in range(len(rc))])
            picked = 0
            for idx in order:
                crow = rc[int(idx)]
                if int(crow["local_id"]) == lid:
                    continue
                if abs(float(crow["stdmag"]) - rec["stdmag"]) > 1.0:
                    continue
                cdf = V.read_lightcurve(os.path.join(
                    SESSION_ROOT, "lightcurves",
                    str(crow["ref_text"]) + ".ecsv"))
                on = np.where(
                    (cdf["series"].fillna("").to_numpy(dtype=str)
                     == target_plate[0])
                    & (cdf["platenum"].fillna(0).to_numpy(dtype=np.int64)
                       == target_plate[1]))[0]
                cmags = cdf["magcal_magdep"].to_numpy(dtype=float)
                hits = [float(cmags[j]) for j in on if np.isfinite(cmags[j])]
                comp_lines.append(
                    f"- {crow['ref_text']} (APASS stdmag "
                    f"{float(crow['stdmag']):.2f}): "
                    + (f"detected on the plate at mag "
                       f"{', '.join(f'{h:.2f}' for h in hits)}"
                       if hits else "no detection row on the plate"))
                picked += 1
                if picked >= 3:
                    break

        # dossier text
        L = []
        L.append(f"# Dossier: vanished-star candidate, DASCH source "
                 f"{rec['ref_text']} (local_id {lid})")
        L.append("")
        L.append("## 1. Target identity and claim")
        L.append("")
        L.append(f"- Reference catalog: APASS (DASCH DR7 refcat extract, "
                 f"RY Cnc field, {summary['n_sources']} sources).")
        L.append(f"- Coordinates (APASS): RA {rec['ra_deg']:.5f} deg, "
                 f"Dec {rec['dec_deg']:.5f} deg.")
        L.append(f"- APASS stdmag {rec['stdmag']:.2f}, color "
                 f"{rec['color']:.2f}; refcat proper motion "
                 f"{fmt(rec.get('pm_mas_yr'), 1)} mas/yr.")
        L.append(f"- Nearest refcat neighbor: {rec['nn_arcsec']:.1f} "
                 f"arcsec ({rec['nn_ref_text']}) - source-splitting "
                 f"check per pilot-design.md cut 6.")
        L.append(f"- **Claim**: the source was solidly detected early "
                 f"in the plate record (median mag {m_early:.2f} from "
                 f"{rec['n_early_det']} good detections, "
                 f"{rec['early_span_yr']:.1f} yr span) and is absent "
                 f"from every late plate (year >= 1950) despite "
                 f"{rec['n_late_deep_opp']} plates reaching at least "
                 f"1 mag deeper than that brightness. Last good "
                 f"detection: {rec['t_last_det']:.2f}.")
        L.append("")
        L.append("## 2. Light curve, pre-cut")
        L.append("")
        L.append(f"- Total rows {rec['n_rows']}: {rec['n_det_raw']} "
                 f"detections, {rec['n_nondet']} non-detection rows, "
                 f"all {rec['n_nondet_with_lim']} non-detections with "
                 f"a finite limiting_mag_local.")
        L.append(f"- Detection span {rec['t_first_det']:.2f} to "
                 f"{rec['t_last_det']:.2f}.")
        L.append("")
        L.append("## 3. Rejection summary (detections only, in order)")
        L.append("")
        L.append(f"- DASCH standard AFLAGS: "
                 f"{rec['rej_standard_aflags_det']} removed.")
        L.append(f"- Separation > 15 arcsec: {rec['rej_sep15_det']} "
                 f"removed.")
        L.append(f"- SUSPECTED_DEFECT: {rec['rej_defect_det']} removed.")
        L.append(f"- Surviving good detections: {rec['n_det_good']} of "
                 f"{rec['n_det_raw']} "
                 f"({100.0 * rec['n_det_good'] / max(rec['n_det_raw'], 1):.1f}%).")
        L.append("")
        L.append("## 4. Era detection statistics (the vanishing evidence)")
        L.append("")
        L.append("| Decade | Rows | Good detections | Deep opportunities "
                 "(lim >= M_early + 1) | Detections on deep rows |")
        L.append("|---|---|---|---|---|")
        for d0 in sorted(rec["decades"]):
            dd = rec["decades"][d0]
            L.append(f"| {d0}s | {dd['n_rows']} | {dd['n_det_good']} | "
                     f"{dd['n_deep_opp']} | {dd['n_det_on_deep']} |")
        L.append("")
        L.append(f"- Early median magnitude M_early = {m_early:.2f} "
                 f"(MAD {rec['m_early_mad']:.3f}); early detection "
                 f"fraction on deep plates: "
                 f"{fmt(rec.get('early_det_frac_deep'), 2)}.")
        if autopsy and "error" not in autopsy:
            L.append(f"- **Late-window cut autopsy**: the late window "
                     f"contains {autopsy['raw_late_det']} raw detections "
                     f"(median mag {fmt(autopsy['raw_late_det_mag_median'], 2)}). "
                     f"Of those, {autopsy['late_after_standard']} survive "
                     f"the standard AFLAGS mask, "
                     f"{autopsy.get('late_removed_by_sep', 0)} of the "
                     f"survivors are then removed by the separation cut, "
                     f"and {autopsy['late_after_all_cuts']} survive all "
                     f"cuts. The vanishing statistic counts only "
                     f"post-cut detections.")
        L.append(f"- Late window: {rec['n_late_rows']} rows, "
                 f"{rec['n_late_deep_opp']} deep opportunities on "
                 f"{rec['deep_n_plates']} plates / {rec['deep_n_series']} "
                 f"series spanning {rec['deep_span_yr']:.1f} yr; "
                 f"{rec['n_deep_after_last']} of them after the last "
                 f"detection. Late detections: {rec['n_late_det']} "
                 f"(bright {rec['n_late_det_bright']}, faint "
                 f"{rec['n_late_det_faint']}).")
        L.append("")
        L.append("## 5. Load-bearing plates")
        L.append("")
        for label in ("last_detection", "first_deep_absence"):
            e = cut_info.get(label)
            if not e:
                continue
            L.append(f"- **{label}**: series {e['series']} plate "
                     f"{e['platenum']}, year {e['year']:.2f}, "
                     f"mag {fmt(e['mag'], 2)}, limiting mag "
                     f"{e['limiting_mag_local']:.2f}, AFLAGS "
                     f"{e['aflags']} ({e['aflags_decoded']}).")
            if "stats" in e:
                s = e["stats"]
                L.append(f"  Cutout: center median {s['center_median']:.0f} "
                         f"vs border {s['border_median']:.0f} "
                         f"(contrast {s['contrast_center_minus_border']:.0f}), "
                         f"peak near center {s['peak_near_center']:.0f}, "
                         f"centroid offset "
                         f"{s['centroid_offset_px']} px.")
            elif "cutout_error" in e:
                L.append(f"  Cutout fetch failed: {e['cutout_error']}")
        L.append("")
        L.append("## 6. Plate cutout references")
        L.append("")
        for label in ("last_detection", "first_deep_absence"):
            e = cut_info.get(label)
            if e:
                L.append(f"- {label}: session cutout "
                         f"{e.get('cutout')}")
        L.append("")
        L.append("## 7. Comparison-star behavior")
        L.append("")
        L.append("On the first deep-absence plate, comparison sources "
                 "of similar APASS magnitude:")
        L.append("")
        L.extend(comp_lines if comp_lines else
                 ["- No comparison rows found on that plate."])
        L.append("")
        L.append("## 8. Catalog cross-match")
        L.append("")
        L.append(f"- Cross-match verdict: "
                 f"**{centry['crossmatch_verdict']}** - "
                 f"{centry.get('reason', '')}")
        L.append(f"- APASS stdmag {centry['apass_stdmag']:.2f} vs "
                 f"M_early {centry['m_early']:.2f} "
                 f"(difference {centry['apass_minus_early']:+.2f} mag).")
        g = centry.get("gaia_nearest")
        if g:
            L.append(f"- Nearest Gaia DR3 source: {g['sep_arcsec']:.1f} "
                     f"arcsec, G {fmt(g['phot_g_mean_mag'], 2)}, "
                     f"source_id {g['source_id']}.")
        else:
            L.append("- No Gaia DR3 source within 10 arcsec.")
        L.append(f"- VSX check: {json.dumps(centry.get('vsx', {}))[:300]}")
        L.append(f"- Bright-end regime (stdmag < 9): "
                 f"{rec['bright_end_regime']}.")
        L.append("")
        L.append("## 9. Look-elsewhere accounting")
        L.append("")
        L.append(f"- The screen ran over {summary['n_sources']} sources; "
                 f"{summary['n_screenable_early']} had strong early "
                 f"detections and were screenable for vanishing. This "
                 f"candidate is one of "
                 f"{len(summary['candidates_vanished']) + len(summary['candidates_vanished_bright_end'])} "
                 f"vanished-class flags and "
                 f"{len(summary['candidates_faded'])} faded-class flags "
                 f"in the field.")
        L.append("")
        path = os.path.join(
            CAND_OUT, f"src_{lid:03d}_vanished_dossier.md")
        with open(path, "w") as f:
            f.write("\n".join(L) + "\n")
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
