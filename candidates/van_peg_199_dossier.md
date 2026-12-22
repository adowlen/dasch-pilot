# Vanished-star dossier: APASS_J220036.5+245104 (field peg, local_id 199)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J220036.5+245104 at RA 330.15194, Dec 24.85116
(stdmag 13.80, color 0.5699999928474426) was detected on DASCH
plates from 1896.6 to 1946.8 and never
afterwards, despite 42 deep plate opportunities
(42 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 3488; raw detections 45; good
  (post-cut) detections 18.
- Early: 13 detections; early deep detection fraction
  0.26; early median mag 13.91.
- Late: 0 detections (0 bright,
  0 faint) on 440 rows.
- Cut chain on detections: standard AFLAGS rejected
  23, separation >15 arcsec rejected
  2, SUSPECTED_DEFECT rejected 2.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J220036.9+245102 at 6.0
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1890 | 33 | 1 | 0 | 2 |
| 1900 | 355 | 4 | 1 | 1 |
| 1910 | 438 | 6 | 5 | 7 |
| 1920 | 465 | 7 | 2 | 3 |
| 1930 | 779 | 76 | 0 | 0 |
| 1940 | 978 | 53 | 4 | 5 |
| 1950 | 198 | 6 | 0 | 0 |
| 1960 | 26 | 7 | 0 | 0 |
| 1970 | 85 | 15 | 0 | 0 |
| 1980 | 131 | 14 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.3, 'G': 13.17, 'bprp': 0.82}, {'sep': 11.2, 'G': 13.56, 'bprp': 0.84}, {'sep': 21.7, 'G': 18.05, 'bprp': 1.63}, {'sep': 27.8, 'G': 20.1, 'bprp': 1.61}]

Nearest source: 0.31 arcsec, G = 13.16779; proper motion
18.4 mas/yr (1950-to-Gaia-epoch displacement
1.2 arcsec).

## Field control

In field peg, 361 sources are
screenable-early; only 1% of them
have their last detection before 1950 (median last detection
1989.811129364384). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
- Helium critique: BLOCKED on 2026-12-22 (free-tier daily quota, HTTP
  429, limit 20, exhausted by the LPV critique rounds). Retry after the
  quota resets.
- VSX check via vsx.aavso.org for known variability.
