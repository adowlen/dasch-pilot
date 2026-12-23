# Decisive periodogram test: APASS_J220044.7-542312 (Indus)

Run 2026-12-23 at Alex's direction, exactly as specified in
`candidates/dim_ind_J220044_dossier.adjudication.md`: a periodogram and
phase fold of the century-long DASCH curve on cut-passing detections
only (216 d fold plus a free 20-5,000 d search), read together with
the modern ASAS-SN light curve, Gaia DR3 variability results, and a
SIMBAD identity check. Candidate only; nothing here is a discovery
claim, and Alex has not ruled.

## Verdict up front

**The unexplained reading REMAINS.** No period in 20-5,000 d (nor in
a binned search out to 15,000 d) organizes the fades: at every period
tried, the folded curve's minimum is shallow (0.11-0.42 mag, against
fades of 1.3-2.0 mag) and the fade points do not sit at it. The
216 d fold is flat. The modern star (ASAS-SN 2014-2018, Gaia
2014-2017) is a quiet, ordinary low-amplitude pulsator at
107.5-108.4 d with a total range of 0.2-0.34 mag and no point more
than 0.3 mag from its median, so the modern record does not account
for the fades either. By the adjudication's own decision rule, that
combination is the branch where the unexplained reading stands.

## 1. The sample, stated precisely

Source: the saved differential curve
`candidates/dim_ind_J220044_lightcurve.csv` (1,184 detections,
1889.55-1989.67), produced by `code/compare_with_neighbors.py` from
`measure_dimming_recovery.load`. Column `d` is the plate-by-plate
differential: the star's magnitude minus its own usable-detection
median (13.086) minus the median offset of 16 comparison stars on the
same plate.

**Cut-passing** = the CSV `use` column, which is the loader's
standard-cut mask: finite `magcal_magdep`, `(aflags & STANDARD_BAD)
== 0` with STANDARD_BAD = 47168 (HIGH_BACKGROUND | LARGE_ISO_RMS |
LARGE_LOCAL_SMOOTH_RMS | CLOSE_TO_LIMITING | BIN_DRAD_UNKNOWN),
`(aflags & SUSPECTED_DEFECT) == 0`, and the detection within
15 arcsec of the star's mean position. This is the project's own cut
status, NOT the `ok` column the comparison script's analysis gate
used (that column is the non-meteor flag - the disclosed bug).

- Included: **840 detections** (the primary sample). Every one has a
  finite `d`, and all 840 also satisfy the comparison-support
  condition nc >= 4, so the nc>=4 sensitivity run is identical.
- Excluded: 344 detections failing one or more of the standard cuts.
- No meteor-series rows exist in this curve (series present: a, am,
  ax, b, br, dsb, dsr, dsy, mf, rb), so no series exclusion applies.
- A raw-magnitude sensitivity run (plate zero points not removed)
  gives the same picture (top peaks 5000 / 114.5 / 388 d, power at
  216 d = 0.0013).
- Robust scatter of `d` in the cut sample: 0.233 mag; median 0.001.

What the cuts do to the fade record: of 30 points with d >= 0.7 in
the loose gate, 17 fail the cuts, leaving **13 cut-passing fade
points** (d >= 0.7), and 64 cut-passing points at d >= 0.4 of 117
loose. Per named epoch, on the cut sample:

| Epoch | Cut points | Median d | Max d | Points d>=0.7 |
|---|---|---|---|---|
| 1895 | 2 | 0.95 | 1.02 | 2 |
| 1904 | 5 | 0.33 | 0.62 | 0 |
| 1905-1906 deep | 2 | 1.61 | 1.76 | 2 |
| 1907 | 2 | 0.38 | 0.44 | 0 |
| 1908-1910 | 9 | 0.66 | 0.90 | 4 |
| 1920 | 0 | - | - | 0 |
| 1924 | 8 | 0.59 | 0.98 | 5 |
| ~1940 (1938.5-1941.5) | 103 | 0.23 | 0.62 | 0 |

Two corrections to the dossier's epoch list follow from the cuts,
and they cut against the candidate, so they are recorded plainly:
the **1920 fade has no cut-passing support at all** - its three
plates (1920.60-63, mf series, d = 0.75-1.05) all fail the standard
cuts, and they are the only detections in 1919-1922 - and the
1935-1941 points at d = 0.70-0.80 all fail the cuts too, leaving the
~1940 epoch as a mild broad elevation (median 0.23 over 103 points),
not a fade. The cut-supported fade epochs are 1895, 1905-1906,
1907-1908 (shoulder), and 1924. All 13 cut-passing fade points fall
in 1895-1924; of 673 cut-passing detections from 1930-1989, none
reaches d = 0.7.

## 2. Periodogram, free search 20-5,000 d

Method: astropy Lomb-Scargle, standard normalization, floating mean,
constant dy = 0.233 mag (the sample's robust scatter), frequency grid
at 10 samples per peak - the project's house method
(`code/analyze_lpv.py`). Top peaks (separated by >2% in period):

| Period (d) | Power | Baluev FAP | Reading |
|---|---|---|---|
| 5000.0 (grid edge) | 0.121 | 5e-20 | era trend, see below |
| 387.5 | 0.109 | 1e-17 | annual-alias complex |
| 4858.6 | 0.104 | 1e-16 | era trend |
| 341.0 | 0.096 | 4e-15 | annual-alias complex |
| 3160.6 | 0.090 | 7e-14 | era trend |
| 114.5 | 0.087 | 3e-13 | near the modern pulsation |
| 4725.0 | 0.085 | 6e-13 | era trend |
| 3075.7 | 0.074 | 8e-11 | era trend |
| 3250.2 | 0.071 | 4e-10 | era trend |
| 4598.5 | 0.069 | 7e-10 | era trend |

Honest significance: the Baluev FAPs assume white Gaussian noise and
are not believable at face value for a curve with era-level offsets.
A magnitude-shuffle bootstrap (100 trials) gives FAP = 0.0099 for
the top peak - i.e. no shuffle in 100 exceeded it, the resolution
floor - which says only that the curve is not white noise. What
drives the power is visible in the folds (section 3): slow era
differences (faint 1895-1924, bright 1968-1975, normal elsewhere)
plus the sampling window. The spectral window of this sampling
itself peaks at 365.3, 357.7, 373.6 and 383.6 d: the 341-390 d LS
peaks sit inside the annual-alias forest and cannot be separated
from window leakage of the slow variations. None of this is a
fade-organizing period, as the folds show directly.

**At 216 d specifically: power 0.0027** (best within +/-10%:
197.8 d at 0.023). There is no signal at the VSX period.

## 3. Fold assessment: do the fades phase up?

For each period: the 10-bin folded median profile of the cut sample,
its depth (max-min), and where the 13 cut-passing fade points
(d >= 0.7) land - Rayleigh concentration R of their phases, and the
fraction within +/-0.15 phase of the folded minimum (chance
expectation 0.30).

| Period (d) | Fold depth (mag) | Fade frac. near min | Rayleigh R | Rayleigh p |
|---|---|---|---|---|
| 216.0 | 0.11 | 0.38 | 0.201 | 0.60 |
| 5000.0 | 0.42 | 0.38 | 0.648 | 0.0027 |
| 4858.6 | 0.33 | 0.54 | 0.571 | 0.012 |
| 387.5 | 0.27 | 0.15 | 0.480 | 0.047 |
| 341.0 | 0.25 | 0.00 | 0.461 | 0.061 |
| 114.5 | 0.36 | 0.15 | 0.634 | 0.0036 |
| 3160.6 | 0.21 | 0.15 | 0.619 | 0.0049 |
| 3250.2 | 0.19 | 0.00 | 0.688 | 0.0011 |
| 6901.7 | 0.42 | 0.15 | 0.661 | 0.0020 |
| 365.25 | 0.17 | 0.08 | 0.718 | 0.0005 |

Reading: **no fold puts the fades at a deep minimum.** The largest
fold depth anywhere is 0.42 mag, a factor of 3-5 below the fade
depths. Where Rayleigh p is small (long periods, 365.25 d), the
concentration is the trivial kind: all 13 fade points lie in
1895-1924, so any period longer than the plate baseline's early era
folds them into a narrow phase range, and plate seasons cluster
them near the annual phase - but in those same folds the fade
points are NOT at the brightness minimum (fraction near min
0.00-0.15 at 341, 3250, 365 d), and the minima themselves are
0.17-0.42 mag deep. At 216 d the fade points are uniform in phase
(p = 0.60) and the profile is flat (-0.06 to +0.04 mag); the
1905-1906 deep window alone spans 413 d, about 1.9 cycles of 216 d,
covering all phases, as the adjudication's geometry objection
already showed.

Out-of-sample check on the long periods: a ~5000 d or ~6900 d cycle
fitted to the 1895-1924 fades predicts further deep fades near
1938-43, 1951-62 and 1965-81. The 1940s are the most densely covered
decade in the curve (350 cut points) and their maximum d is 0.62;
1930-1989 as a whole (673 cut points) has no point at d >= 0.7. The
long-period readings fail as cycles, not just as folds.

Epoch spacings of the cut-supported fades - 1895, 1905.5,
1907.6-1908.6, 1924.5 - are 10.5, ~2-3 and ~16 years: irregular on
their face.

## 4. The modern star: ASAS-SN and Gaia

**ASAS-SN Sky Patrol** (photometry database source at 0.2 arcsec
from the target, mean V 11.56): the full V-band curve, 251 epochs,
JD 2456792.8-2458383.6 (2014.4-2018.7, 4.36 yr).

- Median V = 11.524; total range 11.462-11.806 (0.344 mag);
  std 0.079 mag.
- **Zero points more than 0.3 mag from the median in either
  direction.** No fades, at any depth, in 4.36 years.
- Lomb-Scargle: best period **107.5 d**, power 0.659, FAP ~1e-54;
  10-bin fold depth 0.20 mag. Power at 216 d: 0.053 (nothing);
  at 108.4 d: 0.615.

**Gaia DR3** (source 6509201371504803840): the star is in
`vari_long_period_variable` with frequency 0.009228 +/- 0.001058
c/d, i.e. **period 108.4 +/- 12.4 d**, sinusoidal amplitude
0.059 mag, `is_cstar` not flagged. `vari_summary`: 54 G epochs over
988 d, G range 10.959-11.177 (0.219 mag), std 0.060. The classifier
result: best class **LPV** (score 0.63), in the LPV table, and
explicitly **not** in the eclipsing-binary table.

Two independent modern datasets agree: today this is an ordinary
low-amplitude semi-regular / long-period variable pulsating at
~108 d with a ~0.2 mag full range. Note what that does to the VSX
entry: the cataloged 216 d period is, within errors, exactly twice
the true period (2 x 107.5 = 215.0; 2 x 108.4 = 216.8), and the
type ED (eclipsing) is contradicted by Gaia's classifier. The
adjudication's suspicion that the ASAS-era classification mislabels
this giant is confirmed with data: a doubled period and a wrong
type on a pulsator. It also follows from VSX's own 0.25 mag
amplitude that ASAS-3 saw only low-amplitude variation during its
2000s watch - no deep fade then either (inference from the catalog
values, labeled as such; the ASAS-3 curve itself was not pulled).

## 5. SIMBAD identity check

Attempted through four routes (astroquery SIMBAD TAP, the CDS TAP
sync endpoint, the CDS classic ASCII identifier interface, the
Harvard mirror): **SIMBAD is unreachable today** - CDS serves its
"Page unavailable" outage page for both the TAP and classic
interfaces, the TAP capabilities endpoint 404s, and the Harvard
mirror returns 504. (Claude's dossier attempt found the same.) The
identity is nevertheless anchored three ways without it: the VSX
entry (ASAS J220045-5423.2, via the dossier), the Gaia DR3 source
and LPV classification above, and the ASAS-SN source at 0.2 arcsec
with mean V 11.56. What SIMBAD would add - a spectral type and any
literature flags (e.g. a published SRd/LSP classification or an
R CrB / DY Per note) - remains an open lookup for when the service
is back, and is the one genuinely missing piece of this test.

## 6. Request ledger

- DASCH API: **0 requests.** Everything DASCH-side ran on the saved
  curve file; no re-fetch.
- Gaia TAP (ESA): 4 successful queries (LPV table, vari_summary x2,
  classifier join) plus 2 failed astroquery attempts.
- ASAS-SN: 4 requests (cone JSON, source JSON x2 pages + index).
- SIMBAD/CDS: ~6 failed attempts (service outage, above).
- No other archive traffic.

## 7. Verdict

By the adjudication's decision rule:

- Fades fold onto a period? **No.** 216 d is flat (power 0.0027,
  fade phases uniform); the free search's peaks are era trend and
  annual-alias power whose folds are 0.11-0.42 mag deep and do not
  collect the fade points at their minima; long-cycle readings fail
  out of sample in the densely covered 1930s-1980s.
- Modern data show ordinary periodic giant variability that
  accounts for the fades? **No.** They show ordinary periodic giant
  variability (107.5-108.4 d, ~0.2 mag) that accounts for the
  star's normal behavior and corrects its catalog entry - and
  contains nothing within a factor of 4 of the 1.3-2.0 mag DASCH
  fades, across 2014-2018.
- Therefore, in the adjudication's words: no period organizes the
  fades and the modern record shows a quiet baseline at the
  cataloged amplitude, so **the unexplained reading is what remains
  standing.**

What this test does NOT do: it does not promote the candidate. The
fade epochs on cut-passing data are four (1895, 1905-1906,
1907-1908, 1924), the last of them a century ago; the dossier audit
gaps the adjudication sustained (no rejection table, no
look-elsewhere accounting, no IR photometry) are untouched by this
test; and the SIMBAD/literature identity check is still owed. What
kind of variable fades by 1.3-2.0 mag a handful of times in
1895-1924 and then sits quiet at 0.2 mag for a century of
intermittent watching is an open question. This is a candidate,
not a discovery, and must not be described as one.
