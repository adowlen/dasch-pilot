# Adjudication: AS 281 1950.3-1954.4 elevated state

Candidate: AS 281 (NODSV tier: confirmed; no outburst flag in NODSV; VSX ZAND, period 533 d). Claim: bright plateau 1950.32-1954.42, 73 points, series mf/b, 28 nights, ~12.0-12.4 vs median 14.56 (max +3.81).
Helium critique: **CRITIQUE BLOCKED** - free-tier Gemini quota (HTTP 429, daily limit 20 for gemini-helium) after repeated UNAVAILABLE responses, 2026-12-21/22. Held, not cleared; re-run when quota resets.
Adjudication below is Davey's own layer-2 analysis.

## Evidence for reality

- Four-year plateau at a consistent level across two series (mf 1950-53, b 1953), 73 points, 28 nights. The light curve's surviving detections end at 1954.42, the plateau's end, consistent with a state change persisting to the end of useful coverage.
- Position test (2026-12-22): bright-group centroid within 0.69 arcsec of the faint points' centroid. No position split.

## Evidence against

- The field is one of the most crowded in the screen (bulge; 23,862 refcat sources) and the nearest APASS neighbor sits 7.2 arcsec away, inside the DASCH blending zone.
- The second comparison star (S301232146369, stdmag 14.80) reads systematically BRIGHT on the candidate's deviant plates, deviations -0.79 to -2.22 mag across 20 points. Other stars should not brighten in step with the candidate; this points to an era/series photometric problem for faint stars in this field (mf-series crowding systematics), not a unique event on AS 281. The first comparison star is mixed (-0.55 to +0.27), so the evidence is not one-sided, but a clean candidate needs its comparisons quiet, and these are not.
- Cutout central excesses are again ambiguous (1286 and 1110 on bright plates vs 937 on the control) - weaker than a real +2.5 mag brightening should produce.

## Ruling

**WEAKENED, leaning artifact.** The comparison-star brightening on the same plates is the kind of evidence that killed the field screen's eruption flags, and it is present here. AS 281 stays on the candidate list only because the plateau is long, two-series, and positionally coherent; it should not be carried forward unless (1) the Helium critique runs, and (2) a fuller comparison-star set (the builder used only two) shows the brightening is unique to AS 281 on those plates.

## Update 2026-12-22 (nightly screen): Helium critique obtained - candidate KILLED

The blocked critique was retried on the 2026-12-22 nightly run. After the free-tier daily quota reset, the call completed: model_version `gemini-helium` verified in the response, ~61,700 thinking tokens. Caveat: finish_reason is CONTINUATION and the saved critique text ends mid-sentence in Statistical Objection 4; the template's later sections (dossier audit, missing evidence, conditions) were not delivered. The verdict recommendation and Objections 1-4 are complete and were adjudicated; the kill below rests on the verified findings, not on the recommendation line.

Critique verdict recommendation: **KILL** - a magnitude- and/or color-dependent photometric systematic on the 1950-1954 mf/b plates, compounded by the unchecked 7.2-arcsec neighbor.

Findings checked against the dossier and the data:

- **Substantiated (decisive): the magnitude-matched comparison star brightens in step.** The critique recomputed S301232146369's deviations on the candidate's deviant plates from the dossier's own Section 8 list: 10 of 10 negative, mean -1.221 mag, median -1.075, SD 0.446, t = -8.65, sign-test p = 0.00195. Davey re-verified the arithmetic from the dossier text (mean -1.221, median -1.075, SD 0.446 - exact). The brighter comparison S30123211053 shifts mean -0.204 mag (also verified), giving the critique's magnitude-ordered sequence (13.80 -> -0.20; 14.80 -> -1.22; 14.96 -> -2.46), the signature of a magnitude-dependent calibration failure on those plates. This is the same evidence Davey's layer-2 analysis flagged; the critique quantifies it past any reasonable doubt.
- **Substantiated: the headline +3.81 mag is a single plate.** mf 40267 (1952-08-27, 10.75 +/- 0.349) alone carries the peak; the plateau median is 12.10, i.e. +2.46 mag over the 14.562 baseline. Verified in the dossier table.
- **Substantiated: "28 nights" is a bin count, not a night count.** The dossier's deviant-points table lists 73 points on 40 unique calendar dates (verified by extraction); the builder's "nights" are 0.01-yr bins. A reporting defect in the dossier, recorded here; it does not change the plateau's existence, only its stated sampling.
- **Substantiated as an open hazard, not decided: the 7.2-arcsec neighbor** S301232146967 was never itself checked (no magnitude, color, or light curve in the dossier), and the dossier's red-emulsion defense does not hold as stated (b contributes 7 of 73 points over 22 days; no emulsion/logbook codes are reported for any plate). Both are real dossier gaps; neither is needed for the kill.
- **Noted, unverified:** the critique's phase argument eliminating the 533-d VSX period as the plateau's sole cause was not independently recomputed; it is not load-bearing for the outcome.

**Final ruling: KILLED - artifact (plate-era photometric systematic), substantiated.** AS 281 is closed and comes off the pending list. The 1950-1954 plateau is what the mf/b plates of that era do to faint red stars in this crowded field, not an eruption of AS 281.
