# Vanished-star dossier: APASS_J121136.7+772536 (field cam, local_id 111)

Program C piggyback on the 2026-12-23 DASCH dimming batch 12.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J121136.7+772536 at RA 182.90291, Dec 77.42661
(stdmag 13.90, color 0.5099999904632568) was detected on DASCH
plates from 1892.3 to 1944.3 and never
afterwards, despite 105 deep plate opportunities
(105 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 4476; raw detections 107; good
  (post-cut) detections 23.
- Early: 17 detections; early deep detection fraction
  0.14; early median mag 13.86.
- Late: 0 detections (0 bright,
  0 faint) on 815 rows.
- Cut chain on detections: standard AFLAGS rejected
  67, separation >15 arcsec rejected
  4, SUSPECTED_DEFECT rejected 13.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: N11012033744 at 20.0
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 15.14
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1890 | 40 | 1 | 0 | 2 |
| 1900 | 554 | 6 | 0 | 1 |
| 1910 | 557 | 6 | 1 | 3 |
| 1920 | 466 | 13 | 3 | 5 |
| 1930 | 950 | 97 | 5 | 10 |
| 1940 | 1094 | 53 | 1 | 2 |
| 1950 | 181 | 11 | 0 | 0 |
| 1960 | 46 | 13 | 0 | 0 |
| 1970 | 246 | 39 | 0 | 0 |
| 1980 | 342 | 42 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.5, 'G': 13.29, 'bprp': 0.85}, {'sep': 19.9, 'G': 16.18, 'bprp': 0.93}]

Nearest source: 0.52 arcsec, G = 13.286064; proper motion
31.7 mas/yr (1950-to-Gaia-epoch displacement
2.1 arcsec; displacement since the last DASCH
detection 2.3 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field cam, 155 sources are
screenable-early; only 1% of them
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 21 raw detections after 1944.3; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (The latest: 1988.19, mag 10.36, dnb6143.) The generator template is fixed.
