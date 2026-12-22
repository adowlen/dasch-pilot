# Adjudication: lpv_cyg_1714_period_changer_dossier.md

Critique: Gemini Helium (xhigh), 2026-12-21. Verdict recommendation: **KILL**.
Adjudicator: Davey (screen author), 2026-12-21. Method: every load-bearing
critique claim was checked against the dossier text and the saved survivor
arrays (`runs/2026-12-21-lpv-slice/candidates/cyg_src_1714.npz`).

## Ruling: critique SUBSTANTIATED. The period-change claim is withdrawn.

## Findings checked

1. **Same-night photometric contradiction (decisive).** Verified directly
   from the survivor arrays: on 1953-09-11, plate j 4514 gives 15.41 mag
   and plate j 4519 gives 12.76 mag, a 2.65 mag disagreement on one night,
   larger than the claimed 2.32 mag folded amplitude. The previous night
   is also inconsistent (j 4499: 14.46; j 4500: 15.31). The extreme points
   that build the folded amplitude are not reliable photometry.
2. **Brightest point has no image.** The dossier's own cutout summary for
   the brightest survivor (i 51341, 10.85 mag) gives central 11x11 median
   2558.0 ADU vs border median 2565.0 ADU: no central concentration. A
   genuine 10.85 mag star cannot look like that. Verified in the dossier.
3. **Era-2 period is a boundary artifact candidate.** Era 2's 80.2 d sits
   0.2 d above the 80 d floor of the search grid (a grid choice made by
   this screen, now recorded as a design flaw for LPV work: the floor
   must extend below the shortest plausible LPV period and below
   harmonics of known neighbors). The VSX neighbor ZTF J201917.52+395127.6
   (SR, 39.35 d, 40 arcsec away) has 2P = 78.7 d, just under the floor.
4. **Look-elsewhere.** Demeaned era-2 FAP 0.025 across 36 period-searched
   candidates gives a global FAP of 1 - 0.975^36 = 0.598. Arithmetic
   verified. The changer claim's era-2 leg is not significant after the
   trials factor the dossier itself reports.
5. **Formal-sigma objection.** The "21 sigma" is a peak-separation ratio,
   not a detection significance, and the HWHM period errors exclude the
   dominant systematics (series demeaning alone moves era 2 by 0.5 d,
   1.7x the quoted error). Substantiated; this screen's changer statistic
   is retired in its current form (see the run report).
6. **Phase-smearing argument.** A smooth -0.30 d/yr drift is inconsistent
   with the strong single-period full-baseline peak. Correct as stated
   against a smooth secular drift; an abrupt SR mode switch would evade
   it, but mode switching is the mundane explanation, not the claim.

## Critique claims answered or corrected

- "9 survivors missing from the per-series list": by design, series with
  fewer than 5 surviving points (9 points here) are left undemeaned, not
  demeaned with small-n medians. The dossier should have said so; the
  omission is a documentation gap, not a hidden manipulation.
- LARGE_DRAD gloss ("large radial distance from plate center"): correct
  in substance; the flag marks large plate-centric distance, which
  degrades photometry. It is not a centroid-offset flag.

## Residual status of the source

N033300071466 may still be a genuine semiregular variable (the ~91 d
region signal survives series demeaning at FAP 1.8e-3 before trials
correction, and 91.1 d is uncomfortably close to the 365.25/4 = 91.31 d
seasonal harmonic). Status: **not a period changer; possible SR variable,
period unverified; novelty unverified** (VSX-only cross-match, nearest
catalogued variable 40 arcsec away). No discovery claim of any kind.
