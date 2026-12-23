# Vanished-star dossier: APASS_J073432.5-824650 (field cha, local_id 71)

Program C piggyback on the 2026-12-23 DASCH dimming batch 13.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J073432.5-824650 at RA 113.63552, Dec -82.78042
(stdmag 13.94, color 1.6799999475479126) was detected on DASCH
plates from 1897.9 to 1947.3 and never
afterwards, despite 60 deep plate opportunities
(60 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 3802; raw detections 190; good
  (post-cut) detections 14.
- Early: 8 detections; early deep detection fraction
  0.09; early median mag 14.05.
- Late: 0 detections (0 bright,
  0 faint) on 407 rows.
- Cut chain on detections: standard AFLAGS rejected
  144, separation >15 arcsec rejected
  24, SUSPECTED_DEFECT rejected 8.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S11002226132 at 9.6
  arcsec.
- Refcat entries within 15 arcsec (cut 6): S11002226132 at 9.6 arcsec (stdmag 16.40999984741211).
- Expected late detections if unchanged: 5.58
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1890 | 14 | 2 | 0 | 1 |
| 1900 | 85 | 8 | 2 | 4 |
| 1910 | 31 | 0 | 0 | 0 |
| 1920 | 121 | 17 | 0 | 0 |
| 1930 | 1089 | 140 | 6 | 7 |
| 1940 | 2055 | 118 | 2 | 2 |
| 1950 | 114 | 17 | 0 | 0 |
| 1970 | 90 | 16 | 0 | 0 |
| 1980 | 203 | 27 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.2, 'G': 11.39, 'bprp': 2.22}, {'sep': 9.4, 'G': 16.04, 'bprp': 1.1}, {'sep': 10.3, 'G': 20.05, 'bprp': 0.87}, {'sep': 18.0, 'G': 20.92, 'bprp': 1.87}, {'sep': 24.4, 'G': 9.0, 'bprp': 1.35}]

Nearest source: 0.17 arcsec, G = 11.392618; proper motion
11.4 mas/yr (1950-to-Gaia-epoch displacement
0.8 arcsec; displacement since the last DASCH
detection 0.8 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field cha, 190 sources are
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

## Cutout gate addendum (2026-12-23, batch 16)

Plate cutout gate (code/check_vanished_cutouts_batch16.py, runs/2026-12-23-cutout-gate-batch16): round 1 verdict SURVIVES - genuinely absent/faint on late deep plates (2 absent, 4 ambiguous), but the early control plate read ABSENT, which weakens round 1's sensitivity proof. Round 2 (sharp series): combined verdict SURVIVES (0 present on 13 plates). Pair-light test: neighbor stdmag 10.48 at 24.7 arcsec, 3.46 mag brighter than the star (13.94); expected vanishing signal ~0.07 mag, so pair-light has NO POWER at this geometry (merged 10.40 on 368 plates before the 1947.3 cutoff, 10.35 on 315 after). VSX route failed on 2026-12-23 (HTTP 404): novelty UNVERIFIED.

**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator and is wrong for this star. A direct recount of the full lightcurve on 2026-12-23 finds 20 raw detections after 1947.3, including one at 1970.42 (mag 11.15 on dsy36); every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. This candidate's ruling rests on the camera-aware decisive test (runs/2026-12-23-vanished-decisive-test/report.md), not on that sentence. The generator template is fixed.
