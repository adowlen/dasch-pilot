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
