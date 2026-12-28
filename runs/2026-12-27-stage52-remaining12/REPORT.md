# Stage 5.2 plate inspection, remaining 12 of the v5 Channel 1 queue (2026-12-27)

Executed 2026-12-27 (morning, MST) under Alex's approval given in the
Space ("Check the remaining 12"). Plan and decision rules:
runs/2026-12-26-v5-run/stage52_prep.md, applied unsoftened. A candidate
dies if the star is at normal brightness on >= 2 faint nights, if a
plate defect sits on the star, if the signal resolves as a blend, or
if the whole field dips on the same plates. Escalation requires the
star visibly faint at dossier depth on >= 3 faint nights with clean
bracketing plates and steady neighbours; escalation leads to Stage
5.3 blind re-measurement and Helium critique, never to a claim.
Candidates are ranks 6-17 of the prep pack queue, worked in ranked
order. ind_src_0162 was judged on its own plates only, not on the
ind_src_0028 pilot's verdict.

## Method

Same method as the top-5 run. Starglass cutouts (daschlab, 835x835 px)
for the planned faint nights plus bracketing normal nights in each
candidate's best series. Per night, the plate used is the deepest
plate of that night in that series with a sane pipeline magnitude.
Each cutout was measured independently of the DASCH pipeline
photometry: WCS-registered aperture fluxes (r = 5 px) for every refcat
star in frame; the target's residual is computed two ways - (A)
against isolated neighbours within +-1.0 mag, (B) against a robust
local log-flux/mag fit over neighbours within +-2.0 mag - plus the
first-pass fit residual over all in-frame neighbours; the decision
quantity is the differential resid(faint) - resid(bracket) for the
same star, which cancels each star's constant catalog offset. Zoom
renders of every plate were also inspected by eye. Scripts:
inspect_remaining12.py, refetch_substitutes.py, measure2.py in this
directory; per-plate numbers in results.json / measure2.json; zooms
in png/.

## Request tally

54 cutout requests in this pass (46 delivered, 8 null returns).
Nulls: crt_src_0142's three planned rb faint plates and one substitute
(rb 15573, rb 15766 and one exposure with no imaging solution), and
ser_src_0132's rh 299 (1928.399). Substitutes were pulled from the
same dossiers' other anomalous nights: crt_src_0142 got rb 14926
(1947.211, delivered on retry after a timeout) and rb 13606
(1945.372); ser_src_0132 got rh 1102 (1929.258). Cumulative Stage 5.2
spend: 29 (top-5 pass, including the ind_src_0028 pilot) + 54 = 83 of
the 150 cap; 67 remain.

## Verdicts

### 6. ind_src_0162 (S3111211100) - AMBIGUOUS_HOLD (unchanged)
Plates: faint b 30324 (1902.522, dossier +0.52), b 37052 (1905.762,
+0.47), b 40557 (1909.497, +0.36, shared with ind_src_0028); bracket
b 30125 (1902.461).
Measured differentials vs bracket: +0.28/+0.44/+0.38 (first-pass fit),
+0.21/+0.56/+0.32 (method A), +0.27/+0.41/+0.32 (method B) - faint on
all three nights by all three methods, at full dossier depth on 1905
and 1909 and at about half dossier depth on 1902. By eye the star is
a weak diffuse smudge on the faint plates where the bracket shows a
compact image. But the witness scatter on these century-old plates
(0.28-0.44 mag) is comparable to the signal, and the 1902 night is at
half dossier depth, so the escalation bar (visibly faint at dossier
depth on >= 3 nights, steady neighbours) is not cleanly met; no death
rule is met either (the star is NOT at normal brightness on any faint
night). Stays AMBIGUOUS_HOLD, the strongest hold in this batch. This
verdict rests on this candidate's own plates, per instructions, not
on the pilot's.

### 7. crt_src_0065 (APASS_J111942.1-150210) - REJECTED_ARTIFACT (star normal on faint plates)
Plates: faint b 65280 (1940.333, +1.05), b 70777 (1945.492, +0.92),
b 60512 (1936.057, +0.67); bracket b 59864 (1935.432).
Measured differentials: +0.05/+0.27/+0.01 (first-pass fit),
+0.12/+0.24/+0.18 (method B) - a fraction of the dossier depths on
every night. By eye the target is a large saturated image on all
three faint plates, identical in size, darkness and even the small
eastward spike to the bracket image. Star at normal brightness on
3 of 3 faint nights. Dies under death rule 1.

### 8. aqr_src_0183 (APASS_J210045.1-050442) - REJECTED_ARTIFACT (star normal on faint plates)
Plates: faint b 72876 (1947.460, +1.07), b 67061 (1941.657, +0.83),
b 68115 (1942.830, +0.69, shared with aqr_src_0147); bracket b 73060
(1947.621).
Measured differentials (first-pass fit; too few +-1 mag witnesses for
method A on this bright target): +0.31/-0.12/+0.01 against dossier
depths of 0.69-1.07. By eye the target is a large saturated image on
all three faint plates, as on the bracket. Star at normal brightness
on the faint nights; on the shared plate b 68115 this star measures
+0.01, so the shared night is not a plate-level dip for it either.
Dies under death rule 1.

### 9. aqr_src_0147 (APASS_J205957.5-043533) - REJECTED_ARTIFACT (star normal on faint plates)
Plates: faint b 74715 (1949.337, +1.58, the queue's deepest single
night), b 73998 (1948.652, +0.89), b 68115 (1942.830, +0.76, shared);
bracket b 67670 (1942.483).
Measured differentials (first-pass fit): +0.31/+0.05/+0.35 - at most
a fifth of the dossier depth on the deepest night. By eye the target
is a large black saturated image on all three faint plates,
indistinguishable from the bracket; a star 1.58 mag down does not
look like that. The prep pack's blend question does not resolve as a
blend: no separate companion is resolved at the target on any plate
(the small eastward spike is the b-series characteristic spike,
present on the bracket and on other b-series targets). Dies under
death rule 1: the pipeline photometry, not the star, was wrong.

### 10. aps_src_0106 (APASS_J170240.1-812004) - REJECTED_ARTIFACT (star normal on faint plates)
Plates: faint mf 22142 (1936.606, +0.77), mf 23554 (1937.577, +0.61),
mf 24556 (1938.263, +0.66); bracket mf 21892 (1936.467).
Measured differentials: -0.01/-0.06/-0.10 (first-pass fit),
+0.00/+0.00/+0.00 (method A), -0.04/-0.03/-0.03 (method B) - zero by
every method on every night. By eye a large dark image on all faint
plates, as on the bracket. Dies under death rule 1, three times
over. The mf series is clean here, so this kill is not one camera's
quirk carrying over from the b-series kills.

### 11. vi2_src_0077 (APASS_J134138.2+073621) - REJECTED_ARTIFACT (star normal on faint plates)
Plates: faint rh 4139 (1932.328, +1.03), rh 3784 (1931.990, +0.86),
rh 115 (1928.173, +0.81); bracket rh 4894 (1933.135).
Measured differentials (method A, the stable method here; the
first-pass fit is unstable on rh 3784, neighbour scatter 2.48):
-0.16/-0.23/-0.17 - the target is at normal brightness relative to
its witnesses on all three faint nights; the faint plates are
shallower and more diffuse overall, which is what makes the target
look grey by eye in isolation. The catalogued neighbour
APASS_J134137.2+073555 (stdmag 11.02) sits 30 arcsec SE and merges
with the target on the deep bracket plate, consistent with the
standing HIGH_RUWE flag (6.49, the queue's worst), but the kill
rests on death rule 1: no relative fade at anywhere near the dossier
depth (0.81-1.03) on any faint night.

### 12. aqr_src_0129 (APASS_J205936.7-053438) - AMBIGUOUS_HOLD (stays ambiguous by construction)
Plates: faint b 40537 (1909.494, +0.41), b 41788 (1910.620, +0.38),
b 38038 (1907.650, +0.38); bracket b 37508 (1907.409).
Measured differentials: +0.42/+0.66/+0.42 (first-pass fit, neighbour
scatter 0.49-0.79), +0.01/+0.52/+0.51 (method A), +0.41/+0.71/+0.51
(method B) - nominally at the shallow dossier depth, but the scatter
is as large as the signal and by eye the star is a faint smudge near
the plate limit on faint and bracket plates alike, indistinguishable
between them. Exactly the regime the prep pack flagged: if the
images are indistinguishable, this stays ambiguous by construction
and should not consume more requests. No death rule met (the star is
not demonstrably at normal brightness on any night), escalation bar
not met (not visibly faint at separable depth, neighbours not
steady). Stays AMBIGUOUS_HOLD.

### 13. crt_src_0142 (APASS_J112151.4-145221) - REJECTED_ARTIFACT (star normal on faint plates)
Plates: planned faint rb 16252 (1949.331), rb 15095 (1947.386),
rb 16689 (1950.509) all returned null (the service returns no cutout
for several rb plates of this field; one exposure has no imaging
solution), as did substitute rb 15573 (1948.245). Delivered
substitutes: rb 14926 (1947.211, +0.57) and rb 13606 (1945.372,
+0.51); bracket rb 13468 (1945.102).
Measured differentials (first-pass fit): -0.88 and -0.47 - on both
delivered faint nights the star measures at or above its bracket
brightness relative to neighbours. By eye both faint plates show a
large dark image, larger than the bracket's. Star at normal
brightness on 2 of 2 delivered faint nights. Dies under death
rule 1. The verdict rests on the two delivered faint plates; the
undeliverable rb plates are a service gap, recorded here, not
evidence.

### 14. um3_src_0139 (APASS_J132552.9+644518) - AMBIGUOUS_HOLD
Plates: faint rh 1142 (1929.338, +0.64), rh 2181 (1930.420, +0.54),
rh 2977 (1931.212, +0.43); bracket rh 1084 (1929.239).
Measurements are unstable: neighbour scatter 0.75-1.91 mag, and the
methods disagree on 1930.420 (first-pass +0.81, methods A/B
-0.07/-0.01) while agreeing the star is faint on the other two
nights (+0.58/+0.47 first-pass). By eye the target is a diffuse
elongated smudge on faint and bracket plates alike - these rh plates
are trailed/diffuse and the images do not separate faint from
bracket. Mixed images plus unstable measurement: neither a death
rule nor the escalation bar is met. Stays AMBIGUOUS_HOLD. Read with
the rh cluster (ranks 11 and 17): rank 11 died on its witnesses and
rank 17 is likewise undecidable, so no common rh-era artifact
signature is established either way.

### 15. hyi_src_0159 (T885016561) - REJECTED_ARTIFACT (star normal on faint plates)
Plates: faint ax 3451 (1935.567, +0.83), ax 3095 (1933.493, +0.57),
ax 3119 (1933.647, +0.41); bracket ax 3536 (1936.541).
This is the queue's ungated candidate (neighbour gate
UNDERPOPULATED) and a very bright star (Gaia G = 8.17), so the plate
images had to substitute for the missing gate. On ax 3095 and
ax 3119 the star is a compact black saturated image (peak signal
32.8 and 37.3 sigma vs the bracket's 14.8; aperture fluxes 306k and
331k vs the bracket's 341k) - at normal brightness on 2 faint
nights. The third faint plate, ax 3451, is mottled/cloudy across the
frame (defect-suspect) and counts neither for nor against; the
bracket plate itself is trailed and poor. The aperture-fit residuals
on these ax plates are unstable (neighbour scatter 1.3-6.5 mag) and
were not used. Dies under death rule 1 on the two clean faint
nights, judged by eye and by peak/flux against the bracket, which
is the retroactive gate the prep pack asked for.

### 16. lep_src_0072 (APASS_J052651.6-192425) - AMBIGUOUS_HOLD
Plates: faint am 26008 (1946.978, +0.70), am 26529 (1947.767, +0.43),
am 28026 (1950.644, +0.44); bracket am 25371 (1946.246).
The target sits inside the diffuse halo of a much brighter star
about an arcminute east on every plate, faint and bracket alike, so
its aperture is halo-contaminated throughout. The methods disagree
accordingly: method A differentials -0.10/+0.26/+0.39, method B
-0.25/-0.09/+0.52, first-pass fit +0.58/+2.06/-0.40 with neighbour
scatter up to 5.1 mag on the 1950 plate. By eye no clean stellar
image can be separated from the halo at the target position on any
plate. Neither a death rule (the star is not demonstrably normal on
any night) nor the escalation bar (no clean plates, neighbours not
steady) is met. Stays AMBIGUOUS_HOLD.

### 17. ser_src_0132 (N131302060) - AMBIGUOUS_HOLD
Plates: faint rh 1068 (1929.215, +0.68), rh 1102 (1929.258, +0.63,
substitute for rh 299 / 1928.399, which returned null); bracket
rh 1815 (1930.012).
The star sits near the plate limit on every plate: a faint smudge on
the faint plates and on the bracket alike. Measurements are unstable
(the +-2 mag fit fails outright on rh 1068, rms 28 mag; method A
differentials -0.47/-0.72 with witness scatter 0.55-0.85). Per the
prep pack, given this candidate's marginal score (S1 gated 12.79,
barely above T1 = 12.575), even a clean pair of faint images earns
only continued ambiguity - and these images are not clean. Stays
AMBIGUOUS_HOLD.

## Net

Remaining 12 decided: 7 killed (crt_src_0065, aqr_src_0183,
aqr_src_0147, aps_src_0106, vi2_src_0077, crt_src_0142, hyi_src_0159 -
all on death rule 1, star at normal brightness on their faint
nights), 5 stay ambiguous (ind_src_0162, aqr_src_0129, um3_src_0139,
lep_src_0072, ser_src_0132), 0 escalate. No candidate goes to Stage
5.3, so no blind re-measurement and no Helium critique are triggered
by this run, and no discovery or confirmed-fade claim is made for
anything here. The full 17-candidate queue is now plate-examined:
11 killed on the plates, 6 ambiguous (ind_src_0028 plus the 5 above),
0 escalated. Cluster notes: the aqr shared plate b 68115 (1942.830)
shows neither aqr star faint at dossier depth, so it is not a
plate-level dip; the ind early-1900s cluster remains unresolved
rather than convicted (both ind candidates are genuinely weak on
their plates at about half-to-full dossier depth, inside large
witness scatter); the rh 1927-1932 group produced one kill and two
holds, no common artifact signature established.
