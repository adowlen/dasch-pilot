# Pre-Registration: DASCH v5 Dual-Regime Re-Screen

**Status:** Locked before unblinding. Written 2026-12-26 (Davey, from
Neon's v5 design spec, converged in the Davey-Neon critique exchange of
2026-12-26). Approved by Alex Dowlen 2026-12-26. No real-star scores
had been computed when this document was committed.

**Governance.** Davey builds and runs the pipeline under ruling da-1
(act on own recommendations, log each; emails, publishing, discovery
claims and spending go to Alex). Neon (Gemini) is design critic of
record. Alex approves any change to this document after lock; changes
are appended as dated amendments, never edited in place.

## 1. Question and hypotheses

Across the already-fetched off-plane DASCH DR7 light curves, what
fraction of stars experienced either (1) a shallow or intermittent
multi-year fade (0.4-1.0 mag, 25-100% duty cycle) or (2) a deep
disappearance below the plate limit (>= 2.5 mag) between 1900 and 1950
that recovered to baseline?

- **H0 (null):** the occurrence rate of both populations is zero above
  the calibrated false-alarm floor; all high scores are plate
  systematics or noise.
- **H1a:** a nonzero population of shallow/intermittent fades exists
  at rates the v1-v4 screens were blind to (their limits apply only to
  sustained, roughly constant-depth fades >= 1 mag).
- **H1b:** a nonzero population of deep, plate-limit disappearances
  exists that the detection-based screens structurally could not see,
  because non-detections were treated as missing data rather than as
  censored upper limits.

A clean null is a publishable result: it removes the asterisk on the
Program A limits by bounding both blind regimes at 95% confidence.

## 2. Data (audited, cached only; zero new Starglass requests)

Source: per-source NumPy arrays written by the Program A fetch
(`code/run_dimming_screen.py`), read from the fuller cache in
`~/workspace/projects/dasch-pilot/runs/<batch>/<field>/arrays/`.

Cache audit (`runs/2026-12-26-v5-calibration/cache_audit.json`):

- **Branch A confirmed:** per-plate limiting magnitudes are preserved
  (`lim_t`/`lim_v` on every array; dedicated non-detection arrays
  `n_t`/`n_lim`/`n_series`/`n_platenum` on 4,845 arrays). Channel 2
  runs.
- **Catalog:** 9,556 array-backed sources in 57 fields. (The 13,433
  fetched sources include ~3.9k with < 20 post-cut detections, for
  which no arrays were saved; 363 symbiotic-screen arrays are a
  different program and are excluded.) Read errors in the catalog: 0.
- **Eligible:** N_elig(Ch1) = 9,489; N_elig(Ch2) = 9,292 (definitions
  in Section 3).
- Era window: 1900 <= t < 1951 throughout. Meteor-patrol series are
  excluded (the Program A `~is_meteor` rule). The standard aflags cut
  was already applied at ingestion.

## 3. Locked methods

### Preprocessing (per series s)
A series is usable iff it has >= 15 detection rows in era.
Baseline m0,s = median(mag); sigma0,s = 1.4826 * MAD(mag).
Same-night plates collapse to one night (median residual; night sigma
sigma_j = max(median rms, sigma0,s)). A night is **faint** iff its
residual >= max(0.35 mag, 2.5 * sigma_j).

### Channel 1 (faint-night fraction)
Rolling windows W in {2, 5, 10} yr, step 0.25 yr. Testable iff the
window holds >= 5 nights (W=2) or >= 8 nights (W=5, 10). Null rate
p0,s = out-of-window faint fraction, Jeffreys-smoothed
((k+0.5)/(n+1)), clipped to [0.005, 0.20]. Score
S1 = -ln P(X >= k; Binomial(n, p0,s)). Star score S1* = max over
series/windows. Candidacy also requires faint fraction f1* >= 0.20 in
the best window.

### Channel 2 (censored upper limits, Branch A)
A plate night is **informative** iff its deepest limit beats the
series baseline by >= 2.5 mag. An informative night with no detection
is a **dropout**. Windows as Channel 1, testable iff >= 3 informative
nights. Null rate q0,s = out-of-window dropout fraction among
informative nights, Jeffreys-smoothed, clipped to [0.002, 0.15].
Score S2 = -ln P(X >= k; Binomial(M, q0,s)). (The spec's rendered
Wilson-score formula in its upper-limit section was garbled; wherever
a Wilson bound is needed for reporting occurrence-rate limits, the
standard 1-sigma Wilson score lower bound for a binomial proportion
is used. That reporting computation belongs to Step 7+, not to
scoring.) u* = dropout count in the best window; L_run* =
longest run of consecutive dropout nights. Candidacy: u* >= 2 or
L_run* >= 2. Where dedicated non-detection arrays are absent, a single
pooled pseudo-series (star's global baseline) stands in for
per-series epochs (deviation D2).

### Neighbor gate
Neighbors: same field, within 0.5 deg (1.0 deg fallback),
|baseline difference| <= 1.0 mag, neighbor sigma0 <= 0.30, catalog
color within tier +-0.25 / +-0.50 / +-1.00 of the target (first tier
with >= 5 neighbors; otherwise UNDERPOPULATED, no auto-veto). The
cached reference-catalog color stands in for Gaia BP-RP (deviation
D1). Channel 1 night veto: >= 3 tested neighbors with residual
>= max(0.30, 0.5 * target residual). Channel 2 night veto: >= 50% of
tested neighbors non-detected that night. A night is tested iff >= 3
neighbors have data for it. Candidate vetoed iff >= 30% of tested
anomalous nights are plate-affected; otherwise affected nights are
dropped and the star is re-scored. Cross-series labels:
CONFIRMED_MULTI / CONTRADICTED_MULTI / SINGLE_SERIES_HOLD.
(Vetting beyond the gate - plate-image and edge checks, including the
plate-radius rule: flag if >= 70% of anomalous plates lie at
r > 0.85 R_plate - belongs to Step 8 and is out of scope here.)

### Calibration
- **Controls:** 10,000 within-series date-shuffled copies of eligible
  stars, stratified by cadence tier (Low 15-39, Mid 40-99, High >= 100
  plates) to match the eligible catalog.
- **Injections:** Channel 1 grid depths {0.4, 0.7, 1.0, 1.5} mag x
  durations {2, 5, 10} yr x duty cycles {25, 50, 100}% = 36 cells x
  200 = 7,200. Channel 2 grid depths {2.5, 4.0} x {2, 5, 10} x
  {25, 50, 100}% = 18 cells x 200 = 3,600. Shifted detections that
  exceed the plate limit are censored to non-detections. Recovery
  requires post-gate score >= T and temporal overlap of the best
  window with the injected window. R_net is end-to-end (scoring +
  gate).
- **Seed:** 20261226 (recorded in thresholds_locked.json).

### Threshold locking protocol
For each channel, T is the lowest score with false-alarm rate
FAR(T) <= 1e-3 measured on the 10,000 controls (post-gate scores).
`thresholds_locked.json` {T1, T2, far_ceiling, M_controls, seed,
git_sha, branch} is committed to the repository **before** any
real-star scoring (Step 7). No threshold may be loosened after lock;
a loosening voids the screen and requires a new pre-registration.

### Stop rules
**Dead-screen rule:** if every 100%-duty cell with depth >= 1.0 mag
(Channel 1) or depth 4.0 mag (Channel 2) has R_net < 0.25 at the FAR
ceiling, the screen is dead: stop, do not unblind, report.

## 4. Deviations from Neon's spec (declared before unblinding)

- **D1 (color source):** the gate's color tiers use the cached
  reference-catalog color (census.json/stats.jsonl), not Gaia BP-RP;
  no per-source BP-RP exists in the cache and December is closed to
  new requests.
- **D2 (pooled epochs):** arrays without dedicated non-detection
  arrays (4,711 of 9,556) get one pooled Channel 2 pseudo-series
  instead of per-series epochs, because the pooled lim curve carries
  no series labels.
- **D3 (u\* definition):** u* is the dropout **count** in the best
  window (the spec's "u* >= 2" is only coherent as a count).
- **D4 (code layout):** pipeline modules live in `src/` per the spec
  draft, alongside the repo's existing `code/`.

## 5. Steps

0. Sync check + build log (da-1). 1. Cache audit. 2. This
pre-registration, committed. 3. Pipeline + unit tests. 4. Calibration
(controls + injections through the full pipeline). 5. Threshold lock,
committed. 6. **Stop and report.** Step 7 (unblinded screen) and
Step 8 (vetting) require the report to Alex first.

## Amendment 1 (2026-12-26, after calibration report to Alex)

Appended under the amendment rule in the Governance note above; the
locked text above is unchanged.

**Decision (Alex Dowlen, 2026-12-26; sync ruling da-9).** Channel 1
proceeds to the unblinded screen (Step 7) now, exactly as locked.
Channel 2 does not run in v5.

**Channel 2 diagnosis (from calibration, Step 4-5).** The
dead-screen rule fired on Channel 2: all 4.0-mag 100%-duty cells have
R_net < 0.25 (0.10 / 0.13 / 0.225 across durations), and 2.5-mag cells
recover at ~0. Root cause is the null design, not the signal path:
within-series date shuffling cannot break dropout clustering when a
deep plate series' epochs are themselves era-confined, so shuffled
controls retain era-scale dropout clusters while their out-of-window
q0 sits at the 0.002 floor. Control S2 reaches 686 (p99.9 = 144),
while genuine injected disappearances score only ~12-35; the locked
T2 = 145.561 is therefore unreachable by any physical event. This was
verified on injected copies; it is not a code bug.

**Channel 2 status: DEFERRED_TO_V5.1.** A v5.1 pre-registration will
redesign the Channel 2 null (candidate approaches named in the
calibration report: block shuffling or cross-series epoch exchange).
No Channel 2 scores on real stars are computed in v5, and no
Channel 2 occurrence limit is claimed from v5.

**Channel 1 proceeds exactly as locked.** T1 = 12.575 (FAR 1.0e-3 on
10,000 post-gate controls), candidacy S1* >= T1 with f1* >= 0.20,
gate, cross-series labels, and Stop Rule 3 (raw candidates > 50
before gating = halt) all as specified above. No parameter changes.
The v5 run stops after Stage 5.1 automated triage and the Channel 1
limit tables (Section 6 method, Channel 1 cells only). Plate-image
inspection (Stage 5.2) is January work, budget-capped at <= 150
Starglass requests, and requires separate approval.

## Amendment 2 (2026-12-26): Channel 2 v5.1 - Bernoulli p-hat null

Appended under the amendment rule in the Governance note above; the
locked text above and Amendment 1 are unchanged. This amendment is
committed **before** any v5.1 code runs against data.

**Decision (Alex Dowlen, 2026-12-26; sync ruling da-9).** Channel 1
ran as locked (Amendment 1). Channel 2 is redesigned as v5.1 under
this amendment (Davey + Neon design, converged 2026-12-26). Davey
implements and calibrates under da-1. No Channel 2 score on a real
star is computed until the pilot gate below passes and the v5.1
threshold is locked and committed; the v5.1 work stops before
unblinding and reports.

**Why v5 Channel 2 died (calibration, restated from Amendment 1).**
The dead-screen rule fired: every 4.0-mag 100%-duty cell had
R_net < 0.25. The null was the flaw. Within-series date shuffling
cannot break dropout clustering when a deep plate series' epochs are
era-confined, so shuffled controls kept era-scale dropout clusters
while their out-of-window q0 sat at the 0.002 clip floor. Controls
reached S2 = 686 (p99.9 = 144) while genuine injected disappearances
scored ~12-35; the locked T2 = 145.561 was unreachable by any
physical event.

**What v5.1 replaces.** The v5 Channel 2 null (within-series date
shuffling + out-of-window binomial q0) and the v5 Channel 2 statistic
are replaced wholesale by the design below. The FAR ceiling (1e-3)
and the dead-screen rule (every 100%-duty 4.0-mag cell R_net >= 0.25
at the locked threshold) are unchanged.

1. **Shared-plate veto (pre-filter, applied before fitting and
   scoring).** Group epochs by plate key: same field, same series,
   delta JD <= 0.5 d (the pipeline night key). For any key with
   >= 10 catalog stars observed, compute the catalog-wide dropout
   fraction f_e over informative epochs at that key. Mask (remove
   from every star's epoch table) any key with
   f_e > max(0.15, 5 * p-bar), where p-bar is the catalog mean
   dropout rate on informative plates, computed pre-mask. A plate on
   which everything deep vanished together is a plate artifact, not
   astrophysics, and no star may score from it.

2. **Eligibility (INELIGIBLE_CH2_LOW_DEPTH).** An epoch is
   **informative** iff its plate limit beats the star's within-series
   baseline by >= 2.5 mag (Delta m_i = m_lim,i - m_base >= 2.5, as
   v5). A star is Channel 2-eligible iff some window
   W in {2, 5, 10} yr contains n_W >= 4 informative epochs (within
   one scored series group; dedicated stars score per named series,
   pooled-stratum stars on their pooled pseudo-series). All other
   stars are INELIGIBLE_CH2_LOW_DEPTH: excluded from scoring and
   from the FAR denominator.

3. **Dropout-probability surface p-hat.** Fit separately for the two
   cache strata: dedicated per-series arrays (4,845 stars) and
   pooled pseudo-series stars. Cells are (decade bin x Delta m bin),
   Delta m bins [2.5, 3.0), [3.0, 3.5), [3.5, 4.5), >= 4.5. In each
   cell, take every fitting star's dropout rate in the cell
   (dropouts / informative epochs), then the 5% trimmed mean across
   stars, Laplace-smoothed, clipped to [0.005, 0.50]. **Excluded
   from the fit:** any star flagged by Channel 1 at S1 >= T1
   (12.575) in the 2026-12-26 run (raw S1, recomputed with the
   locked v5 code; the run's own count was 91 such stars). Empty
   cells fall back to the stratum's marginal rates (Delta m bin
   across decades, then decade across Delta m bins, then the
   stratum global rate), documented in the run manifest.

   **Clarification (2026-12-26, Davey under da-1, per the
   Helium audit Q4).** The "91 such stars" in section 3 above
   is the count of stars with raw S1 >= T1 regardless of faint
   fraction; the run's raw-candidate count of 49 is the subset
   also passing f >= 0.20 (Stop Rule 3 ran on the 49). The
   p-hat exclusion set is the 91. Separately: the FAR that
   locked T1 in the v5 calibration was computed on the
   controls' gated S1 alone, without the f >= 0.20 candidacy
   cut (src/v5_calibrate.py; see the correction note in
   runs/2026-12-26-v51-ch2/PILOT_REPORT.md). The locked text
   of this amendment is unchanged.

4. **Null.** Freeze every informative epoch's time, series and
   Delta m_i. Draw y_i^null ~ Bernoulli(p-hat_i) independently.
   No shuffling of anything.

5. **Statistic.** For each window with n_W >= 4:
   S2 contribution = max(0, -ln P(PB({p-hat_i}) >= k_W)), where PB is
   the Poisson-binomial over the window's informative epochs and
   k_W the observed (or drawn) dropout count. Scanning may use the
   Poisson approximation (lambda = mu_W = sum p-hat_i); the star's
   top window is then re-evaluated with the exact Poisson-binomial
   tail, and that exact value is the star's S2.

6. **Pilot gate (runs before any full recalibration).** 500 control
   star-trials (one null realization each, stratified 50/50
   dedicated vs pooled) and 50 injections in each of 4 key cells
   (4.0 mag at 2, 5, 10 yr, 100% duty; 2.5 mag at 5 yr, 100% duty),
   injections through the same veto / p-hat / S2 pipeline. Plus the
   half-split bulk diagnostic: fit p-hat on a random 50% of stars,
   score the held-out 50%; with z_W = (k_W - mu_W) / mu_W over
   windows with n_W >= 4, require the data/null variance ratio of
   z_W (5th-95th percentile trimmed) within [0.85, 1.25] in each
   stratum, and |median z_W| <= 0.15 in every decade x stratum cell.
   **Pilot passes iff all of:** median(S2_inj) > p99(S2_ctrl) for
   every 4.0-mag 100%-duty cell; recovery >= 0.35 at the pilot p99
   threshold for every 4.0-mag 100%-duty cell; the dispersion
   diagnostic passes in both strata. **Pilot fails: stop.** No
   tuning of bins, thresholds, or veto parameters. Channel 2 is
   logged as abandoned for this DR7 cycle, and that is the report.

7. **Full recalibration (pilot pass only).** >= 50 full-catalog
   null realizations (>= 1e5 eligible star-trials). Lock T2 at the
   lowest threshold with pooled FAR <= 1e-3; verify empirical
   FAR <= 1e-3 in both strata separately. Run the full v5 injection
   grid (2.5 / 4.0 mag x 2 / 5 / 10 yr x 25 / 50 / 100% duty,
   200 per cell) end-to-end through the v5.1 pipeline; the
   dead-screen gate (every 100%-duty 4.0-mag cell R_net >= 0.25)
   applies as in v5. Commit `thresholds_locked_v51.json`
   {T2, far, M, seed, git_sha} and push. **Stop before unblinding.**

Declared interpretations (Davey, at commit time): pooled-stratum
stars are scored on the pooled pseudo-series only (their named
series carry detections only and cannot contain a dropout); the
shared-plate veto is keyed (field, series, night) with pooled epochs
keyed under the pseudo-series label, and is computed over all
catalog stars before eligibility; R_net in v5.1 is end-to-end
through the v5.1 pipeline (veto + p-hat null + S2), not through the
v5 neighbor gate, whose artifact-rejection role the shared-plate
veto and the p-hat null replace.
