# Adjudication: V840 Cen 1916 group

Candidate: V840 Cen (confirmed symbiotic, ZAND). Claim: new outburst 1916.42-1916.63, 9 points, series am+b, max +4.01 mag.
Helium critique: NEEDS MORE EVIDENCE (critique file symb_v840_cen_dossier.critique.md).
Final adjudication: **REFUTED** (documented artifact family), on the layer-2 literature check, which the blind critic did not have.

## The decisive fact (layer 2, post-critique)

The RNAAS note that published this star's 1932 and 1984 DASCH outbursts (Survillo, DOI 10.3847/2515-5172/aec2de) states that isolated bright measurements between 1916 and 1987 all carry blend flags, and that the ones from 1916 to 1947 which the author inspected "are multiple exposures or the halo of HD 115842, so I reject all of them." V840 Cen is the SE component of a ~3 arcsec pair DASCH does not resolve, just south of HD 115842 (B = 6.4). The screen's 1916 group, the 1918 b-series group (+5.50), and the 1922 single point (+6.37) are exactly that rejected family. The blend information lives in DASCH bflags, which the standard AFLAGS cuts never inspect.

## Helium claims, ruled one by one

- "Corroboration rests on one artifact-flagged plate (b 47071, artifact signature YES); without it the group is single-series." **Substantiated** from the dossier's own table. The >=2-series rule was technically met but materially weaker than the headline.
- "Comparison stars have 0 points on all deviant plates." **Substantiated** (dossier section 8). A real coverage hole in this dossier.
- "Both eruption cutouts show weaker central excess than the quiescent control." **Substantiated** as printed (787 and 1224 vs 2250 ADU). Consistent with the halo account: DASCH's bright magnitudes here do not correspond to a brighter image at the target position.
- "'5 nights' contradicts the table's 9 distinct dates." **Substantiated as a bookkeeping flaw.** The screen counts nights as distinct int(decimal_year x 365.25) values, a lossy day counter that merges distinct nights (it yields 7 for this group, the dossier printed 5 from the merged stats, the table shows 9 calendar dates). Corroboration (>=2 series, >=2 distinct dates) holds under any counting, but the nights figure is unreliable and the counter is replaced in the upgrade list.
- "'refcat extract 3302' equals 'rows returned 3302', suggesting a variable-reuse bug." **Refuted.** The daschlab session header for this field independently reports "Refcat: 3302 sources from apass"; the light curve genuinely has 3,302 rows. Coincidence, verified 2026-12-22 by reopening the session.
- "Section 4 chi-square mixes masked/outburst points and rests on the 43 error-bearing points of 138." **Substantiated by construction**: the printed post-cut statistics are computed before masking is applied for flagging, and only 31% of survivors carry rms values. The chi-square is context, not evidence for the group; the dossier should have said so.
- "VSX lists outburst 1986, outside the [1983.5, 1985.5] mask." **Substantiated as a masking-precision caveat.** The mask window came from the RNAAS note's dating of the 1984 event; VSX's 1986 may be a distinct later epoch or a dating difference. No V840 group falls in 1985.5-1986.2, so it changes nothing here, but the window should have been widened.
- "20.1% of screened stars trigger, so false-positive control is absent." **Arithmetic substantiated, interpretation qualified.** 73/363 includes stars whose activity is real but unmasked (the layer-1 table covers 16 stars); the rate overstates the artifact rate. The underlying demand - a non-variable field-star null rate - is fair and is in the upgrade list.

## Bottom line

The pipeline's control case did its job twice over: masking kept the known 1932/1984 outbursts out of the candidate list, and the one surviving group was killed by the literature check the design reserves for exactly this. Screen upgrade bought: inspect bflags (blend) before flagging, and fix the nights counter.
