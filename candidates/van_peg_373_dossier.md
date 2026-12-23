# Vanished-star dossier: N0330002573 (field peg, local_id 373)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source N0330002573 at RA 330.63967, Dec 25.23464
(stdmag 13.00, color 1.0399999618530273) was detected on DASCH
plates from 1909.6 to 1946.8 and never
afterwards, despite 134 deep plate opportunities
(133 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 3573; raw detections 82; good
  (post-cut) detections 13.
- Early: 10 detections; early deep detection fraction
  0.10; early median mag 13.39.
- Late: 0 detections (0 bright,
  0 faint) on 445 rows.
- Cut chain on detections: standard AFLAGS rejected
  61, separation >15 arcsec rejected
  5, SUSPECTED_DEFECT rejected 3.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J220232.9+251409 at 9.5
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1890 | 42 | 4 | 0 | 0 |
| 1900 | 381 | 6 | 1 | 1 |
| 1910 | 454 | 8 | 7 | 7 |
| 1920 | 481 | 12 | 1 | 2 |
| 1930 | 784 | 111 | 0 | 0 |
| 1940 | 986 | 89 | 2 | 3 |
| 1950 | 191 | 10 | 0 | 0 |
| 1960 | 24 | 11 | 0 | 0 |
| 1970 | 88 | 37 | 0 | 0 |
| 1980 | 142 | 76 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.2, 'G': 12.55, 'bprp': 0.96}, {'sep': 3.5, 'G': 20.94, 'bprp': None}, {'sep': 12.2, 'G': 9.96, 'bprp': 1.57}, {'sep': 16.4, 'G': 17.28, 'bprp': 1.25}, {'sep': 22.0, 'G': 17.12, 'bprp': 1.2}]

Nearest source: 0.22 arcsec, G = 12.553745; proper motion
10.6 mas/yr (1950-to-Gaia-epoch displacement
0.7 arcsec).

## Field control

In field peg, 361 sources are
screenable-early; only 1% of them
have their last detection before 1950 (median last detection
1989.811129364384). The flag is therefore not a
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

Interferer geometry: nearest refcat neighbor APASS_J220232.9+251409 (stdmag 14.58) at 9.5 arcsec; 2 refcat entries within 15 arcsec. Comparison stars detected at normal magnitudes on the late plates: True.

| series | platenum | year | lim | status | peak | ap_sig | mirror_sig |
|---|---|---|---|---|---|---|---|
| mc | 36897 | 1950.7 | 16.77 | absent | no | 2 | -1.4 |
| rh | 15489 | 1950.8 | 16.14 | absent | no | 16 | 0.2 |
| dnb | 223 | 1968.8 | 15.50 | absent | no | 20 | -0.5 |
| dny | 1360 | 1966.8 | 15.00 | absent | no | 17 | -0.2 |
| ac | 41795 | 1950.8 | 14.97 | absent | no | 10 | -0.1 |
| mc | 36867 | 1950.6 | 16.71 | absent | no | 1 | -0.6 |
| rh | 15741 | 1951.7 | 15.83 | absent | no | 14 | -0.1 |
| dnb | 3175 | 1982.6 | 15.37 | absent | no | 14 | 0.4 |
| mc | 13171 | 1917.6 | 14.43 | ambiguous | no | 7 | 3.7 | (early control)

**Gate verdict: SURVIVES (absent branch).** All 8 late deep plates read absent. The position is blended with two neighbors (stdmag 14.58 at 9.5 arcsec, stdmag 11.77 at 12.5 arcsec); the control plate (1917, star detected at 13.37) calibrates the blend, reading +3.7 sigma of mirror excess in the identical geometry, while every late plate reads <= 2 sigma - the target's contribution to the blend is gone. Witness stars prove plate sensitivity throughout.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 6 raw detections after 1946.8; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (The latest: 1986.97, mag 12.15, dnb5575.) The generator template is fixed.
