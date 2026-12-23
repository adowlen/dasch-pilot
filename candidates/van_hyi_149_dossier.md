# Vanished-star dossier: S012301255 (field hyi, local_id 149)

Program C piggyback on the 2026-12-23 DASCH dimming batch 13.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S012301255 at RA 23.50495, Dec -59.30843
(stdmag 12.40, color None) was detected on DASCH
plates from 1906.8 to 1948.7 and never
afterwards, despite 117 deep plate opportunities
(105 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2413; raw detections 46; good
  (post-cut) detections 14.
- Early: 11 detections; early deep detection fraction
  0.04; early median mag 13.10.
- Late: 0 detections (0 bright,
  0 faint) on 182 rows.
- Cut chain on detections: standard AFLAGS rejected
  25, separation >15 arcsec rejected
  4, SUSPECTED_DEFECT rejected 3.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S01230128229 at 16.1
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 4.58
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 48 | 23 | 0 | 0 |
| 1900 | 337 | 30 | 1 | 1 |
| 1910 | 196 | 11 | 4 | 8 |
| 1920 | 210 | 90 | 2 | 2 |
| 1930 | 430 | 129 | 1 | 1 |
| 1940 | 1009 | 267 | 2 | 2 |
| 1950 | 79 | 37 | 0 | 0 |
| 1970 | 19 | 16 | 0 | 0 |
| 1980 | 84 | 64 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.3, 'G': 11.68, 'bprp': 1.18}, {'sep': 12.9, 'G': 21.08, 'bprp': 1.52}, {'sep': 22.4, 'G': 8.09, 'bprp': 1.18}, {'sep': 26.7, 'G': 19.69, 'bprp': 2.12}]

Nearest source: 0.31 arcsec, G = 11.684781; proper motion
18.8 mas/yr (1950-to-Gaia-epoch displacement
1.2 arcsec; displacement since the last DASCH
detection 1.3 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field hyi, 146 sources are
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

## Cutout gate addendum (2026-12-23, batch 14)

Plate cutout gate (code/check_vanished_cutouts_batch14.py, runs/2026-12-23-cutout-gate-batch14): round 1 verdict SURVIVES - genuinely absent/faint on late deep plates (b 75594 1950.8 absent, am 28042 1950.7 absent), early control plate PRESENT. Round 2 (code/check_vanished_round2_batch14.py, sharp series only): combined 7 absent / 0 present on 9 late plates, SURVIVES. Pair-light test against the nearest usable neighbor (S01230128229 family; chosen neighbor stdmag 9.60 at 22.2 arcsec): LOW POWER - the star (12.40) contributes only ~7% of the merged flux (pair predicted 9.52 vs neighbor alone 9.69), so the expected vanishing signal is ~0.17 mag; merged reads 9.69 on 546 plates before the 1948.7 cutoff and 9.60 on 112 plates after, which neither confirms nor refutes absence at this contrast. VSX route failed on 2026-12-23 (HTTP 404 on the query route): novelty UNVERIFIED. Gaia DR3 has the star today at G = 11.68, so the claim is a decades-long faint episode after 1948.7, not a permanent disappearance.

**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator and is wrong for this star. A direct recount of the full lightcurve on 2026-12-23 finds 3 raw detections after 1948.7 (1949.47 mag 10.06 on am27532; 1950.70 mag 10.89 on b75549; 1952.87 mag 11.45 on ax4776); every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. This candidate's ruling rests on the camera-aware decisive test (runs/2026-12-23-vanished-decisive-test/report.md), not on that sentence. The generator template is fixed.
