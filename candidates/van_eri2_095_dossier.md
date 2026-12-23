# Vanished-star dossier: APASS_J020503.8-494055 (field eri2, local_id 95)

Program C piggyback on the 2026-12-23 DASCH dimming batch 8.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J020503.8-494055 at RA 31.26600, Dec -49.68205
(stdmag 13.78, color 0.7799999713897705) was detected on DASCH
plates from 1895.5 to 1938.0 and never
afterwards, despite 63 deep plate opportunities
(62 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1782; raw detections 22; good
  (post-cut) detections 14.
- Early: 12 detections; early deep detection fraction
  0.07; early median mag 13.79.
- Late: 0 detections (0 bright,
  0 faint) on 130 rows.
- Cut chain on detections: standard AFLAGS rejected
  6, separation >15 arcsec rejected
  0, SUSPECTED_DEFECT rejected 2.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: T804508201 at 33.3
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 4.16
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 3 | 1 | 0 | 0 |
| 1890 | 55 | 24 | 4 | 5 |
| 1900 | 258 | 21 | 1 | 2 |
| 1910 | 148 | 4 | 2 | 2 |
| 1920 | 171 | 47 | 2 | 2 |
| 1930 | 351 | 75 | 3 | 3 |
| 1940 | 666 | 130 | 0 | 0 |
| 1950 | 55 | 23 | 0 | 0 |
| 1970 | 16 | 9 | 0 | 0 |
| 1980 | 59 | 31 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.8, 'G': 12.85, 'bprp': 0.95}, {'sep': 9.0, 'G': 21.25, 'bprp': 1.11}, {'sep': 15.9, 'G': 21.55, 'bprp': 2.38}, {'sep': 25.7, 'G': 18.48, 'bprp': 1.45}]

Nearest source: 0.79 arcsec, G = 12.848992; proper motion
50.4 mas/yr (1950-to-Gaia-epoch displacement
3.3 arcsec; displacement since the last DASCH
detection 3.9 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field eri2, 117 sources are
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

## Cutout gate addendum (2026-12-23, batch 8)

Plate cutout gate (code/check_vanished_cutouts_batch8.py, runs/2026-12-23-cutout-gate-batch8): verdict SURVIVES - genuinely absent/faint on late deep plates; late plate classes [absent, ambiguous, absent], early control plate PRESENT. First gate attempt failed on a DASCH API 429 (Too Many Requests) before any plate was classified; the retry completed. Pair-light test against the nearest neighbor (T804508201, 33.3 arcsec, stdmag 8.05): INCONCLUSIVE - the neighbor has zero plates where it is listed alone and only 1 merged plate before the 1938.0 cutoff (merged 8.96 before, 8.95 on 15 plates after), so pair-light cannot settle presence for this geometry. VSX route returned HTTP 403 on 2026-12-23: novelty UNVERIFIED.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 2 raw detections after 1938.0; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (Latest of them: 1939.32, mag 9.88, am19649; 1944.63, mag 11.96, bi1695.) The generator template is fixed.
