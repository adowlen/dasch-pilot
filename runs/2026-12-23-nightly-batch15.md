# DASCH nightly screen - 2026-12-23 (dimming batch 15 + Program C piggyback)

Continuous mode (Alex's direction, 2026-12-23 only), check-tier
extension (Alex, 2026-12-23 11:38). Batch 15 works the three
entirely-far-south Tier 2 fields whose coverage was the open
question: oct (dec -77.2), men (dec -77.8), vol (dec -73.8).
Free routes only; nothing is described as a discovery anywhere.

## Coverage checks (far-south Tier 2)

- oct (353.4, -77.2, b -39.0): census 4,415 patch rows, 4,060
  unique sources - CLEARS.
- men (56.6, -77.8, b -35.6): census 4,988 patch rows, 4,622
  unique sources - CLEARS.
- vol (101.8, -73.8, b -26.2): census 7,253 patch rows, 6,723
  unique sources - CLEARS (richest far-south field yet).

The far-south coverage fear does not materialize: even at
dec -77 to -78 the DASCH census is as rich as screened southern
fields. All three were screened.

## Program A batch 15 - 3 fields, zero events

- oct: 188 fetched, 163 eligible
- men: 219 fetched, 194 eligible
- vol: 305 fetched, 270 eligible

Batch totals: 712 fetched, 627 eligible. **Zero dimming events
under detector v1 and v2.** Injection recovery (v2): 111/151 =
73.5% (oct 44/54, men 37/55, vol 30/42). Near misses (watch
items only, all with cover 0.12): oct S3101232590, 1.052 mag;
men T936703801, 0.606 mag; vol T919012741, 0.804 mag.

## Missing-plate search on batch 15 (Claude's C7)

`code/run_missing_plate_batch.py runs/2026-12-23-dimming-batch15`
(with Alex's 2026-12-23 11:47 offset-entry rule applied): 627
eligible, **2 stars flagged**, combined catch rate **62.0%** on
1,254 injections (v2 42.9%, missing-plate 60.0%). The flags,
both in oct: S3101232539 (1929.0-1935.0, 81 of 88 deep plates
missing) and T948103661 (1936.0-1952.5, 1,171 of 1,187).
**PENDING: the 2 flags are awaiting Claude's plate viewing and
Alex's ruling; batch 15's 627 eligible do NOT yet count toward
the cumulative (7,742 stars / 52 fields / ~0.06%).**

## Program C - vanished piggyback on batch 15

712 band sources screened, 675 screenable-early, **1 flag**:
vol T919012751 (stdmag 11.69, last detection 1943.1) KILLED at
follow-up on cut 6 - the brighter refcat neighbor T919012741
(stdmag 11.5) sits 13.6 arcsec away and is itself detected
decades later (it is also this batch's deepest dimming
near-miss), the src_033 flux-filing configuration; a second
neighbor, APASS_J065448.1-741641, sits 8.2 arcsec away. No
dossier built, no critique needed. VSX route failed (HTTP 404):
novelty UNVERIFIED and moot.

**Cumulative Program C flags: 53 (48 killed, 3 closed, 2
unresolved).** December API total (Davey pipeline): 24,767 of
100,000 (batch 15 added 1,719 counted: 900 dimming + 819
vanished, per-field api_requests.json).
