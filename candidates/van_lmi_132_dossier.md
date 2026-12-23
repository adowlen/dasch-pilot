# Vanished-star dossier: N2011133116 (field lmi, local_id 132)

Program C piggyback on the 2026-12-23 DASCH dimming batch 8.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source N2011133116 at RA 164.44658, Dec 25.60438
(stdmag 13.76, color 0.8700000047683716) was detected on DASCH
plates from 1894.1 to 1948.0 and never
afterwards, despite 83 deep plate opportunities
(83 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2695; raw detections 115; good
  (post-cut) detections 60.
- Early: 10 detections; early deep detection fraction
  0.14; early median mag 13.89.
- Late: 0 detections (0 bright,
  0 faint) on 532 rows.
- Cut chain on detections: standard AFLAGS rejected
  41, separation >15 arcsec rejected
  3, SUSPECTED_DEFECT rejected 11.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J105747.9+253633 at 19.6
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 11.86
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 14 | 5 | 3 | 4 |
| 1900 | 282 | 7 | 1 | 2 |
| 1910 | 363 | 6 | 1 | 2 |
| 1920 | 253 | 6 | 1 | 2 |
| 1930 | 633 | 118 | 30 | 32 |
| 1940 | 617 | 89 | 17 | 18 |
| 1950 | 272 | 17 | 0 | 0 |
| 1960 | 15 | 5 | 0 | 0 |
| 1970 | 108 | 26 | 0 | 0 |
| 1980 | 137 | 35 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.3, 'G': 13.15, 'bprp': 0.78}, {'sep': 19.5, 'G': 11.92, 'bprp': 0.8}]

Nearest source: 0.32 arcsec, G = 13.154575; proper motion
17.9 mas/yr (1950-to-Gaia-epoch displacement
1.2 arcsec; displacement since the last DASCH
detection 1.2 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field lmi, 126 sources are
screenable-early; only 2% of them
have their last detection before 1950 (median last detection
1989.4). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-7 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 6 raw detections after 1948.0 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1948.03, mag 13.84, ir10435. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1948.03 (ir10435), and no post-cut detection exists at any later date. The generator template is fixed.
