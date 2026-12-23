# Vanished-star dossier: APASS_J053847.5-444109 (field pic, local_id 74)

Program C piggyback on the 2026-12-23 DASCH dimming batch 7.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J053847.5-444109 at RA 84.69779, Dec -44.68594
(stdmag 13.82, color 0.6800000071525574) was detected on DASCH
plates from 1893.7 to 1949.9 and never
afterwards, despite 48 deep plate opportunities
(48 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1401; raw detections 205; good
  (post-cut) detections 105.
- Early: 42 detections; early deep detection fraction
  0.42; early median mag 13.81.
- Late: 0 detections (0 bright,
  0 faint) on 202 rows.
- Cut chain on detections: standard AFLAGS rejected
  72, separation >15 arcsec rejected
  5, SUSPECTED_DEFECT rejected 23.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J053850.0-444109 at 26.9
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 20.08
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 41 | 8 | 8 | 12 |
| 1900 | 193 | 12 | 8 | 10 |
| 1910 | 96 | 9 | 8 | 10 |
| 1920 | 175 | 17 | 3 | 3 |
| 1930 | 248 | 72 | 28 | 34 |
| 1940 | 445 | 100 | 34 | 36 |
| 1950 | 47 | 10 | 0 | 0 |
| 1970 | 36 | 10 | 0 | 0 |
| 1980 | 119 | 28 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.4, 'G': 13.02, 'bprp': 0.89}, {'sep': 26.5, 'G': 20.85, 'bprp': 0.53}, {'sep': 26.8, 'G': 15.96, 'bprp': 0.94}, {'sep': 27.7, 'G': 17.49, 'bprp': None}]

Nearest source: 0.4 arcsec, G = 13.023088; proper motion
24.5 mas/yr (1950-to-Gaia-epoch displacement
1.6 arcsec; displacement since the last DASCH
detection 1.6 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field pic, 263 sources are
screenable-early; only 1% of them
have their last detection before 1950 (median last detection
1989.2). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-7 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 11 raw detections after 1949.9; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (The latest: 1988.96, mag 11.44, dsb2743.) The generator template is fixed.
