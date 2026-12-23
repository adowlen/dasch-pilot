# DASCH nightly screen - 2026-12-23 (dimming batch 13 + Program C piggyback)

Continuous mode (Alex's direction, 2026-12-23 only), chained after
batch 12. This is the final batch of the chain: hya2 is the field
plan's optional extra field, and with it every unscreened
off-plane field in the plan (Tier 1, 15 fields, plus hya2) has
been screened. Tier 2 fields are blocked on spacing and
far-south coverage checks, and Tier 3 corner fields need Alex's
ruling, so the chain stops here, cleanly. Program B: no screen -
known-Mira direction awaiting Alex. Free routes only; nothing is
described as a discovery anywhere.

## Program A batch 13 - 1 field, zero events

- hya2 (191.3, -25.2, b +37.6): 4,313 census, 194 fetched, 158 eligible

Batch totals: 194 fetched, 158 eligible, 116,550 sliding windows
tested. **Zero dimming events under detector v1 and v2.**
Injection recovery (v2): 33/51 = 64.7%.
Near miss (watch item only): hya2 APASS_J124437.4-250659,
0.564 mag. Wrong-date audit re-run over all batches
(runs/wrongdate-audit-2026-12-23.json).

## Missing-plate search on batch 13 (Claude's C7)

`code/run_missing_plate_batch.py runs/2026-12-23-dimming-batch13`:
158 eligible, **1 star flagged**, combined catch rate **65.2%**
on 316 injections (v2 39.9%, missing-plate 63.9%). The flag:
hya2 APASS_J124435.6-250706, window 1933.5-1939.0, 95 deep
plates, 0 normal detections, 95 missing - the same star as the
Program C flag below (killed there by pair-light; the
missing-plate flag itself still needs its own viewing and
ruling). **PENDING: batch 13's 158 eligible do NOT yet count
toward the cumulative behind the ~0.10% limit.** Cumulative
Program A stays 4,334 eligible / 30 fields / ~0.10%.

## Program C - vanished piggyback on batch 13

194 band sources screened, 171 screenable-early, **4 flags** -
all four with last detections in 1949.1-1949.5, a plate-mix
boundary in this field. VSX returned HTTP 403 for all: novelty
UNVERIFIED. **All 4 KILLED on the project's own data checks; no
Helium critiques were needed.**

- hya2 APASS_J124719.4-254109: KILLED at follow-up on cut 6
  (brighter neighbor at 9.6 arcsec detected until 1989.4, the
  src_033 configuration). No dossier built.
- hya2 APASS_J124435.6-250706, APASS_J124544.7-243226,
  APASS_J124552.5-245522: all passed the Gaia checks and the
  cutout gate, and all KILLED by pair-light - merged light
  unchanged or brighter after the claimed vanishing against
  neighbor-alone levels 0.5-0.8 mag fainter. Dossiers and
  adjudications in candidates/van_hya2_*.

**Cumulative Program C flags: 49 (45 killed, 3 closed, 1
unresolved).** December API total (Davey pipeline): ~21,474 of
100,000; combined with Claude's ~20,710, ~42,184 (~42%).

## Continuous-mode chain summary (batches 8-13, 2026-12-23)

Six batches, 16 new fields (lmi, psa, eri2, crb, ser, ind, crv,
dor, cae, tau, mic, and, cam, tel, equ, hya2): 3,288 eligible
Program A stars screened, **zero dimming events** under v1+v2.
Missing-plate batch searches ran on every batch: 19 flags on 18
stars (batches 9, 11, 12, 13), all pending Claude's plate viewing
and Alex's ruling; none of the 3,288 joins the cumulative behind
the ~0.10% limit until then. Program C: 23 new flags, 22 killed
on the project's own data checks, 1 unresolved (eri2
APASS_J020503.8-494055, batch 8 - see its adjudication for the
open question and the decisive negative-control test).
