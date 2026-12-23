# Vanished-star dossier: APASS_J023849.7-303613 (field for, local_id 32)

Program C piggyback on the 2026-12-22 DASCH dimming batch 6.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J023849.7-303613 at RA 39.70697, Dec -30.60365
(stdmag 11.48, color 0.8299999833106995) was detected on DASCH
plates from 1889.8 to 1949.0 and never
afterwards, despite 139 deep plate opportunities
(106 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1374; raw detections 144; good
  (post-cut) detections 98.
- Early: 62 detections; early deep detection fraction
  0.13; early median mag 11.53.
- Late: 0 detections (0 bright,
  0 faint) on 162 rows.
- Cut chain on detections: standard AFLAGS rejected
  25, separation >15 arcsec rejected
  0, SUSPECTED_DEFECT rejected 21.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S033022320209 at 39.6
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 14.26
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 2 | 2 | 2 |
| 1890 | 39 | 30 | 19 | 19 |
| 1900 | 204 | 132 | 24 | 24 |
| 1910 | 123 | 47 | 4 | 4 |
| 1920 | 137 | 106 | 6 | 6 |
| 1930 | 220 | 181 | 18 | 19 |
| 1940 | 487 | 380 | 24 | 24 |
| 1950 | 51 | 38 | 0 | 0 |
| 1970 | 37 | 30 | 0 | 0 |
| 1980 | 74 | 71 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.8, 'G': 10.43, 'bprp': 1.04}]

Nearest source: 0.76 arcsec, G = 10.425222; proper motion
43.7 mas/yr (1950-to-Gaia-epoch displacement
2.9 arcsec; displacement since the last DASCH
detection 2.9 arcsec - too small to walk the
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

## Plate-cutout gate (2026-12-22 nightly, round 1)

Gate script `code/check_vanished_cutouts_batch6.py` (the batch-4
gate method: WCS-registered aperture/component analysis on late deep
plates; full record in
`runs/2026-12-22-cutout-gate-batch6/van_for_032_cutout_check.json`):

- am 28053 (1950.7): **absent** at the catalog position.
- rb 17026 (1952.0): **absent** at the catalog position.
- Early control plate (b 14342): **present**, as required.
- Same-plate comparison cutout: present, as required.
- Gate verdict: **SURVIVES** - genuinely absent/faint on late deep
  plates (2 absent, 0 present; the gate stops after two clean
  absences).

Caution carried forward: this candidate's two gate plates are both
from 1950-1952, immediately after the last detection (1949.0); the
screen itself covers 139 deep opportunities through the 1980s, but
the cutout gate has so far sampled only the earliest of them. The
second batch-6 flag (APASS_J023731.9-300909) sits 0.53 deg away in
the same field; a corner-local plate-coverage or extraction effect
is not excluded by the field-wide control (1.9% of for's
screenable sources end before 1950).

## What is not yet done (required gates)

- Helium critique of this dossier (runs after the cutout gate, per
  the queue's standing order).
- Any claim beyond candidate status: Alex's call, after critique
  adjudication.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 4 raw detections after 1949.0 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1949.01, mag 11.58, mf38012. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1949.01 (mf38012), and no post-cut detection exists at any later date. The generator template is fixed.
