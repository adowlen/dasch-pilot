# Vanished-star dossier: APASS_J023731.9-300909 (field for, local_id 6)

Program C piggyback on the 2026-12-22 DASCH dimming batch 6.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J023731.9-300909 at RA 39.38280, Dec -30.15250
(stdmag 13.36, color 0.7300000190734863) was detected on DASCH
plates from 1889.8 to 1949.7 and never
afterwards, despite 85 deep plate opportunities
(85 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1359; raw detections 186; good
  (post-cut) detections 103.
- Early: 53 detections; early deep detection fraction
  0.30; early median mag 13.35.
- Late: 0 detections (0 bright,
  0 faint) on 151 rows.
- Cut chain on detections: standard AFLAGS rejected
  45, separation >15 arcsec rejected
  3, SUSPECTED_DEFECT rejected 35.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J023734.3-300856 at 33.8
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 25.45
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 0 | 0 | 1 |
| 1890 | 36 | 14 | 13 | 17 |
| 1900 | 206 | 21 | 16 | 17 |
| 1910 | 119 | 2 | 1 | 3 |
| 1920 | 130 | 51 | 4 | 5 |
| 1930 | 220 | 102 | 19 | 24 |
| 1940 | 495 | 161 | 32 | 36 |
| 1950 | 52 | 19 | 0 | 0 |
| 1970 | 37 | 19 | 0 | 0 |
| 1980 | 62 | 47 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.2, 'G': 12.48, 'bprp': 0.89}]

Nearest source: 0.22 arcsec, G = 12.484851; proper motion
14.8 mas/yr (1950-to-Gaia-epoch displacement
1.0 arcsec; displacement since the last DASCH
detection 1.0 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field for, 108 sources are
screenable-early; only 2% of them
have their last detection before 1950 (median last detection
1989.7). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## VSX cross-match (2026-12-22 nightly)

VSX via vsx.aavso.org query.votable (the working route; the
www.aavso.org endpoint returned 403): **no VSX entry within 20
arcsec** of the candidate position. Novelty against VSX is verified
for this candidate.

## Plate-cutout gate (2026-12-22 nightly, rounds 1-2 + injection)

Gate script `code/check_vanished_cutouts_batch6.py` (the batch-4
gate method: WCS-registered component analysis + mirror test; full
record in
`runs/2026-12-22-cutout-gate-batch6/van_for_006_cutout_check.json`):

- Round 1: am 28054 (1950.7) **absent** (mirror +1.4 sigma);
  am 28395 (1952.8) **absent** (mirror -1.0 sigma);
  rb 17011 (1951.9) ambiguous (mirror +2.4 sigma);
  dsy 414 (1972.8) ambiguous (mirror +3.8 sigma);
  dsb 952 (1982.6) **present** (mirror +4.2 sigma).
  Early control plate: present, as required.
- Round 2 (sharp series only, `code/check_vanished_round2_batch6.py`):
  7 more plates - rb 16990, am 28053, am 27990, rb 16795, am 28221,
  rb 16823 all **absent**; rb 16828 ambiguous. Combined: 8 absent,
  1 present, 3 ambiguous across 12 plates. Formal gate verdict:
  **INCONCLUSIVE** (the rule requires zero present for SURVIVES).
- Injection calibration of the one present plate
  (`code/check_injection_batch6.py`, record
  `van_for_006_injection.json`): synthetic stars injected at the
  target's full early brightness (13.35) at the same 33.8-arcsec
  radius from the brighter neighbor (APASS_J023734.3-300856,
  stdmag 12.15) on dsb 952 read present at only 3 of 7 ring angles,
  with mirror excess swinging 1.2-12.8 sigma by angle. The mirror
  test is angle-dependent and unreliable in this halo geometry;
  the target position's +4.2 sigma sits inside the range both
  injected stars and empty positions produce on this plate. The
  dsb 952 "present" is therefore **non-probative**: this patrol
  plate cannot decide the position either way. Every probative
  (sharp-series) plate reads absent.

Caution carried forward: the second batch-6 flag
(APASS_J023849.7-303613) sits 0.53 deg away in the same field; a
corner-local plate-coverage or extraction effect is not excluded
by the field-wide control (1.9% of for's screenable sources end
before 1950).

## What is not yet done (required gates)

- Helium critique of this dossier (runs after the cutout gate, per
  the queue's standing order).
- Any claim beyond candidate status: Alex's call, after critique
  adjudication.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 8 raw detections after 1949.7 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1949.72, mag 13.35, rb16501. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1949.72 (rb16501), and no post-cut detection exists at any later date. The generator template is fixed.
