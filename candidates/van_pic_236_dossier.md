# Vanished-star dossier: S0300032808 (field pic, local_id 236)

Program C piggyback on the 2026-12-23 DASCH dimming batch 7.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S0300032808 at RA 85.38734, Dec -44.74378
(stdmag 13.88, color 0.49000000953674316) was detected on DASCH
plates from 1893.7 to 1949.9 and never
afterwards, despite 19 deep plate opportunities
(19 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1401; raw detections 108; good
  (post-cut) detections 56.
- Early: 21 detections; early deep detection fraction
  0.28; early median mag 14.16.
- Late: 0 detections (0 bright,
  0 faint) on 200 rows.
- Cut chain on detections: standard AFLAGS rejected
  29, separation >15 arcsec rejected
  4, SUSPECTED_DEFECT rejected 19.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J054133.3-444419 at 18.8
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 5.35
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 44 | 6 | 3 | 5 |
| 1900 | 199 | 6 | 4 | 7 |
| 1910 | 98 | 7 | 1 | 3 |
| 1920 | 165 | 12 | 3 | 3 |
| 1930 | 243 | 52 | 13 | 18 |
| 1940 | 451 | 78 | 20 | 20 |
| 1950 | 47 | 6 | 0 | 0 |
| 1970 | 36 | 5 | 0 | 0 |
| 1980 | 117 | 8 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.1, 'G': 13.58, 'bprp': 0.68}, {'sep': 18.8, 'G': 12.49, 'bprp': 0.59}]

Nearest source: 0.14 arcsec, G = 13.584398; proper motion
6.9 mas/yr (1950-to-Gaia-epoch displacement
0.5 arcsec; displacement since the last DASCH
detection 0.5 arcsec - too small to walk the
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 2 raw detections after 1949.9; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (Latest of them: 1952.07, mag 12.92, am28262; 1970.99, mag 13.64, dsb172.) The generator template is fixed.
