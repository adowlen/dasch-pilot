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
