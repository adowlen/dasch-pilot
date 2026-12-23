# Vanished-star dossier: S3310033779 (field aqr, local_id 275)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S3310033779 at RA 315.52966, Dec -4.45616
(stdmag 13.97, color 0.9399999976158142) was detected on DASCH
plates from 1896.9 to 1942.6 and never
afterwards, despite 61 deep plate opportunities
(61 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 3227; raw detections 44; good
  (post-cut) detections 11.
- Early: 10 detections; early deep detection fraction
  0.04; early median mag 13.71.
- Late: 0 detections (0 bright,
  0 faint) on 484 rows.
- Cut chain on detections: standard AFLAGS rejected
  32, separation >15 arcsec rejected
  1, SUSPECTED_DEFECT rejected 0.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J210206.2-042711 at 17.6
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1890 | 117 | 14 | 0 | 1 |
| 1900 | 407 | 27 | 2 | 3 |
| 1910 | 352 | 2 | 1 | 3 |
| 1920 | 479 | 32 | 1 | 1 |
| 1930 | 458 | 74 | 0 | 2 |
| 1940 | 930 | 128 | 0 | 1 |
| 1950 | 209 | 12 | 0 | 0 |
| 1960 | 20 | 0 | 0 | 0 |
| 1970 | 106 | 20 | 0 | 0 |
| 1980 | 149 | 29 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 1.0, 'G': 13.16, 'bprp': 1.07}, {'sep': 17.8, 'G': 16.86, 'bprp': 0.83}, {'sep': 17.8, 'G': 18.77, 'bprp': 1.96}, {'sep': 18.8, 'G': 11.63, 'bprp': 0.94}]

Nearest source: 1.02 arcsec, G = 13.164766; proper motion
63.3 mas/yr (1950-to-Gaia-epoch displacement
4.2 arcsec).

## Field control

In field aqr, 272 sources are
screenable-early; only 0% of them
have their last detection before 1950 (median last detection
1989.667063515068). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
- Helium critique: BLOCKED on 2026-12-22 (free-tier daily quota, HTTP
  429, limit 20, exhausted by the LPV critique rounds). Retry after the
  quota resets.
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 6 raw detections after 1942.6 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1942.61, mag 12.44, bi668. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1942.61 (bi668), and no post-cut detection exists at any later date. The generator template is fixed.
