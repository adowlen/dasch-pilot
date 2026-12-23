#!/usr/bin/env python3
"""Build compact dossiers + adjudications for batch-5 vanished flags
that survived the Gaia cross-match and the screen upgrades.

Reads runs/2026-12-22-vanished-batch5/{summary.json, per-field
stats.jsonl, gaia_crossmatch.json, gaia_pm.json, field_control.json,
adjudication_checks.json} and writes one dossier + adjudication per
SURVIVES flag to candidates/van_<field>_<local_id>_dossier.md (the
batch-4 format). Flags that failed a check get no dossier; their
verdicts live in adjudication_checks.json and the run report.

Per this track's instructions, plate cutouts are the next gate and
Helium critique is NOT run on batch-5 flags yet.
"""

import json
import os

PROJECT = os.path.expanduser("~/workspace/projects/dasch-pilot")
VB = os.path.join(PROJECT, "runs", "2026-12-22-vanished-batch5")
CAND = os.path.join(PROJECT, "candidates")
FIELDS = ["tri", "phe", "cnc", "crt", "cap", "lep"]


def load(field, name):
    with open(os.path.join(VB, field, name)) as f:
        return [json.loads(ln) for ln in f if ln.strip()]


def main():
    with open(os.path.join(VB, "gaia_crossmatch.json")) as f:
        xm = json.load(f)
    with open(os.path.join(VB, "gaia_pm.json")) as f:
        pm = json.load(f)
    with open(os.path.join(VB, "field_control.json")) as f:
        fc_all = json.load(f)
    with open(os.path.join(VB, "adjudication_checks.json")) as f:
        checks = json.load(f)

    built = []
    for field in FIELDS:
        for r in load(field, "stats.jsonl"):
            if not str(r.get("status", "")).startswith("candidate"):
                continue
            key = f"{field}:{r['ref_text']}"
            if checks[key]["verdict"] != "SURVIVES - dossier":
                continue
            chk = checks[key]
            g = xm[key]
            p = pm[key]
            fc = fc_all[field]
            stem = f"van_{field}_{r['local_id']:03d}_dossier"
            decades = r.get("decades", {})
            dtab = "\n".join(
                f"| {d} | {v['n_rows']} | {v['n_deep_opp']} | "
                f"{v['n_det_on_deep']} | {v['n_det_good']} |"
                for d, v in sorted(decades.items()))
            neigh = chk["refcat_within_15arcsec"]
            neigh_txt = ("; ".join(
                f"{n['ref_text']} at {n['sep_arcsec']} arcsec "
                f"(stdmag {n['stdmag']})" for n in neigh)
                if neigh else "none within 15 arcsec")
            dossier = f"""# Vanished-star dossier: {r['ref_text']} (field {field}, local_id {r['local_id']})

Program C piggyback on the 2026-12-22 DASCH dimming batch 5.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: {r['status']}.

## The claim

APASS refcat source {r['ref_text']} at RA {r['ra_deg']:.5f}, Dec {r['dec_deg']:.5f}
(stdmag {r['stdmag']:.2f}, color {r['color']}) was detected on DASCH
plates from {r['t_first_det']:.1f} to {r['t_last_det']:.1f} and never
afterwards, despite {r['n_late_deep_opp']} deep plate opportunities
({r['n_late_deep_opp_sane']} passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows {r['n_rows']}; raw detections {r['n_det_raw']}; good
  (post-cut) detections {r['n_det_good']}.
- Early: {r['n_early_det']} detections; early deep detection fraction
  {r['early_det_frac_deep']:.2f}; early median mag {r['m_early']:.2f}.
- Late: {r['n_late_det']} detections ({r['n_late_det_bright']} bright,
  {r['n_late_det_faint']} faint) on {r['n_late_rows']} rows.
- Cut chain on detections: standard AFLAGS rejected
  {r['rej_standard_aflags_det']}, separation >15 arcsec rejected
  {r['rej_sep15_det']}, SUSPECTED_DEFECT rejected {r['rej_defect_det']}.
  The late absence, stated precisely: no late detection survives the
  standard cuts above. Raw late detections are not counted by this
  template and are not claimed to be zero.
- Nearest refcat neighbor: {r['nn_ref_text']} at {r['nn_arcsec']:.1f}
  arcsec.
- Refcat entries within 15 arcsec (cut 6): {neigh_txt}.
- Expected late detections if unchanged: {chk['expected_late_det']}
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: {r['bright_end_regime']}.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
{dtab}

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): {g['gaia'][:5]}

Nearest source: {p['sep0']} arcsec, G = {p['G']}; proper motion
{p['pm_mas_yr']} mas/yr (1950-to-Gaia-epoch displacement
{p['disp_1950_2016_arcsec']} arcsec; displacement since the last DASCH
detection {p['disp_lastdet_2016_arcsec']} arcsec - too small to walk the
star out of the extraction window).

## Field control

In field {field}, {fc['n_screenable_early']} sources are
screenable-early; only {100 * fc['frac_last_det_before_1950']:.0f}% of them
have their last detection before 1950 (median last detection
{fc['median_last_det']:.1f}). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-5 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.
"""
            with open(os.path.join(CAND, stem + ".md"), "w") as f:
                f.write(dossier)
            adj = f"""# Adjudication: {r['ref_text']} (field {field}) - vanished flag

Date: 2026-12-22. Dossier: `{stem}.md`.

## Ruling: **UNRESOLVED - live candidate**

What is established:
- The star exists today: Gaia DR3 has it {p['sep0']} arcsec from the
  catalog position at G = {p['G']}, consistent with its APASS stdmag
  {r['stdmag']:.2f}. It did not vanish permanently.
- The DASCH absence holds after the standard cuts (no late detection
  survives them; raw late detections are not counted here and are not
  claimed to be zero), and is not a field-wide coverage effect (field control in the
  dossier: only {100 * fc['frac_last_det_before_1950']:.0f}% of the
  field's screenable sources end before 1950).
- Proper motion ({p['pm_mas_yr']} mas/yr, ~{p['disp_1950_2016_arcsec']}
  arcsec since 1950) is too small to walk it out of the extraction
  window.
- The absence is statistically solid: {chk['expected_late_det']} late
  detections expected if unchanged, zero observed.
- Cut 6 passes: {neigh_txt}.

Open question: why does DASCH stop detecting a star that is still there
after {r['t_last_det']:.1f}, across {r['n_late_deep_opp']} deep
opportunities? The candidates are a decades-long faint episode (the star
really was below the plate limit for decades and has since recovered -
an astrophysical claim that would need the cutout gate), a positional /
extraction failure on the late plate series at this position, or an
identity problem in the early detections.

Required next steps, in order: (1) plate cutouts on 2-3 late deep plates
at the catalog position with comparison stars; (2) Helium critique of
this dossier (not run in this track, by instruction); (3) VSX check.
Until then the source stays a live candidate. It is NOT a discovery and
must not be described as one.
"""
            with open(os.path.join(CAND, stem + ".adjudication.md"),
                      "w") as f:
                f.write(adj)
            built.append(stem)
            print("built", stem)
    print(f"{len(built)} dossiers built")


if __name__ == "__main__":
    main()
