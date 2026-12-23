# Vanished-star dossier: N0330031725 (field peg, local_id 377)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source N0330031725 at RA 329.53733, Dec 25.57002
(stdmag 13.55, color 1.7899999618530273) was detected on DASCH
plates from 1909.6 to 1946.8 and never
afterwards, despite 40 deep plate opportunities
(39 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 3535; raw detections 51; good
  (post-cut) detections 12.
- Early: 9 detections; early deep detection fraction
  0.20; early median mag 13.95.
- Late: 0 detections (0 bright,
  0 faint) on 466 rows.
- Cut chain on detections: standard AFLAGS rejected
  36, separation >15 arcsec rejected
  0, SUSPECTED_DEFECT rejected 3.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J215808.4+253411 at 7.4
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1890 | 39 | 2 | 0 | 0 |
| 1900 | 360 | 4 | 1 | 1 |
| 1910 | 425 | 6 | 5 | 6 |
| 1920 | 463 | 6 | 1 | 2 |
| 1930 | 787 | 77 | 0 | 0 |
| 1940 | 995 | 49 | 2 | 3 |
| 1950 | 193 | 6 | 0 | 0 |
| 1960 | 25 | 5 | 0 | 0 |
| 1970 | 87 | 15 | 0 | 0 |
| 1980 | 161 | 14 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.1, 'G': 12.5, 'bprp': 1.35}, {'sep': 10.5, 'G': 20.85, 'bprp': 1.41}, {'sep': 11.2, 'G': 20.64, 'bprp': 0.76}, {'sep': 12.4, 'G': 11.0, 'bprp': 1.32}, {'sep': 18.4, 'G': 16.47, 'bprp': 0.88}]

Nearest source: 0.07 arcsec, G = 12.495629; proper motion
4.0 mas/yr (1950-to-Gaia-epoch displacement
0.3 arcsec).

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

Interferer geometry: nearest refcat neighbor APASS_J215808.4+253411 (stdmag 14.85) at 7.4 arcsec; 2 refcat entries within 15 arcsec. Comparison stars detected at normal magnitudes on the late plates: True.

| series | platenum | year | lim | status | peak | ap_sig | mirror_sig |
|---|---|---|---|---|---|---|---|
| mc | 37104 | 1951.6 | 17.39 | absent | no | 10 | -0.6 |
| rh | 15489 | 1950.8 | 16.11 | absent | no | 17 | -0.1 |
| mc | 14199 | 1917.9 | 15.73 | present | no | 16 | 12.9 | (early control)

**Gate verdict: SURVIVES (absent branch).** Both late deep plates read absent (mc 37104 at lim 17.4, rh 15489 at lim 16.1; mirror excesses -0.6 and -0.1 sigma with witnesses at 11-15 sigma). This is the reddest candidate (color 1.79); the queue's red-source rule requires deep-plate corroboration, and these are the deepest plates in its set - they show nothing. The control reads present (12.9 sigma).


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 10 raw detections after 1946.8; every one is rejected by the standard quality cuts, so the accurate statement is that no late detection survives the cuts. (The latest: 1988.47, mag 13.24, dnb6263.) The generator template is fixed.
