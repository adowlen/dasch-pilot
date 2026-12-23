# Vanished-star dossier: APASS_J124435.6-250706 (field hya2, local_id 78)

Program C piggyback on the 2026-12-23 DASCH dimming batch 13.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J124435.6-250706 at RA 191.14818, Dec -25.11840
(stdmag 13.51, color 1.0399999618530273) was detected on DASCH
plates from 1895.4 to 1949.5 and never
afterwards, despite 85 deep plate opportunities
(84 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1850; raw detections 289; good
  (post-cut) detections 138.
- Early: 45 detections; early deep detection fraction
  0.23; early median mag 13.49.
- Late: 0 detections (0 bright,
  0 faint) on 199 rows.
- Cut chain on detections: standard AFLAGS rejected
  62, separation >15 arcsec rejected
  2, SUSPECTED_DEFECT rejected 87.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S2012203422 at 14.0
  arcsec.
- Refcat entries within 15 arcsec (cut 6): S2012203422 at 14.0 arcsec (stdmag 17.399999618530273).
- Expected late detections if unchanged: 19.35
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 28 | 5 | 3 | 6 |
| 1900 | 159 | 10 | 5 | 6 |
| 1910 | 175 | 6 | 6 | 6 |
| 1920 | 135 | 46 | 4 | 6 |
| 1930 | 374 | 201 | 40 | 46 |
| 1940 | 779 | 284 | 65 | 68 |
| 1950 | 96 | 15 | 0 | 0 |
| 1970 | 43 | 23 | 0 | 0 |
| 1980 | 60 | 47 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.2, 'G': 12.16, 'bprp': 1.26}, {'sep': 9.3, 'G': 18.62, 'bprp': 0.99}, {'sep': 12.5, 'G': 18.24, 'bprp': 1.05}, {'sep': 13.9, 'G': 16.7, 'bprp': 1.14}, {'sep': 16.4, 'G': 16.17, 'bprp': 0.84}]

Nearest source: 0.21 arcsec, G = 12.156484; proper motion
14.5 mas/yr (1950-to-Gaia-epoch displacement
1.0 arcsec; displacement since the last DASCH
detection 1.0 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field hya2, 171 sources are
screenable-early; only 2% of them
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 2 raw detections after 1949.5; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (Latest of them: 1950.20, mag 12.98, rh15275; 1951.17, mag 12.18, ka2364.) The generator template is fixed.
