# Vanished-star dossier: APASS_J201349.1-545823 (field tel, local_id 244)

Program C piggyback on the 2026-12-23 DASCH dimming batch 12.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J201349.1-545823 at RA 303.45463, Dec -54.97310
(stdmag 13.67, color 0.7599999904632568) was detected on DASCH
plates from 1889.5 to 1949.5 and never
afterwards, despite 83 deep plate opportunities
(83 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2730; raw detections 192; good
  (post-cut) detections 83.
- Early: 69 detections; early deep detection fraction
  0.28; early median mag 13.65.
- Late: 0 detections (0 bright,
  0 faint) on 191 rows.
- Cut chain on detections: standard AFLAGS rejected
  70, separation >15 arcsec rejected
  6, SUSPECTED_DEFECT rejected 33.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S31220101292 at 17.5
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 23.21
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 4 | 0 | 0 | 1 |
| 1890 | 80 | 19 | 9 | 11 |
| 1900 | 362 | 45 | 18 | 21 |
| 1910 | 289 | 7 | 6 | 8 |
| 1920 | 263 | 64 | 8 | 11 |
| 1930 | 518 | 108 | 19 | 23 |
| 1940 | 1023 | 184 | 7 | 8 |
| 1950 | 42 | 11 | 0 | 0 |
| 1970 | 54 | 25 | 0 | 0 |
| 1980 | 95 | 47 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.6, 'G': 12.75, 'bprp': 0.95}, {'sep': 4.2, 'G': 20.78, 'bprp': 0.44}, {'sep': 13.7, 'G': 18.15, 'bprp': 1.09}, {'sep': 15.8, 'G': 19.56, 'bprp': 1.74}, {'sep': 17.7, 'G': 14.93, 'bprp': 0.84}]

Nearest source: 0.58 arcsec, G = 12.751416; proper motion
35.9 mas/yr (1950-to-Gaia-epoch displacement
2.4 arcsec; displacement since the last DASCH
detection 2.4 arcsec - too small to walk the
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 4 raw detections after 1949.5; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (Latest of them: 1949.63, mag 13.48, mf38624; 1949.70, mag 12.90, b75069; 1949.88, mag 12.86, am27775.) The generator template is fixed.
