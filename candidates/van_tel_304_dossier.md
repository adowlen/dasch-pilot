# Vanished-star dossier: S3122320144 (field tel, local_id 304)

Program C piggyback on the 2026-12-23 DASCH dimming batch 12.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S3122320144 at RA 301.69321, Dec -54.54642
(stdmag 13.97, color 1.5299999713897705) was detected on DASCH
plates from 1890.7 to 1949.7 and never
afterwards, despite 24 deep plate opportunities
(24 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2897; raw detections 171; good
  (post-cut) detections 103.
- Early: 50 detections; early deep detection fraction
  0.35; early median mag 14.33.
- Late: 0 detections (0 bright,
  0 faint) on 202 rows.
- Cut chain on detections: standard AFLAGS rejected
  51, separation >15 arcsec rejected
  1, SUSPECTED_DEFECT rejected 16.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S3122320146 at 15.8
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 8.36
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 5 | 0 | 0 | 0 |
| 1890 | 75 | 7 | 3 | 6 |
| 1900 | 359 | 27 | 13 | 17 |
| 1910 | 288 | 2 | 1 | 4 |
| 1920 | 276 | 14 | 2 | 6 |
| 1930 | 518 | 53 | 19 | 19 |
| 1940 | 1174 | 215 | 48 | 51 |
| 1950 | 45 | 7 | 0 | 0 |
| 1970 | 54 | 12 | 0 | 0 |
| 1980 | 103 | 5 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.1, 'G': 12.68, 'bprp': 1.48}, {'sep': 13.8, 'G': 19.96, 'bprp': 1.15}, {'sep': 14.0, 'G': 20.14, 'bprp': 0.83}, {'sep': 15.5, 'G': 13.2, 'bprp': 0.91}, {'sep': 18.4, 'G': 17.11, 'bprp': 0.97}]

Nearest source: 0.08 arcsec, G = 12.675859; proper motion
4.9 mas/yr (1950-to-Gaia-epoch displacement
0.3 arcsec; displacement since the last DASCH
detection 0.3 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field tel, 300 sources are
screenable-early; only 3% of them
have their last detection before 1950 (median last detection
1989.7). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-7 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 5 raw detections after 1949.7 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1949.70, mag 14.42, b75069. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1949.70 (b75069), and no post-cut detection exists at any later date. The generator template is fixed.
