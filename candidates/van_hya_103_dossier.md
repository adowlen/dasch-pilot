# Vanished-star dossier: APASS_J093958.0-100117 (field hya, local_id 103)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J093958.0-100117 at RA 144.99153, Dec -10.02150
(stdmag 13.98, color 0.7900000214576721) was detected on DASCH
plates from 1888.1 to 1948.1 and never
afterwards, despite 41 deep plate opportunities
(41 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2788; raw detections 200; good
  (post-cut) detections 106.
- Early: 39 detections; early deep detection fraction
  0.35; early median mag 13.96.
- Late: 0 detections (0 bright,
  0 faint) on 393 rows.
- Cut chain on detections: standard AFLAGS rejected
  54, separation >15 arcsec rejected
  4, SUSPECTED_DEFECT rejected 36.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J093958.6-100141 at 25.9
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 1 | 1 | 1 |
| 1890 | 65 | 6 | 6 | 14 |
| 1900 | 339 | 13 | 12 | 14 |
| 1910 | 389 | 3 | 3 | 6 |
| 1920 | 267 | 14 | 3 | 4 |
| 1930 | 556 | 135 | 27 | 29 |
| 1940 | 777 | 178 | 36 | 38 |
| 1950 | 124 | 12 | 0 | 0 |
| 1960 | 12 | 0 | 0 | 0 |
| 1970 | 103 | 4 | 0 | 0 |
| 1980 | 154 | 25 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.1, 'G': 12.96, 'bprp': 0.98}, {'sep': 25.7, 'G': 12.08, 'bprp': 0.83}]

Nearest source: 0.13 arcsec, G = 12.959474; proper motion
11.1 mas/yr (1950-to-Gaia-epoch displacement
0.7 arcsec).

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
