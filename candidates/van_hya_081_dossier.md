# Vanished-star dossier: APASS_J093932.1-092146 (field hya, local_id 81)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J093932.1-092146 at RA 144.88366, Dec -9.36284
(stdmag 13.37, color 0.6600000262260437) was detected on DASCH
plates from 1888.1 to 1947.1 and never
afterwards, despite 126 deep plate opportunities
(126 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2701; raw detections 161; good
  (post-cut) detections 79.
- Early: 57 detections; early deep detection fraction
  0.33; early median mag 13.38.
- Late: 0 detections (0 bright,
  0 faint) on 415 rows.
- Cut chain on detections: standard AFLAGS rejected
  64, separation >15 arcsec rejected
  10, SUSPECTED_DEFECT rejected 8.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S12132317324 at 18.6
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 1 | 1 | 1 |
| 1890 | 65 | 15 | 13 | 21 |
| 1900 | 355 | 22 | 20 | 22 |
| 1910 | 405 | 7 | 6 | 6 |
| 1920 | 285 | 36 | 4 | 6 |
| 1930 | 479 | 113 | 6 | 8 |
| 1940 | 695 | 205 | 13 | 15 |
| 1950 | 132 | 27 | 0 | 0 |
| 1960 | 12 | 3 | 0 | 0 |
| 1970 | 109 | 24 | 0 | 0 |
| 1980 | 162 | 72 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.5, 'G': 12.52, 'bprp': 0.86}, {'sep': 18.5, 'G': 16.18, 'bprp': 1.08}, {'sep': 25.6, 'G': 16.26, 'bprp': 0.93}, {'sep': 27.8, 'G': 17.02, 'bprp': 1.42}]

Nearest source: 0.49 arcsec, G = 12.520105; proper motion
29.8 mas/yr (1950-to-Gaia-epoch displacement
2.0 arcsec).

## Field control

In field hya, 198 sources are
screenable-early; only 2% of them
have their last detection before 1950 (median last detection
1989.9161511397258). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
- Helium critique: BLOCKED on 2026-12-22 (free-tier daily quota, HTTP
  429, limit 20, exhausted by the LPV critique rounds). Retry after the
  quota resets.
- VSX check via vsx.aavso.org for known variability.

## Plate cutout gate (2026-12-22)

Method: daschlab cutouts (835x835 px, 1.44 arcsec/px, WCS-
registered) on late deep plates (year >= 1950, limiting_mag_local in
[m_early+1.0, m_early+3.5], after the last good detection), selected
round-robin across series, plus one early control plate where the
star was detected near m_early. Each cutout is measured with
aperture photometry (r = 4 px) at the WCS-predicted position of
every refcat star, a peak/prominence finder, and a mirror test: the
target's aperture is compared against the local halo level of the
strongest nearby interferer, modeled from a 12-angle ring at the
target's own radius (adjacent-angle samples). A plate reads
"present" only with a genuine peak at the position or a mirror
excess >= 4 sigma over the local halo model; "absent" requires
excess <= 2 sigma with plate sensitivity proven (in-frame witness
stars of similar magnitude detected, or comparison stars detected
at normal magnitudes on the same plates from their own light
curves); anything else is "ambiguous" or "contaminated". The
classifier was calibrated on the control plates and on visual
inspection of the contested cutouts (code/check_vanished_cutouts.py,
runs/2026-12-22-cutout-gate/).

Interferer geometry: nearest refcat neighbor S12132317324 (stdmag 16.67) at 18.6 arcsec; 0 refcat entries within 15 arcsec. Comparison stars detected at normal magnitudes on the late plates: True.

| series | platenum | year | lim | status | peak | ap_sig | mirror_sig |
|---|---|---|---|---|---|---|---|
| rb | 16659 | 1950.4 | 16.25 | absent | no | 12 | 0.9 |
| dsb | 707 | 1981.2 | 15.77 | ambiguous | no | 17 | 2.9 |
| ac | 41913 | 1951.2 | 15.44 | absent | no | 5 | -1.9 |
| am | 28433 | 1953.1 | 15.27 | absent | no | 7 | -0.9 |
| rh | 15236 | 1950.0 | 15.21 | present | no | 15 | 4.3 |
| ax | 4629 | 1950.1 | 15.11 | absent | no | 7 | -0.8 |
| dnb | 856 | 1974.9 | 15.05 | absent | no | 9 | 1.7 |
| dsy | 198 | 1971.3 | 14.45 | present | no | 17 | 5.9 |
| rb | 16667 | 1950.4 | 16.10 | absent | no | 11 | -0.5 | (round 2, sharp series)
| ac | 41884 | 1951.0 | 15.13 | absent | no | 8 | -1.1 | (round 2, sharp series)
| am | 28472 | 1953.2 | 15.06 | absent | no | 17 | -1.1 | (round 2, sharp series)
| rh | 15590 | 1951.2 | 15.15 | absent | no | 9 | 1.2 | (round 2, sharp series)
| ax | 4628 | 1950.1 | 15.07 | absent | no | 10 | -0.3 | (round 2, sharp series)
| rb | 16629 | 1950.3 | 15.49 | present | no | 15 | 5.8 | (round 2, sharp series)
| ac | 41878 | 1951.0 | 15.08 | absent | no | 4 | -1.8 | (round 2, sharp series)
| b | 39982 | 1909.2 | 15.46 | present | yes | 26 | 25.3 | (early control)

**Gate verdict: SURVIVES (faint branch), by adjudication over the raw plate count.** 15 plates: 11 absent, 1 ambiguous, 3 read present - but all three (rh 15236, rb 16629, dsy 198) are core-less halo-shoulder excesses (peak = None on every plate) inside the saturated halo of the stdmag 10.4 neighbor 28 arcsec away, and the cleanest plate (rb 16659, target position outside the neighbor's image) shows nothing. No plate shows the star at anything like its early brightness (early median 13.38, plate limits 15.1-16.3). The shoulder excesses (target aperture above the neighbor's far-side halo on 3 plates) leave open whether the star sits ~2 mag down inside the halo rather than fully absent - a faint episode, not an extraction failure. That sub-question goes to critique.

## Cutout gate addendum (2026-12-22, calibration follow-up)

Two calibration analyses were run after the gate (data: runs/2026-12-22-cutout-gate/van_hya_081_injection.json), and the gate verdict is REVISED:

1. **Synthetic injection.** A full-brightness 13.37-mag star injected inside the halo geometry of this field (28 px from APASS_J093930.6-092220, stdmag 10.44, the mirror test's interferer on rb 16659) at seven angles on rb 16659: 0 present, 2 ambiguous, 5 absent. The mirror test cannot separate a present star from an absent one inside this halo; the target's own +0.85 reading on rb 16659 sits inside the injected range. The gate's absent readings on halo-dominated plates are non-probative.
2. **Per-series split.** The series that detected the star (a 9/10, b 17/21, i 17/17 pre-1950 deep rows) all end before 1950; the series carrying the post-1950 record (rb 7/134, rh 7/50 pre-1950) rarely detected it even when it was bright.

Revised outcome: the absence is NOT established at image level. The light-curve record is fully explained by the series mix plus the halo blend, and the cutout gate is blind in this geometry. Closed at the gate (see the adjudication file); the star's true behavior in 1950-1989 is undetermined by DASCH data, and the candidate does not survive as a live candidate.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 21 raw detections after 1947.1 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1947.14, mag 13.39, rh14228. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1947.14 (rh14228), and no post-cut detection exists at any later date. The generator template is fixed.
