# Adjudication: lpv_cyg_2137_period_changer_dossier.md

Critique: Gemini Helium (xhigh), 2026-12-21. Verdict recommendation: **KILL**.
Adjudicator: Davey (screen author), 2026-12-21. Method: load-bearing claims
checked against the dossier text and the saved survivor arrays
(`runs/2026-12-21-lpv-slice/candidates/cyg_src_2137.npz`).

## Ruling: critique SUBSTANTIATED. The period-change claim is withdrawn.

## Findings checked

1. **The changer statistic is invalidated by the screen's own robustness
   test (decisive).** Series demeaning moves era 1 from 1422.3 d to
   700.5 d (a 721.8 d shift = 16.3x the quoted +/- 44.4 d formal error)
   and the full-curve period from 176.7 d to 131.3 d (25.2x the quoted
   +/- 1.8 d). Numbers verified against the dossier's section 4 and the
   run's series-check output. Formal HWHM errors that exclude the
   dominant systematic cannot support a "29.0 sigma" claim. Conceded in
   full; the statistic is retired (run report).
2. **Physically impossible intranight swing (decisive).** Verified from
   the survivor arrays: j 4500 gives 14.04 mag at 1953.691 and j 4520
   gives 17.38 mag at 1953.694, a 3.34 mag drop in about a day (the
   critique's 3.44 uses j 4521 at 17.48 the same night). No LPV changes
   by 3.3 mag in a day. Seven of the ten extreme points sit in one
   52-day window of Aug-Oct 1953 and swing 13.73-17.48 mag; whatever
   those plates are recording (emulsion/quality failure on a very red
   star, or a genuinely rapid non-LPV variable), it is not a 131-1422 d
   pulsation.
3. **Flag enrichment.** All 10 extreme plates carry
   BAD_PLATE_QUALITY+UNCERTAIN_CATALOG_MAG (Fisher one-sided p = 0.0065
   vs the normal-point plates). Verified in the dossier tables. The
   standard AFLAGS cut set does not reject BAD_PLATE_QUALITY (bit 8);
   that was a deliberate project-wide choice inherited from the field
   screen, and this case is now the standing argument for testing an
   extended cut set (run report, screen upgrades).
4. **Excess scatter is 1.09x.** This source entered the period search
   only through the Stetson-J route added mid-run; its scatter is at the
   field's (inflated) noise floor. The critique's noise-model objection
   (field floor 0.41 mag vs comparison stars at 0.11 mag) is a fair hit
   on the Cygnus field's reference population and is carried into the
   run report as a field-level caveat.
5. **Near-annual alias pattern.** 176.7 d, 700.5 d, and 1422.3 d sit at
   0.97x, 0.96x, and 0.97x of 0.5, 2, and 4 years; era 1 flips between
   the 4-yr and 2-yr aliases under demeaning (ratio 2.03). Consistent
   with alias switching on a seasonal window, not secular evolution.

## Critique claims answered or corrected

- "7 survivors missing from the per-series list": same design point as
  the 1714 adjudication - series with fewer than 5 points (7 points
  here) are left undemeaned by the series check. Documentation gap in
  the dossier, conceded; not a hidden exclusion.
- The critique's alternative (a rapid non-LPV variable: EB/CV/YSO) is
  explicitly untested by this screen because the period grid starts at
  80 d. Correct, and recorded as a scope limit: this census cannot
  classify sources whose true periods are under 80 d, and the 1953
  behavior of this source is precisely the signature that the grid is
  blind to.

## Residual status of the source

N03330001153 is **not a period changer** and not established as an LPV.
It is a source with large, partly plate-correlated scatter in the
Cygnus field whose 1953 plates demand an explanation this screen cannot
give (defective red-star photometry vs a genuine rapid variable). Status:
**unresolved, no claim**. If followed up, the first step is a 0.05-80 d
period search plus modern survey photometry (ZTF/ASAS-SN), neither of
which was available to this run.
