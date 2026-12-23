# Vanished-star dossier: N201113397 (field lmi, local_id 133)

Program C piggyback on the 2026-12-23 DASCH dimming batch 8.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source N201113397 at RA 164.01463, Dec 25.69543
(stdmag 14.00, color 0.5799999833106995) was detected on DASCH
plates from 1894.2 to 1941.4 and never
afterwards, despite 13 deep plate opportunities
(13 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2648; raw detections 88; good
  (post-cut) detections 21.
- Early: 15 detections; early deep detection fraction
  0.47; early median mag 14.45.
- Late: 0 detections (0 bright,
  0 faint) on 522 rows.
- Cut chain on detections: standard AFLAGS rejected
  59, separation >15 arcsec rejected
  7, SUSPECTED_DEFECT rejected 1.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: N20111332670 at 17.8
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 6.07
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 15 | 2 | 2 | 4 |
| 1900 | 277 | 2 | 2 | 2 |
| 1910 | 366 | 4 | 2 | 2 |
| 1920 | 258 | 2 | 1 | 7 |
| 1930 | 602 | 53 | 1 | 1 |
| 1940 | 607 | 33 | 2 | 5 |
| 1950 | 269 | 5 | 0 | 0 |
| 1960 | 12 | 2 | 0 | 0 |
| 1970 | 106 | 5 | 0 | 0 |
| 1980 | 135 | 1 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.1, 'G': 13.88, 'bprp': 0.73}, {'sep': 28.0, 'G': 9.15, 'bprp': 0.93}]

Nearest source: 0.15 arcsec, G = 13.880067; proper motion
9.9 mas/yr (1950-to-Gaia-epoch displacement
0.7 arcsec; displacement since the last DASCH
detection 0.7 arcsec - too small to walk the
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 13 raw detections after 1941.4; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (The latest: 1981.38, mag 9.82, dnr1101.) The generator template is fixed.
