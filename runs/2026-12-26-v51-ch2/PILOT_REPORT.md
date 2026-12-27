# DASCH v5.1 Channel 2 - Pilot Report

**Date:** 2026-12-26. **Authority:** PREREGISTRATION_v5.md Amendment 2
(commit fed4c19, committed before any v5.1 data work); Alex's
2026-12-26 decision (sync ruling da-9); Davey under da-1.
**Verdict: PILOT FAIL.** Per the amendment's abandon-on-fail rule,
Channel 2 is abandoned for this DR7 cycle. No parameters were tuned
after the failure. No full recalibration was run, no v5.1 threshold
was locked, and no Channel 2 score on a real star was computed
(the p-hat fit and the bulk diagnostic windows are calibration by
design; there are no candidate scores).

## Prep (veto, eligibility)

- Catalog 9,556; read errors 0. Ch1-flag set for the p-hat exclusion
  recomputed with the locked v5 code: **91 stars**, exactly the
  Dec 26 run's own count.
- Catalog mean dropout rate on informative plates p-bar = 0.0660;
  veto threshold max(0.15, 5 p-bar) = 0.330.
- Shared-plate veto masked **8,835 of 106,034 plate keys**,
  removing **72,737 of 1,755,585 informative epochs (4.1%)**;
  6,989 stars lost at least one informative epoch.
- **Ch2-eligible (v5.1 rule, post-mask): 9,096** (dedicated 4,638;
  pooled 4,458), vs 9,292 under the v5 rule. The drop is small: the
  n_W >= 4 rule and the veto together removed only ~200 net.

## Pilot - signal side (PASSED)

Pooled control p99 (500 trials, 250 per stratum) = **7.07**
(dedicated p99 7.18, pooled 6.78). Compare v5: shuffled controls
reached S2 = 686. The Bernoulli p-hat null produces a sane null
scale, and the statistic separates cleanly:

| cell (100% duty) | median S2_inj | recovery at p99 |
|---|---|---|
| 4.0 mag / 2 yr  | 21.19 | 0.64 (32/50) |
| 4.0 mag / 5 yr  | 23.84 | 0.70 (35/50) |
| 4.0 mag / 10 yr | 25.52 | 0.58 (29/50) |
| 2.5 mag / 5 yr (not gated) | 1.47 | 0.06 (3/50) |

Every gated cell condition held with wide margins: median injected
S2 > p99 control for all three 4.0-mag cells, recovery >= 0.35 for
all three. The 2.5-mag cell remains weak, as in v5: at the margin
depth, most shifted detections stay detections or fall on
non-informative plates.

## Pilot - dispersion diagnostic (FAILED; this is the gate that fired)

Half-split (fit on 4,662 stars, held out 4,710), z_W = (k_W - mu_W)/mu_W
over windows with n_W >= 4:

- Trimmed variance ratio Var(z_data)/Var(z_null): **dedicated
  0.001**, **pooled 3.36**. Required [0.85, 1.25] in both strata.
- |median z_W| <= 0.15 required in every decade x stratum cell;
  the data median is **-1.0 in 7 of 10 cells** - and so is the null
  median in the same cells.

Why, in plain terms (verified by brute force on individual stars;
not a code bug):

1. **The median criterion is unsatisfiable as specified.** A
   typical informative window has mu_W ~ 0.03-0.2 expected dropouts,
   so k_W = 0 in the large majority of windows for real data and
   for null draws alike, and z_W = -1 whenever k_W = 0. The null's
   own draws fail the criterion identically. That part of the
   diagnostic is void, not informative.
2. **The dedicated variance ratio (0.001) is dominated by the same
   discreteness.** With >= 95% of z values sitting on the point
   mass at -1, the 5-95% trimmed variance collapses toward zero in
   the data while the null's slightly fatter tail survives the
   trim. The ratio measures the trim's interaction with the point
   mass more than any physical misfit.
3. **The pooled variance ratio (3.36) is a genuine misfit.** Real
   pooled-stratum dropouts cluster in time (the lim-curve
   construction manufactures correlated pseudo-dropouts), so the
   data are overdispersed relative to independent Bernoulli draws.
   Note the stratum asymmetry in the fit itself: dedicated global
   p-hat sits at the 0.005 clip floor while pooled global p-hat is
   0.0688 - the two strata are different instruments, and the
   pooled one does not behave like independent coin flips.

## Disposition

Per Amendment 2 Section 6: pilot fail -> stop, no tuning of bins,
thresholds, or veto parameters, **Channel 2 abandoned for this DR7
cycle**. The v5 Channel 1 results stand untouched; no Channel 2
occurrence limit is claimed from v5.1. Whether a future cycle
repairs the diagnostic (e.g. a z statistic defined on aggregated
counts rather than per-window ratios, and a clustered null for the
pooled stratum) is a new pre-registration decision for Alex, not
something this run may improvise.

Artifacts: prep_summary.json, pilot_summary.json, prep.log,
pilot.log in this directory; code src/v51_ch2.py, src/v51_prep.py,
src/v51_pilot.py. prep_cache.pkl (218 MB) is a local working cache
and is not committed. Runtime: prep 399 s, pilot 80 s. Zero
Starglass requests.

## Correction and clarification notes (2026-12-26, Davey under da-1, per the Helium audit: runs/2026-12-26-v5-run/helium_audit.md Q4)

**91 vs 49.** The Prep section above says the Ch1-flag set was
"91 stars, exactly the Dec 26 run's own count", and Amendment 2
section 3 of the pre-registration uses the same phrase. That
invites a misreading: the run's headline raw-candidate count is
49. The two numbers count different sets (src/v5_run.py):
**91** = stars whose raw S1 >= T1 (12.575) regardless of faint
fraction; **49** = the subset also passing f >= 0.20, i.e. the
raw candidates on which Stop Rule 3 ran. The p-hat exclusion set
in this pilot is the 91: any star at or above threshold is
excluded from the null fit, candidate or not. Related, from
src/v5_calibrate.py: the FAR that locked T1 was computed on the
10,000 shuffled controls' gated S1 values alone (lock_T takes
the fraction with gated S1 >= T); **the f >= 0.20 candidacy cut
was not applied to the controls**. The S1-only FAR is the
conservative direction for threshold-setting (applying the cut
could only reduce control exceedances), but strictly, T1's
FAR = 1e-3 is an S1 exceedance rate; the injection recovery
behind R_net used the same S1-only convention (gated S1 >= T1
plus window overlap, no candidate flag).

**The half-split pool (the "9,372").** The diagnostic above
quotes "fit on 4,662 stars, held out 4,710" without defining the
pool; the two numbers sum to 9,372, which is not the pool size.
Verified against src/v51_pilot.py and the prep cache: the pool
(the code's "universe") is every catalog record with at least
one informative epoch (lim - m0 >= 2.5 in any scored group, in
the post-veto groups as cached) - **9,420 records**, a superset
of the 9,096 v5.1-eligible stars. A random permutation split it
4,710 / 4,710 by star. The Amendment 2 section 3 exclusion then
removed Ch1-flagged stars from the fit half only: all 91 flagged
stars are in the pool, 48 of them had landed in the fit half,
leaving 4,662. The held-out half was not filtered and kept its
4,710. So 9,372 = post-exclusion fit half + held-out half, and
the 48-star asymmetry between the halves is exactly the
one-sided exclusion, by design.
