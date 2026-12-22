# Vanished-star dossier: N0330002573 (field peg, local_id 373)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source N0330002573 at RA 330.63967, Dec 25.23464
(stdmag 13.00, color 1.0399999618530273) was detected on DASCH
plates from 1909.6 to 1946.8 and never
afterwards, despite 134 deep plate opportunities
(133 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 3573; raw detections 82; good
  (post-cut) detections 13.
- Early: 10 detections; early deep detection fraction
  0.10; early median mag 13.39.
- Late: 0 detections (0 bright,
  0 faint) on 445 rows.
- Cut chain on detections: standard AFLAGS rejected
  61, separation >15 arcsec rejected
  5, SUSPECTED_DEFECT rejected 3.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J220232.9+251409 at 9.5
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1890 | 42 | 4 | 0 | 0 |
| 1900 | 381 | 6 | 1 | 1 |
| 1910 | 454 | 8 | 7 | 7 |
| 1920 | 481 | 12 | 1 | 2 |
| 1930 | 784 | 111 | 0 | 0 |
| 1940 | 986 | 89 | 2 | 3 |
| 1950 | 191 | 10 | 0 | 0 |
| 1960 | 24 | 11 | 0 | 0 |
| 1970 | 88 | 37 | 0 | 0 |
| 1980 | 142 | 76 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.2, 'G': 12.55, 'bprp': 0.96}, {'sep': 3.5, 'G': 20.94, 'bprp': None}, {'sep': 12.2, 'G': 9.96, 'bprp': 1.57}, {'sep': 16.4, 'G': 17.28, 'bprp': 1.25}, {'sep': 22.0, 'G': 17.12, 'bprp': 1.2}]

Nearest source: 0.22 arcsec, G = 12.553745; proper motion
10.6 mas/yr (1950-to-Gaia-epoch displacement
0.7 arcsec).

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
