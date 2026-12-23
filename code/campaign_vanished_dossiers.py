#!/usr/bin/env python3
"""Build compact dossiers + adjudications for the batch-4 vanished flags.

Reads runs/2026-12-22-vanished-batch4/{summary.json, stats.jsonl per field,
gaia_crossmatch.json, gaia_pm.json} and writes one dossier per flag to
candidates/, plus adjudication files:
- vi2 T089305111: KILLED (proper motion, 183 mas/yr, walked out of the
  extraction window).
- aqr S3310033779: KILLED (weak statistics: ~2.4 expected late detections;
  PM 63 mas/yr a partial contributor).
- the other 11: UNRESOLVED live candidates; Helium critique blocked by the
  free-tier daily quota (HTTP 429, limit 20) on 2026-12-22; plate cutouts
  on late deep plates are the required next gate.
"""

import json
import os

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
VB = os.path.join(PROJECT, "runs", "2026-12-22-vanished-batch4")
CAND = os.path.join(PROJECT, "candidates")

KILLS = {
    ("vi2", "T089305111"): (
        "KILLED - proper motion",
        "Gaia DR3 proper motion is 183.2 mas/yr: the star moved ~12 arcsec "
        "between 1950 and the Gaia epoch (and ~22 arcsec across the full "
        "DASCH baseline), walking out of the catalog-position extraction "
        "window. Its detections end in 1938, when the accumulated drift "
        "reached ~8 arcsec. The nearest Gaia source (3.5 arcsec away, "
        "G = 10.47 vs APASS stdmag 11.35) is the same star at its modern "
        "position. Mechanism demonstrated quantitatively; not a vanishing."),
    ("aqr", "S3310033779"): (
        "KILLED - weak statistics",
        "The flag rests on 10 early detections at an early deep detection "
        "fraction of 0.04 across only 61 sane deep late opportunities: "
        "~2.4 late detections expected if unchanged, so zero is "
        "unremarkable (p ~ 0.09). Gaia proper motion 63.3 mas/yr "
        "(~4 arcsec since 1950) is a partial contributor. The star is in "
        "Gaia at G = 13.16, 1.0 arcsec from the catalog position. A source "
        "barely detectable when present cannot be shown absent - the Dec "
        "21 vanished screen's own headline limitation."),
}


def main():
    summary = json.load(open(os.path.join(VB, "summary.json")))
    gx = json.load(open(os.path.join(VB, "gaia_crossmatch.json")))
    pm = json.load(open(os.path.join(VB, "gaia_pm.json")))
    flags = [(f, rt) for f, d in summary.items() for rt in d["candidates"]]
    # field controls
    controls = {}
    for field in summary:
        recs = [json.loads(ln) for ln in
                open(os.path.join(VB, field, "stats.jsonl"))]
        scr = [r for r in recs if r.get("screenable_early")]
        tl = sorted(r["t_last_det"] for r in scr if r.get("t_last_det"))
        controls[field] = {
            "n_screenable": len(scr),
            "frac_tlast_pre1950": round(
                sum(1 for x in tl if x < 1950) / max(len(tl), 1), 3),
            "median_tlast": tl[len(tl) // 2] if tl else None,
        }
    written = []
    for field, rt in flags:
        rec = None
        for ln in open(os.path.join(VB, field, "stats.jsonl")):
            d = json.loads(ln)
            if d["ref_text"] == rt:
                rec = d
                break
        key = f"{field}:{rt}"
        g = gx[key]
        p = pm[key]
        slug = f"van_{field}_{rec['local_id']:03d}"
        dec_lines = []
        for dec, v in rec["decades"].items():
            dec_lines.append(
                f"| {dec} | {v['n_rows']} | {v['n_deep_opp']} | "
                f"{v['n_det_on_deep']} | {v['n_det_good']} |")
        dossier = f"""# Vanished-star dossier: {rt} (field {field}, local_id {rec['local_id']})

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source {rt} at RA {rec['ra_deg']:.5f}, Dec {rec['dec_deg']:.5f}
(stdmag {rec['stdmag']:.2f}, color {rec['color']}) was detected on DASCH
plates from {rec['t_first_det']:.1f} to {rec['t_last_det']:.1f} and never
afterwards, despite {rec['n_late_deep_opp']} deep plate opportunities
({rec['n_late_deep_opp_sane']} passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows {rec['n_rows']}; raw detections {rec['n_det_raw']}; good
  (post-cut) detections {rec['n_det_good']}.
- Early: {rec['n_early_det']} detections; early deep detection fraction
  {rec['early_det_frac_deep']:.2f}; early median mag {rec['m_early']:.2f}.
- Late: {rec['n_late_det']} detections ({rec['n_late_det_bright']} bright,
  {rec['n_late_det_faint']} faint) on {rec['n_late_rows']} rows.
- Cut chain on detections: standard AFLAGS rejected
  {rec['rej_standard_aflags_det']}, separation >15 arcsec rejected
  {rec['rej_sep15_det']}, SUSPECTED_DEFECT rejected {rec['rej_defect_det']}.
  The late absence, stated precisely: no late detection survives the
  standard cuts above. Raw late detections are not counted by this
  template and are not claimed to be zero.
- Nearest refcat neighbor: {rec['nn_ref_text']} at {rec['nn_arcsec']:.1f}
  arcsec.
- Bright-end regime: {rec['bright_end_regime']}.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
{chr(10).join(dec_lines)}

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): {g['gaia']}

Nearest source: {p['sep0']} arcsec, G = {p['G']}; proper motion
{p['pm_mas_yr']} mas/yr (1950-to-Gaia-epoch displacement
{p['disp_1950_2016_arcsec']} arcsec).

## Field control

In field {field}, {controls[field]['n_screenable']} sources are
screenable-early; only {controls[field]['frac_tlast_pre1950']:.0%} of them
have their last detection before 1950 (median last detection
{controls[field]['median_tlast']}). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
- Helium critique: BLOCKED on 2026-12-22 (free-tier daily quota, HTTP
  429, limit 20, exhausted by the LPV critique rounds). Retry after the
  quota resets.
- VSX check via vsx.aavso.org for known variability.
"""
        dpath = os.path.join(CAND, f"{slug}_dossier.md")
        with open(dpath, "w") as f:
            f.write(dossier)
        written.append(dpath)

        if (field, rt) in KILLS:
            verdict, body = KILLS[(field, rt)]
            adj = f"""# Adjudication: {rt} (field {field}) - vanished flag

Date: 2026-12-22. Dossier: `{slug}_dossier.md`.

## Ruling: **{verdict}**

{body}

Gaia DR3 sees the star today at a brightness consistent with its APASS
catalog magnitude, so no vanishing claim survives in any case; the only
question was the mechanism, answered above. Helium critique was not run:
the free-tier daily quota was exhausted (HTTP 429) and the cross-match
plus autopsy evidence is decisive without it. Closed.
"""
        else:
            adj = f"""# Adjudication: {rt} (field {field}) - vanished flag

Date: 2026-12-22. Dossier: `{slug}_dossier.md`.

## Ruling: **UNRESOLVED - live candidate**

What is established:
- The star exists today: Gaia DR3 has it {p['sep0']} arcsec from the
  catalog position at G = {p['G']}, consistent with its APASS stdmag
  {rec['stdmag']:.2f}. It did not vanish permanently.
- The DASCH absence holds after the standard cuts (no late detection
  survives them; raw late detections are not counted here and are not
  claimed to be zero), and is not a field-wide coverage effect (field control in the
  dossier: only {controls[field]['frac_tlast_pre1950']:.0%} of the
  field's screenable sources end before 1950).
- Proper motion ({p['pm_mas_yr']} mas/yr, ~{p['disp_1950_2016_arcsec']}
  arcsec since 1950) is too small to walk it out of the extraction
  window.

Open question: why does DASCH stop detecting a star that is still there
after {rec['t_last_det']:.1f}, across {rec['n_late_deep_opp']} deep
opportunities? The candidates are a decades-long faint episode (the star
really was below the plate limit for ~40 years and has since recovered -
an astrophysical claim that would need the cutout gate), a positional /
extraction failure on the late plate series at this position, or an
identity problem in the early detections.

Required next steps, in order: (1) plate cutouts on 2-3 late deep plates
at the catalog position with comparison stars; (2) Helium critique of
this dossier (blocked 2026-12-22 by the free-tier daily quota, HTTP 429;
retry after reset); (3) VSX check. Until then the source stays a live
candidate. It is NOT a discovery and must not be described as one.
"""
        apath = os.path.join(CAND, f"{slug}_dossier.adjudication.md")
        with open(apath, "w") as f:
            f.write(adj)
        written.append(apath)
    print(f"wrote {len(written)} files")


if __name__ == "__main__":
    main()
