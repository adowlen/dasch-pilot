# Vanished-star dossier: S3130330135 (field pav, local_id 170)

Program C piggyback on the 2026-12-23 DASCH dimming batch 13.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S3130330135 at RA 314.49825, Dec -59.94056
(stdmag 13.15, color 0.7300000190734863) was detected on DASCH
plates from 1891.4 to 1949.4 and never
afterwards, despite 129 deep plate opportunities
(129 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2432; raw detections 235; good
  (post-cut) detections 62.
- Early: 43 detections; early deep detection fraction
  0.16; early median mag 13.39.
- Late: 0 detections (0 bright,
  0 faint) on 182 rows.
- Cut chain on detections: standard AFLAGS rejected
  165, separation >15 arcsec rejected
  2, SUSPECTED_DEFECT rejected 6.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S3130330136 at 22.6
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 20.99
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 3 | 0 | 0 | 0 |
| 1890 | 59 | 32 | 18 | 21 |
| 1900 | 328 | 39 | 12 | 13 |
| 1910 | 204 | 7 | 3 | 4 |
| 1920 | 226 | 73 | 2 | 3 |
| 1930 | 396 | 102 | 5 | 6 |
| 1940 | 1034 | 240 | 6 | 15 |
| 1950 | 33 | 14 | 0 | 0 |
| 1970 | 54 | 39 | 0 | 0 |
| 1980 | 95 | 76 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.1, 'G': 12.67, 'bprp': 0.81}, {'sep': 13.2, 'G': 20.55, 'bprp': 2.1}, {'sep': 22.5, 'G': 12.07, 'bprp': 1.26}, {'sep': 29.5, 'G': 20.92, 'bprp': 1.19}]

Nearest source: 0.14 arcsec, G = 12.665212; proper motion
8.3 mas/yr (1950-to-Gaia-epoch displacement
0.5 arcsec; displacement since the last DASCH
detection 0.6 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field pav, 210 sources are
screenable-early; only 1% of them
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 5 raw detections after 1949.4 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1949.43, mag 13.40, mf38381. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1949.43 (mf38381), and no post-cut detection exists at any later date. The generator template is fixed.
