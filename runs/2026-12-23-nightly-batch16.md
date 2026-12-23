# DASCH nightly screen - 2026-12-23 (dimming batch 16 + Program C piggyback)

Continuous mode (Alex's direction, 2026-12-23 only), check-tier
extension (Alex, 2026-12-23 11:38). Batch 16 works the last two
Tier 2 fields, aps (dec -81.2) and cha (dec -82.8), the most
extreme southern centers in the plan. With this batch every one
of the 11 check-tier fields is resolved: 3 skipped on spacing
(umi, ret, col), 8 screened after their coverage checks cleared.
Tier 3 corner fields remain unapproved and were not screened.
Free routes only; nothing is described as a discovery anywhere.

## Coverage checks (far-south Tier 2)

- aps (256.4, -81.2, b -23.0): census 11,908 patch rows, 9,321
  unique sources - CLEARS, the richest census of any batch
  tonight despite the most extreme declination.
- cha (114.9, -82.8, b -25.4): census 8,029 patch rows, 5,568
  unique sources - CLEARS.

## Program A batch 16 - 2 fields, zero events

- aps: 284 fetched, 226 eligible
- cha: 199 fetched, 178 eligible

Batch totals: 483 fetched, 404 eligible. **Zero dimming events
under detector v1 and v2.** Injection recovery (v2): 71/104 =
68.3% (aps 39/56, cha 32/48). Near misses (watch items only):
aps S2100132198, 0.688 mag; cha T949313231, 0.822 mag.

## Missing-plate search on batch 16 (Claude's C7)

`code/run_missing_plate_batch.py runs/2026-12-23-dimming-batch16`:
404 eligible, **1 star flagged**, combined catch rate **60.9%**
on 808 injections (v2 36.6%, missing-plate 57.3%). The flag:
aps S210013218673 (1912.0-1924.0, 21 of 26 deep plates missing).
**PENDING: the flag is awaiting Claude's plate viewing and
Alex's ruling; batch 16's 404 eligible do NOT yet count toward
the cumulative (7,742 stars / 52 fields / ~0.06%).**

## Program C - vanished piggyback on batch 16

483 band sources screened, 441 screenable-early, **2 flags** -
both passed follow-up (Gaia PM, weak statistics, field cliff,
cut 6), were dossiered, and went through the cutout gate,
pair-light, and Helium critique. VSX route failed (HTTP 404):
novelty UNVERIFIED for both. **Both UNRESOLVED after
adjudication; neither is a discovery.**

- aps S2100101335: gate SURVIVES both rounds (0 present on 9
  plates, control present), all gate plates 1950.4-1951.6.
  Helium KILL not sustained on its headline arithmetic (screen
  early scope verified: 0.30303 x 150 = 45.45 exactly), but its
  series-mix objection IS sustained: 36 of 45 pre-1950 deep
  detections sit in 1890-1919 (77% rate on 47 plates) against
  9/639 in 1920-1949, so one sharp early series ending ~1919
  reproduces the table. Pair-light post-cutoff merged level
  (10.51) equals the pair-present prediction. Open question:
  which series made the early detections, and is the star
  absent on 1960s-1980s gate plates? Dossier:
  candidates/van_aps_253_dossier.md.
- cha APASS_J073432.5-824650: gate round 1 SURVIVES with its
  control plate ABSENT (sensitivity proof weakened), round 2
  combined SURVIVES (0 present on 13 plates, all
  1950.1-1951.6). Helium KILL not sustained on its headline
  arithmetic (8/86 = 0.09302, expected 5.58 exactly), but
  sustained on the 1940s baseline (2/118 = 1.7% makes the late
  zero ordinary), the control failure, and uneliminated
  red-giant variability (color 1.68; Gaia has it today at
  G = 11.39). The weakest of the three live Program C
  candidates. Dossier: candidates/van_cha_071_dossier.md.

**Cumulative Program C flags: 55 (48 killed, 3 closed, 4
unresolved: eri2 095, hyi 149, aps 253, cha 071).** December
API total (Davey pipeline): 26,046 of 100,000 (batch 16 added
~1,279: 692 dimming + 542 vanished + 22 gate + round-2 cutouts
+ ~9 pair-light estimate).

## Check-tier chain summary (batches 14-16, 2026-12-23)

All 11 Tier 2 fields resolved. Skipped on spacing: umi, ret,
col. Screened after coverage cleared on real fetched counts:
tuc, hyi, pav, oct, men, vol, aps, cha - 1,471 eligible Program
A stars, zero dimming events under v1+v2. Missing-plate batch
searches ran on all three batches: 7 flags total, all pending
Claude's plate viewing and Alex's ruling; none of the 1,471
joins the cumulative until then. Program C: 6 new flags, 3
killed on the project's own data checks, 3 unresolved after
adjudication (hyi 149, aps 253, cha 071), each with its open
question and decisive next test in its adjudication file.
