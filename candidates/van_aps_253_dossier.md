# Vanished-star dossier: S2100101335 (field aps, local_id 253)

Program C piggyback on the 2026-12-23 DASCH dimming batch 13.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S2100101335 at RA 257.66361, Dec -81.07428
(stdmag 13.20, color 0.8199999928474426) was detected on DASCH
plates from 1893.3 to 1949.6 and never
afterwards, despite 150 deep plate opportunities
(150 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 4490; raw detections 238; good
  (post-cut) detections 64.
- Early: 54 detections; early deep detection fraction
  0.30; early median mag 13.72.
- Late: 0 detections (0 bright,
  0 faint) on 423 rows.
- Cut chain on detections: standard AFLAGS rejected
  121, separation >15 arcsec rejected
  27, SUSPECTED_DEFECT rejected 26.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S21001014834 at 20.3
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 45.45
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 0 | 0 | 0 |
| 1890 | 35 | 13 | 12 | 17 |
| 1900 | 268 | 31 | 22 | 23 |
| 1910 | 195 | 3 | 2 | 9 |
| 1920 | 162 | 24 | 0 | 0 |
| 1930 | 1158 | 290 | 7 | 10 |
| 1940 | 2247 | 325 | 2 | 5 |
| 1950 | 93 | 26 | 0 | 0 |
| 1970 | 148 | 55 | 0 | 0 |
| 1980 | 182 | 69 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.9, 'G': 12.65, 'bprp': 1.06}, {'sep': 13.7, 'G': 19.96, 'bprp': 1.23}, {'sep': 14.6, 'G': 21.22, 'bprp': None}, {'sep': 20.2, 'G': 19.88, 'bprp': 2.98}, {'sep': 20.7, 'G': 17.72, 'bprp': 1.4}]

Nearest source: 0.88 arcsec, G = 12.645684; proper motion
54.6 mas/yr (1950-to-Gaia-epoch displacement
3.6 arcsec; displacement since the last DASCH
detection 3.6 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field aps, 251 sources are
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

## Cutout gate addendum (2026-12-23, batch 16)

Plate cutout gate (code/check_vanished_cutouts_batch16.py, runs/2026-12-23-cutout-gate-batch16): round 1 verdict SURVIVES - genuinely absent/faint on late deep plates (2 absent), early control plate PRESENT. Round 2 (sharp series): combined verdict SURVIVES (0 present on 9 plates). Pair-light test: neighbor stdmag 10.61 at 25.7 arcsec; pair predicted 10.51, neighbor alone 10.87 (48 plates); merged reads 10.70 on 962 plates before the 1949.6 cutoff and 10.51 on 301 plates after. The pre-cutoff merged level (10.70) already sits between the pair prediction and the neighbor-alone level, so the test's calibration at this geometry is imperfect; it neither confirms nor refutes absence. VSX route failed on 2026-12-23 (HTTP 404): novelty UNVERIFIED.

**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator and is wrong for this star. A direct recount of the full lightcurve on 2026-12-23 finds 10 raw detections after 1949.6 (including mag 13.80 on plate b75919 at 1951.72, the one Claude cited); every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. This candidate's ruling rests on the camera-aware decisive test (runs/2026-12-23-vanished-decisive-test/report.md), not on that sentence. The generator template is fixed.
