# Vanished-star dossier: APASS_J094153.2-092840 (field hya, local_id 164)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J094153.2-092840 at RA 145.47181, Dec -9.47767
(stdmag 13.26, color 0.38999998569488525) was detected on DASCH
plates from 1895.3 to 1939.9 and never
afterwards, despite 61 deep plate opportunities
(61 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2656; raw detections 36; good
  (post-cut) detections 10.
- Early: 8 detections; early deep detection fraction
  0.06; early median mag 13.83.
- Late: 0 detections (0 bright,
  0 faint) on 407 rows.
- Cut chain on detections: standard AFLAGS rejected
  23, separation >15 arcsec rejected
  1, SUSPECTED_DEFECT rejected 2.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S1213231126 at 4.8
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 0 | 0 | 0 |
| 1890 | 70 | 8 | 0 | 3 |
| 1900 | 353 | 17 | 1 | 2 |
| 1910 | 393 | 5 | 2 | 2 |
| 1920 | 278 | 20 | 1 | 1 |
| 1930 | 468 | 67 | 0 | 2 |
| 1940 | 685 | 136 | 0 | 0 |
| 1950 | 125 | 19 | 0 | 0 |
| 1960 | 12 | 1 | 0 | 0 |
| 1970 | 109 | 6 | 0 | 0 |
| 1980 | 161 | 35 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 4.7, 'G': 13.19, 'bprp': 0.86}, {'sep': 5.7, 'G': 12.82, 'bprp': 0.65}]

Nearest source: 4.7 arcsec, G = 13.194027; proper motion
11.4 mas/yr (1950-to-Gaia-epoch displacement
0.8 arcsec).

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
