#!/usr/bin/env python3
"""Build critique-ready dossiers for the dimming slice's candidates.

One dossier per flagged source (every candidate, per the field
screen's lesson), following the critique-stage.md checklist:
identity, pre-cut census, per-cut rejection summary, post-cut
statistics and the full event record, the in-window (deviant) points
with plate metadata plus nearest-in-time normal points, plate
cutouts for the two most load-bearing in-window plates (per-source
daschlab session, central-vs-border concentration summary),
comparison-star behavior on the same plates, nearest-neighbor /
splitting check from the field census, and a catalog cross-match.

Cross-match route (documented in the run report): AAVSO VSX web is
Cloudflare-blocked from this environment (HTTP 403 "Just a moment")
and CDS Vizier/SIMBAD are unreachable (404 / connection closed), the
same failure the field screen hit. The working route is ESA Gaia
TAP: cone search of gaiadr3.gaia_source, then gaiadr3.vari_summary
and gaiadr3.vari_classification_result membership for the nearest
Gaia source. That establishes Gaia-DR3 variability status; VSX
novelty itself remains UNVERIFIED and the dossiers say so.

Outputs: candidates/dimming_<field>_<src_index>_dossier.md
"""

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_DIR = os.environ.get(
    "DASCH_RUN_DIR",
    os.path.join(PROJECT, "runs", "2026-12-21-dimming-slice"))
CAND_OUT = os.path.join(PROJECT, "candidates")
os.makedirs(CAND_OUT, exist_ok=True)

import numpy as np  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
import astropy.units as u  # noqa: E402

sys.path.insert(0, os.path.join(PROJECT, "code"))
import run_field_screen as R  # noqa: E402

UA = {"User-Agent": "dasch-pilot research (public read)"}
GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"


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


def gaia_query(adql, timeout=120, tries=3):
    data = urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
         "QUERY": adql}).encode()
    last = None
    for _ in range(tries):
        try:
            req = urllib.request.Request(GAIA_TAP, data=data, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(8)
    raise last


def gaia_xmatch(ra, dec, radius_arcsec=20.0):
    """Returns text lines for dossier section 8 (Gaia part)."""
    r_deg = radius_arcsec / 3600.0
    q = ("SELECT source_id, ra, dec, phot_g_mean_mag FROM "
         "gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS', ra, dec), "
         f"CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {r_deg:.6f}))")
    try:
        txt = gaia_query(q)
    except Exception as e:  # noqa: BLE001
        return [f"Gaia TAP cone search failed: {e!r}"]
    rows = [ln.split(",") for ln in txt.strip().split("\n")[1:] if ln.strip()]
    if not rows:
        return [f"Gaia DR3: no source within {radius_arcsec:.0f} arcsec "
                f"(a B 10-14 star should have a Gaia counterpart; absence "
                f"is itself suspicious - check coordinates/splitting)."]
    pos = SkyCoord(ra, dec, unit=u.deg)
    best = None
    for row in rows:
        try:
            sid, gra, gdec, gmag = int(row[0]), float(row[1]), float(row[2]), float(row[3])
        except Exception:
            continue
        sep = float(pos.separation(SkyCoord(gra, gdec, unit=u.deg)).arcsec)
        if best is None or sep < best[1]:
            best = (sid, sep, gmag)
    sid, sep, gmag = best
    lines = [f"Gaia DR3: nearest source_id {sid} at {sep:.1f} arcsec, "
             f"G = {gmag:.2f} ({len(rows)} Gaia source(s) within "
             f"{radius_arcsec:.0f} arcsec)."]
    try:
        txt = gaia_query(
            "SELECT source_id, in_vari_classification_result, "
            "in_vari_rotation_modulation, in_vari_ms_oscillator, "
            "in_vari_eclipsing_binary, in_vari_agn, in_vari_rrlyrae, "
            "in_vari_cepheid, in_vari_planetary_transit, "
            "in_vari_short_timescale, in_vari_long_period_variable, "
            "in_vari_microlensing, in_vari_composite, in_vari_beta_lyrae "
            f"FROM gaiadr3.vari_summary WHERE source_id = {sid}")
        rows2 = [ln for ln in txt.strip().split("\n")[1:] if ln.strip()]
        if rows2:
            lines.append(
                "Gaia DR3 vari_summary: this source IS in the DR3 "
                "variability summary tables (selected as variable by "
                "Gaia's variability pipeline). Full row: " + rows2[0])
        else:
            lines.append(
                "Gaia DR3 vari_summary: source is NOT in the DR3 "
                "variability summary tables (Gaia did not select it "
                "as a variable at DR3 sensitivity/epoch coverage; "
                "this does not rule out a plate-era-only event).")
    except Exception as e:  # noqa: BLE001
        lines.append(f"Gaia vari_summary lookup failed: {e!r}")
    try:
        txt = gaia_query(
            "SELECT source_id, best_class_name, best_class_score "
            "FROM gaiadr3.vari_classification_result "
            f"WHERE source_id = {sid}")
        rows3 = [ln for ln in txt.strip().split("\n")[1:] if ln.strip()]
        if rows3:
            lines.append("Gaia DR3 vari_classification_result: "
                         + rows3[0])
    except Exception as e:  # noqa: BLE001
        lines.append(f"Gaia classification lookup failed: {e!r}")
    lines.append(
        "VSX: AAVSO VSX web (detail.top / api.delim) returns HTTP 403 "
        "(Cloudflare) from this environment and CDS Vizier/SIMBAD are "
        "unreachable (404 / connection closed), as in the field "
        "screen. VSX/GCVS novelty is therefore UNVERIFIED; the Gaia "
        "DR3 check above is the working substitute, not an equivalent.")
    return lines


def load_field(field):
    out_dir = os.path.join(RUN_DIR, field)
    recs = []
    with open(os.path.join(out_dir, "stats.jsonl")) as f:
        for line in f:
            line = line.strip()
            if line:
                recs.append(json.loads(line))
    with open(os.path.join(out_dir, "census.json")) as f:
        census = json.load(f)
    return out_dir, recs, census


def build_dossier(field, rec, recs, census, rank, n_eligible, total_windows):
    out_dir = os.path.join(RUN_DIR, field)
    idx = rec["src_index"]
    z = np.load(os.path.join(out_dir, "arrays", f"src_{idx:04d}.npz"),
                allow_pickle=True)
    t, m, rms = z["t"], z["mag"], z["rms"]
    afl, ser, plate = z["aflags"], z["series"], z["platenum"]
    is_met = z["is_meteor"]
    lim_t, lim_v = z["lim_t"], z["lim_v"]
    keep = ~is_met
    tn, mn, sn, pn, an, rn = t[keep], m[keep], ser[keep], plate[keep], afl[keep], rms[keep]

    ev = max(rec["dimming_events"], key=lambda e: e["depth_mag"])
    ws, we = ev["best_window"]
    inwin = (tn >= ws) & (tn < we)
    outwin = ~inwin

    L = []
    L.append(f"# Dimming candidate dossier - {rec['ref_text']} "
             f"({field} field)")
    L.append("")
    L.append("## 1. Target identity and claim")
    L.append("")
    L.append(f"- Catalog source: {rec['ref_text']} (APASS reference "
             f"catalog, DASCH DR7).")
    L.append(f"- Coordinates (J2000): RA {rec['ra_deg']:.5f} deg, "
             f"Dec {rec['dec_deg']:+.5f} deg.")
    gal = SkyCoord(rec["ra_deg"], rec["dec_deg"], unit=u.deg).galactic
    L.append(f"- Galactic: l {float(gal.l.deg):.1f} deg, "
             f"b {float(gal.b.deg):+.1f} deg (off-plane slice, "
             f"|b| > 20 deg by construction).")
    L.append(f"- APASS stdmag {fmt(rec['stdmag'], 2)}, color "
             f"{fmt(rec['color'], 2)}.")
    L.append(f"- Field census: {census['n_unique_sources']} unique "
             f"refcat sources in the field's patches; this source is "
             f"one of {n_eligible} eligible sources screened in the "
             f"field (stdmag 10-14, >= 100 surviving detections, "
             f">= 50 yr span).")
    L.append(f"- **Claim**: the source's median brightness fell by "
             f"{ev['depth_mag']:.2f} mag for a sustained interval "
             f"(best window {year_to_date(ws)} to {year_to_date(we)}, "
             f"{ev['duration_yr']:.0f} yr window; merged event span "
             f"{year_to_date(ev['span'][0])} to "
             f"{year_to_date(ev['span'][1])}), on plates from "
             f"{len(ev['series_depths'])} series, and returned to its "
             f"baseline afterward (completed: {ev['completed']}). "
             f"Found by the sliding-window dimming detector of the "
             f"2026-12-21 off-plane slice.")
    L.append("")
    L.append("## 2. Light curve, pre-cut")
    L.append("")
    L.append(f"- Total rows: {rec['n_rows']}; detections (finite "
             f"magcal_magdep): {rec['n_det_raw']}; non-detection "
             f"(limiting-mag) rows: {rec['n_nondet']}.")
    L.append(f"- Time span of detections: "
             f"{year_to_date(t.min())} to {year_to_date(t.max())} "
             f"({t.max() - t.min():.1f} yr).")
    L.append("")
    L.append("## 3. Rejection summary (detections only, in order)")
    L.append("")
    L.append(f"- DASCH standard AFLAGS (bits 7/12/13/14/16): "
             f"{rec['rej_standard_aflags_det']} detections removed.")
    L.append(f"- Separation > 15 arcsec from mean position: "
             f"{rec['rej_sep15_det']} removed.")
    L.append(f"- SUSPECTED_DEFECT: {rec['rej_defect_det']} removed.")
    L.append(f"- Surviving detections: {rec['n_det_post']} of "
             f"{rec['n_det_raw']} "
             f"({100.0 * rec['rej_rate_det']:.1f}% rejected). Of the "
             f"survivors, {rec['n_meteor_post']} are meteor-series "
             f"points, excluded from the primary detector; "
             f"{int(keep.sum())} non-meteor points carry the claim.")
    L.append("")
    L.append("## 4. Post-cut statistics and event record")
    L.append("")
    L.append(f"- Surviving-point median {fmt(rec['mag_median'])} mag, "
             f"MAD {fmt(rec['mag_mad'])} mag.")
    L.append(f"- Detector: sliding windows of 5/8/12/16/20 yr stepped "
             f"0.5 yr over non-meteor points; {rec['n_windows_tested']} "
             f"windows tested for this source; acceptance required "
             f"depth >= 1.0 mag, significance >= 8, >= 70% of in-window "
             f"points > 0.5 mag faint, year coverage >= 50%, max "
             f"detection gap <= 2.5 yr, >= 2 plate series each dimmed "
             f">= 0.7 mag, and median in-window limiting mag within "
             f"0.3 mag of (i.e. at least as deep as) the dimmed level.")
    L.append(f"- Events found for this source: {rec['n_events']} "
             f"({rec['n_events_completed']} completed). This dossier "
             f"covers the deepest.")
    L.append(f"- Best window: {year_to_date(ws)} to {year_to_date(we)}; "
             f"median in {ev['median_in']:.2f} vs out "
             f"{ev['median_out']:.2f} (depth {ev['depth_mag']:.2f} mag); "
             f"n_in {ev['n_in']}; significance {ev['sig']:.1f}; "
             f"coverage {ev['cover_frac']:.2f}; max gap "
             f"{ev['max_gap_yr']:.2f} yr; frac faint "
             f"{ev['frac_faint']:.2f}; median limiting mag in window "
             f"{fmt(ev['median_lim_in'], 2)}.")
    L.append(f"- Per-series in-window depths (mag vs baseline): "
             + ", ".join(f"{k} {v:+.2f}" for k, v in
                         sorted(ev["series_depths"].items())))
    # meteor cross-check
    met_in = is_met & (t >= ws) & (t < we)
    met_out = is_met & ((t < ws) | (t >= we))
    if met_in.sum() >= 3 and met_out.sum() >= 3:
        d_met = float(np.median(m[met_in]) - np.median(m[met_out]))
        L.append(f"- Meteor-series cross-check: {int(met_in.sum())} "
                 f"meteor points fall in the window; their median is "
                 f"{d_met:+.2f} mag vs the meteor out-of-window median "
                 f"(meteor plates are excluded from the claim; this "
                 f"line records whether they agree).")
    else:
        L.append(f"- Meteor-series cross-check: only "
                 f"{int(met_in.sum())} meteor points in window "
                 f"(cross-check not informative).")
    # flag-signature check (field-screen lesson: bits 8/24 mark artifacts)
    sig_bits = (1 << 7) | (1 << 23)  # AFLAGS bits 8 and 24 (1-based)
    f_in = float(np.mean((an[inwin] & sig_bits) != 0)) if inwin.any() else 0.0
    f_out = float(np.mean((an[outwin] & sig_bits) != 0)) if outwin.any() else 0.0
    L.append(f"- Artifact-signature check (AFLAGS bits 8 BAD_PLATE_QUALITY "
             f"/ 24 LARGE_DRAD, the field screen's measured artifact "
             f"family): {100 * f_in:.1f}% of in-window points carry "
             f"either bit vs {100 * f_out:.1f}% of out-of-window points.")
    L.append("")
    L.append("## 5. Deviant points (in-window, non-meteor) and nearest "
             "normal points")
    L.append("")
    L.append("| date | mag | rms | series | plate | AFLAGS |")
    L.append("|---|---|---|---|---|---|")
    ii = np.where(inwin)[0]
    for j in ii:
        L.append(f"| {year_to_date(tn[j])} | {mn[j]:.2f} | "
                 f"{fmt(rn[j], 2)} | {sn[j]} | {int(pn[j])} | "
                 f"{int(an[j])} |")
    L.append("")
    pre = np.where(tn < ws)[0][-5:]
    post = np.where(tn >= we)[0][:5]
    L.append("Nearest-in-time normal points before the window:")
    L.append("")
    L.append("| date | mag | rms | series | plate | AFLAGS |")
    L.append("|---|---|---|---|---|---|")
    for j in pre:
        L.append(f"| {year_to_date(tn[j])} | {mn[j]:.2f} | "
                 f"{fmt(rn[j], 2)} | {sn[j]} | {int(pn[j])} | "
                 f"{int(an[j])} |")
    L.append("")
    L.append("Nearest-in-time normal points after the window:")
    L.append("")
    L.append("| date | mag | rms | series | plate | AFLAGS |")
    L.append("|---|---|---|---|---|---|")
    for j in post:
        L.append(f"| {year_to_date(tn[j])} | {mn[j]:.2f} | "
                 f"{fmt(rn[j], 2)} | {sn[j]} | {int(pn[j])} | "
                 f"{int(an[j])} |")
    L.append("")
    return L, ev, (tn, mn, sn, pn, inwin)


def cutout_section(field, rec, ev, tn, mn, sn, pn, inwin):
    """Attempt cutouts for the two deepest in-window plates via a
    per-source daschlab session. Returns lines for section 6."""
    from daschlab import open_session

    sess_dir = os.path.join(RUN_DIR, "dossier_sessions",
                            f"{field}_{rec['src_index']:04d}")
    os.makedirs(sess_dir, exist_ok=True)
    lines = []
    try:
        try:
            sess = open_session(sess_dir, interactive=False)
        except TypeError:
            sess = open_session(sess_dir)
        sess.select_target(ra_deg=rec["ra_deg"], dec_deg=rec["dec_deg"])
        sess.select_refcat("apass")
        lc = sess.lightcurve(0)
    except Exception as e:  # noqa: BLE001
        return [f"- Cutout session failed to open/fetch: {e!r}. Plate "
                f"references are in the section 5 table."]
    # map (series, platenum) -> exp_local_id from this session's lc
    exp_map = {}
    try:
        for row in lc:
            key = (str(row["series"]), int(row["platenum"]))
            exp_map.setdefault(key, int(row["exp_local_id"]))
    except Exception as e:  # noqa: BLE001
        return [f"- Could not read exp_local_id from session light "
                f"curve: {e!r}."]
    ii = np.where(inwin)[0]
    deepest = ii[np.argsort(-(mn[ii] - np.median(mn)) )][:2] \
        if len(ii) else []
    # deepest = largest mag (faintest) in-window points
    deepest = ii[np.argsort(-mn[ii])][:2] if len(ii) else []
    for j in deepest:
        key = (str(sn[j]), int(pn[j]))
        exp_id = exp_map.get(key)
        if exp_id is None or exp_id < 0:
            lines.append(f"- {key[0]} {key[1]} ({year_to_date(tn[j])}, "
                         f"mag {mn[j]:.2f}): no exposure match in the "
                         f"per-source session; cutout not available.")
            continue
        try:
            rel = sess.cutout(exp_id)
        except Exception as e:  # noqa: BLE001
            lines.append(f"- {key[0]} {key[1]} ({year_to_date(tn[j])}, "
                         f"mag {mn[j]:.2f}): cutout call failed: {e!r}")
            continue
        if rel is None:
            lines.append(f"- {key[0]} {key[1]} ({year_to_date(tn[j])}, "
                         f"mag {mn[j]:.2f}): no cutout available.")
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
            lines.append(
                f"- {key[0]} {key[1]} ({year_to_date(tn[j])}, mag "
                f"{mn[j]:.2f}): cutout `{rel}` in session "
                f"`dossier_sessions/{field}_{rec['src_index']:04d}`, "
                f"{w}x{h} px; central 11x11 median {center:.1f}, "
                f"border median {border:.1f}, peak near center "
                f"{peak:.1f} (plate-scan ADU; a real stellar image "
                f"shows a central concentration at the catalog "
                f"position, a defect typically does not).")
        except Exception as e:  # noqa: BLE001
            lines.append(f"- {key[0]} {key[1]}: cutout at `{rel}` "
                         f"but FITS read failed: {e!r}")
    if not lines:
        lines.append("- No in-window plates to cut out.")
    return lines


def comparison_section(field, rec, ev, out_dir):
    """Comparison sources sharing the candidate's in-window plates."""
    ws, we = ev["best_window"]
    z = np.load(os.path.join(out_dir, "arrays",
                             f"src_{rec['src_index']:04d}.npz"),
                allow_pickle=True)
    t, m, ser, plate = z["t"], z["mag"], z["series"], z["platenum"]
    inwin = (t >= ws) & (t < we) & (~z["is_meteor"])
    win_plates = {(str(ser[j]), int(plate[j])) for j in np.where(inwin)[0]}
    lines = []
    stats_path = os.path.join(out_dir, "stats.jsonl")
    others = []
    with open(stats_path) as f:
        for line in f:
            line = line.strip()
            if line:
                d = json.loads(line)
                if d["ref_text"] != rec["ref_text"] and \
                        d.get("n_det_post", 0) >= 100:
                    others.append(d)
    scored = []
    for d in others:
        p = os.path.join(out_dir, "arrays", f"src_{d['src_index']:04d}.npz")
        if not os.path.exists(p):
            continue
        zz = np.load(p, allow_pickle=True)
        tt, mm, ss, pp = zz["t"], zz["mag"], zz["series"], zz["platenum"]
        keys = [(str(ss[j]), int(pp[j])) for j in range(len(tt))]
        shared = np.array([k in win_plates for k in keys])
        if shared.sum() >= 2:
            med_all = float(np.median(mm))
            shift = float(np.median(mm[shared]) - med_all)
            scored.append((int(shared.sum()), d["ref_text"], shift,
                           float(np.median(mm[shared])), med_all))
    scored.sort(reverse=True)
    if not scored:
        lines.append("- No other screened source in this field shares "
                     ">= 2 of the candidate's in-window plates, so a "
                     "same-plate control could not be built from the "
                     "screened pool (a coverage hole of the same kind "
                     "the field screen found; the per-series depths "
                     "in section 4 are the working control).")
        return lines
    lines.append("Sources from the same field measured on the "
                 "candidate's in-window plates (their in-window-plate "
                 "median vs their own global median; a plate/series "
                 "event would shift them too):")
    lines.append("")
    for n_shared, rt, shift, med_shared, med_all in scored[:3]:
        lines.append(f"- {rt}: {n_shared} shared plates; median on "
                     f"those plates {med_shared:.2f} vs global median "
                     f"{med_all:.2f} (shift {shift:+.2f} mag).")
    return lines


def main():
    fields = sys.argv[1:]
    if not fields:
        print("usage: build_dimming_dossiers.py FIELD [FIELD ...]")
        return 2
    for field in fields:
        out_dir, recs, census = load_field(field)
        elig = [r for r in recs if r.get("eligible")]
        total_windows = int(sum(r.get("n_windows_tested", 0)
                                for r in elig))
        cands = [r for r in elig if r.get("n_events", 0) > 0]
        cands.sort(key=lambda r: -max(e["depth_mag"]
                                      for e in r["dimming_events"]))
        for rank, rec in enumerate(cands, 1):
            L, ev, arrays = build_dossier(field, rec, recs, census,
                                          rank, len(elig), total_windows)
            tn, mn, sn, pn, inwin = arrays
            L.append("## 6. Plate cutouts")
            L.append("")
            L.extend(cutout_section(field, rec, ev, tn, mn, sn, pn,
                                    inwin))
            L.append("")
            L.append("## 7. Comparison-star behavior")
            L.append("")
            L.extend(comparison_section(field, rec, ev, out_dir))
            L.append("")
            L.append("## 8. Catalog cross-match")
            L.append("")
            # nearest neighbor / splitting from census
            pos = SkyCoord(rec["ra_deg"], rec["dec_deg"], unit=u.deg)
            best_nn, best_rt = None, None
            for s in census["sources"].values():
                if s["ref_text"] == rec["ref_text"]:
                    continue
                sep = float(pos.separation(
                    SkyCoord(s["ra_deg"], s["dec_deg"],
                             unit=u.deg)).arcsec)
                if best_nn is None or sep < best_nn:
                    best_nn, best_rt = sep, s["ref_text"]
            L.append(f"- Nearest refcat neighbor: {best_rt} at "
                     f"{best_nn:.1f} arcsec "
                     f"({'inside' if best_nn < 30 else 'outside'} the "
                     f"30 arcsec splitting-caution zone; DASCH "
                     f"detections are split across light curves for "
                     f"blended groups - see pilot-design cut 6).")
            L.extend(gaia_xmatch(rec["ra_deg"], rec["dec_deg"]))
            L.append(f"- Red-emulsion caution (pilot-design cut 7): "
                     f"APASS color {fmt(rec['color'], 2)}; the logbook "
                     f"emulsion class is not available in the light-"
                     f"curve table (masked in this environment, as in "
                     f"the field screen), so the working guard is the "
                     f">= 2-series requirement in section 4, not a "
                     f"per-plate emulsion check.")
            L.append("")
            L.append("## 9. Look-elsewhere accounting")
            L.append("")
            L.append(f"- This screen ran over {len(elig)} eligible "
                     f"sources in the {field} field and "
                     f"{total_windows} source-windows in the field "
                     f"(all eligible sources, all durations/steps); "
                     f"this candidate is rank {rank} of "
                     f"{len(cands)} flagged in the field by depth.")
            L.append("")
            path = os.path.join(
                CAND_OUT,
                f"dimming_{field}_{rec['src_index']:04d}_dossier.md")
            with open(path, "w") as f:
                f.write("\n".join(L) + "\n")
            print(f"wrote {path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
