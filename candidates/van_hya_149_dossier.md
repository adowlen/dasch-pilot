# Vanished-star dossier: APASS_J094112.4-093512 (field hya, local_id 149)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J094112.4-093512 at RA 145.30155, Dec -9.58663
(stdmag 13.42, color 0.6299999952316284) was detected on DASCH
plates from 1895.1 to 1938.2 and never
afterwards, despite 127 deep plate opportunities
(127 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2664; raw detections 98; good
  (post-cut) detections 44.
- Early: 38 detections; early deep detection fraction
  0.22; early median mag 13.39.
- Late: 0 detections (0 bright,
  0 faint) on 405 rows.
- Cut chain on detections: standard AFLAGS rejected
  42, separation >15 arcsec rejected
  9, SUSPECTED_DEFECT rejected 3.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S121323110173 at 10.9
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 1 | 0 | 0 |
| 1890 | 70 | 15 | 12 | 19 |
| 1900 | 358 | 22 | 6 | 6 |
| 1910 | 394 | 7 | 6 | 7 |
| 1920 | 270 | 37 | 4 | 5 |
| 1930 | 474 | 121 | 6 | 7 |
| 1940 | 691 | 208 | 0 | 0 |
| 1950 | 129 | 28 | 0 | 0 |
| 1960 | 13 | 3 | 0 | 0 |
| 1970 | 108 | 25 | 0 | 0 |
| 1980 | 155 | 71 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.5, 'G': 12.59, 'bprp': 0.83}, {'sep': 3.9, 'G': 19.91, 'bprp': None}, {'sep': 26.0, 'G': 9.6, 'bprp': 1.23}]

Nearest source: 0.45 arcsec, G = 12.588332; proper motion
29.0 mas/yr (1950-to-Gaia-epoch displacement
1.9 arcsec).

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

Interferer geometry: nearest refcat neighbor S121323110173 (stdmag 17.67) at 10.9 arcsec; 1 refcat entries within 15 arcsec. Comparison stars detected at normal magnitudes on the late plates: False.

| series | platenum | year | lim | status | peak | ap_sig | mirror_sig |
|---|---|---|---|---|---|---|---|
| rb | 16659 | 1950.4 | 16.29 | ambiguous | no | 16 | -0.3 |
| dsb | 707 | 1981.2 | 15.76 | absent | no | 14 | 1.3 |
| am | 28161 | 1951.2 | 15.46 | ambiguous | no | 11 | -0.7 |
| ac | 41913 | 1951.2 | 15.43 | ambiguous | no | 4 | -1.3 |
| rh | 15236 | 1950.0 | 15.24 | absent | no | 23 | 0.4 |
| ax | 4628 | 1950.1 | 15.08 | absent | no | 12 | -0.3 |
| dnb | 856 | 1974.9 | 15.03 | absent | no | 22 | -0.1 |
| dsy | 198 | 1971.3 | 14.43 | absent | no | 21 | 1.3 |
| rb | 16667 | 1950.4 | 16.10 | absent | no | 19 | -0.3 | (round 2, sharp series)
| am | 28292 | 1952.2 | 15.26 | ambiguous | no | 12 | -0.8 | (round 2, sharp series)
| ac | 41884 | 1951.0 | 15.09 | ambiguous | no | 7 | -1.1 | (round 2, sharp series)
| rh | 15582 | 1951.2 | 15.19 | ambiguous | no | 14 | 0.5 | (round 2, sharp series)
| ax | 4629 | 1950.1 | 14.76 | ambiguous | no | 9 | -0.6 | (round 2, sharp series)
| rb | 16629 | 1950.3 | 15.71 | absent | no | 16 | 0.8 | (round 2, sharp series)
| am | 28433 | 1953.1 | 15.25 | absent | no | 21 | -0.8 | (round 2, sharp series)
| i | 12692 | 1895.3 | 14.90 | present | no | 12 | 11.2 | (early control)

**Gate verdict: SURVIVES (absent branch).** 15 plates: 0 present, 8 absent, 7 ambiguous. Two deep patrol plates (dsb 707, dnb 856) initially read present under a 3-point mirror test; the ring halo model and visual inspection showed a merged blend dominated by the stdmag ~10.9 (Gaia G 9.6) neighbor 26 arcsec away, with no core at the target position. The sharp-series plates (rb, ac, am, rh, ax, 1950-1953) show no target image. Not an extraction failure at catalog brightness.

## Cutout gate addendum (2026-12-22, calibration follow-up)

1. **Synthetic injection (rb 16659).** A full-brightness 13.42-mag star injected at the target's exact 25.6-arcsec radius from APASS_J094110.8-093523 (stdmag 10.94) at seven other angles: 2 present (peak found), 4 absent, 1 ambiguous. The gate is only partially sensitive in this geometry on this plate - a present star is missed more often than not - so the absent readings carry less weight than the raw 15-plate count suggests. They are not worthless: zero peaks across 15 plates is still unlikely (order 0.5% if every plate behaved like rb 16659 at ~30% per-plate peak detection, and several of the 15 are sharper or less blended), but the margin is thinner than the gate section implies.
2. **Per-series split.** The fine series that detected the star (a 9/10, b 4/25, i 13/18 pre-1950 deep rows) end before 1950; rb, which carries much of the late record, extracted it only once in 128 pre-1950 deep rows - the LC silence alone would be weak evidence. The cutouts, not the LC, carry this candidate.

Revised gate outcome: SURVIVES, with reduced confidence. The two round-1 "present" plates are a neighbor blend (adjudicated in the gate section); on the remaining plates the star shows no core anywhere, and the injection test shows a present star would still be caught a fair fraction of the time. Helium critique pending: two rounds of free-tier attempts on 2026-12-22 (initial + retry) all returned no complete response.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 14 raw detections after 1938.2; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (The latest: 1988.93, mag 10.80, dnb6464.) The generator template is fixed.
