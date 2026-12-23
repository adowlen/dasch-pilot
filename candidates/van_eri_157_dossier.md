# Vanished-star dossier: S033201024 (field eri, local_id 157)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source S033201024 at RA 54.51279, Dec -24.97137
(stdmag 13.89, color 1.2200000286102295) was detected on DASCH
plates from 1895.7 to 1948.9 and never
afterwards, despite 50 deep plate opportunities
(50 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1472; raw detections 104; good
  (post-cut) detections 45.
- Early: 19 detections; early deep detection fraction
  0.17; early median mag 13.96.
- Late: 0 detections (0 bright,
  0 faint) on 173 rows.
- Cut chain on detections: standard AFLAGS rejected
  44, separation >15 arcsec rejected
  3, SUSPECTED_DEFECT rejected 12.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S033201022 at 16.1
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 0 | 0 | 0 |
| 1890 | 58 | 9 | 3 | 5 |
| 1900 | 155 | 6 | 2 | 3 |
| 1910 | 121 | 2 | 1 | 3 |
| 1920 | 133 | 30 | 1 | 1 |
| 1930 | 272 | 55 | 15 | 16 |
| 1940 | 559 | 140 | 17 | 17 |
| 1950 | 91 | 23 | 0 | 0 |
| 1970 | 30 | 12 | 0 | 0 |
| 1980 | 52 | 15 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.2, 'G': 13.08, 'bprp': 0.95}, {'sep': 5.3, 'G': 21.25, 'bprp': 1.67}, {'sep': 15.9, 'G': 13.25, 'bprp': 0.8}, {'sep': 26.6, 'G': 18.53, 'bprp': 1.42}]

Nearest source: 0.18 arcsec, G = 13.078272; proper motion
11.6 mas/yr (1950-to-Gaia-epoch displacement
0.8 arcsec).

## Field control

In field eri, 147 sources are
screenable-early; only 1% of them
have their last detection before 1950 (median last detection
1989.6677236383564). The flag is therefore not a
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

Interferer geometry: nearest refcat neighbor S033201022 (stdmag 13.83) at 16.1 arcsec; 0 refcat entries within 15 arcsec. Comparison stars detected at normal magnitudes on the late plates: True.

| series | platenum | year | lim | status | peak | ap_sig | mirror_sig |
|---|---|---|---|---|---|---|---|
| b | 76608 | 1953.1 | 17.23 | ambiguous | no | 30 | 2.8 |
| mf | 39414 | 1951.0 | 16.89 | present | no | 34 | 7.8 |
| rb | 16771 | 1950.7 | 16.03 | absent | no | 9 | -1.0 |
| ax | 4623 | 1950.0 | 15.77 | absent | no | 9 | 0.1 |
| dsb | 429 | 1972.9 | 15.60 | absent | no | 10 | -0.7 |
| am | 28414 | 1953.0 | 15.48 | absent | no | 5 | -0.3 |
| dsy | 171 | 1971.0 | 15.01 | absent | no | 5 | -1.1 |
| b | 75650 | 1950.9 | 17.16 | present | no | 30 | 6.6 |
| b | 14530 | 1895.7 | 15.53 | ambiguous | no | 12 | 3.9 | (early control)

**Gate verdict: DIES (extraction failure).** The star IS on the late deep plates: mf 39414 (1951) and b 75650 (1951) read present (mirror excess 7.8 and 6.6 sigma, aperture signal ~30-34 sigma), and b 76608 (1953) shows a compact core at the catalog position on visual inspection (aperture signal 30 sigma; the automated reading is 'ambiguous' only because the 13.8-mag neighbor 16 arcsec away contaminates the halo ring at that small radius). Shallower plates (lim <= 16.0) read absent - this red (color 1.22) star sits near their blue-band limit - but on the deepest plates the flux is present at a level DASCH extracts for witness stars, and the pipeline recorded nothing after 1948.9. The absence is an extraction failure; the candidate dies.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 6 raw detections after 1948.9 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1948.91, mag 14.05, b74336. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1948.91 (b74336), and no post-cut detection exists at any later date. The generator template is fixed.
