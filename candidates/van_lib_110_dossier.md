# Vanished-star dossier: APASS_J152100.8-153213 (field lib, local_id 110)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J152100.8-153213 at RA 230.25341, Dec -15.53693
(stdmag 10.70, color 0.5799999833106995) was detected on DASCH
plates from 1891.5 to 1942.4 and never
afterwards, despite 341 deep plate opportunities
(182 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2605; raw detections 285; good
  (post-cut) detections 124.
- Early: 116 detections; early deep detection fraction
  0.10; early median mag 10.67.
- Late: 0 detections (0 bright,
  0 faint) on 395 rows.
- Cut chain on detections: standard AFLAGS rejected
  143, separation >15 arcsec rejected
  0, SUSPECTED_DEFECT rejected 18.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J152103.1-153231 at 37.8
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 1 | 0 | 0 |
| 1890 | 74 | 74 | 50 | 50 |
| 1900 | 317 | 297 | 33 | 33 |
| 1910 | 433 | 377 | 19 | 19 |
| 1920 | 287 | 254 | 7 | 7 |
| 1930 | 376 | 343 | 12 | 12 |
| 1940 | 722 | 657 | 3 | 3 |
| 1950 | 143 | 100 | 0 | 0 |
| 1960 | 13 | 13 | 0 | 0 |
| 1970 | 129 | 122 | 0 | 0 |
| 1980 | 110 | 106 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.7, 'G': 9.91, 'bprp': 0.84}, {'sep': 3.9, 'G': 15.29, 'bprp': 0.97}, {'sep': 11.8, 'G': 15.91, 'bprp': 3.25}, {'sep': 18.2, 'G': 15.66, 'bprp': 1.01}, {'sep': 22.1, 'G': 17.98, 'bprp': 1.01}]

Nearest source: 0.65 arcsec, G = 9.90886; proper motion
40.3 mas/yr (1950-to-Gaia-epoch displacement
2.7 arcsec).

## Field control

In field lib, 158 sources are
screenable-early; only 1% of them
have their last detection before 1950 (median last detection
1989.666675126027). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
- Helium critique: BLOCKED on 2026-12-22 (free-tier daily quota, HTTP
  429, limit 20, exhausted by the LPV critique rounds). Retry after the
  quota resets.
- VSX check via vsx.aavso.org for known variability.
