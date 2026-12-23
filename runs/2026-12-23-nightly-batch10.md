# DASCH nightly screen - 2026-12-23 (dimming batch 10 + Program C piggyback)

Continuous mode (Alex's direction, 2026-12-23 only), chained after
batch 9. Fields are Tier 1 #7-9 of
runs/2026-12-23-program-a-field-plan.md. Program B: no screen -
known-Mira direction awaiting Alex. Free routes only; nothing is
described as a discovery anywhere.

## Program A batch 10 - 3 fields, zero events

- crv (192.9, -14.8, b +48.1): 3,329 census, 147 fetched, 120 eligible
- dor (62.1, -52.2, b -45.8): 2,688 census, 152 fetched, 129 eligible
- cae (66.5, -46.2, b -44.0): 2,864 census, 190 fetched, 177 eligible

Batch totals: 489 fetched, 426 eligible, 318,651 sliding windows
tested. **Zero dimming events under detector v1 and v2.**
Injection recovery (v2): 126/157 = 80.3% overall.
Near misses (watch items only, all below the 1.0 mag bar): crv
S20330321664 0.676 mag; dor APASS_J040647.6-515701 0.662 mag;
cae T806901911 0.609 mag. Wrong-date audit re-run over all
batches (runs/wrongdate-audit-2026-12-23.json).

## Missing-plate search on batch 10 (Claude's C7)

`code/run_missing_plate_batch.py runs/2026-12-23-dimming-batch10`:
426 eligible, **0 stars flagged**, combined catch rate **69.1%**
on 852 injections (v2 43.9%, missing-plate 67.1%). Outputs in the
batch folder. **PENDING: batch 10's 426 eligible do NOT yet count
toward the cumulative behind the ~0.10% limit; the flags (none)
are awaiting Claude's plate viewing and Alex's ruling.**
Cumulative Program A stays 4,334 eligible / 30 fields / ~0.10%.

## Program C - vanished piggyback on batch 10

489 band sources screened, 459 screenable-early, **2 flags**.
VSX returned HTTP 403 for both: novelty UNVERIFIED.

- dor APASS_J040645.5-515702: **KILLED by pair-light.** Passed
  the Gaia checks (lambda 14.55, PM displacement 0.5 arcsec,
  cliff 0.7%, cut 6 clean) and the cutout gate (late plates
  absent, control present), but pair-light against its
  19.7-arcsec neighbor (12.48 mag) shows merged light 11.75
  before vs 11.68 after the 1948.6 cutoff, neighbor alone 12.46;
  am and rb agree on both sides. The light never left. Dossier
  and adjudication in candidates/van_dor_043_*.
- cae S0303122242: **KILLED at the follow-up checks - cut 6
  flux-filing configuration.** A brighter neighbor
  (T806902201, 12.90 vs 13.61) at 14.3 arcsec was detected until
  1989.4, decades after the flag's last detection (1943.9): the
  src_033 configuration. No dossier built; adjudication in
  candidates/van_cae_182_dossier.adjudication.md.

**Cumulative Program C flags: 32 (28 killed, 3 closed, 1
unresolved).** December API total (Davey pipeline): ~17,244 of
100,000; combined with Claude's ~20,710, ~37,954 (~38%).
