# Vanished-star dossier: S121320232 (field hya, local_id 196)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S121320232 at RA 144.52444, Dec -9.57176
(stdmag 13.89, color 0.8600000143051147) was detected on DASCH
plates from 1895.1 to 1938.2 and never
afterwards, despite 46 deep plate opportunities
(46 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2637; raw detections 72; good
  (post-cut) detections 31.
- Early: 26 detections; early deep detection fraction
  0.24; early median mag 13.90.
- Late: 0 detections (0 bright,
  0 faint) on 395 rows.
- Cut chain on detections: standard AFLAGS rejected
  37, separation >15 arcsec rejected
  2, SUSPECTED_DEFECT rejected 2.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S121320234 at 15.9
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 1 | 0 | 0 |
| 1890 | 63 | 8 | 5 | 9 |
| 1900 | 333 | 15 | 8 | 8 |
| 1910 | 396 | 4 | 4 | 5 |
| 1920 | 275 | 22 | 2 | 2 |
| 1930 | 485 | 58 | 5 | 7 |
| 1940 | 688 | 117 | 0 | 0 |
| 1950 | 122 | 11 | 0 | 0 |
| 1960 | 11 | 1 | 0 | 0 |
| 1970 | 103 | 3 | 0 | 0 |
| 1980 | 159 | 31 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.6, 'G': 13.17, 'bprp': 0.84}, {'sep': 8.8, 'G': 19.74, 'bprp': 1.06}, {'sep': 15.9, 'G': 12.4, 'bprp': 0.84}, {'sep': 25.8, 'G': 16.22, 'bprp': 1.06}, {'sep': 27.0, 'G': 16.6, 'bprp': 1.54}]

Nearest source: 0.58 arcsec, G = 13.170228; proper motion
35.2 mas/yr (1950-to-Gaia-epoch displacement
2.3 arcsec).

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
