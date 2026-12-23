# Vanished-star dossier: APASS_J052817.8-193143 (field lep, local_id 132)

Program C piggyback on the 2026-12-22 DASCH dimming batch 5.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J052817.8-193143 at RA 82.07430, Dec -19.52870
(stdmag 13.55, color 0.75) was detected on DASCH
plates from 1893.7 to 1948.1 and never
afterwards, despite 55 deep plate opportunities
(54 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1803; raw detections 51; good
  (post-cut) detections 19.
- Early: 11 detections; early deep detection fraction
  0.10; early median mag 13.54.
- Late: 0 detections (0 bright,
  0 faint) on 162 rows.
- Cut chain on detections: standard AFLAGS rejected
  25, separation >15 arcsec rejected
  4, SUSPECTED_DEFECT rejected 3.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J052818.6-193117 at 28.6
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 5.55
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 42 | 6 | 3 | 4 |
| 1900 | 203 | 5 | 4 | 5 |
| 1910 | 158 | 2 | 1 | 1 |
| 1920 | 154 | 31 | 1 | 1 |
| 1930 | 426 | 180 | 7 | 7 |
| 1940 | 657 | 175 | 1 | 1 |
| 1950 | 88 | 18 | 0 | 0 |
| 1970 | 20 | 7 | 0 | 0 |
| 1980 | 54 | 30 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.2, 'G': 12.62, 'bprp': 0.94}, {'sep': 2.2, 'G': 18.46, 'bprp': None}, {'sep': 12.2, 'G': 21.48, 'bprp': 1.73}, {'sep': 27.6, 'G': 21.1, 'bprp': 1.3}, {'sep': 28.8, 'G': 9.6, 'bprp': 0.58}]

Nearest source: 0.19 arcsec, G = 12.61871; proper motion
12.8 mas/yr (1950-to-Gaia-epoch displacement
0.8 arcsec; displacement since the last DASCH
detection 0.9 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field lep, 250 sources are
screenable-early; only 2% of them
have their last detection before 1950 (median last detection
1989.2). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-5 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 5 raw detections after 1948.1 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1948.11, mag 13.83, b73314. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1948.11 (b73314), and no post-cut detection exists at any later date. The generator template is fixed.
