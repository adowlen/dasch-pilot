# Vanished-star dossier: S31303308 (field pav, local_id 233)

Program C piggyback on the 2026-12-23 DASCH dimming batch 13.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S31303308 at RA 315.12869, Dec -59.50819
(stdmag 13.09, color -0.10999999940395355) was detected on DASCH
plates from 1892.7 to 1948.7 and never
afterwards, despite 130 deep plate opportunities
(130 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2421; raw detections 147; good
  (post-cut) detections 68.
- Early: 59 detections; early deep detection fraction
  0.23; early median mag 13.39.
- Late: 0 detections (0 bright,
  0 faint) on 182 rows.
- Cut chain on detections: standard AFLAGS rejected
  71, separation >15 arcsec rejected
  3, SUSPECTED_DEFECT rejected 5.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S31303304 at 20.1
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 30.53
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 56 | 27 | 19 | 24 |
| 1900 | 325 | 37 | 16 | 17 |
| 1910 | 206 | 8 | 7 | 8 |
| 1920 | 228 | 78 | 9 | 10 |
| 1930 | 396 | 102 | 3 | 3 |
| 1940 | 1027 | 237 | 5 | 6 |
| 1950 | 33 | 14 | 0 | 0 |
| 1970 | 55 | 40 | 0 | 0 |
| 1980 | 94 | 76 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.3, 'G': 13.22, 'bprp': 0.18}, {'sep': 20.1, 'G': 11.87, 'bprp': 0.69}]

Nearest source: 0.29 arcsec, G = 13.217655; proper motion
18.5 mas/yr (1950-to-Gaia-epoch displacement
1.2 arcsec; displacement since the last DASCH
detection 1.2 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field pav, 210 sources are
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 3 raw detections after 1948.7; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (Latest of them: 1952.66, mag 13.13, am28364; 1978.50, mag 13.13, dsb537; 1987.87, mag 13.05, dsb2408.) The generator template is fixed.
