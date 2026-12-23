# Vanished-star dossier: APASS_J224035.2-503735 (field gru, local_id 100)

Program C piggyback on the 2026-12-23 DASCH dimming batch 7.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J224035.2-503735 at RA 340.14666, Dec -50.62625
(stdmag 13.85, color 0.6899999976158142) was detected on DASCH
plates from 1889.5 to 1948.4 and never
afterwards, despite 70 deep plate opportunities
(70 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2320; raw detections 98; good
  (post-cut) detections 58.
- Early: 52 detections; early deep detection fraction
  0.27; early median mag 13.79.
- Late: 0 detections (0 bright,
  0 faint) on 135 rows.
- Cut chain on detections: standard AFLAGS rejected
  26, separation >15 arcsec rejected
  8, SUSPECTED_DEFECT rejected 6.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S330310013154 at 20.2
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 18.72
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 0 | 0 | 1 |
| 1890 | 67 | 14 | 9 | 14 |
| 1900 | 366 | 31 | 18 | 22 |
| 1910 | 208 | 3 | 3 | 4 |
| 1920 | 214 | 40 | 4 | 9 |
| 1930 | 415 | 93 | 3 | 5 |
| 1940 | 913 | 217 | 3 | 3 |
| 1950 | 41 | 14 | 0 | 0 |
| 1970 | 46 | 22 | 0 | 0 |
| 1980 | 48 | 34 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.5, 'G': 13.01, 'bprp': 0.85}, {'sep': 19.6, 'G': 19.84, 'bprp': None}, {'sep': 20.8, 'G': 18.12, 'bprp': 0.87}]

Nearest source: 0.48 arcsec, G = 13.013096; proper motion
29.5 mas/yr (1950-to-Gaia-epoch displacement
1.9 arcsec; displacement since the last DASCH
detection 2.0 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field gru, 155 sources are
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 2 raw detections after 1948.4; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (Latest of them: 1949.50, mag 11.28, bi4913; 1953.84, mag 12.32, am28540.) The generator template is fixed.
