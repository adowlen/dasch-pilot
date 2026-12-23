# Adjudication: cyg 167 (N0331100524) - candidate new LPV

Date: 2026-12-22. Critique: `lpv_cyg_167_new_lpv_dossier.critique.md`
(Gemini Helium, xhigh; model_version verified gemini-helium, finish STOP;
verdict recommendation KILL). The critique landed on the first attempt
of the 2026-12-22 evening retry, after the 2026-12-22 daytime blocks
(HTTP 503 x2 rounds, then the free-tier daily 429 quota).

## Ruling: **KILLED**

cyg 167 was the last open Cygnus candidate and the one apparent
exception to the campaign pattern: its period reproduced on deep
plates only (311.4 d, FAP 3.3e-05) even though the finalist rule
failed. The critique shows why the deep-only reproduction does not
rescue it - the deep subset was never freed of the bad plates, and the
faint extremes that drive it are exactly the plates the finalist rule
exists to exclude. The candidate also fails the project's governing
gate on its own numbers: the finalist rule is not optional, and this
source does not pass it.

## Claim-by-claim

1. **Finalist cut (bits 8/24) destroys the claim** (196 -> 67 points;
   period 311.2 -> 228.6 d, shift 26.5%; FAP 3.09e-04 -> 1.18e-02;
   amplitude 0.95 -> 0.37 mag). **Substantiated** - the campaign's own
   section-10 numbers. The critique's Sidak correction of the post-cut
   FAP across the slice's 47 period-searched candidates (0.428) is
   correct arithmetic on the dossier's own counts; even the un-cut
   baseline FAP corrects to 1.44e-02 at N=47, so the baseline was
   never family-significant either.
2. **Physically impossible same-night swings in the 1953 j-series**:
   j 4418 = 13.06 vs j 4419 = 15.78 on 1953-08-13 (2.72 mag, same
   night); j 4487 = 15.85 vs j 4489 = 13.92 on 1953-09-09 (1.93 mag);
   j 4515 = 13.01 vs j 4519 = 15.89 on 1953-09-11 (2.88 mag); 15.89 to
   12.85 in 21 days (3.04 mag). **Substantiated** - read directly from
   the dossier's section-5 tables. A 311 d, 0.95 mag LPV moves at most
   ~0.01 mag/day; these jumps are 200-300x that bound, and every plate
   involved carries BAD_PLATE_QUALITY. This is the same 1953 j-series
   bad-plate family that killed cyg 181, cyg 1479, and cyg 30. If the
   jumps were real, the source would not be an LPV at all; either way
   the claim as stated is dead.
3. **9 of 10 extreme survivors carry BAD_PLATE_QUALITY** (the tenth,
   md 29681, carries SXT_BLEND). **Substantiated** - section 5.
4. **The deep-only reproduction does not isolate a clean subset.**
   **Substantiated**, and this is the decisive point against the
   campaign's interim "unresolved" reading. Every faint extreme
   (15.78-15.89: j 4419, j 4454, j 4487, j 4519, mc 34672) sits on a
   plate deep enough to reach mag ~15.9, so restricting to deep
   plates (limiting_mag_local >= 15.5) necessarily retains them, and
   all five carry BAD_PLATE_QUALITY. The deep-only LS therefore
   concentrates the bad-plate outliers rather than excluding them,
   which also explains the amplitude inflating 0.95 -> 1.58 mag. The
   test that could have rescued the candidate - deep plates AND
   bits 8/24 removed, jointly - was never run, and the bits-8/24 cut
   on its own already collapses the signal (claim 1), so there is no
   clean subset on record in which 311 d survives.
5. **Depth censoring**: Spearman(mag, lim) = 0.66 (p = 1.1e-25);
   shallow median 13.66 vs deep 14.17; 93.2% of rows are
   non-detections. **Substantiated** - the campaign's own upgrade
   numbers. As with cyg 181, a real large-amplitude variable would
   produce some of this by censoring alone; supporting, not decisive.
6. **Blending**: 147 of 196 survivors (75.0%) carry BLEND and
   NEIGHBORS bflags, 0 corrected for blend; brighter refcat neighbor
   N0331100529 (stdmag 13.91) at 15.4 arcsec, just outside the 15
   arcsec separation cut; 18 Gaia DR3 sources within 30 arcsec.
   **Substantiated** as counts (sections 5 and 10). The critique's
   blend arithmetic (target + N0331100529 -> 13.36 mag, matching the
   shallow-plate median) is correct as arithmetic and consistent with
   the depth split; supporting, not independently decisive.
7. **Comparison stars misbehave on the extreme plates**: deviations
   to -0.44 mag (comp 1, -3.6 sigma) and -0.55/-0.50 mag (comp 2,
   -3.9/-3.5 sigma), with RMS blowups of 1.7-2.3x their own robust
   sigmas. **Substantiated** from the section-7 deviation lists; the
   critique's chi-square arithmetic checks out. The deviations are
   not keyed to plate IDs in the dossier, so which specific extreme
   plates they land on is unverifiable from the dossier alone - a
   real dossier gap, recorded, but it cannot cut in the candidate's
   favor: at minimum the extreme plates are not certified clean.
8. **Series offsets and period instability**: per-series medians span
   1.44 mag (i 13.69 to ir 15.13), 1.5x the claimed amplitude;
   demeaning moves the period to 80.8 d at the search floor; neither
   era recovers 311.2 d (era 1 801.7 d, era 2 89.3 d).
   **Substantiated** - section 4. The critique is also right that the
   dossier's "series-explained verdict: False" is a defect in the
   verdict rule (it asks whether any peak survives demeaning, not
   whether the claimed period does); recorded as a pipeline note for
   future screens, it does not affect this ruling.
9. **Cutout weakness**: j 4519's central 11x11 median (3834.0) sits
   below its border median (3930.0), unlike j 4557. **Substantiated**
   as the dossier's own numbers; the faint-end cutout does not show
   the central concentration expected of a real stellar image.
10. **Unverifiable items**: the red-emulsion question (all 18
    tabulated plates have logbook class "--", so the guard never
    engaged); modern-survey checks (ZTF/ASAS-SN/ATLAS routes not
    available); the sub-80 d variable alternative (below the screen's
    period floor, and it would not rescue the 311 d LPV claim in any
    case). None affects the ruling.

## Disposition

cyg 167 / N0331100524 is closed as a candidate new LPV. With this
ruling the Cygnus LPV list from the Dec 21 slice is fully closed:
18 of 18 dead - 5 killed with Helium concurrence (cyg 181, 492, 30,
1479, 167) and 13 killed on the campaign's own data checks. The
recurring engines are the 1953 j-series bad plates, depth censoring
on red/threshold sources, and uncorrected blending in a crowded
plane field. The Program B lesson stands and is now the screen-time
rule for new fields: apply the finalist cut (AFLAGS bits 8/24, with
the deep-plate reproduction computed on the jointly clean subset)
before any dossier is built.
