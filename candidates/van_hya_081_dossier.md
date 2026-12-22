# Vanished-star dossier: APASS_J093932.1-092146 (field hya, local_id 81)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J093932.1-092146 at RA 144.88366, Dec -9.36284
(stdmag 13.37, color 0.6600000262260437) was detected on DASCH
plates from 1888.1 to 1947.1 and never
afterwards, despite 126 deep plate opportunities
(126 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2701; raw detections 161; good
  (post-cut) detections 79.
- Early: 57 detections; early deep detection fraction
  0.33; early median mag 13.38.
- Late: 0 detections (0 bright,
  0 faint) on 415 rows.
- Cut chain on detections: standard AFLAGS rejected
  64, separation >15 arcsec rejected
  10, SUSPECTED_DEFECT rejected 8.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S12132317324 at 18.6
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 1 | 1 | 1 |
| 1890 | 65 | 15 | 13 | 21 |
| 1900 | 355 | 22 | 20 | 22 |
| 1910 | 405 | 7 | 6 | 6 |
| 1920 | 285 | 36 | 4 | 6 |
| 1930 | 479 | 113 | 6 | 8 |
| 1940 | 695 | 205 | 13 | 15 |
| 1950 | 132 | 27 | 0 | 0 |
| 1960 | 12 | 3 | 0 | 0 |
| 1970 | 109 | 24 | 0 | 0 |
| 1980 | 162 | 72 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.5, 'G': 12.52, 'bprp': 0.86}, {'sep': 18.5, 'G': 16.18, 'bprp': 1.08}, {'sep': 25.6, 'G': 16.26, 'bprp': 0.93}, {'sep': 27.8, 'G': 17.02, 'bprp': 1.42}]

Nearest source: 0.49 arcsec, G = 12.520105; proper motion
29.8 mas/yr (1950-to-Gaia-epoch displacement
2.0 arcsec).

## Field control

In field hya, 198 sources are
screenable-early; only 2% of them
have their last detection before 1950 (median last detection
1989.9161511397258). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
- Helium critique: BLOCKED on 2026-12-22 (free-tier daily quota, HTTP
  429, limit 20, exhausted by the LPV critique rounds). Retry after the
  quota resets.
- VSX check via vsx.aavso.org for known variability.
