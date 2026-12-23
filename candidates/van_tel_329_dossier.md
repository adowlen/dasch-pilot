# Vanished-star dossier: S3122323231 (field tel, local_id 329)

Program C piggyback on the 2026-12-23 DASCH dimming batch 12.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S3122323231 at RA 302.34232, Dec -55.43470
(stdmag 12.08, color 0.46000000834465027) was detected on DASCH
plates from 1897.6 to 1932.7 and never
afterwards, despite 135 deep plate opportunities
(135 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2738; raw detections 26; good
  (post-cut) detections 11.
- Early: 11 detections; early deep detection fraction
  0.03; early median mag 13.10.
- Late: 0 detections (0 bright,
  0 faint) on 195 rows.
- Cut chain on detections: standard AFLAGS rejected
  9, separation >15 arcsec rejected
  3, SUSPECTED_DEFECT rejected 3.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J200923.1-552623 at 19.7
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 4.23
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 3 | 1 | 0 | 0 |
| 1890 | 78 | 26 | 4 | 4 |
| 1900 | 359 | 53 | 1 | 1 |
| 1910 | 280 | 12 | 0 | 0 |
| 1920 | 275 | 87 | 0 | 0 |
| 1930 | 514 | 165 | 6 | 6 |
| 1940 | 1034 | 285 | 0 | 0 |
| 1950 | 42 | 15 | 0 | 0 |
| 1970 | 54 | 40 | 0 | 0 |
| 1980 | 99 | 80 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 1.1, 'G': 12.1, 'bprp': 0.99}, {'sep': 20.8, 'G': 9.51, 'bprp': 0.68}, {'sep': 22.8, 'G': 19.18, 'bprp': 2.84}, {'sep': 28.7, 'G': 20.98, 'bprp': 2.49}]

Nearest source: 1.1 arcsec, G = 12.101646; proper motion
68.1 mas/yr (1950-to-Gaia-epoch displacement
4.5 arcsec; displacement since the last DASCH
detection 5.7 arcsec - too small to walk the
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 12 raw detections after 1932.7 (this dossier's printed last-detection year), of which 4 survive the standard quality cuts: 1932.72, mag 13.06, a16238; 1932.72, mag 12.90, a16239; 1932.73, mag 12.95, a16248; 1932.75, mag 13.41, a16259. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1932.75 (a16259), and no post-cut detection exists at any later date. The generator template is fixed.
