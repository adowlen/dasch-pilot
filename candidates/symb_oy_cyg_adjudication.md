# Adjudication: OY Cyg 1945.8-1949.9 elevated state

Candidate: OY Cyg (NODSV tier: suspected). Claim: sustained bright state 1945.82-1949.88, 76 points, series ir/j/mc, 44 nights, plateau ~11.7-12.2 vs median 15.35 (max single point +5.92).
Helium critique: **CRITIQUE BLOCKED** - the free-tier Gemini service returned UNAVAILABLE, then HTTP 429 (daily free-tier request quota, limit 20 for gemini-helium) across repeated attempts on 2026-12-21/22. Per the pipeline rule the candidate is held, not killed and not cleared; the critique should be re-run when quota resets.
Adjudication below is Davey's own layer-2 analysis, written without the critic.
**Superseded 2026-12-22 (daytime): the critique was obtained and the candidate is KILLED - see the update at the end of this file.**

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

## Update 2026-12-22 (daytime screen): critique obtained; candidate KILLED

The Helium critique finally ran (2026-12-22 daytime session, via
`code/critique_candidate.py`): model_version `gemini-helium` verified,
~62,970 thinking tokens. Caveat, same as AS 281: finish_reason
CONTINUATION and the saved text ends mid-sentence in Statistical
Objection 4; the template's later sections (full dossier audit,
missing evidence, conditions) were not delivered. Verdict
recommendation: KILL. Davey adjudicated each delivered claim against
the light-curve table (session ECSV + the screen's survivor array,
364 points):

1. **Headline +5.92 mag rests on the single flagged plate j 3149 -
   SUBSTANTIATED.** Arithmetic verified: 15.353 - 9.43 = 5.92.
   j 3149's AFLAGS 277348480 decodes (1-based) to bits 8
   (BAD_PLATE_QUALITY), 20 (UNCERTAIN_CATALOG_MAG), 24 (LARGE_DRAD),
   29 - the dossier's own artifact-signature column already said YES.
   Removing it leaves j 2396 (+4.21) as the peak, itself a single
   point inside the shallow-plate bright family (below).
2. **Bandpass / red-emulsion mundane explanation - SUBSTANTIATED in
   substance, and sharpened by Davey's own check.** The critique
   argued a non-blue emulsion offset on a color = 2.87 star explains
   all four groups at once, and that the dossier's Section 9
   dismissal ("multi-series corroboration rules it out") is
   logically invalid. Both points stand. The data check below shows
   the operative discriminator is per-plate, not per-series, which
   is stronger than the critique's version: the same series, on the
   same night, reads the star at both levels, split by plate family.
   The critique's specific V/R estimates (V ~ 13.16 from assumed
   passbands) are plausible but unverified arithmetic; the
   plate-depth test supersedes them and they are not relied on.
3. **Same-night contradiction (mc 34810 vs ir 9001) - SUBSTANTIATED
   as a fact.** Both points are dated 1946-09-01 (decimal year
   1946.666): ir 9001 reads 11.43, mc 34810 reads 15.55. The
   resolution is plate family, not a dating or calibration error in
   the control: mc 34810 is a deep plate, ir 9001 a shallow one
   (below). The critique's alternative branch (control
   miscalibrated, which would void Section 7) is not needed.
4. **Shared AFLAGS 524416 across all flagged points - arithmetic
   SUBSTANTIATED, implication REFUTED.** Every flagged AFLAGS value
   does contain 1-based bits 8 + 20 (524416 itself; 268959872,
   8913024, 277348480, 1572992 add bits 29/24/21). But bit 8
   (BAD_PLATE_QUALITY) and bit 20 (UNCERTAIN_CATALOG_MAG) are not
   in the standard rejection mask (verified convention,
   critique-stage.md), and the same flag family appears on this
   source's faint points too. The flags are generic to this field's
   plates, not a property of the bright points.
5. **Dossier audit gaps - SUBSTANTIATED.** The dossier reports no
   comparison-star colors and no emulsion/logbook metadata (the
   logbook class is masked in the light-curve table, a known
   environment limitation), so the dossier as written could not
   exclude the band explanation. That is a dossier defect, recorded
   here; it is part of why the candidate survived to critique.

**Davey's decisive check (plate depth vs measured level).** Across
all 364 surviving detections, measured magnitude is a step function
of the plate's limiting magnitude: plates with
limiting_mag_local < 15.5 read the star at median 11.94-12.18
(n = 115); plates with limiting_mag_local >= 15.5 read it at
median 15.37-15.61 (n = 249). Spearman(mag, limiting mag) = 0.79.
No point on a plate deeper than 15.5 reads brighter than 14.71;
no point on a plate shallower than 14.5 reads fainter than 13.62.
The split is interleaved in time and within series: on 1947-07-15,
j 1591 (deep plate, limit 16.29) reads 15.19 while j 1592 and
j 1593 (shallow, limits 13.34/14.33) read 11.85/11.81, with nearly
identical instrumental mag_iso (-12.16 vs -12.18) - the images
record similar flux and the calibrations diverge by 3.3 mag.
Every bright point in the 83-year curve, in every era and every
series (ir, j, mc, dnr, dny, dnb), sits on a shallow plate; the
1945.82-1949.88 "plateau" is simply the era when shallow and deep
plates were interleaved most densely (290 of 364 survivors fall in
1944-1950), and outside the window the sparse coverage never
assembled a flaggable group - except the 1943 mc pair and the
Damon points, which the screen did flag as Groups 2-4 and which
sit on shallow plates too (limits 12.26-15.32). Positions do not
split (bright centroid within 0.25 arcsec of the faint centroid),
so this is not a neighbor blend: it is the plate-family color-term
failure the pilot design's cut 7 warns about, on one of the
reddest stars in the catalog (color 2.87), with plate depth as its
observable proxy.

**Ruling: KILLED.** The elevated state is a plate-family
calibration artifact, established by substantiated critique
findings and by Davey's own step-function check, either of which
is sufficient. OY Cyg is closed, in the AS 281 class: not an
eruption. Screen upgrade recorded for the symbiotic and eruption
screens: for very red sources (color >= ~2), corroboration must
include deep plates (limiting_mag_local >= 15.5, or within ~0.5
mag of the source's deep-plate level); a bright group carried
only by shallow plates is a plate-family artifact until shown
otherwise. The identity tangle and the classification question
become moot for this candidate and are not pursued.

**UNRESOLVED - the single most interesting candidate of the run.** The plateau is positionally coherent, multi-series, multi-year, and not explained by plate zero-points or a position split. The identity tangle and the missing literature echo keep it from being called a discovery. Next steps, in order: (1) re-run the Helium critique when the free quota resets; (2) visual inspection of a handful of plateau-plate cutouts against the control with proper aperture photometry (the T139508061 method, not the builder's center statistic); (3) a dedicated literature pass on the three historical OY Cyg identifications to establish which star DASCH measured and whether its 1940s state was ever remarked.
