# Vanished-star dossier: T797807951 (field mic, local_id 224)

Program C piggyback on the 2026-12-23 DASCH dimming batch 11.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source T797807951 at RA 318.38941, Dec -44.23621
(stdmag 12.16, color -0.09000000357627869) was detected on DASCH
plates from 1889.7 to 1943.6 and never
afterwards, despite 198 deep plate opportunities
(194 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2461; raw detections 149; good
  (post-cut) detections 73.
- Early: 63 detections; early deep detection fraction
  0.15; early median mag 12.85.
- Late: 0 detections (0 bright,
  0 faint) on 277 rows.
- Cut chain on detections: standard AFLAGS rejected
  64, separation >15 arcsec rejected
  6, SUSPECTED_DEFECT rejected 6.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: T797802321 at 17.1
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 29.2
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 5 | 4 | 1 | 1 |
| 1890 | 61 | 38 | 17 | 19 |
| 1900 | 383 | 66 | 18 | 22 |
| 1910 | 275 | 19 | 10 | 10 |
| 1920 | 228 | 108 | 7 | 9 |
| 1930 | 346 | 166 | 2 | 2 |
| 1940 | 886 | 366 | 7 | 10 |
| 1950 | 41 | 22 | 0 | 0 |
| 1970 | 122 | 78 | 0 | 0 |
| 1980 | 114 | 98 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.6, 'G': 12.03, 'bprp': 0.8}, {'sep': 16.6, 'G': 11.53, 'bprp': 0.93}, {'sep': 20.3, 'G': 16.32, 'bprp': 0.86}, {'sep': 20.9, 'G': 20.78, 'bprp': 1.06}, {'sep': 23.0, 'G': 18.93, 'bprp': 1.61}]

Nearest source: 0.58 arcsec, G = 12.031074; proper motion
36.4 mas/yr (1950-to-Gaia-epoch displacement
2.4 arcsec; displacement since the last DASCH
detection 2.6 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field mic, 206 sources are
screenable-early; only 0% of them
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 13 raw detections after 1943.6; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (The latest: 1971.65, mag 11.14, dsr303.) The generator template is fixed.
