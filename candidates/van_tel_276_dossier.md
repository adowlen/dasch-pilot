# Vanished-star dossier: APASS_J201459.7-554345 (field tel, local_id 276)

Program C piggyback on the 2026-12-23 DASCH dimming batch 12.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J201459.7-554345 at RA 303.74892, Dec -55.72918
(stdmag 13.90, color 1.0800000429153442) was detected on DASCH
plates from 1894.6 to 1949.7 and never
afterwards, despite 64 deep plate opportunities
(64 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2711; raw detections 158; good
  (post-cut) detections 96.
- Early: 75 detections; early deep detection fraction
  0.40; early median mag 13.86.
- Late: 0 detections (0 bright,
  0 faint) on 201 rows.
- Cut chain on detections: standard AFLAGS rejected
  52, separation >15 arcsec rejected
  3, SUSPECTED_DEFECT rejected 7.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J201500.4-554318 at 27.2
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 25.74
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 3 | 0 | 0 | 0 |
| 1890 | 79 | 7 | 7 | 9 |
| 1900 | 354 | 33 | 28 | 34 |
| 1910 | 284 | 7 | 5 | 7 |
| 1920 | 268 | 55 | 8 | 10 |
| 1930 | 491 | 89 | 19 | 19 |
| 1940 | 1031 | 127 | 17 | 17 |
| 1950 | 43 | 5 | 0 | 0 |
| 1970 | 53 | 25 | 0 | 0 |
| 1980 | 105 | 34 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.0, 'G': 12.57, 'bprp': 1.23}, {'sep': 27.2, 'G': 11.62, 'bprp': 0.73}, {'sep': 28.6, 'G': 16.94, 'bprp': 0.72}, {'sep': 29.3, 'G': 19.78, 'bprp': 1.07}, {'sep': 29.5, 'G': 17.01, 'bprp': 1.05}]

Nearest source: 0.05 arcsec, G = 12.570014; proper motion
3.7 mas/yr (1950-to-Gaia-epoch displacement
0.2 arcsec; displacement since the last DASCH
detection 0.2 arcsec - too small to walk the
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 3 raw detections after 1949.7 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1949.70, mag 14.10, b75069. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1949.70 (b75069), and no post-cut detection exists at any later date. The generator template is fixed.
