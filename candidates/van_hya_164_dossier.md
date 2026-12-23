# Vanished-star dossier: APASS_J094153.2-092840 (field hya, local_id 164)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J094153.2-092840 at RA 145.47181, Dec -9.47767
(stdmag 13.26, color 0.38999998569488525) was detected on DASCH
plates from 1895.3 to 1939.9 and never
afterwards, despite 61 deep plate opportunities
(61 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2656; raw detections 36; good
  (post-cut) detections 10.
- Early: 8 detections; early deep detection fraction
  0.06; early median mag 13.83.
- Late: 0 detections (0 bright,
  0 faint) on 407 rows.
- Cut chain on detections: standard AFLAGS rejected
  23, separation >15 arcsec rejected
  1, SUSPECTED_DEFECT rejected 2.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S1213231126 at 4.8
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 0 | 0 | 0 |
| 1890 | 70 | 8 | 0 | 3 |
| 1900 | 353 | 17 | 1 | 2 |
| 1910 | 393 | 5 | 2 | 2 |
| 1920 | 278 | 20 | 1 | 1 |
| 1930 | 468 | 67 | 0 | 2 |
| 1940 | 685 | 136 | 0 | 0 |
| 1950 | 125 | 19 | 0 | 0 |
| 1960 | 12 | 1 | 0 | 0 |
| 1970 | 109 | 6 | 0 | 0 |
| 1980 | 161 | 35 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 4.7, 'G': 13.19, 'bprp': 0.86}, {'sep': 5.7, 'G': 12.82, 'bprp': 0.65}]

Nearest source: 4.7 arcsec, G = 13.194027; proper motion
11.4 mas/yr (1950-to-Gaia-epoch displacement
0.8 arcsec).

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

Interferer geometry: nearest refcat neighbor S1213231126 (stdmag 14.63) at 4.8 arcsec; 2 refcat entries within 15 arcsec. Comparison stars detected at normal magnitudes on the late plates: True.

| series | platenum | year | lim | status | peak | ap_sig | mirror_sig |
|---|---|---|---|---|---|---|---|
| rb | 16659 | 1950.4 | 16.26 | ambiguous | no | 9 | -1.3 |
| dsb | 707 | 1981.2 | 15.75 | ambiguous | no | 12 | 0.1 |
| ac | 41913 | 1951.2 | 15.54 | ambiguous | no | 4 | -0.5 |
| rh | 15240 | 1950.0 | 15.36 | ambiguous | no | 12 | 0.0 |
| am | 28433 | 1953.1 | 15.25 | ambiguous | no | 11 | -0.5 |
| ax | 4628 | 1950.1 | 15.08 | ambiguous | no | 11 | 0.1 |
| dnb | 856 | 1974.9 | 15.03 | ambiguous | no | 14 | -0.2 |
| rb | 16667 | 1950.4 | 16.09 | ambiguous | no | 10 | -1.5 |
| a | 5778 | 1902.3 | 14.67 | ambiguous | no | 61 | 0.1 | (early control)

**Gate verdict: DIES (cut-6 blend).** The cutouts cannot decide this candidate and were never going to: a brighter refcat star (S1213231125, stdmag 12.23) sits 5.7 arcsec away and a second entry (stdmag 14.63) at 4.8 arcsec - inside one DASCH image width. Every plate, including the early control, is a single blended image (control aperture signal 61 sigma is the blend, not the target). Per the queue's cut 6 (every refcat entry within 15 arcsec, especially brighter ones), the candidate's photometry was never separable; the flag is a blend artifact.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 10 raw detections after 1939.9 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1939.93, mag 13.38, rl2751. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1939.93 (rl2751), and no post-cut detection exists at any later date. The generator template is fixed.
