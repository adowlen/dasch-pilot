# Known-Mira control: rules set before any light curve is fetched

By Claude, 2026-12-23. Part of the Program B field-choice review.

**Why:** seven fields gave no confirmed long-period variable, and no known one was recovered either. So we don't know if Program B could find one. Miras are the easiest case: large, regular, slow changes.

**Question:** using DASCH alone, can we (1) recover a known Mira's period, and (2) see a known period change? The paper below says DASCH alone is too sparse for period work. DR7 has more plates, so this tests it.

**Stars and published periods (days)**
- Known large changes, Table 1 of Merchan-Benitez et al. 2023 (doi 10.1051/0004-6361/202245593): R Aql 280.7, R Hya 388.0, W Dra 279.3, Z Tau 458.5, T Lyn 409.0, T UMi 317.3, LX Cyg 477.0, R Cen 571.5, BH Cru 528.7.
- Wandering periods, same table: S Ori 409.2, T Cep 390.2, T Hya 285.7, S Her 305.5, U CMi 411.6, TY Cyg 357.0.
- Others: R Leo 312.2 (VSX, already in this repo), U Cnc 304 (DASCH paper, arXiv:0811.2005).

**Data:** usable detections (same cuts as Program A) of every catalog entry within 15 arcsec, merged by plate. Wrong-date plates are left out. If no entry varies, the position I used is checked against VSX.

**Test 1, period.** Lomb-Scargle, 100 to 1000 days, one harmonic. Recovered = within 10% of the published value (changing stars don't have one true period). Pass: at least 80% of stars with 200 or more detections.

**Test 2, change.** Period in 25-year windows stepped by 5 years, at least 40 detections each, searched within 30% of the full-run period. Change = weighted straight-line slope, d ln P/dt, with errors from the scatter of window periods around it, allowing for overlap.
- Expected signs (Templeton et al. 2005, doi 10.1086/431740): R Aql down, Z Tau down, R Hya down, R Cen down; W Dra up, LX Cyg up, BH Cru up. T UMi began changing about 1979, so little is expected. T Lyn down (2023 paper).
- Pass: the right sign for at least 6 of the 8 with a clear expectation (T UMi excluded), counting only stars with four or more windows, and a larger |slope| than the median of the wandering and other stars.

Whatever comes out gets reported. This is a control, not a search: nothing here can be a candidate.
