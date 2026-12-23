# Vanished-star dossier: APASS_J105419.4+260758 (field lmi, local_id 45)

Program C piggyback on the 2026-12-23 DASCH dimming batch 8.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J105419.4+260758 at RA 163.58098, Dec 26.13283
(stdmag 13.26, color 0.9200000166893005) was detected on DASCH
plates from 1894.1 to 1945.3 and never
afterwards, despite 211 deep plate opportunities
(211 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2642; raw detections 216; good
  (post-cut) detections 111.
- Early: 42 detections; early deep detection fraction
  0.24; early median mag 13.14.
- Late: 0 detections (0 bright,
  0 faint) on 517 rows.
- Cut chain on detections: standard AFLAGS rejected
  84, separation >15 arcsec rejected
  5, SUSPECTED_DEFECT rejected 16.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J105418.6+260721 at 38.7
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 50.89
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 14 | 8 | 5 | 5 |
| 1900 | 273 | 11 | 6 | 6 |
| 1910 | 378 | 13 | 4 | 4 |
| 1920 | 279 | 31 | 14 | 14 |
| 1930 | 586 | 175 | 40 | 47 |
| 1940 | 594 | 181 | 34 | 35 |
| 1950 | 264 | 23 | 0 | 0 |
| 1960 | 11 | 8 | 0 | 0 |
| 1970 | 98 | 66 | 0 | 0 |
| 1980 | 144 | 114 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.0, 'G': 12.16, 'bprp': 1.02}]

Nearest source: 0.02 arcsec, G = 12.157012; proper motion
0.8 mas/yr (1950-to-Gaia-epoch displacement
0.1 arcsec; displacement since the last DASCH
detection 0.1 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field lmi, 126 sources are
screenable-early; only 2% of them
have their last detection before 1950 (median last detection
1989.4). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-7 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 10 raw detections after 1945.3; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (The latest: 1984.25, mag 9.78, dnb4094.) The generator template is fixed.
