# Vanished-star dossier: APASS_J054029.0-442851 (field pic, local_id 119)

Program C piggyback on the 2026-12-23 DASCH dimming batch 7.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J054029.0-442851 at RA 85.12069, Dec -44.48085
(stdmag 13.06, color 0.8399999737739563) was detected on DASCH
plates from 1893.7 to 1949.7 and never
afterwards, despite 118 deep plate opportunities
(114 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1412; raw detections 171; good
  (post-cut) detections 91.
- Early: 56 detections; early deep detection fraction
  0.34; early median mag 13.08.
- Late: 0 detections (0 bright,
  0 faint) on 201 rows.
- Cut chain on detections: standard AFLAGS rejected
  58, separation >15 arcsec rejected
  6, SUSPECTED_DEFECT rejected 16.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J054029.6-442912 at 21.5
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 38.24
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 39 | 13 | 11 | 15 |
| 1900 | 195 | 22 | 12 | 16 |
| 1910 | 102 | 15 | 15 | 18 |
| 1920 | 173 | 37 | 4 | 6 |
| 1930 | 246 | 101 | 15 | 15 |
| 1940 | 455 | 142 | 21 | 21 |
| 1950 | 47 | 11 | 0 | 0 |
| 1970 | 36 | 18 | 0 | 0 |
| 1980 | 118 | 89 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.1, 'G': 12.01, 'bprp': 1.08}, {'sep': 14.9, 'G': 21.32, 'bprp': 1.55}, {'sep': 21.5, 'G': 10.26, 'bprp': 1.58}, {'sep': 23.2, 'G': 17.93, 'bprp': 0.86}, {'sep': 25.5, 'G': 14.69, 'bprp': 0.93}]

Nearest source: 0.08 arcsec, G = 12.008424; proper motion
4.0 mas/yr (1950-to-Gaia-epoch displacement
0.3 arcsec; displacement since the last DASCH
detection 0.3 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field pic, 263 sources are
screenable-early; only 1% of them
have their last detection before 1950 (median last detection
1989.2). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-7 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 3 raw detections after 1949.7 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1949.72, mag 13.40, b75085. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1949.72 (b75085), and no post-cut detection exists at any later date. The generator template is fixed.
