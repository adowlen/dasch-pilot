# DASCH nightly screen - 2026-12-23 (dimming batch 8 + Program C piggyback)

Continuous mode (Alex's direction, 2026-12-23 only): batch 8 is the
first chained batch after batch 7. Fields are Tier 1 #1-3 of
runs/2026-12-23-program-a-field-plan.md. Program B: no screen - its
next step is the known-Mira direction review, awaiting Alex. Free
routes only; nothing is described as a discovery anywhere.

## Program A batch 8 - 3 fields, zero events

- lmi (163.9, +26.2, b +64.2): 1,312 census, 134 fetched, 117 eligible
- psa (344.1, -35.2, b -64.2): 2,413 census, 142 fetched, 118 eligible
- eri2 (30.6, -49.2, b -64.0): 1,875 census, 117 fetched, 108 eligible

Batch totals: 393 fetched, 343 eligible, 254,083 sliding windows
tested. **Zero dimming events under detector v1 and v2.**
Injection recovery (v2): 108/153 = 70.6% overall.
Near misses (watch items only): psa APASS_J225638.2-353606 depth
1.594 mag but cover 0.42 and max gap 6.65 yr (fails cover and gap
gates); lmi N201113072 0.356 mag; eri2 APASS_J020632.7-490907
0.215 mag. Wrong-date audit re-run over all batches: no near-miss
star's window relies on a listed plate (full audit in
runs/wrongdate-audit-2026-12-23.json).

## Missing-plate search on batch 8 (Claude's C7)

`code/run_missing_plate_batch.py runs/2026-12-23-dimming-batch8`:
343 eligible, **0 stars flagged**, combined catch rate **64.6%**
on 686 injections (v2 37.5%, missing-plate 62.7%). Outputs:
missing_plate_flags.csv (empty) and missing_plate_injections.csv
in the batch folder. **PENDING: batch 8's 343 eligible do NOT yet
count toward the cumulative behind the ~0.10% limit; the flags
(none) are awaiting Claude's plate viewing and Alex's ruling.**
Cumulative Program A stays 4,334 eligible / 30 fields / ~0.10%.

## Program C - vanished piggyback on batch 8

393 band sources screened, 371 screenable-early, **4 flags**.
All 4 passed the Gaia cross-match checks (lambda 4.16-50.89, PM
displacement 0.1-3.9 arcsec, field cliffs 0.9-2.4%, cut 6 clean).
VSX returned HTTP 403 for all four: novelty UNVERIFIED.
Dossiers in candidates/van_{lmi_045,lmi_132,lmi_133,eri2_095}_*.

- lmi APASS_J105419.4+260758: **KILLED by pair-light.** Gate read
  SURVIVES (control ambiguous); pair-light merged image 10.02
  before vs 9.98 after the 1945.3 cutoff, neighbor alone 10.18;
  ac agrees both sides. The light never left.
- lmi N2011133116: **KILLED by pair-light.** Gate SURVIVES with
  control present; merged 12.27 before vs 12.19 after, neighbor
  alone 12.68, expected fade about 0.4 mag, none observed.
- lmi N201113397: **KILLED by pair-light.** Gate SURVIVES but its
  early control classified absent (unvalidated survival); merged
  10.13 before vs 10.13 after, neighbor alone 10.14.
- eri2 APASS_J020503.8-494055: **UNRESOLVED after adjudication.**
  Gate SURVIVES (late [absent, ambiguous, absent], control
  present; first attempt died on a DASCH 429, retry completed).
  Pair-light has no power at this geometry (8.05-mag neighbor at
  33.3 arcsec; expected blend change about 0.006 mag). Helium
  critique recommended KILL; adjudication did NOT sustain its two
  headline claims (the 1940s are excluded from the screen's eras
  by design and show 0/130 deep detections in the dossier's own
  table; expected 4.16 reproduces exactly as 0.06704 x 62), but
  SUSTAINED its weak-statistics and bright-neighbor objections:
  lambda 4.16, early deep detection fraction only 6.7%, gate
  sampled 3 of 62 late plates with no negative controls. Open
  question: extraction failure in T804508201's halo on the
  post-1938 plate mix, or a real decades-long faint episode?
  Decisive next test: gate negative controls on 1920-1939
  non-detection plates plus a larger late-plate sample.

**Cumulative Program C flags: 30 (26 killed, 3 closed, 1
unresolved).** December API total (Davey pipeline): ~14,554 of
100,000; combined with Claude's ~20,710, ~35,264 (~35%).
