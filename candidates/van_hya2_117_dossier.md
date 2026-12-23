# Vanished-star dossier: APASS_J124552.5-245522 (field hya2, local_id 117)

Program C piggyback on the 2026-12-23 DASCH dimming batch 13.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J124552.5-245522 at RA 191.46887, Dec -24.92267
(stdmag 13.70, color 0.699999988079071) was detected on DASCH
plates from 1895.4 to 1949.3 and never
afterwards, despite 72 deep plate opportunities
(71 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1837; raw detections 200; good
  (post-cut) detections 122.
- Early: 40 detections; early deep detection fraction
  0.24; early median mag 13.62.
- Late: 0 detections (0 bright,
  0 faint) on 191 rows.
- Cut chain on detections: standard AFLAGS rejected
  34, separation >15 arcsec rejected
  6, SUSPECTED_DEFECT rejected 38.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S20122033182 at 13.1
  arcsec.
- Refcat entries within 15 arcsec (cut 6): S20122033182 at 13.1 arcsec (stdmag 17.260000228881836).
- Expected late detections if unchanged: 16.99
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 0 | 0 | 0 |
| 1890 | 26 | 5 | 4 | 4 |
| 1900 | 152 | 11 | 5 | 6 |
| 1910 | 177 | 6 | 6 | 6 |
| 1920 | 142 | 41 | 9 | 11 |
| 1930 | 364 | 175 | 37 | 42 |
| 1940 | 783 | 253 | 51 | 53 |
| 1950 | 92 | 13 | 0 | 0 |
| 1970 | 41 | 21 | 0 | 0 |
| 1980 | 58 | 38 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.5, 'G': 12.8, 'bprp': 0.92}, {'sep': 4.6, 'G': 19.22, 'bprp': 1.04}, {'sep': 13.6, 'G': 17.09, 'bprp': 0.8}, {'sep': 26.0, 'G': 10.98, 'bprp': 0.84}, {'sep': 26.5, 'G': 20.07, 'bprp': 0.81}]

Nearest source: 0.51 arcsec, G = 12.798673; proper motion
32.2 mas/yr (1950-to-Gaia-epoch displacement
2.1 arcsec; displacement since the last DASCH
detection 2.1 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field hya2, 171 sources are
screenable-early; only 2% of them
have their last detection before 1950 (median last detection
1989.5). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-7 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 2 raw detections after 1949.3 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1949.34, mag 13.95, mf38271. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1949.34 (mf38271), and no post-cut detection exists at any later date. The generator template is fixed.
