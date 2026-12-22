# Vanished-star dossier: S0332010107 (field eri, local_id 148)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S0332010107 at RA 55.47740, Dec -25.17789
(stdmag 13.96, color 1.3700000047683716) was detected on DASCH
plates from 1897.2 to 1948.9 and never
afterwards, despite 25 deep plate opportunities
(25 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1445; raw detections 66; good
  (post-cut) detections 22.
- Early: 8 detections; early deep detection fraction
  0.10; early median mag 14.45.
- Late: 0 detections (0 bright,
  0 faint) on 172 rows.
- Cut chain on detections: standard AFLAGS rejected
  36, separation >15 arcsec rejected
  1, SUSPECTED_DEFECT rejected 7.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J034154.3-251046 at 6.6
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 0 | 0 | 0 |
| 1890 | 69 | 5 | 0 | 1 |
| 1900 | 170 | 3 | 0 | 0 |
| 1910 | 113 | 0 | 0 | 1 |
| 1920 | 122 | 11 | 2 | 2 |
| 1930 | 257 | 36 | 7 | 9 |
| 1940 | 540 | 96 | 8 | 9 |
| 1950 | 88 | 19 | 0 | 0 |
| 1970 | 32 | 6 | 0 | 0 |
| 1980 | 52 | 0 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.0, 'G': 13.22, 'bprp': 1.18}, {'sep': 8.6, 'G': 18.75, 'bprp': 0.65}, {'sep': 14.2, 'G': 12.74, 'bprp': 0.92}, {'sep': 14.9, 'G': 18.22, 'bprp': 2.73}, {'sep': 15.9, 'G': 15.3, 'bprp': 1.46}]

Nearest source: 0.01 arcsec, G = 13.218817; proper motion
0.9 mas/yr (1950-to-Gaia-epoch displacement
0.1 arcsec).

## Field control

In field eri, 147 sources are
screenable-early; only 1% of them
have their last detection before 1950 (median last detection
1989.6677236383564). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
- Helium critique: BLOCKED on 2026-12-22 (free-tier daily quota, HTTP
  429, limit 20, exhausted by the LPV critique rounds). Retry after the
  quota resets.
- VSX check via vsx.aavso.org for known variability.
