# DASCH nightly screen - 2026-12-23 (dimming batch 11 + Program C piggyback)

Continuous mode (Alex's direction, 2026-12-23 only), chained after
batch 10. Fields are Tier 1 #10-12 of
runs/2026-12-23-program-a-field-plan.md. Program B: no screen -
known-Mira direction awaiting Alex. Free routes only; nothing is
described as a discovery anywhere.

## Program A batch 11 - 3 fields, zero events

- tau (52.0, -0.2, b -43.8): 2,029 census, 163 fetched, 139 eligible
- mic (318.4, -43.8, b -43.6): 4,910 census, 225 fetched, 188 eligible
- and (4.9, +22.8, b -39.5): 2,652 census, 174 fetched, 150 eligible

Batch totals: 562 fetched, 477 eligible, 366,090 sliding windows
tested. **Zero dimming events under detector v1 and v2.**
Injection recovery (v2): 129/160 = 80.6% overall.
Near misses (watch items only, all below the 1.0 mag bar): tau
APASS_J032758.4-000835 0.548 mag; mic T797802321 0.720 mag; and
APASS_J001715.6+223541 0.451 mag. Wrong-date audit re-run over
all batches (runs/wrongdate-audit-2026-12-23.json).

## Missing-plate search on batch 11 (Claude's C7)

`code/run_missing_plate_batch.py runs/2026-12-23-dimming-batch11`:
477 eligible, **3 stars flagged**, combined catch rate **72.7%**
on 954 injections (v2 41.9%, missing-plate 70.9%). The flags
(missing_plate_flags.csv in the batch folder):

- mic APASS_J211055.8-442601: window 1929.5-1938.5, 72 deep
  plates, 13 normal detections, 59 missing
- mic APASS_J211552.3-431151: window 1971.5-1979.5, 54 deep,
  2 normal, 52 missing
- tau APASS_J032654.5+001654: window 1929.5-1934.5, 14 deep,
  3 normal, 11 missing

**PENDING: these 3 flags are awaiting Claude's plate viewing and
Alex's ruling, per the standing rule. Batch 11's 477 eligible do
NOT count toward the cumulative behind the ~0.10% limit.**
Cumulative Program A stays 4,334 eligible / 30 fields / ~0.10%.

## Program C - vanished piggyback on batch 11

562 band sources screened, 519 screenable-early, **2 flags**.
VSX returned HTTP 403 for both: novelty UNVERIFIED.

- mic T797807951: **KILLED by pair-light.** Passed the Gaia
  checks (lambda 29.20, PM displacement 2.6 arcsec, cliff 0.5%,
  cut 6 clean); gate SURVIVES on its face but with an ambiguous
  control; pair-light against its 17.1-arcsec neighbor
  (11.87 mag) shows merged light 11.85 before vs 11.68 after the
  1943.6 cutoff, neighbor alone 12.52; am and rb agree on both
  sides. Dossier and adjudication in candidates/van_mic_224_*.
- and APASS_J001842.3+221603: **KILLED at the follow-up checks -
  cut 6 flux-filing configuration.** A brighter neighbor
  (T118520091, 12.52 vs 12.89) at 9.7 arcsec was detected until
  1989.8, decades after the flag's last detection (1943.8): the
  src_033 configuration. No dossier built; adjudication in
  candidates/van_and_051_dossier.adjudication.md.

**Cumulative Program C flags: 34 (30 killed, 3 closed, 1
unresolved).** December API total (Davey pipeline): ~18,781 of
100,000; combined with Claude's ~20,710, ~39,491 (~39%).
