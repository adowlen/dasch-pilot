# Adjudication: cyg 181 (N03311001107) - candidate new LPV

Date: 2026-12-22. Critique: `lpv_cyg_181_new_lpv_dossier.critique.md`
(Gemini Helium, xhigh; model_version verified gemini-helium, finish STOP;
verdict recommendation KILL). Critique landed on the campaign's second
attempt round after two HTTP 503 blocks.

## Ruling: **KILLED**

The flagship candidate from the Dec 21 LPV slice is closed. It was the
strongest of the 18 (period reproduced on deep plates only, FAP 1.5e-03,
signal essentially unchanged by series demeaning), and it still does not
survive contact with the plate-quality flags and the consecutive-night
record.

## Claim-by-claim

1. **Finalist cut (bits 8/24) destroys the claim** (117 -> 46 points;
   period 112.9 -> 646.7 d; FAP 1.53e-03 -> 0.0635; amplitude 1.53 ->
   0.48 mag). **Substantiated** - the campaign's own section-10 numbers.
2. **All 10 extreme survivors carry BAD_PLATE_QUALITY.**
   **Substantiated** - verified directly from the light curve: 10/10.
3. **Physically impossible consecutive-night swings**: j 4558 = 13.33
   (1953-10-02), j 4571 = 14.93 (1953-10-03), j 4583 = 13.53 (1953-10-04);
   j 4489 = 14.58 -> j 4517 = 17.05 in ~2 days. **Substantiated** - read
   directly from the light curve (t = 1953.751/754/756 and 1953.688/694);
   all five plates carry bit 8. A 112.9 d LPV cannot move 1.4-2.5 mag in
   1-2 days; these are the same 1953 j-series bad-plate family that killed
   cyg 1479 and cyg 30.
4. **Depth censoring**: Spearman(mag, lim) = 0.75; shallow median 14.25 vs
   deep 14.78; 95.6% of plate visits are non-detections. **Substantiated** -
   campaign's own upgrade numbers. The critique's caveat is also correct:
   a real large-amplitude variable would produce some of this correlation
   by censoring alone, so this claim is supporting, not decisive.
5. **Blend arithmetic**: target (15.13) + brighter neighbor cyg 172
   (15.03) at 12.8" blend to 14.33 mag, matching the i-series and
   shallow-plate medians. **Substantiated** as arithmetic and as a
   mechanism consistent with the depth split; not independently decisive.
6. **Look-elsewhere**: baseline FAP 1.53e-03 corrects to ~0.87-0.99 family
   values after the finalist cut across the slice's trial counts.
   **Substantiated** as arithmetic on the slice's own counts.
7. **Deep-only reproduction (112.9 d, FAP 4.1e-03) does not rescue the
   claim**: the deep subset was never freed of bits 8/24 or BLEND points,
   and the plates carrying the extremes are in it. **Substantiated** as
   far as the counts go; supersedes the campaign's interim "unresolved"
   classification.
8. **Unverifiable items**: the ZTF J202006.31+395841.9 harmonic speculation
   (critique itself flags it as likely coincidental); the sub-80 d variable
   alternative (the screen's period floor makes it untestable here, and it
   would not rescue the 112.9 d LPV claim in any case); modern-survey
   variability checks (routes unavailable). None affects the ruling.

## Disposition

cyg 181 / N03311001107 is closed as a candidate new LPV. With cyg 181 dead,
no Cygnus LPV candidate from the Dec 21 slice survives: 13 killed on the
campaign's own data checks, cyg 30 and cyg 1479 killed with Helium
concurrence, cyg 181 killed with Helium concurrence. (cyg 492 and cyg 167
remain critique-blocked at the time of writing; see the queue file.)
The 1953 j-series plate family is the field's dominant false-positive
engine; future Cygnus work must exclude or down-weight it by construction.
