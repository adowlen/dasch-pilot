# Vanished-star dossier: APASS_J220036.5+245104 (field peg, local_id 199)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J220036.5+245104 at RA 330.15194, Dec 24.85116
(stdmag 13.80, color 0.5699999928474426) was detected on DASCH
plates from 1896.6 to 1946.8 and never
afterwards, despite 42 deep plate opportunities
(42 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 3488; raw detections 45; good
  (post-cut) detections 18.
- Early: 13 detections; early deep detection fraction
  0.26; early median mag 13.91.
- Late: 0 detections (0 bright,
  0 faint) on 440 rows.
- Cut chain on detections: standard AFLAGS rejected
  23, separation >15 arcsec rejected
  2, SUSPECTED_DEFECT rejected 2.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J220036.9+245102 at 6.0
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1890 | 33 | 1 | 0 | 2 |
| 1900 | 355 | 4 | 1 | 1 |
| 1910 | 438 | 6 | 5 | 7 |
| 1920 | 465 | 7 | 2 | 3 |
| 1930 | 779 | 76 | 0 | 0 |
| 1940 | 978 | 53 | 4 | 5 |
| 1950 | 198 | 6 | 0 | 0 |
| 1960 | 26 | 7 | 0 | 0 |
| 1970 | 85 | 15 | 0 | 0 |
| 1980 | 131 | 14 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.3, 'G': 13.17, 'bprp': 0.82}, {'sep': 11.2, 'G': 13.56, 'bprp': 0.84}, {'sep': 21.7, 'G': 18.05, 'bprp': 1.63}, {'sep': 27.8, 'G': 20.1, 'bprp': 1.61}]

Nearest source: 0.31 arcsec, G = 13.16779; proper motion
18.4 mas/yr (1950-to-Gaia-epoch displacement
1.2 arcsec).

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

Interferer geometry: nearest refcat neighbor APASS_J220036.9+245102 (stdmag 13.72) at 6.0 arcsec; 2 refcat entries within 15 arcsec. Comparison stars detected at normal magnitudes on the late plates: True.

| series | platenum | year | lim | status | peak | ap_sig | mirror_sig |
|---|---|---|---|---|---|---|---|
| mc | 37104 | 1951.6 | 17.14 | ambiguous | no | 2 | -1.9 |
| rh | 15489 | 1950.8 | 16.19 | ambiguous | no | 13 | -0.1 |
| dnb | 3784 | 1983.8 | 15.43 | ambiguous | no | 9 | -0.3 |
| dny | 1360 | 1966.8 | 15.00 | present | yes | 9 | 0.2 |
| ac | 41739 | 1950.7 | 15.00 | ambiguous | no | 1 | -0.1 |
| mc | 40228 | 1979.7 | 17.11 | present | yes | 35 | -0.1 |
| a | 2014 | 1896.6 | 14.61 | ambiguous | no | nan | nan | (early control)

**Gate verdict: DIES (deblend artifact).** An equal-brightness refcat companion (APASS_J220036.9+245102, stdmag 13.7 vs the target's 13.80) sits 6 arcsec away - 4 px, inside one DASCH image on every plate. Flux IS present at the blend position on late plates (mc 40228, 1980: aperture signal 34.6 sigma with a peak at the position; dny 1360, 1967: peak at the position), so the pair never vanished; DASCH simply stopped filing flux under this entry after 1946.8. A deblend/catalog artifact of exactly the src_033 family. The candidate dies.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 4 raw detections after 1946.8; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (Latest of them: 1950.56, mag 13.66, ac41679; 1952.79, mag 12.89, ac42421; 1966.56, mag 13.19, dnb12.) The generator template is fixed.
