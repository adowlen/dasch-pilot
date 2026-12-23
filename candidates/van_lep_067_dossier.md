# Vanished-star dossier: APASS_J052647.1-192334 (field lep, local_id 67)

Program C piggyback on the 2026-12-22 DASCH dimming batch 5.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J052647.1-192334 at RA 81.69618, Dec -19.39274
(stdmag 13.52, color 0.5699999928474426) was detected on DASCH
plates from 1890.7 to 1949.6 and never
afterwards, despite 50 deep plate opportunities
(50 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1763; raw detections 151; good
  (post-cut) detections 82.
- Early: 30 detections; early deep detection fraction
  0.27; early median mag 13.52.
- Late: 0 detections (0 bright,
  0 faint) on 164 rows.
- Cut chain on detections: standard AFLAGS rejected
  48, separation >15 arcsec rejected
  4, SUSPECTED_DEFECT rejected 17.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J052647.3-192409 at 34.8
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 13.55
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 43 | 8 | 6 | 8 |
| 1900 | 204 | 3 | 3 | 6 |
| 1910 | 167 | 3 | 3 | 3 |
| 1920 | 168 | 31 | 2 | 2 |
| 1930 | 385 | 127 | 46 | 47 |
| 1940 | 631 | 150 | 16 | 16 |
| 1950 | 89 | 14 | 0 | 0 |
| 1970 | 21 | 7 | 0 | 0 |
| 1980 | 54 | 29 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.2, 'G': 12.81, 'bprp': 0.75}]

Nearest source: 0.17 arcsec, G = 12.813118; proper motion
10.5 mas/yr (1950-to-Gaia-epoch displacement
0.7 arcsec; displacement since the last DASCH
detection 0.7 arcsec - too small to walk the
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 1 raw detection after 1949.6 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1949.64, mag 13.43, mf38638. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1949.64 (mf38638), and no post-cut detection exists at any later date. The generator template is fixed.
