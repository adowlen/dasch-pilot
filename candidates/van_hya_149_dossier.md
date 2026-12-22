# Vanished-star dossier: APASS_J094112.4-093512 (field hya, local_id 149)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J094112.4-093512 at RA 145.30155, Dec -9.58663
(stdmag 13.42, color 0.6299999952316284) was detected on DASCH
plates from 1895.1 to 1938.2 and never
afterwards, despite 127 deep plate opportunities
(127 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2664; raw detections 98; good
  (post-cut) detections 44.
- Early: 38 detections; early deep detection fraction
  0.22; early median mag 13.39.
- Late: 0 detections (0 bright,
  0 faint) on 405 rows.
- Cut chain on detections: standard AFLAGS rejected
  42, separation >15 arcsec rejected
  9, SUSPECTED_DEFECT rejected 3.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S121323110173 at 10.9
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 1 | 0 | 0 |
| 1890 | 70 | 15 | 12 | 19 |
| 1900 | 358 | 22 | 6 | 6 |
| 1910 | 394 | 7 | 6 | 7 |
| 1920 | 270 | 37 | 4 | 5 |
| 1930 | 474 | 121 | 6 | 7 |
| 1940 | 691 | 208 | 0 | 0 |
| 1950 | 129 | 28 | 0 | 0 |
| 1960 | 13 | 3 | 0 | 0 |
| 1970 | 108 | 25 | 0 | 0 |
| 1980 | 155 | 71 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.5, 'G': 12.59, 'bprp': 0.83}, {'sep': 3.9, 'G': 19.91, 'bprp': None}, {'sep': 26.0, 'G': 9.6, 'bprp': 1.23}]

Nearest source: 0.45 arcsec, G = 12.588332; proper motion
29.0 mas/yr (1950-to-Gaia-epoch displacement
1.9 arcsec).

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
