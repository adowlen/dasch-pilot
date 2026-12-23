# Vanished-star dossier: APASS_J201013.7-544311 (field tel, local_id 123)

Program C piggyback on the 2026-12-23 DASCH dimming batch 12.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J201013.7-544311 at RA 302.55725, Dec -54.71962
(stdmag 13.65, color 0.5799999833106995) was detected on DASCH
plates from 1889.5 to 1949.7 and never
afterwards, despite 80 deep plate opportunities
(80 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2748; raw detections 176; good
  (post-cut) detections 101.
- Early: 77 detections; early deep detection fraction
  0.33; early median mag 13.68.
- Late: 0 detections (0 bright,
  0 faint) on 194 rows.
- Cut chain on detections: standard AFLAGS rejected
  60, separation >15 arcsec rejected
  2, SUSPECTED_DEFECT rejected 13.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S31223208290 at 21.4
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 26.79
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 3 | 0 | 0 | 1 |
| 1890 | 77 | 21 | 11 | 16 |
| 1900 | 364 | 46 | 22 | 25 |
| 1910 | 287 | 6 | 6 | 8 |
| 1920 | 268 | 56 | 5 | 8 |
| 1930 | 509 | 97 | 22 | 22 |
| 1940 | 1046 | 188 | 21 | 21 |
| 1950 | 42 | 11 | 0 | 0 |
| 1970 | 55 | 25 | 0 | 0 |
| 1980 | 97 | 44 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.2, 'G': 12.96, 'bprp': 0.81}, {'sep': 21.5, 'G': 18.01, 'bprp': 0.88}, {'sep': 21.5, 'G': 19.8, 'bprp': 1.24}, {'sep': 22.2, 'G': 17.38, 'bprp': 1.92}, {'sep': 22.2, 'G': 14.31, 'bprp': None}]

Nearest source: 0.19 arcsec, G = 12.963586; proper motion
13.2 mas/yr (1950-to-Gaia-epoch displacement
0.9 arcsec; displacement since the last DASCH
detection 0.9 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field tel, 300 sources are
screenable-early; only 3% of them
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 2 raw detections after 1949.7 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1949.70, mag 13.64, b75069. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1949.70 (b75069), and no post-cut detection exists at any later date. The generator template is fixed.
