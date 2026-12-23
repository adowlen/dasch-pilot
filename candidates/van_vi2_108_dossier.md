# Vanished-star dossier: T089305111 (field vi2, local_id 108)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source T089305111 at RA 204.36322, Dec 8.11626
(stdmag 11.35, color 0.7699999809265137) was detected on DASCH
plates from 1897.1 to 1938.0 and never
afterwards, despite 404 deep plate opportunities
(289 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2855; raw detections 80; good
  (post-cut) detections 55.
- Early: 54 detections; early deep detection fraction
  0.05; early median mag 11.13.
- Late: 0 detections (0 bright,
  0 faint) on 535 rows.
- Cut chain on detections: standard AFLAGS rejected
  22, separation >15 arcsec rejected
  1, SUSPECTED_DEFECT rejected 2.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J133727.0+080659 at 2.7
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1890 | 24 | 24 | 3 | 3 |
| 1900 | 335 | 249 | 18 | 21 |
| 1910 | 433 | 208 | 12 | 13 |
| 1920 | 303 | 183 | 5 | 6 |
| 1930 | 630 | 521 | 8 | 12 |
| 1940 | 595 | 505 | 0 | 0 |
| 1950 | 266 | 158 | 0 | 0 |
| 1960 | 1 | 1 | 0 | 0 |
| 1970 | 104 | 87 | 0 | 0 |
| 1980 | 164 | 158 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 3.5, 'G': 10.47, 'bprp': 0.78}]

Nearest source: 3.54 arcsec, G = 10.467936; proper motion
183.2 mas/yr (1950-to-Gaia-epoch displacement
12.1 arcsec).

## Field control

In field vi2, 103 sources are
screenable-early; only 1% of them
have their last detection before 1950 (median last detection
1989.4230056219174). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
- Helium critique: BLOCKED on 2026-12-22 (free-tier daily quota, HTTP
  429, limit 20, exhausted by the LPV critique rounds). Retry after the
  quota resets.
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 6 raw detections after 1938.0 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1938.04, mag 11.11, rh8036. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1938.04 (rh8036), and no post-cut detection exists at any later date. The generator template is fixed.
