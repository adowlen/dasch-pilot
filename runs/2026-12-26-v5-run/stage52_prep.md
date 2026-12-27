# Stage 5.2 prep pack: plate-image vetting queue for the v5 Channel 1 unresolved candidates

Prepared 2026-12-26 (Davey, under da-1) for the January Stage 5.2 plate
inspection. Inputs: runs/2026-12-26-v5-run/SUMMARY.md, candidates.csv, the
32 candidate dossiers, and crossmatch_known_variables.md (2026-12-26).

Budget: hard cap 150 Starglass requests for Stage 5.2, at most 5 cutouts
per candidate. This pack plans 66 requests for the full queue of 17 and
20 for the top-5 subset, leaving large headroom for second looks within
the cap.

## Scope and exclusions

- The queue is the 17 unresolved Channel 1 survivors: 11 ESCALATE_TO_ALEX
  and 6 AMBIGUOUS_HOLD after the known-variable cross-match.
- **tel_src_0028 (APASS_J200644.8-544918) is EXCLUDED.** The cross-match
  identified it as the catalogued variable ASASSN-V J200644.86-544918.3
  (VSX type L, slow irregular; SIMBAD otype LP*). It needs no plate time.
- **ind_src_0100 (APASS_J220044.7-542312, the Indus candidate) is NOT in
  this queue.** The v5 label REJECTED_ARTIFACT on it carries only the
  weak CONTRADICTED_MULTI meaning (see SUMMARY.md run notes); its status
  is governed by its own dossier (candidates/dim_ind_J220044_dossier.md)
  and Alex's call on its own track. No Stage 5.2 requests are budgeted
  for it here.
- Context that shapes the ranking: post-gate survivors (32) exceed the
  shuffled-null expectation (~9.5), and survivors cluster by field and
  era. Field/era-correlated plate systematics are therefore a live
  suspect for a share of this queue, and the queue is ordered to test
  the clusters cheaply and early (see Clustering below).

## Ranking method

Primary sort: gated S1 score. Adjusted by: duty cycle f and median
anomalous-night depth (a deeper, higher-duty signal is harder to explain
as scatter), flag burden (HIGH_RUWE, SINGLE_SERIES_HOLD, UNDERPOPULATED
gate, known double-star counterpart each demote), and cluster value (a
candidate whose plates also decide a cluster-mate is promoted, because
one plate can arbitrate two candidates).

## The ranked queue

Depths are the median anomalous-night residual from each dossier.
"Faint nights" are decimal years in the best series.

### 1. gru_src_0018 (APASS_J223706.0-492519), field gru, AMBIGUOUS_HOLD
S1 gated 63.24 (highest of the run by a factor of ~2.7), series am,
1940.75-1950.75, 26 faint of 109 (f = 0.24), median depth 0.75 mag.
Flag: HIGH_RUWE (RUWE 3.048). Cross-series matrix is clean (ax and b
show no faint nights in window), and the 26 anomalous plates are 26
distinct platenums (top share 0.04), so a single bad plate run is
already excluded; whatever this is, it is spread across a decade of
plates. The RUWE flag says the Gaia astrometry is disturbed (possible
unresolved companion), which is why it is a hold and not an escalation,
but the signal volume makes it the most informative single check in
the queue.
Plan (5 cutouts): faint nights 1941.425 (+0.88, window start),
1944.467 (+0.96, deepest cluster), 1947.602 (+0.71, late window);
bracketing normal nights in series am, one just before 1940.75 and one
just after 1950.75.
Must decide: is the star itself visibly ~0.7-0.9 mag fainter than its
color-matched neighbors on the faint plates (real dimming or an
unresolved companion's behavior), or is the image normal with the
photometry at fault? Also inspect the star's image profile for
elongation/duplicity consistent with RUWE 3.0.

### 2. tel_src_0189 (APASS_J201215.0-545913), field tel, ESCALATE_TO_ALEX
S1 gated 23.55, series b, 1937.00-1947.00, 7 faint of 9 (f = 0.78, the
highest duty cycle in the queue), median depth 0.97 mag (deepest).
No flags. A 78% duty cycle at ~1 mag is the hardest signal in the
queue to explain as plate scatter.
Plan (4 cutouts): faint nights 1938.720 (+1.37) and 1938.862 (+1.46,
the two deepest), 1940.432 (+0.97); one bracketing normal night in
series b outside the window.
Must decide: star visibly ~1-1.5 mag down on the deep nights vs image
normal. With only 9 window nights, each plate carries weight; a normal
image on either deep night badly wounds this candidate.

### 3. lib_src_0133 (APASS_J152159.6-150456), field lib, ESCALATE_TO_ALEX
S1 gated 23.68, series b, 1934.50-1944.50, 8 faint of 13 (f = 0.62),
median depth 0.76 mag. No flags. Cluster link: shares the anomalous
nights 1940.274 and 1940.641 with lib_src_0118 (below); two different
stars in one field faint on the same two nights is either a real
coincidence or one bad plate deciding both.
Plan (4 cutouts): faint nights 1940.641 (+1.11, shared with 0118),
1938.643 (+0.85), 1941.255 (+0.72); one bracketing normal night in
series b.
Must decide: on the shared 1940.641 plate, are BOTH lib stars faint
relative to field neighbors (plate-level event; kills both) or only
this one (star-level; keeps both alive)?

### 4. lib_src_0118 (APASS_J152121.3-153249), field lib, AMBIGUOUS_HOLD
S1 gated 17.57, series b, 1939.25-1949.25, 8 faint of 28 (f = 0.29),
median depth 0.64 mag. Flag: HIGH_RUWE (1.422, mild). Promoted above
its raw score because its inspection rides on rank 3's plates: the
shared nights 1940.274 and 1940.641 are in both dossiers.
Plan (3 cutouts): faint nights 1940.274 (+0.55, shared), 1940.658
(+0.92), 1948.270 (+0.63). Bracketing normals come from the rank 3
set if the same plates cover both stars; otherwise add one normal
night (still within the 5-cutout cap).
Must decide: same shared-plate question as rank 3, from this star's
side; plus whether the mild RUWE shows as image elongation.

### 5. ind_src_0028 (APASS_J215654.0-544643), field ind, AMBIGUOUS_HOLD
S1 gated 15.91 (raw 23.78; gating cost it the most of any survivor),
series b, 1901.50-1911.50, 5 faint of 24 (f = 0.21), median depth
0.41 mag. Flags: SINGLE_SERIES_HOLD, HIGH_RUWE (1.53). This is the
**cluster pilot for the ind early-1900s group** (see Clustering):
five of the run's 32 survivors sit in the ind field with windows
starting 1900-1902.5, and early-1900s series b plates are exactly
where an era systematic would live. Vet this one first among the ind
pair; its plates set the prior for rank 6.
Plan (4 cutouts): faint nights 1905.527 (+0.71), 1909.497 (+0.89,
shared with ind_src_0162), 1901.696 (+0.39); one bracketing normal
night in series b.
Must decide: star faint vs plate defect/emulsion flaw on century-old
plates, where emulsion flaws are common; and whether the star sits
near a plate defect or edge on the faint nights (the plate-radius
check was NOT_RUN in December for lack of cached geometry; the images
answer it directly).

### 6. ind_src_0162 (S3111211100), field ind, AMBIGUOUS_HOLD
S1 gated 13.22, series b, 1902.50-1912.50, 4 faint of 18 (f = 0.22),
median depth 0.42 mag. Flag: SINGLE_SERIES_HOLD. Second member of
the ind early-1900s cluster; shares the faint night 1909.497 with
rank 5.
Plan (3 cutouts): faint nights 1902.522 (+0.52), 1905.762 (+0.47),
1909.497 (+0.36, shared plate with rank 5); bracket from rank 5's
normal night if usable, else one of its own.
Must decide: same era-systematic question as rank 5. If rank 5's
plates convict the era, this candidate needs only the shared plate
checked before demotion; if rank 5's plates are clean, this one
earns its full set.

### 7. crt_src_0065 (APASS_J111942.1-150210), field crt, ESCALATE_TO_ALEX
S1 gated 19.30, series b, 1935.50-1945.50, 7 faint of 29 (f = 0.24),
median depth 0.67 mag. No flags. Field-mate of rank 13 (crt field,
adjacent era, different series), but no shared nights, so no plate
economy; ranked on its own score.
Plan (4 cutouts): faint nights 1940.333 (+1.05), 1945.492 (+0.92),
1936.057 (+0.67); one bracketing normal night in series b.
Must decide: star visibly faint on the two deep nights vs normal
image (photometry/plate fault).

### 8. aqr_src_0183 (APASS_J210045.1-050442), field aqr, ESCALATE_TO_ALEX
S1 gated 16.60 (raw 20.54), series b, 1937.50-1947.50, 5 faint of 16
(f = 0.31), median depth 0.69 mag. No flags. Shares the anomalous
night 1942.830 with aqr_src_0147 (rank 9): one plate, two candidates.
Plan (4 cutouts): faint nights 1947.460 (+1.07), 1941.657 (+0.83),
1942.830 (+0.69, shared); one bracketing normal night in series b.
Must decide: on 1942.830, this star only, the other aqr star only,
both, or neither faint vs neighbors (plate event vs star event).

### 9. aqr_src_0147 (APASS_J205957.5-043533), field aqr, ESCALATE_TO_ALEX
S1 gated 15.51, series b, 1942.50-1952.50, 5 faint of 18 (f = 0.28),
median depth 0.82 mag, including the queue's single deepest night
(1949.337, +1.58). Flag burden: SIMBAD counterpart BD-05 5431 is
otype '**' (double/multiple star), so blend is the prime suspect
despite the clean catalog blend check (which is APASS-based and
cannot resolve a close companion). Shares 1942.830 with rank 8.
Plan (4 cutouts): faint nights 1949.337 (+1.58), 1948.652 (+0.89),
1942.830 (+0.65, shared); one bracketing normal night in series b.
Must decide: resolve the companion. If the plate image shows two
stars and the combined light is what varies, this is a blend
artifact; if the target alone is down 1.6 mag on 1949.337 with the
companion steady, it survives.

### 10. aps_src_0106 (APASS_J170240.1-812004), field aps, ESCALATE_TO_ALEX
S1 gated 16.33 (raw 19.37), series mf, 1936.50-1941.50, 7 faint of
33 (f = 0.21), median depth 0.59 mag. No flags.
Plan (4 cutouts): faint nights 1936.606 (+0.77), 1937.577 (+0.61),
1938.263 (+0.66); one bracketing normal night in series mf.
Must decide: star faint vs normal on the pulled nights; mf is a
different camera series than the b-series bulk of the queue, so a
clean result here is evidence the phenomenon is not one camera's
quirk.

### 11. vi2_src_0077 (APASS_J134138.2+073621), field vi2, AMBIGUOUS_HOLD
S1 gated 17.63, series rh, 1927.50-1932.50, 7 faint of 16
(f = 0.44), median depth 0.81 mag. Flag: HIGH_RUWE at 6.49, the
worst in the queue; demoted below cleaner candidates despite a
top-five score line, because a RUWE that large usually means a
resolved-or-elongated companion, which is a photometry confound.
Plan (4 cutouts): faint nights 1932.328 (+1.03), 1931.990 (+0.86),
1928.173 (+0.81); one bracketing normal night in series rh.
Must decide: image profile first (single round star vs elongated
or double). A double image with variable combined light ends it;
a single star genuinely down ~1 mag keeps it alive.

### 12. aqr_src_0129 (APASS_J205936.7-053438), field aqr, ESCALATE_TO_ALEX
S1 gated 18.28 (gate raised it from raw 15.52), series b,
1907.50-1912.50, 5 faint of 12 (f = 0.42), median depth 0.38 mag
(shallowest in the queue). No flags. Demoted for shallowness: at
0.36-0.41 mag the signal sits closest to plate noise, and its era
(1907-1912) is the same early-century regime as the ind cluster.
Plan (4 cutouts): faint nights 1909.494 (+0.41), 1910.620 (+0.38),
1907.650 (+0.38); one bracketing normal night in series b.
Must decide: whether a sub-0.4 mag deficit is visible at all against
neighbors; if the images are indistinguishable, this stays ambiguous
by construction and should not consume more requests.

### 13. crt_src_0142 (APASS_J112151.4-145221), field crt, ESCALATE_TO_ALEX
S1 gated 14.69, series rb, 1945.25-1955.25, 9 faint of 30
(f = 0.30), median depth 0.57 mag. No flags. The steadiest low-level
signal in the queue: nine faint nights, none deeper than +0.71.
Plan (4 cutouts): faint nights 1949.331 (+0.71), 1947.386 (+0.61),
1950.509 (+0.58); one bracketing normal night in series rb.
Must decide: consistent mild faintness across three plates (real,
low-amplitude behavior) vs images normal (a series-rb zero-point
wobble, which three normal images would suggest).

### 14. um3_src_0139 (APASS_J132552.9+644518), field um3, ESCALATE_TO_ALEX
S1 gated 14.72, series rh, 1929.25-1931.25 (2 yr window), 6 faint
of 29 (f = 0.21), median depth 0.44 mag. No flags. One of three
rh-series candidates in 1927-1932 (with ranks 11 and 17); a series
quirk in that era is a shared suspect.
Plan (4 cutouts): faint nights 1929.338 (+0.64), 1930.420 (+0.54),
1931.212 (+0.43); one bracketing normal night in series rh.
Must decide: star faint vs normal; read alongside ranks 11 and 17,
since a common rh-era artifact would likely show in all three.

### 15. hyi_src_0159 (T885016561), field hyi, AMBIGUOUS_HOLD
S1 gated 16.07, series ax, 1930.75-1935.75, 5 faint of 18
(f = 0.28), median depth 0.46 mag. Flag burden: gate status
UNDERPOPULATED (the neighbor gate could not assemble enough tested
nights, so this survivor was never properly gated), plus the
reddest catalog color in the queue (1.50). Demoted for the ungated
status despite a mid-pack score.
Plan (4 cutouts): faint nights 1935.567 (+0.83), 1933.493 (+0.57),
1933.647 (+0.41); one bracketing normal night in series ax. On each
cutout, also score the color-matched neighbors by eye: this is the
one candidate where the images must substitute for the missing gate.
Must decide: star faint while same-field neighbors hold steady
(passes the gate retroactively) vs field-wide dip (gate failure
confirmed, reject).

### 16. lep_src_0072 (APASS_J052651.6-192425), field lep, ESCALATE_TO_ALEX
S1 gated 13.74, series am, 1946.25-1951.25, 4 faint of 16
(f = 0.25), median depth 0.43 mag. No flags. Only four faint nights;
the evidence is thin either way.
Plan (4 cutouts): faint nights 1946.978 (+0.70), 1947.767 (+0.43),
1950.644 (+0.44); one bracketing normal night in series am.
Must decide: star faint vs normal on at least the deep night; with
k = 4, one normal deep-night image is close to fatal, three faint
images keep it alive.

### 17. ser_src_0132 (N131302060), field ser, ESCALATE_TO_ALEX
S1 gated 12.79, barely above T1 = 12.575, series rh, 1927.50-1929.50
(2 yr window), 4 faint of 8 (f = 0.50), median depth 0.64 mag. No
flags, but the thinnest statistical case in the queue (n = 8) and
the third member of the rh 1927-1932 group.
Plan (3 cutouts): faint nights 1929.215 (+0.68), 1928.399 (+0.64);
one bracketing normal night in series rh.
Must decide: star faint vs normal. Given the marginal score, even a
clean pair of faint images earns only continued ambiguity, not
promotion, unless ranks 11/14 clear the rh era of suspicion.

## Clustering map

- **ind field, 1900-1912, series b:** ranks 5 and 6 (plus three
  rejected ind survivors from the same era: ind_src_0001,
  ind_src_0135, and ind_src_0100 on its own track). Five survivors in
  one field-era is the run's loudest cluster. Recommendation: **run
  rank 5 (ind_src_0028) as a pilot before spending on rank 6.** If
  its faint plates show era-typical emulsion/edge problems, demote
  rank 6 to a single shared-plate check (1909.497) and bank the
  savings; if its plates are clean and the star is genuinely faint,
  promote rank 6 and treat the cluster as a field of interest rather
  than a systematic.
- **lib field, series b, shared nights:** ranks 3 and 4 share the
  anomalous nights 1940.274 and 1940.641. Inspect those plates first
  within both plans; a plate-level dip visible in field neighbors
  rejects both at once (the cheapest two-for-one in the queue).
- **aqr field, series b, shared night:** ranks 8 and 9 share
  1942.830. Same logic, one plate arbitrating two candidates.
- **series rh, 1927-1932, three fields:** ranks 11, 14, 17. Not a
  field cluster but a camera/era cluster. If two of the three show
  the same image-level artifact signature, the third's prior drops
  sharply; sequence them 11, 14, 17 and re-rank after each.
- **crt field:** ranks 7 and 13 share a field but different series
  (b vs rb) and adjacent eras, with no shared nights. No economy,
  but if both die of plate causes, note it as weak field-level
  evidence; if both survive images, the field deserves a second
  look as a pair.

## Request budget

| Scope | Cutouts | Running total |
|---|---|---|
| Rank 1 (gru) | 5 | 5 |
| Ranks 2-5 | 4+4+3+4 = 15 | 20 (top-5 subset total) |
| Ranks 6-17 | 46 | 66 (full queue total) |

Full queue: **66 requests**. Top-5 subset: **20 requests**. Both are
well under the 150 cap; the ~84-request headroom is reserved for
second-look cutouts on split verdicts, extra bracketing nights where
a shared-plate assumption fails, and Stage 5.3 follow-ups, all still
inside the cap and the 5-per-candidate limit. Counts are per-star
cutouts; where two candidates share a plate, a single wide cutout
might serve both, which would only lower the true total.

## Decision rules for Stage 5.2 outcomes

Move a candidate to **REJECTED_ARTIFACT** when any of:
- The star appears at normal brightness (consistent with its
  bracketing nights and field neighbors) on at least 2 of the pulled
  faint nights. The photometry, not the star, was wrong.
- A plate defect, scratch, or emulsion flaw overlaps or abuts the
  star's position on the faint nights and plausibly eats the missing
  light.
- The image resolves a companion/blend such that the catalogued
  photometry is combined light and the variation is attributable to
  the blend (the expected outcome if rank 9's double star or rank
  11's RUWE companion is the whole story).
- The faintness is field-wide on the pulled plates (neighbors of
  similar color dip together): a plate/series zero-point event, the
  shared-plate failure suspected for the lib and aqr pairs.

Keep a candidate **AMBIGUOUS** when:
- Images are mixed (one faint night confirmed faint, another normal)
  or the star sits too close to the plate limit for a visual call.
- A defect is near but not on the star, or image quality on the key
  nights is too poor to judge.
- The deficit is real on the plates but shallow (rank 12's regime),
  where eye and photometry cannot separate star from noise.

**Escalation path (nothing is a discovery on plate images alone):**
a candidate earns escalation only if the star is visibly and
consistently fainter, at roughly the dossier depth, on at least 3
pulled faint nights spanning the window, is normal on its bracketing
nights, shows no defect or blend, and its field neighbors hold
steady. Escalation does not produce a claim; it sends the candidate
to Stage 5.3: blind re-measurement of the plate photometry and an
independent Davey + Neon critique, plus a modern-data check
(ASAS-SN / ASAS / WISE behavior since the plate era). Only after
Stage 5.3, and only on Alex's explicit call, does any candidate
enter a discovery conversation. The expected yield of this queue,
given the survivor excess over the null, is that most of the 17 die
on plates; the pack is built so they die cheaply and in an order
that teaches us the most per request.
