# Vanished-star dossier: APASS_J093958.0-100117 (field hya, local_id 103)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J093958.0-100117 at RA 144.99153, Dec -10.02150
(stdmag 13.98, color 0.7900000214576721) was detected on DASCH
plates from 1888.1 to 1948.1 and never
afterwards, despite 41 deep plate opportunities
(41 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2788; raw detections 200; good
  (post-cut) detections 106.
- Early: 39 detections; early deep detection fraction
  0.35; early median mag 13.96.
- Late: 0 detections (0 bright,
  0 faint) on 393 rows.
- Cut chain on detections: standard AFLAGS rejected
  54, separation >15 arcsec rejected
  4, SUSPECTED_DEFECT rejected 36.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J093958.6-100141 at 25.9
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 1 | 1 | 1 |
| 1890 | 65 | 6 | 6 | 14 |
| 1900 | 339 | 13 | 12 | 14 |
| 1910 | 389 | 3 | 3 | 6 |
| 1920 | 267 | 14 | 3 | 4 |
| 1930 | 556 | 135 | 27 | 29 |
| 1940 | 777 | 178 | 36 | 38 |
| 1950 | 124 | 12 | 0 | 0 |
| 1960 | 12 | 0 | 0 | 0 |
| 1970 | 103 | 4 | 0 | 0 |
| 1980 | 154 | 25 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.1, 'G': 12.96, 'bprp': 0.98}, {'sep': 25.7, 'G': 12.08, 'bprp': 0.83}]

Nearest source: 0.13 arcsec, G = 12.959474; proper motion
11.1 mas/yr (1950-to-Gaia-epoch displacement
0.7 arcsec).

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

Interferer geometry: nearest refcat neighbor APASS_J093958.6-100141 (stdmag 12.91) at 25.9 arcsec; 0 refcat entries within 15 arcsec. Comparison stars detected at normal magnitudes on the late plates: True.

| series | platenum | year | lim | status | peak | ap_sig | mirror_sig |
|---|---|---|---|---|---|---|---|
| rb | 16659 | 1950.4 | 16.30 | absent | no | 12 | -0.2 |
| dsb | 707 | 1981.2 | 15.74 | ambiguous | no | 11 | 3.5 |
| ac | 41913 | 1951.2 | 15.42 | absent | no | 4 | -1.0 |
| a | 5224 | 1901.4 | 15.01 | present | no | 9 | 8.9 | (early control)

**Gate verdict: SURVIVES (absent branch).** rb 16659 and ac 41913 read absent with witnesses; dsb 707 reads ambiguous (3.5 sigma shoulder excess inside the stdmag 12.9 neighbor's halo at 26 arcsec, no core - the same patrol-plate pattern adjudicated for hya J093932). The control reads present (mirror excess 8.9 sigma). No plate shows the star at catalog brightness.

## Cutout gate addendum (2026-12-22, critique adjudication)

The Helium critique of this dossier was adjudicated with two new analyses (full text in the adjudication file), and the gate verdict is REVISED:

1. **Per-series split.** Every series that ever detected the star (a 7/8, b 11/13, i 6/6, mf 60/171 pre-1950 deep rows) has ZERO deep plates after 1950. Every series present after 1950 (rb 0/73, ac 0/12, am 0/11, ax 0/23, rh 0/28 pre-1950) never detected it in any era. The light-curve record is fully explained by the series mix plus the 25.9-arcsec neighbor blend.
2. **Synthetic injection.** A full-brightness 13.98-mag star injected at the target's exact 25.9-arcsec radius from APASS_J093958.6-100141 at seven other angles: rb 16659 reads it ABSENT 7/7 and ac 41913 ABSENT 7/7 - the mirror test is blind in this geometry on both plates (adjacent-angle ring samples sit 9.3 px from the target center and absorb the star into the halo model). On dsb 707 the gate works (5/7 present via peak) - and the real target there reads a +3.5 sigma excess, consistent with present-but-fainter, not absent.

Revised outcome: KILLED at the gate. Both "absent" plates are proven non-probative, the only functional plate shows an excess, and the light-curve record needs no event. The critique's KILL recommendation is sustained (its Gaia-presence argument alone would not have sufficed; the calibration data decides it).


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 3 raw detections after 1948.1 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1948.11, mag 12.77, rb15524. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1948.11 (rb15524), and no post-cut detection exists at any later date. The generator template is fixed.
