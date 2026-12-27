# DASCH v5 Channel 1: 95% CL upper limits (2026-12-26)

Eligible stars N_elig,1 = 9489. Zero confirmed novel fades. Clean-null Poisson bound mu_95(0) = 2.9957.
Unresolved survivors (AMBIGUOUS_HOLD + ESCALATE_TO_ALEX) = 18; hold-inclusive Garwood bound mu_95(18) = 26.692 is tabulated alongside.

f_95 = mu_95 / (N_elig x R_net); Gamma_95 = f_95 / (50 - W) per star per year. Conservative columns use the 1-sigma Wilson lower bound of R_net (n_inj = 200/cell). Cells with R_net < 0.10 are UNCONSTRAINED.

Headline cells (nominal R_net):
- 1.0 mag, 5 yr, 100% duty: R_net = 0.935; f_95 < 0.034% (Gamma_95 < 7.503e-06 star^-1 yr^-1); conservative f_95 < 0.034%.
  Hold-inclusive: f_95 < 0.301% (Gamma_95 < 6.685e-05).
- 0.4 mag, 5 yr, 25% duty: R_net = 0.535; f_95 < 0.059% (Gamma_95 < 1.311e-05 star^-1 yr^-1); conservative f_95 < 0.063%.
  Hold-inclusive: f_95 < 0.526% (Gamma_95 < 1.168e-04).

Statement (Branch A, Channel 1 only; Channel 2 deferred to v5.1, no limit claimed): across 9489 eligible off-plane DASCH DR7 stars (1900-1950), Channel 1 found zero confirmed novel shallow/intermittent fades at FAR <= 1e-3, placing a 95% CL upper limit of f_95 < 0.034% for reference events of depth 1.0 mag, duration 5 yr, 100% duty cycle (R_net = 0.935). Full per-cell table: limits_ch1.csv.

## Correction note (2026-12-26, Davey under da-1, per the Helium audit: helium_audit.md Q1/Q4)

**Indus counting.** The hold-inclusive bound above uses k = 18
unresolved (mu_95(18) = 26.692). That count treats the standing
Indus candidate (ind_src_0100, APASS_J220044.7-542312) as resolved:
the screen's CONTRADICTED_MULTI label marked it REJECTED_ARTIFACT,
but that label does not verify normal brightness on the anomalous
nights themselves, and the candidate's own dossier governs it as
an open candidate on its own track. The two cannot both stand.
Consistent accounting: the screen's own unresolved set is 18;
counting the still-open Indus candidate gives k = 19.

**Corrected hold-inclusive bounds (k = 19).** Garwood bound
computed exactly: mu_95(19) = (1/2) chi2_{40, 0.95} = 27.879
(chi2_{40, 0.95} = 55.7585). With f_95 = mu / (N_elig x R_net),
N_elig = 9,489, and Gamma_95 = f_95 / (50 - W), W = 5 (the same
exposure convention as the tables above):

- 1.0 mag, 5 yr, 100% duty (R_net = 0.935, N_eff = 8,872.2):
  f_95 < 0.314%; Gamma_95 < 6.983e-05 star^-1 yr^-1.
  (k = 18 values above: 0.301%; 6.685e-05.) This lands on the
  audit's expected ~0.314% for this cell.
- 0.4 mag, 5 yr, 25% duty (R_net = 0.535, N_eff = 5,076.6):
  f_95 < 0.549%; Gamma_95 < 1.220e-04 star^-1 yr^-1.
  (k = 18 values above: 0.526%; 1.168e-04.)

limits_ch1.csv is not regenerated: its hold-inclusive columns
remain the k = 18 values, and this note is their companion
correction. The clean-null (k = 0) figures are unchanged.

**R_net scope (limitation, previously unstated).** R_net was
measured through preprocessing, Channel 1 scoring, and the
neighbor gate only (src/v5_calibrate.py). The f >= 0.20
candidacy cut and the Stage 5.1 automated triage (cross-series
labels, RUWE/blend flags, dispositions) were not in the
injection-recovery loop, so all bounds in this document assume
those stages reject zero true fades.
