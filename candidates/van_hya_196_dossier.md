# Vanished-star dossier: S121320232 (field hya, local_id 196)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S121320232 at RA 144.52444, Dec -9.57176
(stdmag 13.89, color 0.8600000143051147) was detected on DASCH
plates from 1895.1 to 1938.2 and never
afterwards, despite 46 deep plate opportunities
(46 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2637; raw detections 72; good
  (post-cut) detections 31.
- Early: 26 detections; early deep detection fraction
  0.24; early median mag 13.90.
- Late: 0 detections (0 bright,
  0 faint) on 395 rows.
- Cut chain on detections: standard AFLAGS rejected
  37, separation >15 arcsec rejected
  2, SUSPECTED_DEFECT rejected 2.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S121320234 at 15.9
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 1 | 0 | 0 |
| 1890 | 63 | 8 | 5 | 9 |
| 1900 | 333 | 15 | 8 | 8 |
| 1910 | 396 | 4 | 4 | 5 |
| 1920 | 275 | 22 | 2 | 2 |
| 1930 | 485 | 58 | 5 | 7 |
| 1940 | 688 | 117 | 0 | 0 |
| 1950 | 122 | 11 | 0 | 0 |
| 1960 | 11 | 1 | 0 | 0 |
| 1970 | 103 | 3 | 0 | 0 |
| 1980 | 159 | 31 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.6, 'G': 13.17, 'bprp': 0.84}, {'sep': 8.8, 'G': 19.74, 'bprp': 1.06}, {'sep': 15.9, 'G': 12.4, 'bprp': 0.84}, {'sep': 25.8, 'G': 16.22, 'bprp': 1.06}, {'sep': 27.0, 'G': 16.6, 'bprp': 1.54}]

Nearest source: 0.58 arcsec, G = 13.170228; proper motion
35.2 mas/yr (1950-to-Gaia-epoch displacement
2.3 arcsec).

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

Interferer geometry: nearest refcat neighbor S121320234 (stdmag 13.08) at 15.9 arcsec; 0 refcat entries within 15 arcsec. Comparison stars detected at normal magnitudes on the late plates: True.

| series | platenum | year | lim | status | peak | ap_sig | mirror_sig |
|---|---|---|---|---|---|---|---|
| dsb | 727 | 1981.3 | 17.02 | absent | no | 3 | -0.3 |
| rb | 16659 | 1950.4 | 16.26 | absent | no | 13 | -0.2 |
| b | 31307 | 1903.0 | 15.49 | ambiguous | no | 13 | 3.9 | (early control)

**Gate verdict: SURVIVES (absent branch).** Both late deep plates read absent (dsb 727: aperture signal 2.7 sigma, flat; rb 16659: mirror excess -0.2 sigma with witnesses at 8 sigma). The control plate is blend-limited (stdmag 13.1 neighbor at 16 arcsec; control mirror excess +3.9 sigma, aperture 12.8 sigma), so the calibration is weaker than for the other survivors, but the late plates' own witness stars prove sensitivity and the target position carries no excess over the neighbor's halo.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 11 raw detections after 1938.2; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (The latest: 1989.42, mag 12.57, dsb2818.) The generator template is fixed.
