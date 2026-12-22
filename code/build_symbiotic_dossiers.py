#!/usr/bin/env python3
"""Build critique-stage dossiers for the symbiotic screen's candidates.

Reads all stats files in runs/2026-12-21-symbiotic-screen/worker-a/
(stats.jsonl + stats_shard*.jsonl), selects stars with corroborated
eruption groups (>=2 series, >=2 distinct nights, after masking),
separating the bright-end regime (APASS stdmag < 9), and builds one
dossier per candidate following the critique-stage.md checklist:

  identity (NODSV + APASS + VSX detail page via the verified
  vsx.aavso.org detail.top route, OID taken from the NODSV star page),
  pre-cut census, per-cut rejection summary, post-cut statistics,
  EVERY flagged point in every group (not just the best), plate
  cutouts with a same-star control plate for the top --cutout-dossiers
  candidates, comparison-star behavior on the deviant plates for those
  same candidates, nearest-neighbor / splitting check, masking record,
  and look-elsewhere accounting.

Outputs: candidates/symb_<slug>_dossier.md in the project folder.
"""

import argparse
import glob
import json
import os
import re
import sys
import time
import urllib.request
import warnings

warnings.filterwarnings("ignore")

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
RUN_SHARED = os.path.join(PROJECT, "runs", "2026-12-21-symbiotic-screen")
RUN = os.path.join(RUN_SHARED, "worker-a")
CAND_OUT = os.path.join(PROJECT, "candidates")
os.makedirs(CAND_OUT, exist_ok=True)

sys.path.insert(0, os.path.join(PROJECT, "code"))
import numpy as np  # noqa: E402
import run_field_screen as R  # noqa: E402
from daschlab import open_session  # noqa: E402
from astropy.io import fits  # noqa: E402
from astropy.coordinates import SkyCoord  # noqa: E402
from astropy import units as u  # noqa: E402

UA = {"User-Agent": "Mozilla/5.0 (dasch-pilot research)"}
PAGES = os.path.join(RUN_SHARED, "nodsv_pages")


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


def load_stats():
    recs = {}
    for path in [os.path.join(RUN, "stats.jsonl")] + sorted(glob.glob(os.path.join(RUN, "stats_shard*.jsonl"))):
        if not os.path.exists(path):
            continue
        with open(path) as f:
            for line in f:
                if line.strip():
                    d = json.loads(line)
                    recs[d["name"]] = d
    return recs


def fetch(url, cache_path):
    if os.path.exists(cache_path) and os.path.getsize(cache_path) > 500:
        return open(cache_path, encoding="utf-8", errors="ignore").read()
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read().decode("utf-8", errors="ignore")
    with open(cache_path, "w", encoding="utf-8") as f:
        f.write(data)
    time.sleep(0.3)
    return data


def vsx_for(slug):
    """VSX cross-match via the verified detail.top route. OID from the
    NODSV star page; returns (text, fields dict)."""
    page_path = os.path.join(PAGES, f"star_{slug}.html")
    try:
        html = fetch(f"https://sirrah.troja.mff.cuni.cz/~merc/nodsv/stars/{slug}.html", page_path)
    except Exception as e:  # noqa: BLE001
        return f"VSX cross-match: NODSV star page fetch failed: {e!r}", {}
    m = re.search(r"VSX\s+(\d+)", re.sub(r"<[^>]+>", " ", html))
    if not m:
        return "VSX cross-match: no VSX OID listed on the NODSV star page.", {}
    oid = int(m.group(1))
    cache = os.path.join(RUN, f"vsx_{oid}.html")
    try:
        vh = fetch(f"https://vsx.aavso.org/index.php?view=detail.top&oid={oid}", cache)
    except Exception as e:  # noqa: BLE001
        return f"VSX cross-match attempt failed (OID {oid}): {e!r}", {}
    t = re.sub(r"<[^>]+>", " ", vh)
    t = re.sub(r"\s+", " ", t)
    fields = {"oid": oid}
    for key, pat in [("type", r"Variability type\s+(\S+)"), ("period", r"Period\s+([\d.]+)\s*d"),
                     ("mag_range", r"Mag\. range\s+([\d.]+ - [\d.]+ \w?)"),
                     ("outburst", r"Outburst\s+(\d{4})"), ("epoch", r"Epoch\s+([\d.]+)")]:
        mm = re.search(pat, t)
        if mm:
            fields[key] = mm.group(1)
    line = (f"VSX (vsx.aavso.org detail.top, OID {oid}): type {fields.get('type', 'n/a')}, "
            f"period {fields.get('period', 'n/a')} d, mag range {fields.get('mag_range', 'n/a')}, "
            f"outburst field {fields.get('outburst', '--')}, epoch {fields.get('epoch', '--')}. "
            f"(Route verified on Z And, OID 9: type ZAND, period 759 d, range 7.7-11.3 V - all correct.)")
    return line, fields


def cutout_stats(path):
    data = fits.getdata(path).astype(float)
    h, w = data.shape
    cy, cx = h // 2, w // 2
    center = float(np.nanmedian(data[cy - 5:cy + 6, cx - 5:cx + 6]))
    peak = float(np.nanmax(data[cy - 10:cy + 11, cx - 10:cx + 11]))
    border = float(np.nanmedian(np.concatenate([
        data[:3, :].ravel(), data[-3:, :].ravel(),
        data[:, :3].ravel(), data[:, -3:].ravel()])))
    return center, border, peak


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=12)
    ap.add_argument("--cutout-dossiers", type=int, default=4)
    ap.add_argument("--include-bright", action="store_true")
    args = ap.parse_args()

    recs = load_stats()
    screened = [r for r in recs.values() if r.get("status") == "screened"]
    cand = []
    for r in screened:
        corr = [g for g in r.get("eruption_groups", []) if g["corroborated"]]
        if corr and (args.include_bright or not r.get("bright_regime")):
            cand.append((r, corr))
    cand.sort(key=lambda rc: -max(g["max_dev_mag"] for g in rc[1]))
    print(f"screened {len(screened)}; corroborated-group stars: {len(cand)}")
    picks = cand[: args.max]

    ke_path = os.path.join(RUN_SHARED, "known_epochs.json")
    ke = json.load(open(ke_path))["masks"] if os.path.exists(ke_path) else {}

    index = []
    for di, (rec, corr_groups) in enumerate(picks):
        slug = rec["slug"]
        sess_dir = os.path.join(RUN, "sessions", slug)
        try:
            sess = open_session(sess_dir, interactive=False)
        except TypeError:
            sess = open_session(sess_dir)
        sess.select_target(ra_deg=rec["ra_deg"], dec_deg=rec["dec_deg"])
        sess.select_refcat("apass")
        rc = sess.refcat()
        row = rc[0]
        exposures = sess.exposures()
        exp_by_id = {int(e["local_id"]): e for e in exposures}

        # nearest neighbor
        seps = np.asarray(row["pos"].separation(rc["pos"]).arcsec, dtype=float)
        seps[0] = np.inf
        nn = int(np.argmin(seps))

        # all flagged points across all groups
        all_groups = rec.get("eruption_groups", [])
        lines = []
        lines.append(f"# Candidate Dossier: {rec['name']} (symbiotic screen)")
        lines.append("")
        claims = "; ".join(
            f"eruption group {g['t_start']:.2f}-{g['t_end']:.2f}: {g['n_points']} points, "
            f"{g['n_series']} series ({', '.join(g['series'])}), {g['n_distinct_nights']} nights, "
            f"max +{g['max_dev_mag']:.2f} mag" for g in corr_groups)
        lines.append(f"**Claim under critique**: candidate NEW (post-masking) outburst(s) of the catalogued symbiotic star {rec['name']}: {claims}.")
        lines.append("")
        lines.append("## 1. Target identity")
        lines.append(f"- Name: {rec['name']}; NODSV tier: {rec['category']}; NODSV outbursts flag: {rec.get('nodsv_outbursts')}, type: {rec.get('nodsv_outburst_type')}.")
        lines.append(f"- Coordinates (NODSV): RA {rec['ra_deg']:.4f} deg, Dec {rec['dec_deg']:.4f} deg.")
        lines.append(f"- DASCH APASS source: {rec['ref_text']} (ref {rec['ref_number']}), stdmag {fmt(rec['stdmag'], 2)}, color {fmt(rec['color'], 2)}; separation from NODSV position {rec['sep_target_arcsec']} arcsec; refcat extract {rec['n_refcat']} sources.")
        lines.append(f"- Bright-end regime (stdmag < 9): {'YES - excluded from primary candidates by the field screen lesson' if rec.get('bright_regime') else 'no'}.")
        lines.append("- Data: DASCH DR7 via daschlab 1.1.2, APASS reference catalog, fetched 2026-12-21.")
        lines.append("")
        lines.append("## 2. Light curve, pre-cut")
        lines.append(f"- Rows returned: {rec['n_rows']}; measured detections: {rec['n_det_raw']}; non-detection (limiting-mag) rows: {rec['n_nondet']}.")
        lines.append(f"- Time span of surviving detections: {rec['t_span'][0]:.2f} to {rec['t_span'][1]:.2f}.")
        lines.append("")
        lines.append("## 3. Rejection summary (counts on detections, in cut order)")
        nd = max(rec["n_det_raw"], 1)
        lines.append(f"- Standard AFLAGS (bits 7/12/13/14/16, 1-based): {rec['rej_standard_aflags_det']} of {rec['n_det_raw']} detections rejected ({rec['rej_standard_aflags_det']/nd*100:.1f}%).")
        lines.append(f"- Separation > 15 arcsec from mean position: {rec['rej_sep15_det']} rejected.")
        lines.append(f"- SUSPECTED_DEFECT: {rec['rej_defect_det']} rejected.")
        lines.append(f"- Surviving detections: {rec['n_det_post']} (detection rejection rate {rec['rej_rate_det']*100:.1f}%).")
        lines.append("")
        lines.append("## 4. Post-cut statistics")
        lines.append(f"- Median {rec['mag_median']:.3f} mag; MAD {rec['mag_mad']:.3f}; robust sigma {rec['robust_sigma']:.3f}; full range {rec['mag_range'][0]:.2f} to {rec['mag_range'][1]:.2f}.")
        lines.append(f"- Chi-square vs constant: reduced chi2 {fmt(rec.get('chi2_red'), 1)} on {rec.get('n_err')} error-bearing points (of {rec['n_det_post']} survivors).")
        lines.append("")
        lines.append("## 5. Masking record (applied BEFORE flagging)")
        wins = ke.get(rec["name"], {}).get("windows", [])
        if wins:
            lines.append(f"- Documented windows masked for this star: {wins}. Source: {ke[rec['name']].get('source', 'known_epochs.json')}")
        else:
            lines.append("- No documented outburst windows were in the masking table for this star. Masking coverage for this star is therefore NONE from the table; novelty is provisional until the per-candidate literature check in the run report.")
        lines.append(f"- Points removed from flagging by masking: {rec.get('n_points_masked')}.")
        lines.append("")
        lines.append("## 6. Flagged points - EVERY group, corroborated first")
        for gi, g in enumerate(all_groups):
            tag = "CORROBORATED (>=2 series, >=2 nights)" if g["corroborated"] else "not corroborated"
            lines.append(f"### Group {gi + 1}: {g['t_start']:.2f}-{g['t_end']:.2f}, max +{g['max_dev_mag']:.2f} mag - {tag}")
            lines.append("| year (date) | mag | rms | plate | exposure | AFLAGS | artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) |")
            lines.append("|---|---|---|---|---|---|---|")
            for p in g["points"]:
                e = exp_by_id.get(p["exp_local_id"])
                lines.append(f"| {p['t']:.2f} ({year_to_date(p['t'])}) | {p['mag']:.2f} | {fmt(p['rms'])} | {p['series']} {p['platenum']} | exp {p['exp_local_id']} | {p['aflags']} | {'YES' if p['artifact_signature'] else 'no'} |")
            lines.append("")
        lines.append("## 7. Plate cutouts")
        cut_lines = []
        if di < args.cutout_dossiers and corr_groups:
            g = corr_groups[0]
            pts = sorted(g["points"], key=lambda p: -p["mag"] if False else p["t"])
            # load-bearing: the brightest point of the group + one from a second series
            dev_sorted = sorted(g["points"], key=lambda p: p["mag"])
            chosen = [dev_sorted[0]]
            for p in dev_sorted[1:]:
                if p["series"] != chosen[0]["series"]:
                    chosen.append(p); break
            for p in chosen:
                try:
                    rel = sess.cutout(int(p["exp_local_id"]))
                except Exception as e:  # noqa: BLE001
                    cut_lines.append(f"- {p['series']} {p['platenum']} ({year_to_date(p['t'])}): cutout call failed: {e!r}")
                    continue
                if rel is None:
                    cut_lines.append(f"- {p['series']} {p['platenum']} ({year_to_date(p['t'])}): no cutout available.")
                    continue
                c, b, pk = cutout_stats(str(sess.path(rel)))
                cut_lines.append(f"- {p['series']} {p['platenum']} ({year_to_date(p['t'])}, mag {p['mag']:.2f}): cutout `{rel}`; central 11x11 median {c:.0f}, border median {b:.0f}, central excess {c-b:.0f}, peak near center {pk:.0f} ADU.")
            # control: a normal point (within 0.3 mag of median) on any plate
            arr = np.load(os.path.join(RUN, "arrays", f"{slug}.npz"))
            t_a, m_a, e_a, s_a, pl_a = arr["t"], arr["mag"], arr["exp_local_id"], arr["series"], arr["platenum"]
            med = rec["mag_median"]
            ctrl_idx = [i for i in range(len(t_a)) if abs(m_a[i] - med) < 0.3]
            if ctrl_idx:
                i = ctrl_idx[len(ctrl_idx) // 2]
                try:
                    rel = sess.cutout(int(e_a[i]))
                    if rel:
                        c, b, pk = cutout_stats(str(sess.path(rel)))
                        cut_lines.append(f"- CONTROL {s_a[i]} {int(pl_a[i])} ({year_to_date(t_a[i])}, mag {m_a[i]:.2f}, at the median): central excess {c-b:.0f}, peak {pk:.0f} ADU.")
                except Exception as e:  # noqa: BLE001
                    cut_lines.append(f"- control cutout failed: {e!r}")
        else:
            cut_lines.append("- Not fetched for this dossier (cutouts reserved for the top dossiers); plate references are in the flagged-points tables.")
        lines.extend(cut_lines)
        lines.append("")
        lines.append("## 8. Comparison stars")
        comp_lines = []
        if di < args.cutout_dossiers and corr_groups:
            dev_plates = {(p["series"], p["platenum"]) for g in corr_groups for p in g["points"]}
            order = np.argsort(seps)
            picked = 0
            for idx in order:
                if idx == 0:
                    continue
                crow = rc[int(idx)]
                if abs(float(crow["stdmag"]) - (rec["stdmag"] or 12)) > 1.5:
                    continue
                try:
                    clc = sess.lightcurve(int(crow["local_id"]))
                    sess._lc_cache.pop(str(crow["ref_text"]), None)
                except Exception:
                    continue
                cser = R.col_as_str(clc, "series"); cplate = R.col_as_int(clc, "platenum")
                cmag = R.col_as_float(clc, "magcal_magdep")
                finite = np.isfinite(cmag)
                if finite.sum() < 20:
                    continue
                cmed = float(np.nanmedian(cmag[finite]))
                on = np.array([(str(s), int(p)) in dev_plates for s, p in zip(cser, cplate)])
                devs = [round(float(cmag[i] - cmed), 2) for i in np.where(on & finite)[0][:10]]
                comp_lines.append(f"- {crow['ref_text']} (stdmag {float(crow['stdmag']):.2f}, LC median {cmed:.2f}): {int((on & finite).sum())} points on the candidate's deviant plates; deviations from its own median there (mag, negative = brighter): {devs}.")
                picked += 1
                if picked >= 2:
                    break
            if not comp_lines:
                comp_lines.append("- No suitable comparison source could be measured on the deviant plates (the field screen's known coverage hole for faint sources).")
        else:
            comp_lines.append("- Not run for this dossier (reserved for the top dossiers).")
        lines.extend(comp_lines)
        lines.append("")
        lines.append("## 9. Catalog cross-match")
        vsx_line, vsx_fields = vsx_for(slug)
        lines.append(f"- {vsx_line}")
        lines.append(f"- NODSV: tier {rec['category']}, outbursts flag {rec.get('nodsv_outbursts')}, outburst type {rec.get('nodsv_outburst_type')}.")
        lines.append(f"- Nearest APASS refcat neighbor: {rc[nn]['ref_text']} at {seps[nn]:.1f} arcsec. Source-splitting risk is material only within ~15-30 arcsec.")
        lines.append(f"- Candidate APASS color {fmt(rec['color'], 2)}; red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction).")
        lines.append("")
        lines.append("## 10. Look-elsewhere accounting")
        lines.append(f"- Screen population: {len(recs)} target stars attempted; {len(screened)} screened with >= {20} surviving detections; {sum(1 for r in screened if any(g['corroborated'] for g in r.get('eruption_groups', [])))} stars have at least one corroborated post-masking group; this dossier's star is one of them.")
        lines.append(f"- This star's flagged points (all groups): {rec.get('n_flagged_points')}; corroborated groups: {rec.get('n_corroborated_groups')}.")
        lines.append("")
        path = os.path.join(CAND_OUT, f"symb_{slug}_dossier.md")
        with open(path, "w") as f:
            f.write("\n".join(lines) + "\n")
        print("wrote", path)
        index.append({"name": rec["name"], "slug": slug, "dossier": path,
                      "max_dev": max(g["max_dev_mag"] for g in corr_groups),
                      "vsx": vsx_fields})
    with open(os.path.join(RUN, "dossier_index.json"), "w") as f:
        json.dump(index, f, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
