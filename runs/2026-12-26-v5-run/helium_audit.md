# Helium audit of the DASCH v5 cycle

**Date:** 2026-12-26. **Auditor:** Gemini Helium (`gemini-helium`, xhigh
thinking, free API connector; the project's critic of record).
**Materials audited:** docs/PREREGISTRATION_v5.md (with Amendments 1
and 2), runs/2026-12-26-v5-run/SUMMARY.md,
runs/2026-12-26-v5-run/limits_ch1.md,
runs/2026-12-26-v5-run/crossmatch_known_variables.md,
runs/2026-12-26-v51-ch2/PILOT_REPORT.md. Helium received the key
figures and caveats pasted into one batched prompt; it did not read
the repository. Call record: 2,829 prompt tokens, 43,621 thinking
tokens, 9,072 output tokens, finish STOP.

## Cover note (Davey)

Everything under "Helium's audit" below is Helium's text, unedited.
What I verified myself, separately: (1) The limit arithmetic is
right - I recomputed mu_95(0) = 2.99573, the Garwood bound
mu_95(18) = 26.6918, and the headline/shallow f_95 values
(0.0338% / 0.3008% / 0.0590%) from the stated inputs with scipy, and
they match the limits document and Helium's figures. (2) The v5.1
prep and pilot JSON artifacts confirm every veto, eligibility, cell,
and dispersion number in PILOT_REPORT.md exactly as printed.
(3) Helium's Q4 flag #1 (the half-split total 4,662 + 4,710 = 9,372
matching no declared population) is a documentation gap, not a
numerical error: in src/v51_pilot.py the half-split universe is
every catalog record with at least one informative epoch (9,372
stars, a superset of the 9,096 eligible), split at random by star,
after which Ch1-flagged stars are removed from the fit half only
(the Amendment 2 section 3 exclusion), which produces the 48-star
asymmetry. PILOT_REPORT.md never defines that pool; it should have.
(4) Helium's sharpest findings stand unrefuted by anything I hold:
the clean-null 0.034% headline is not defensible while 18 holds are
unresolved and the open Indus candidate is counted as rejected in
one document and open in its own dossier; and the survivor excess
refutes FAR 1e-3 as a real-sky rate (it remains a property of the
shuffled null only). No candidate's status is changed by this
audit; nothing here is a discovery.

---

## Helium's audit

### Q1 — Channel 1 Upper Limits

#### (a) Are the clean-null and hold-inclusive bounds computed and stated correctly and honestly?

**Arithmetically correct given their inputs; substantively overstated for the clean-null bound and incomplete on three counts.**

1. **Formula and arithmetic verification (correct for the stated inputs).**
   Both tabulated Poisson limits use the consistent **one-sided 95% ($\alpha = 0.05$) upper confidence limit** convention (no background subtraction, so conservative with respect to background):
   - Clean-null ($k = 0$): $\mu_{95}(0) = -\ln(0.05) = 2.99573$, printed as `2.9957` (correct to 5 sig. figs.).
   - Hold-inclusive ($k = 18$): $\mu_{95}(18) = \tfrac{1}{2}\chi^2_{38,\,0.95} = 26.6916$, printed as `26.692` (correct to 5 sig. figs.).
   - Headline cell ($N_{\text{elig}} = 9{,}489$, $R_{\text{net}} = 0.935$, $N_{\text{eff}} = 8{,}872.2$):
     - Clean-null: $2.99573 / 8{,}872.2 = 0.0338\% \to$ `0.034%`; $\Gamma_{95} = 7.503 \times 10^{-6}\text{ star}^{-1}\text{ yr}^{-1}$, implying a $45.00\text{-yr}$ effective baseline ($50\text{ yr} - 5\text{-yr duration}$).
     - Hold-inclusive: $26.6916 / 8{,}872.2 = 0.3008\% \to$ `0.301%`; $\Gamma_{95} = 6.685 \times 10^{-5}\text{ star}^{-1}\text{ yr}^{-1}$ (**$8.91\times$ weaker** than the clean-null bound).
   - Shallow cell ($R_{\text{net}} = 0.535$, $N_{\text{eff}} = 5{,}076.6$):
     - Clean-null: $2.99573 / 5{,}076.6 = 0.05901\% \to$ `0.059%` (minor convention note: exact value slightly exceeds 0.059%, so strict ceiling rounding for an upper limit would print `0.060%` or `0.0590%`).
     - Hold-inclusive: $26.6916 / 5{,}076.6 = 0.5258\% \to$ `0.526%`.
     - The 1-$\sigma$ Wilson lower-bound sensitivity (`0.063%`) implies $R_{\text{lo}} \approx 0.501$, consistent with roughly $n \approx 200\text{–}250$ injections in that cell (cannot be verified without $n$).
   - Poisson vs. Clopper-Pearson binomial discrepancy at $N_{\text{eff}} \approx 8{,}872$ is $<0.1\%$ and negligible.

2. **Where the limits are NOT honest or fully supported:**
   - **Clean-null ($k = 0$) is invalid as an achieved limit.** Setting $k = 0$ while **18** candidates remain unresolved (12 `ESCALATE_TO_ALEX`, 6 `AMBIGUOUS_HOLD`; 17 catalog-unmatched) conflates *"0 confirmed novel fades"* with *"0 fades present."* The data do not currently rule out up to 18 real fades in the signal set; `f_95 < 0.034%` is a **hypothetical projection** (assuming every unresolved hold is later refuted), not a measured bound.
   - **The known catalogued variable breaks `k = 0` for any "all fades" claim.** One of the 18 is a catalogued type-L slow irregular variable whose range matches its screen signal. Leaving all 18 in the hold-inclusive bound is conservative for *novel* fades (for $k = 17$, $\mu_{95}(17) = 25.499$, giving $f_{95} < 0.287\%$, ~4.5% tighter). However, if the limit claims to constrain **all** multi-year stellar fades (not strictly *uncatalogued/novel* ones), then $k \ge 1$ is already established: even if all 17 unmatched holds are refuted, $\mu_{95}(1) = 4.7439$ yields **$f_{95} < 0.0535\%$** ($\Gamma_{95} < 1.188 \times 10^{-5}\text{ star}^{-1}\text{ yr}^{-1}$) — **58% weaker than `0.034%`**.
   - **Understated unresolved count and unverified triage efficiency (`CONTRADICTED_MULTI` / Indus).** One of the 14 `REJECTED_ARTIFACT` candidates is the standing open Indus candidate, rejected only because another series covers the window without faint nights — **without verifying normal brightness on the anomalous nights themselves**. Its own dossier still governs it as open. Treating it as resolved leaves $k$ understated by at least 1: at $k = 19$, $\mu_{95}(19) = 27.879$, raising the hold-inclusive headline bound to **$0.314\%$** ($\Gamma_{95} < 6.983 \times 10^{-5}\text{ star}^{-1}\text{ yr}^{-1}$). More broadly, the materials do not state whether $R_{\text{net}}$ (`0.935`, `0.535`) was measured *end-to-end through* the faint-fraction $\ge 0.20$ cut, plate-affected-night removal, neighbor gate, **and** the automated triage rejections (especially `CONTRADICTED_MULTI`). If automated triage was not inside the injection-recovery loop, both bounds implicitly assume **0% false-negative rate** in triage — an unsupported assumption.
   - **Asymmetric and non-conservative uncertainty propagation on $R_{\text{net}}$.** A 1-$\sigma$ Wilson lower bound on $R_{\text{net}}$ is reported only for the shallow cell (and only for clean-null; hold-inclusive with $R_{\text{lo}} \approx 0.500$ rises to $\approx 0.563\%$), not for the headline cell (at $n \approx 200$, $R_{\text{lo}} \approx 0.915$ shifts clean-null `0.034%` to `0.0345%`). Also, plugging a **1-$\sigma$** lower bound into a **95% CL** upper limit is less conservative than jointly propagating binomial uncertainty on $R_{\text{net}}$ (e.g., profile likelihood or Cousins–Highland).
   - **Unverified baseline assumption.** Converting $f_{95}$ to $\Gamma_{95}$ divides by exactly $45\text{ yr}$. Unless every eligible star spans 1900–1950 (or shorter spans are already absorbed into $R_{\text{net}}$), $\Gamma_{95}$ is overstated in precision and potentially optimistic.

#### (b) Is quoting the clean-null figure as the headline defensible while the 18 holds remain unresolved?

**No.** Publishing `f_95 < 0.034%` as the headline sentence is **not defensible** merely because the hold-inclusive table appears alongside it in the same document. Headline numbers are extracted into abstracts, citations, and review tables stripped of companion caveats; doing so communicates a constraint nearly **$9\times$ stronger** than the data currently support.

**Required change now:** The headline statement must quote the **hold-inclusive** bound — `f_95 < 0.301%` ($\Gamma_{95} < 6.685 \times 10^{-5}\text{ star}^{-1}\text{ yr}^{-1}$), or **`0.314%`** until the open Indus candidate is reconciled with its dossier — explicitly qualified as applying to 1.0 mag, 5 yr, 100%-duty fades (and noting the 17 unmatched holds vs. 1 catalogued type-L variable). The clean-null figure (`0.034%`) may appear only as a subordinate, explicitly labeled *sensitivity floor* ("the bound that would be achieved *if* all unresolved candidates are subsequently ruled out as non-fades, assuming zero triage false negatives").

**Conditions required before promoting `0.034%` to headline status:**
1. All 18 unresolved candidates (12 escalate + 6 hold) are adjudicated and documented as non-target artifacts.
2. The target population explicitly excludes catalogued L-type slow irregular variables (otherwise the floor is `0.0535%`, not `0.034%`).
3. The standing open Indus candidate is resolved under its own dossier, and `CONTRADICTED_MULTI` is audited (confirming no other real fades were dropped solely for non-contemporaneous overlap) — with end-to-end injection recovery confirming that `R_net` includes the faint-fraction cut, neighbor gate, plate-affected-night removal, and automated triage.
4. Uncertainty in `R_net` is propagated consistently for both headline and shallow cells, and the 45-yr baseline assumption is verified.

---

### Q2 — The Channel 1 Shuffled Null and the Survivor Excess

#### (a) Does the excess undermine the claimed FAR of $10^{-3}$ for $T_1$, or only the interpretation of the survivor list?

You must separate two distinct claims that the project documents blur together:

1. **The narrow calibration claim (mostly intact, though slightly overstated as "exact"):**
   $T_1 = 12.575$ was locked at the $10^{-3}$ tail of **10,000 post-gate within-series date-shuffled controls**. The real-star excess does *not* show that $T_1$ fails to achieve $\text{FAR} \approx 10^{-3}$ *under that synthetic null* (assuming no pipeline mismatch — see below). However, calling the FAR **"exactly $1.0 \times 10^{-3}$"** is statistically overstated: $10^{-3}$ on 10,000 draws is **10 exceedances**, whose exact 95% Poisson confidence interval spans **$4.8 \times 10^{-4}$ to $1.84 \times 10^{-3}$** ($\pm 32\%$ relative 1-$\sigma$ uncertainty), corresponding to **4.6 to 17.5** expected survivors across 9,489 stars.

2. **The operational real-sky FAR claim and survivor interpretation (both undermined):**
   If "FAR = $10^{-3}$" is read as the expected false-alarm rate on *real* stars, **it is wrong and refuted by the data.**
   - Observed post-gate survivors: **32 vs. 9.49 expected** (**$3.37\times$**, $+22.5$ excess; $z = 7.3\sigma$ against a fixed $9.49$). Even *fully accounting* for the Monte Carlo calibration uncertainty in $T_1$ (comparing 10/10,000 controls to 32/9,489 real stars), the difference remains decisively significant ($z = 3.57\sigma$, $p \approx 3.6 \times 10^{-4}$).
   - Unresolved subset alone: **18 vs. 9.49** ($1.90\times$, $p \approx 0.009$).
   - Raw candidates (with faint fraction $\ge 0.20$): **49 vs. 9.49** (**$5.16\times$**). High-score set ($S_1 \ge T_1$, no faint-fraction cut): **91** (**$9.59\times$** nominal — *caveat:* we cannot tell from the supplied facts whether the 10,000 shuffled controls applied the faint-fraction $\ge 0.20$ cut; if they did not, 91 is the true threshold-exceedance count and the mismatch is nearly an order of magnitude).
   - **Clustering proves the null is misspecified, not merely noisy:**
     - **4 of 57 fields (7.0%)** contain **15 of 32 survivors (46.9%)**: `ind` (5), `aqr` (4), and two fields (3 each). Under equal star counts per field (unverified caveat: per-field denominators are missing), mean is $0.561$/field; $P(\text{Pois}(0.561) \ge 5) \approx 2.9 \times 10^{-4}$ per field ($\approx 1.7\%$ across 57 fields). Even *excluding* the top 4 fields, 17 survivors in 53 fields vs. 8.82 expected is still **$1.93\times$** ($p \approx 0.01$), so the excess is not confined to `ind`.
     - **Temporal concentration in `ind`:** All 5 of 5 `ind` windows start in **1900–1902.5** (2.5 yr out of a ~45-yr searchable baseline, $\approx 1/18$ of the timeline). Under uniform start times, having all 5 land in *any* single 2.5-yr bin has probability $\sim 18 \times (1/18)^5 \approx 10^{-5}$ — classic signature of an early-era plate/emulsion/calibration systematic surviving a single-star neighbor gate (and note: uneven field star counts cannot explain temporal clustering inside `ind`).
   - **What the excess actually shows:** Date shuffling preserves marginal distributions while destroying *both* (i) field/era-correlated plate systematics (which the run summary rightly flags as the milder cousin of the Ch2 flaw) *and* (ii) genuine intrinsic stellar autocorrelation/variability (as confirmed by the catalogued type-L irregular in the 18). Therefore, the excess of **22.5 survivors above 9.5** cannot be interpreted as a clean excess of candidate novel fades — nor can the 18 unresolved be dismissed as ordinary Poisson background.
   - **Stop Rule 3 verdict:** Pre-registered Stop Rule 3 (halt if raw $> 50$) technically **did not fire** (`49` vs. `50`), but a **1-star (2%) margin** on a raw count already **$5.2\times$** the shuffled-null expectation (with 91 stars above $T_1$ before the faint-fraction filter) provides *zero* validation of the null. The rule's failure to trigger reflects a weak rule definition (raw count only, no clustering metric), not a healthy screen.

#### (b) Prioritized changes to the January Stage 5.2 Starglass protocol

Budget arithmetic first: **18 unresolved $\times$ 5 cutouts = 90 requests** (85 if the known type-L variable is deferred; 95 if the open Indus candidate receives 5 cutouts). Under the **150-request cap**, roughly **55–65 requests remain** for plate-level controls and verification. A naive candidate-by-candidate postage-stamp pass wastes that headroom, cannot diagnose plate-wide era defects, and risks confirmation bias.

Prioritized changes:

1. **P1 — Zero-cost metadata, denominator, and ensemble audit *before* spending any Starglass request.**
   - Normalize survivor counts by **stars per field** across all 57 fields, and build a field-by-era (2.5-yr bin) map of all **32 survivors** (plus the 49 raw and 14 `REJECTED_ARTIFACT` candidates) to see if `ind` 1900–1902.5, `aqr`, and the two 3-survivor fields represent broader plate-series/emulsion/zero-point anomalies (exposure time, limiting mag, plate edge/vignetting, observer, scan flags).
   - Check the **ensemble of field stars** (not just the nearest neighbor used by the neighbor gate) in `ind` 1900–1902.5 for subtle coherent shifts (0.2–0.5 mag or elevated dropout rates) sharing the same plate keys.
   - Verify **all `CONTRADICTED_MULTI`-only rejections** (starting with the open Indus candidate) in the tabular light curves to check whether the "contradicting" series actually covers the *anomalous nights themselves* at normal brightness.
   - Triage the **1 catalogued type-L variable** via existing external photometry first (avoid wasting 5 cutouts unless its match or range is uncertain).

2. **P2 — Cluster-first scheduling and shared-plate leverage within the 150-request cap.**
   - Inspect **clustered fields first** (`ind` 1900–1902.5, then `aqr`, then the two 3-survivor fields) so any shared systematic is uncovered early before interpreting isolated targets. Where clustered candidates share identical plates, pull cutouts coordinated around those shared plate IDs rather than sampling uncoordinated nights.
   - **Standardize the 5 cutouts per candidate** to include internal baselines: **3 faint-window plates** (spanning start, middle, peak/end of the window), **1 bright baseline reference plate** (matched on series/emulsion/exposure where possible), and **1 post-window recovery (or alternate-series) plate**. Five faint cutouts without a baseline invite misreading plate-sensitivity or blending differences.
   - **Allocate the ~55–65 spare requests** deliberately:
     - Up to **5 cutouts** on the **open Indus candidate** (exact anomalous nights + overlapping supposedly-contradicting series near those nights), plus any other `CONTRADICTED_MULTI`-only rejection lacking same-night overlap.
     - **15–25 control-star cutouts** on the *exact same anomalous plates* in `ind` 1900–1902.5, `aqr`, and the two 3-survivor fields (confirming compliance with the 5-cutout-per-candidate rule by tracking these as plate-control requests inside the 150 cap). Seeing comparison stars faint or degraded on the same plate directly tests field/plate systematics; seeing them clean raises confidence the target anomaly is star-specific.

3. **P3 — Two-stage blinded grading and pre-specified decision rules.**
   - **Stage A (blinded):** Randomize candidate and control cutouts with a fixed binary defect checklist (emulsion flaw, scratch/dust, edge/vignetting, blend/crowding, tracking/trail, focus, double exposure, saturation, scan/centering error, missing/drop), blinding the inspector to $S_1$, disposition, and field-cluster membership.
   - **Stage B (cluster synthesis):** Unblind plate series, field, and era to evaluate whether shared plate/emulsion defects explain the `ind` / `aqr` clusters. **Do not auto-reject** an entire cluster from one bad plate without verifying the remaining anomalous nights on each star; conversely, if comparison stars prove an entire plate series/era is systematically biased, downgrade every candidate whose signal depends on that series.
   - **Respect the 5-cutout limit honestly:** Five clean or defective plates do not automatically adjudicate a 20-night fade. If the 5 cutouts are inconclusive or mixed, leave the candidate as **`AMBIGUOUS_HOLD`** — never force-reject it to drive $k$ toward zero.

4. **P4 — Independent inter-rater QC and audit trail.**
   - Dual-inspect any candidate that survives Stage A as clean/potentially real plus a ~20% random audit sample of rejected candidates. Archive plate ID, JD, defect flags, and final justification for every cutout so the updated $k$ feeding Q1's limits document is fully reproducible.

---

### Q3 — Channel 2 v5.1 Pilot and the Abandon Decision

**Audit verdict: Abandoning Channel 2 for this data-release cycle was the right call.** Repairing the diagnostic and re-running the pilot inside the same cycle would have been inappropriate — both on **pre-registration integrity** grounds and on the **substantive merits**.

#### 1. Separating the void diagnostic criteria from the genuine misfit

- **Void / discreteness-broken criteria (poorly engineered, not informative about the model):**
  - The statistic $z_W = (k_W - \mu_W) / \mu_W$ is mathematically defective for rare events (a Pearson residual divides by $\sqrt{\mu_W}$ or $\sigma_W$, not $\mu_W$; here $\text{Var}_{\text{Pois}}(z_W) = 1/\mu_W \in [5, 33]$ for $\mu_W \in [0.03, 0.20]$).
  - For any Poisson($\mu_W$) draw with $\mu_W < \ln 2 = 0.693$, $P(k_W = 0) > 0.5$, so the **median of $z_W$ is identically $-1.0$** for *both* data and null. The $|\text{median } z_W| \le 0.15$ gate was **unsatisfiable by construction** (7 of 10 cells failed with median $-1.0$).
  - Similarly, when $\mu_W < -\ln 0.95 = 0.051$, $>95\%$ of windows have $k_W = 0$, so a 5–95% trim strips out nearly all $k_W \ge 1$ events. In the dedicated stratum, this discreteness interacts with the **`0.005` $\hat{p}$ clip floor**: if the true dedicated dropout rate is lower than `0.005`, the data have even more zeros than the clipped null, causing the trimmed data variance to collapse to near zero while residual nonzeros survive the trim in the null — plausibly driving the **`0.001`** variance ratio. Thus the dedicated stratum is **inconclusive** (and its clip-floor pinning indicates poor model fit of its own), not cleared.

- **Genuine, decisive model failure in the pooled stratum (NOT a diagnostic artifact):**
  - Even if you discarded both broken criteria entirely, **Ch2 v5.1 still fails on the merits.** The pooled pseudo-series (4,458 of 9,096 eligible stars = **49.0%** of the channel, with global $\hat{p} = 0.0688$ — $13.8\times$ the dedicated clip floor) exhibits a trimmed variance ratio of **`3.36`** vs. required `[0.85, 1.25]` (**$2.7\times$ above the upper limit**).
  - Temporal clustering of dropouts invalidates the independent Bernoulli / Poisson-binomial null. Quantifying the tail damage even under a *conservative* Gaussian approximation (real skewed, clustered counts have far heavier right tails): a $3.36\times$ variance inflates $\sigma$ by $\sqrt{3.36} = \mathbf{1.833\times}$. A threshold set for nominal $\text{FAR} = 10^{-3}$ ($z = 3.09$) drops to $1.69\sigma$, yielding **$\text{FAR} \approx 4.6\%$ ($46\times$ inflated; ~205 false alarms in 4,458 stars instead of ~4.5)**. At nominal $\text{FAR} = 10^{-4}$ ($z = 3.72 \to 2.03\sigma$), $\text{FAR} \approx 2.1\%$ (**$210\times$ inflated**).
  - Fixing this is **not** a diagnostic patch — it requires replacing the independent-Bernoulli statistical model itself.

#### 2. Integrity of pre-registration vs. cost of discarding a passing signal side

- **Pre-registration integrity carries decisive weight here.** Amendment 2 was already a *second* design attempt after v5 failed at calibration ($S_2 = 686$ on controls vs. ~12–35 on injections; $T_2 = 145.561$ unreachable). It explicitly prohibited tuning bins, thresholds, or veto parameters on *any* pilot failure. Re-opening the pilot a *third* time inside the same cycle after inspecting pilot scores and misfit diagnostics — especially when half the catalog fails a genuine overdispersion test — turns a confirmatory gate into iterative post-hoc engineering and voids the evidentiary value of future stop rules. (Salvaging only the dedicated stratum inside this cycle would likewise be cherry-picking after seeing pooled fail.)
- **The "signal side passed" cost is materially overstated:**
  - Recovery (`0.64 / 0.70 / 0.58` vs. `0.35` gate) was measured at **pooled control p99 = 7.07** — i.e., **$\text{FAR} = 10^{-2}$**, not a usable production threshold (`1e-3` or `1e-4`; at $\text{FAR} = 10^{-2}$, 9,096 stars generate **~91 false alarms**).
  - Only **500 controls** were run, placing just **~5 controls** above p99 (huge tail uncertainty: true FAR could easily span `0.003`–`0.023`). Moreover, the provided facts do not specify whether those 500 controls were **real held-out pooled data** or **simulated Bernoulli draws** — if simulated, `p99 = 7.07` ignores the $3.36\times$ overdispersion and the reported recoveries are optimistic.
  - Injections used **$n = 50$ per cell** (binomial 1-$\sigma \approx \pm 0.065\text{–}0.070$; 95% Wilson CI for `0.58` is `[0.44, 0.71]` — still above `0.35`, but coarse), and **dedicated-stratum recovery is not separately reported**.
  - Passing cells were restricted to extreme **4.0 mag, 100%-duty** disappearances; the 2.5 mag / 5 yr cell failed badly (median `1.47`, recovery `0.06`).
  - Because real-star Ch2 scores were **never computed**, abandoning this cycle preserves an **unblinded, uncontaminated archive** for a legitimate future cycle.
- **Accountability note:** Failing to dry-run the dispersion diagnostic on synthetic null-vs-null draws *before* freezing Amendment 2 was an avoidable self-inflicted design error. Calling abandonment correct does not excuse shipping an unsatisfiable gate.

#### 3. Requirements for a future cycle to revisit Ch2 legitimately

1. **New pre-registered cycle identity and attempt disclosure:** Freeze a new versioned protocol (e.g., v6) documenting both v5 and v5.1 failures, explicitly noting that pilot/holdout dropout structure has been inspected (ideally reserving a fresh holdout or full cross-validation scheme).
2. **Decouple the two strata:** Treat **dedicated** (per-series non-detection arrays) and **pooled** (limit-curve pseudo-series) as separate sub-channels with independent calibration gates, error budgets, and abandon rules, so a pseudo-series flaw cannot sink the cleaner dedicated series.
3. **Replace the pooled null and remove the dedicated clip floor:**
   - For *pooled*: model temporal clustering explicitly (e.g., beta-binomial / overdispersed likelihood, plate-series random effects, or block/plate-correlated resampling preserving era/series correlations) — or exclude pooled pseudo-series if they cannot meet dispersion gates.
   - For *dedicated*: replace the hard `0.005` clip floor with hierarchical/empirical-Bayes shrinkage or exact low-rate binomial/Poisson estimation.
4. **Use sparse-count-valid diagnostics + mandatory null-vs-null dry run:** Replace $z_W = (k_W - \mu_W)/\mu_W$, median $|z_W| \le 0.15$, and the 5–95% trim with **randomized quantile (Dunn–Smyth) residuals**, **zero-inflation checks**, **epoch-level dropout autocorrelation / runs tests**, **overdispersion tests** ($\hat{\phi}$ / negative-binomial likelihood ratio), and **aggregated Pearson $\chi^2$** binned so expected counts $\ge 5$. Pre-register a **null-vs-null sanity check** (must pass $\ge 95\text{–}99\%$ of synthetic pairs) executed *before* the real pilot freezes.
5. **Test at production FAR with sufficient sample size:** Evaluate recovery separately per stratum at the actual production threshold (e.g., $10^{-3}$ or $10^{-4}$), using **real held-out data** (not purely synthetic Bernoulli controls) to expose tail clustering, with $n \ge 200\text{–}500$ injections per gated cell (SE $\le 0.03$) and explicitly documented detection-regime scope (4.0 mag vs. 2.5 mag).
6. **Pre-register clean data populations and narrow diagnostic-bug clauses:** Fix the half-split/eligibility discrepancies flagged in Q4 (explicitly stating whether splits are star- or field-grouped), and define in advance — *only* with independent referee sign-off and *zero* changes to the model, bins, veto, or thresholds — how a mathematically unsatisfiable diagnostic bug is distinguished from a genuine data-vs-null misfit (which must still mandate stopping). Pre-specify the combined Ch1+Ch2 multiple-testing and upper-limits accounting prior to unblinding.

---

### Q4 — Record Consistency Check

*(Five documents are named in the prompt: pre-registration with Amendments 1–2; Ch1 run summary; Ch1 limits document; cross-match document; v5.1 pilot report.)*

#### Inconsistencies, contradictions, and cross-document hazards found

1. **Unreconciled half-split star total (`9,372`) — *Pilot report* vs. *Pre-registration (and §2)*, *Limits doc*, *Run summary*, and *Pilot report itself*.**
   The pilot report's half-split sums to **`4,662 + 4,710 = 9,372` stars**, which matches **no** declared star population anywhere in the record:
   - **`184` fewer** than the catalog total (`9,556`, all documents);
   - **`117` fewer** than Ch1 eligible (`9,489`, pre-reg, limits doc, run summary);
   - **`80` MORE** than Ch2 v5 eligible (`9,292`, pre-reg §2 and pilot report);
   - **`276` MORE** than the pilot report's own Ch2 v5.1 eligible count (`9,096`).
   It is *possible* `9,372` is an undocumented intermediate pool (e.g., stars with $\ge 1$ post-veto informative epoch before an eligibility cut, since $9{,}096 \le 9{,}372 \le 9{,}556$), but that is nowhere stated. The slight split asymmetry (`4,662` vs. `4,710`, diff 48; 49.7% / 50.3%) is also unexplained. **Verification flag (not a proven error):** `4,710` differs by only 1 from the `4,711` non-dedicated/pooled catalog count — completely plausible by coincidence in a random/field split ($\sigma \approx 48$), *but* must be checked in code to confirm the half-split did not accidentally separate dedicated vs. pooled populations.

2. **Population mismatch for $\hat{p}$ fitting — *Amendment 2* (with *Pre-registration deviations D2*) vs. *Pilot report*.**
   Pre-registration D2 splits the full **`9,556`** catalog into `4,845` dedicated + `4,711` pooled, and **Amendment 2** states $\hat{p}$ is fit separately on the **`4,845`** dedicated stars and the pooled stars. The **pilot report**, however, lists **`4,638` dedicated + `4,458` pooled (`9,096`)** as v5.1 eligible and fits $\hat{p}$ on a **`4,662`-star half-split** (half of `9,372`, not half of `9,556` = `4,778` and not half of `9,096` = `4,548`). Although `4,638 ≤ 4,845` and `4,458 ≤ 4,711` are arithmetically valid (eligible vs. catalog), the documents contradict each other on which population enters the $\hat{p}$ fit and leave `9,556` vs. `9,372` vs. `9,096` unreconciled.

3. **Open Indus candidate status contradiction — *Ch1 run summary*, *Limits doc*, and *Cross-match doc* vs. *Indus candidate's standing dossier*.**
   The run summary places the standing open Indus candidate inside **`14 REJECTED_ARTIFACT`** (rejected solely by `CONTRADICTED_MULTI`, which does not check the anomalous nights themselves), and both the limits document and cross-match document carry **`18` unresolved** excluding it. Yet the project record explicitly states its status remains governed as **open** by its own dossier. The project cannot simultaneously count it as rejected (`k = 18`) and open (`k = 19`). *(Minor related disposition ambiguity — not a numerical contradiction: the cross-match doc identifies 1 of the 18 as a catalogued type-L variable while the run summary/limits doc leave dispositions unchanged at `18`; numerically consistent, but "unresolved" must be distinguished from "catalogued variable" in the scope text.)*

4. **Cross-document labeling/definitional hazard on `91` vs. `49` — *Amendment 2 §3 & Pilot report* vs. *Ch1 run summary* (and *Amendment 1*).**
   This is **not** a mathematical contradiction (`49 ≤ 91` if `49` applies the faint-fraction $\ge 0.20$ filter and `91` does not). However, Amendment 2 §3 and the pilot report call `91` *"the run's own count"*, while the run summary reports **`49` raw candidates** (and Stop Rule 3 ran on `49`, not `91`). Without carrying the faint-fraction qualifier on both counts, readers can mistake the two. Worse, Amendment 1's description of `T1 = 12.575` on 10,000 post-gate shuffled controls does not state whether the faint-fraction filter was applied to those controls, creating a potential apples-to-oranges FAR comparison.

#### Groups compared and found consistent

- **Catalog, Ch1 eligibility, and Ch2 v5 eligibility group** across all applicable documents (pre-registration, limits doc, run summary, cross-match doc, pilot report), including valid subset ordering relative to catalog total and v5.1 eligibility.
- **Stratum-partition sum group** (dedicated + pooled catalog counts in pre-registration D2, and dedicated + pooled v5.1 eligible counts in the pilot report; each pair sums cleanly to its stated total, and each v5.1 stratum is a valid subset of its catalog counterpart).
- **Locked-threshold group** across Amendments 1 and 2 (and project context), noting $T_2$ governs only v5 and not v5.1 (where `7.07` is a diagnostic p99, not a locked threshold).
- **Ch1 run-flow and unresolved-count group** within the run summary (raw $\to$ vetoed/dropped $\to$ survivors $\to$ dispositions) and carrying into the limits document and cross-match document (aside from the Indus dossier contradiction flagged above).
- **Limits-document bound group** (`mu_95(0)`, `mu_95(18)`, and derived `f_95` and `Gamma_95` figures across both cells at 45-yr baseline) — all match exact one-sided 95% Poisson/Garwood formulas to printed precision (both $\mu_{95}$ values printed to 5 sig. figs.; trivial rounding-direction note only: `2.9957` rounds down by $3.2 \times 10^{-5}$ and `0.05901%` rounds down to `0.059%`).
- **Pilot-report veto ratio/percentage group** (fraction of informative epochs removed rounds correctly to `4.1%`, and veto threshold equals exactly $5.0\times$ the quoted catalog $\bar{p}$).

#### Figures that cannot be checked for consistency from the facts provided

- **Underlying veto counts and $\bar{p}$** (`p-bar = 0.0660`, `8,835`, `106,034`, `72,737`, `1,755,585`, `6,989`): reported solely in the pilot report with no cross-document source; also unstated which star set (`9,556`, `9,292`, or `9,372`) produced them. In particular, reconciling pre-veto catalog $\bar{p} = 0.0660$ with the post-veto global $\hat{p}$ values (`0.005` clip floor dedicated, `0.0688` pooled; star-weighted mean `0.0363`) cannot be verified without masked-plate dropout rates (would need ~75% mean dropout on the 4.14% removed epochs under equal epoch weights) and/or per-stratum epoch counts (heavier epoch weighting in pooled).
- **Subset identity of `49` inside `91`, and whether the `10,000` $T_1$ controls applied faint fraction $\ge 0.20$.**
- **Per-stratum v5-to-v5.1 attrition** (`207` dedicated and `253` pooled dropped from `9,556` to `9,096`, and `196` fewer eligible than v5's `9,292`), and whether the exact same `67` excluded stars explain `9,489` across the pre-registration, limits doc, and run summary.
- **Assignment rule of the `4,662` / `4,710` half-split** (star-level vs. field-level, and stratum balance).
- **Underlying calibration of `T1 = 12.575` and `T2 = 145.561`**, and the exact **injection count $n$** behind the shallow-cell 1-$\sigma$ Wilson lower bound (`0.063%`, consistent with $n \approx 200\text{–}250$).
- **Whether `mu_95(0)` / `mu_95(18)` appear elsewhere** (limits doc is single-source in the facts given) and **which pipeline steps are included inside `R_net`** (faint-fraction filter, neighbor gate, plate-affected-night removal, and automated triage).
