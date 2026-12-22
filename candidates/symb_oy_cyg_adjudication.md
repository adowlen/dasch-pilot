# Adjudication: OY Cyg 1945.8-1949.9 elevated state

Candidate: OY Cyg (NODSV tier: suspected). Claim: sustained bright state 1945.82-1949.88, 76 points, series ir/j/mc, 44 nights, plateau ~11.7-12.2 vs median 15.35 (max single point +5.92).
Helium critique: **CRITIQUE BLOCKED** - the free-tier Gemini service returned UNAVAILABLE, then HTTP 429 (daily free-tier request quota, limit 20 for gemini-helium) across repeated attempts on 2026-12-21/22. Per the pipeline rule the candidate is held, not killed and not cleared; the critique should be re-run when quota resets.
Adjudication below is Davey's own layer-2 analysis, written without the critic.

## Evidence for reality

- The group is not a spike family: ~70 points sit at a consistent 11.7-12.4 level for over three years (1946.67-1949.88), across three plate series (ir, j, mc) and 44 nights, with mostly benign AFLAGS. Plate artifacts do not usually hold a level for three years across three series.
- Position test (run 2026-12-22): the bright-group points' centroid sits 0.71 arcsec from the faint points' centroid. No two-star position split; the bright measurements are at the same position as the faint ones.
- Comparison stars on the deviant plates behave normally (deviations -0.42 to +0.40 mag, no systematic brightening), ruling out a plate-level zero-point shift on those plates.
- An earlier pair (1943.70-71, mc series, ~11.9) hints the state may have begun in 1943.

## Evidence against / open problems

- Identity is historically tangled. Baade's variable, Hoffleit's star (IBVS 1063), and Nassau & van Albada's star 23-30 are three different stars that have carried the OY Cyg identification (VSNET 1323/1336; Samus & Manek 1998). The DASCH source matches the VSX/GCVS position (19 54 43.90 +39 17 57.9) at 0.62 arcsec, so any claim must name this star explicitly and note the tangle.
- The star is extremely red (APASS B-V = 2.87). A B-band plateau at ~11.9 implies V ~9 for years in the 1940s, which sits oddly with the complete absence of any literature notice; no outburst of OY Cyg is recorded anywhere we could reach (NODSV: suspected tier, no outburst flag; VSX: ZAND, range 14.8-16.2 p, no outburst year).
- The builder's cutout stats are ambiguous: the control plate's central excess (1066 ADU) exceeds the ir 9001 bright plate's (573 ADU), while j 3149 (the +5.92 point, artifact signature YES) shows the largest excess (2154). The center-based cutout statistic does not cleanly corroborate the bright readings; three group points carry the LARGE_DRAD+BAD_PLATE_QUALITY signature and should be discarded (the plateau survives without them).
- NODSV lists the star as only "suspected" symbiotic; the classification itself is not secure.

## Ruling

**Status update 2026-12-22 (nightly screen): critique retried twice, still BLOCKED.** First retry at 23:58 MST hit the same free-tier daily quota (HTTP 429, limit 20 for gemini-helium). Second retry at 01:02 MST, after the quota reset, reached the service but both attempts returned HTTP 503 UNAVAILABLE (Helium high demand). No critique text was produced either time (the on-disk .gemini-response.json holds only the error payloads). The candidate remains held, neither killed nor cleared; the critique is still owed and is first in the queue for the next run.

**UNRESOLVED - the single most interesting candidate of the run.** The plateau is positionally coherent, multi-series, multi-year, and not explained by plate zero-points or a position split. The identity tangle and the missing literature echo keep it from being called a discovery. Next steps, in order: (1) re-run the Helium critique when the free quota resets; (2) visual inspection of a handful of plateau-plate cutouts against the control with proper aperture photometry (the T139508061 method, not the builder's center statistic); (3) a dedicated literature pass on the three historical OY Cyg identifications to establish which star DASCH measured and whether its 1940s state was ever remarked.
