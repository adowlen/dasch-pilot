# DASCH nightly screen - 2026-12-23 (dimming batch 9 + Program C piggyback)

Continuous mode (Alex's direction, 2026-12-23 only), chained after
batch 8. Fields are Tier 1 #4-6 of
runs/2026-12-23-program-a-field-plan.md. Program B: no screen -
known-Mira direction awaiting Alex. Free routes only; nothing is
described as a discovery anywhere.

## Program A batch 9 - 3 fields, zero events

- crb (230.7, +26.8, b +56.4): 2,275 census, 111 fetched, 95 eligible
- ser (228.8, +19.2, b +56.2): 2,447 census, 140 fetched, 119 eligible
- ind (330.1, -54.8, b -48.5): 3,687 census, 206 fetched, 177 eligible

Batch totals: 457 fetched, 391 eligible, 294,496 sliding windows
tested. **Zero dimming events under detector v1 and v2.**
Injection recovery (v2): 125/158 = 79.1% overall.
Near misses (watch items only, all below the 1.0 mag bar): crb
APASS_J152545.3+270126 0.545 mag; ser N131302060 0.833 mag; ind
APASS_J220410.6-543330 0.793 mag. Wrong-date audit re-run over
all batches (runs/wrongdate-audit-2026-12-23.json).

## Missing-plate search on batch 9 (Claude's C7)

`code/run_missing_plate_batch.py runs/2026-12-23-dimming-batch9`:
391 eligible, **4 stars flagged**, combined catch rate **70.3%**
on 782 injections (v2 39.6%, missing-plate 67.9%). The flags
(missing_plate_flags.csv in the batch folder):

- ind APASS_J220044.7-542312: window 1904.0-1924.5, 41 deep
  plates, 10 normal detections, 21 missing
- ind S3111211145: window 1929.5-1934.5, 79 deep, 9 normal,
  70 missing (saved-curve median 12.33 vs stdmag 10.74)
- ser N131302021659: window 1913.5-1939.0, 516 deep, 29 normal,
  486 missing (median 12.17 vs stdmag 10.93)
- ser T148911611: window 1933.5-1939.0, 165 deep, 12 normal,
  151 missing

**PENDING: these 4 flags are awaiting Claude's plate viewing and
Alex's ruling, per the standing rule. Batch 9's 391 eligible do
NOT count toward the cumulative behind the ~0.10% limit.**
Cumulative Program A stays 4,334 eligible / 30 fields / ~0.10%.

## Program C - vanished piggyback on batch 9

457 band sources screened, 418 screenable-early, **0 flags**.

**Cumulative Program C flags unchanged: 30 (26 killed, 3 closed,
1 unresolved).** December API total (Davey pipeline): ~15,832 of
100,000; combined with Claude's ~20,710, ~36,542 (~37%).
