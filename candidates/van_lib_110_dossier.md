# Vanished-star dossier: APASS_J152100.8-153213 (field lib, local_id 110)

Program C piggyback on the 2026-12-22 campaign dimming batch 4.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J152100.8-153213 at RA 230.25341, Dec -15.53693
(stdmag 10.70, color 0.5799999833106995) was detected on DASCH
plates from 1891.5 to 1942.4 and never
afterwards, despite 341 deep plate opportunities
(182 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2605; raw detections 285; good
  (post-cut) detections 124.
- Early: 116 detections; early deep detection fraction
  0.10; early median mag 10.67.
- Late: 0 detections (0 bright,
  0 faint) on 395 rows.
- Cut chain on detections: standard AFLAGS rejected
  143, separation >15 arcsec rejected
  0, SUSPECTED_DEFECT rejected 18.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J152103.1-153231 at 37.8
  arcsec.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 1 | 1 | 0 | 0 |
| 1890 | 74 | 74 | 50 | 50 |
| 1900 | 317 | 297 | 33 | 33 |
| 1910 | 433 | 377 | 19 | 19 |
| 1920 | 287 | 254 | 7 | 7 |
| 1930 | 376 | 343 | 12 | 12 |
| 1940 | 722 | 657 | 3 | 3 |
| 1950 | 143 | 100 | 0 | 0 |
| 1960 | 13 | 13 | 0 | 0 |
| 1970 | 129 | 122 | 0 | 0 |
| 1980 | 110 | 106 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.7, 'G': 9.91, 'bprp': 0.84}, {'sep': 3.9, 'G': 15.29, 'bprp': 0.97}, {'sep': 11.8, 'G': 15.91, 'bprp': 3.25}, {'sep': 18.2, 'G': 15.66, 'bprp': 1.01}, {'sep': 22.1, 'G': 17.98, 'bprp': 1.01}]

Nearest source: 0.65 arcsec, G = 9.90886; proper motion
40.3 mas/yr (1950-to-Gaia-epoch displacement
2.7 arcsec).

## Field control

In field lib, 158 sources are
screenable-early; only 1% of them
have their last detection before 1950 (median last detection
1989.666675126027). The flag is therefore not a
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

Interferer geometry: nearest refcat neighbor APASS_J152103.1-153231 (stdmag 14.03) at 37.8 arcsec; 0 refcat entries within 15 arcsec. Comparison stars detected at normal magnitudes on the late plates: True.

| series | platenum | year | lim | status | peak | ap_sig | mirror_sig |
|---|---|---|---|---|---|---|---|
| dsr | 59 | 1970.5 | 14.16 | absent | no | 23 | 0.1 |
| dsb | 84 | 1970.6 | 14.16 | absent | no | 34 | -1.3 |
| dsy | 74 | 1970.5 | 14.15 | absent | no | 33 | -0.2 |
| dnb | 3001 | 1982.2 | 14.15 | absent | no | 14 | 1.7 |
| am | 28209 | 1951.6 | 14.10 | absent | no | 16 | -0.3 |
| ac | 41568 | 1950.3 | 13.90 | absent | no | 32 | 0.4 |
| dny | 109 | 1968.4 | 13.89 | absent | no | 21 | -0.1 |
| kh | 92 | 1951.2 | 13.48 | absent | no | 4 | -0.0 |
| b | 15689 | 1896.3 | 13.02 | present | yes | 57 | 2.8 | (early control)

**Gate verdict: SURVIVES (absent branch).** All 8 late deep plates (1950-1989, five series families) read absent: the catalog position sits inside the saturated halo of the mag 9.12 neighbor 41 arcsec away on the coarse patrol plates, but the mirror test shows zero excess over the neighbor's own halo at the target's radius on every plate, and the comparison star (stdmag 11.43, fainter than the target) is detected at normal magnitudes on the same plates. The early control reads present. The star is genuinely not on these plates at anything near its catalog brightness.

## Cutout gate addendum (2026-12-22, critique response)

Three follow-ups were run after the Helium critique challenged the gate's calibration and the screen's pooled statistics (full adjudication in the critique adjudication file):

1. **Per-series split (from the cached light curve).** The patrol series never detected this star in ANY era (deep rows before 1942.44: am 0/517, ac 0/232, ax 0/191, ai 0/72 good detections) - the neighbor's halo defeats extraction on coarse plates, so most of the "341 deep opportunities" are non-probative. The fine b series detected it 81/197 times before 1942.44 (41%) and 0/26 times after. Opportunity accounting corrected: deep rows after 1942.44 total 851 (510 in 1942.44-1950 plus 341 after 1950); the probative subset is the fine-series plates plus the injection-calibrated cutouts below.
2. **Post-1942 b-series cutouts (the series that saw it 81 times).** b 72149 (1946.65, lim 16.32): target PRESENT - local peak found, mirror excess +8.5 sigma; the light curve holds a raw detection at mag 10.44 on this plate, rejected by AFLAGS (34078720). b 72879 (1947.46, lim 15.33): ABSENT (mirror -0.03). b 75474 (1950.59, lim 15.44): ABSENT (mirror +0.11). The image-level disappearance is bracketed to 1946.65-1947.46; the screen's "last detection 1942.4" was a flag-cut artifact.
3. **Synthetic injection calibration.** A 10.70-mag star (the comparison star's own image scaled up) injected at the target's exact 41-arcsec radius from APASS_J152101.4-153253 (stdmag 9.12, the halo source) at other angles: dsr 59 and dsy 74 classify the injections PRESENT (4/4, peaks at 48-75 sigma) while the real target reads absent on both - the gate is sensitive in this geometry on those plates. On dsb 84 the gate is blind (0/2 injections detected); dsb 84's absent reading is discounted and removed from the evidence base.

Revised gate outcome: SURVIVES, on the corrected evidence: present 1946.65, absent on every probative plate from 1947.46 through 1982.2 (b 72879, b 75474, dsr 59 and dsy 74 injection-calibrated, kh 92, dnb 3001, dny 109). Still open: VSX check, POSS-I/SERC independent plates, Gaia characterization of the target and the 9.12 neighbor.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 14 raw detections after 1942.4 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1942.44, mag 10.94, rh11087. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1942.44 (rh11087), and no post-cut detection exists at any later date. The generator template is fixed.
