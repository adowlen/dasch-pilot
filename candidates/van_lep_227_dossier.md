# Vanished-star dossier: APASS_J053031.8-193953 (field lep, local_id 227)

Program C piggyback on the 2026-12-22 DASCH dimming batch 5.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J053031.8-193953 at RA 82.63268, Dec -19.66475
(stdmag 13.80, color 0.47999998927116394) was detected on DASCH
plates from 1890.7 to 1948.7 and never
afterwards, despite 39 deep plate opportunities
(39 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1836; raw detections 261; good
  (post-cut) detections 118.
- Early: 33 detections; early deep detection fraction
  0.31; early median mag 13.80.
- Late: 0 detections (0 bright,
  0 faint) on 167 rows.
- Cut chain on detections: standard AFLAGS rejected
  51, separation >15 arcsec rejected
  5, SUSPECTED_DEFECT rejected 87.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S023133013632 at 39.5
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 12.19
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 39 | 6 | 5 | 7 |
| 1900 | 200 | 3 | 3 | 8 |
| 1910 | 161 | 2 | 2 | 3 |
| 1920 | 154 | 19 | 1 | 2 |
| 1930 | 438 | 164 | 57 | 62 |
| 1940 | 676 | 163 | 34 | 36 |
| 1950 | 89 | 14 | 0 | 0 |
| 1970 | 21 | 7 | 0 | 0 |
| 1980 | 57 | 18 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.2, 'G': 13.21, 'bprp': 0.66}, {'sep': 29.0, 'G': 19.05, 'bprp': 1.56}]

Nearest source: 0.17 arcsec, G = 13.209461; proper motion
10.2 mas/yr (1950-to-Gaia-epoch displacement
0.7 arcsec; displacement since the last DASCH
detection 0.7 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field lep, 250 sources are
screenable-early; only 2% of them
have their last detection before 1950 (median last detection
1989.2). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-5 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 13 raw detections after 1948.7; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (The latest: 1983.92, mag 11.59, dsb1134.) The generator template is fixed.
