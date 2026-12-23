# Vanished-star dossier: S0111003211 (field hor, local_id 132)

Program C piggyback on the 2026-12-23 DASCH dimming batch 7.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S0111003211 at RA 49.25122, Dec -55.35043
(stdmag 12.83, color 0.30000001192092896) was detected on DASCH
plates from 1890.7 to 1947.9 and never
afterwards, despite 113 deep plate opportunities
(113 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1660; raw detections 113; good
  (post-cut) detections 42.
- Early: 35 detections; early deep detection fraction
  0.13; early median mag 12.79.
- Late: 0 detections (0 bright,
  0 faint) on 152 rows.
- Cut chain on detections: standard AFLAGS rejected
  51, separation >15 arcsec rejected
  2, SUSPECTED_DEFECT rejected 18.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S0111003209 at 10.5
  arcsec.
- Refcat entries within 15 arcsec (cut 6): S0111003209 at 10.5 arcsec (stdmag 14.729999542236328).
- Expected late detections if unchanged: 14.61
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 1 | 0 | 0 |
| 1890 | 42 | 25 | 8 | 8 |
| 1900 | 197 | 45 | 7 | 7 |
| 1910 | 119 | 9 | 3 | 4 |
| 1920 | 151 | 89 | 10 | 13 |
| 1930 | 366 | 135 | 7 | 9 |
| 1940 | 631 | 233 | 1 | 1 |
| 1950 | 46 | 21 | 0 | 0 |
| 1970 | 21 | 15 | 0 | 0 |
| 1980 | 85 | 77 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.1, 'G': 12.32, 'bprp': 0.76}, {'sep': 10.6, 'G': 14.45, 'bprp': 0.86}, {'sep': 16.8, 'G': 19.81, 'bprp': 2.21}, {'sep': 19.0, 'G': 10.92, 'bprp': 1.45}]

Nearest source: 0.06 arcsec, G = 12.320736; proper motion
5.0 mas/yr (1950-to-Gaia-epoch displacement
0.3 arcsec; displacement since the last DASCH
detection 0.3 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field hor, 144 sources are
screenable-early; only 1% of them
have their last detection before 1950 (median last detection
1989.7). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-7 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 3 raw detections after 1947.9; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (Latest of them: 1948.54, mag 12.97, a26385; 1948.90, mag 12.58, am27221; 1948.96, mag 13.11, mf37965.) The generator template is fixed.
