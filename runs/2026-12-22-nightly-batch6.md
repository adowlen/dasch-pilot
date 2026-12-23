# DASCH nightly screen - 2026-12-22 (dimming batch 6 + Program C piggyback)

Queue worked in order: Program A first (3 new off-plane fields),
Program C piggyback on the same fields, then the full candidate
pipeline (cross-match, dossiers, VSX, cutout gate, injection
calibration, Helium critique scaffold) for the flags the piggyback
produced. Program B: no time taken - its seven probed fields are
screened and the queue's next Program B step is a field-choice
revisit, not a screen. Free routes only; nothing is described as a
discovery anywhere in this report.

## Program A batch 6 - 3 fields, zero events

New fields, chosen >= 12 deg from every screened center, |b| > 40:

- sex (155.0, 0.0, b +44.6): 2,274 census, 125 fetched, 112 eligible
- for (40.0, -30.0, b -66.0): 1,639 census, 121 fetched, 101 eligible
- ari (45.0, +12.0, b -40.0): 1,881 census, 96 fetched, 90 eligible

Batch totals: 342 fetched, 303 eligible, 232,419 sliding windows
tested. **Zero dimming events under detector v1 and v2** (v2
rescreen from the saved arrays). Injection recovery (v2, 60 trials
per field): 133/163 = 81.6% overall; 82/104 = 78.8% in the Liu box
(12-20 yr) - in line with batches 2-5 (79-86%).

Near misses (watch items only, all far below the 1.0 mag bar):
sex APASS_J102053.7-003548 0.335 mag; for APASS_J024219.1-292921
0.404 mag; ari APASS_J030049.8+122821 0.280 mag. This batch's null
is not a near thing.

**Cumulative Program A: 4,334 eligible stars across 30 fields, 0
surviving events. Poisson 95% upper limit ~0.07%** of B 10-14
off-plane stars per DASCH baseline (was ~0.09% after batch 5), at
~81% completeness.

## Program C - vanished piggyback on batch 6

342 band sources screened, 323 screenable-early, **2 flags, both
in for**:

- **UNRESOLVED - live candidate**: for APASS_J023849.7-303613
  (local_id 32; stdmag 11.48; last detection 1949.0; 139 deep
  opportunities, 14.26 late detections expected, zero observed).
  Cross-match checks pass (Gaia DR3 at 0.76 arcsec, G = 10.43;
  PM 43.7 mas/yr, 2.9 arcsec displacement - no walk-out; cut 6
  clean; field cliff 1.9%). VSX: no entry within 20 arcsec.
  **Cutout gate round 1: SURVIVES** - absent on am 28053 (1950.7)
  and rb 17026 (1952.0), mirror excess -1.4 / -1.2 sigma, control
  plate present. Cautions: both gate plates are 1950-1952, just
  after the last detection; the second flag sits 0.53 deg away.
  Helium critique: **BLOCKED** (free-tier daily quota exhausted,
  HTTP 429 on both scaffold attempts; on-disk response file empty,
  checked before declaring failure). Dossier + adjudication:
  `candidates/van_for_032_*`.
- **UNRESOLVED - live candidate**: for APASS_J023731.9-300909
  (local_id 6; stdmag 13.36; last detection 1949.7; 85 deep
  opportunities, 25.45 late detections expected, zero observed).
  Cross-match checks pass (Gaia DR3 at 0.22 arcsec, G = 12.48;
  PM 14.8 mas/yr, 1.0 arcsec displacement; cut 6 clean). VSX: no
  entry within 20 arcsec. Cutout gate rounds 1-2: 12 late plates,
  8 absent, 1 present, 3 ambiguous - every sharp-series plate
  absent; formal verdict **INCONCLUSIVE**. The one present plate
  (dsb 952, 1982.6, mirror +4.2 sigma) was injection-calibrated:
  stars injected at full early brightness at the same 33.8-arcsec
  radius from the brighter neighbor read present at only 3 of 7
  ring angles (mirror 1.2-12.8 sigma by angle), so that plate
  cannot decide the position and its present reading is
  non-probative. Open question: a genuine late detection on dsb
  952 (a recovered star) vs halo noise on an unmeasurable patrol
  plate; a sharp plate after 1953 or a second deep patrol plate
  from the 1970s-80s would decide it. Helium critique:
  **BLOCKED** (same quota failure). Dossier + adjudication:
  `candidates/van_for_006_*`.

Both flags cluster in for's southwest within 0.53 deg of each
other - the lep batch-5 caution repeats: not a field-wide cliff
(1.9% of for's screenable sources end before 1950), but a
corner-local coverage/extraction effect is not excluded.

**Cumulative Program C flags: 21 (10 killed/closed, 11
unresolved).** Pending Helium critiques: 7 (the batch-4 five plus
these two), all waiting on the free-tier quota reset.

## API usage

Measured live by the instrumented fetchers: batch 6 dimming 369
(342 lightcurve + 27 querycat); vanished batch 6 342 lightcurve;
cutout gate batch 6 35 (querycat 8, lightcurve 9, cutout 18;
injection calibration used cached cutouts). December 2026 total:
**11,694 of the 100,000 monthly quota (~12%)**. Ledger:
`runs/api-usage-2026-12.json`.

## Code added this run

- `code/run_dimming_screen.py`: batch-6 fields (sex, for, ari).
- `code/batch6_vanished_followup.py`,
  `code/batch6_vanished_dossiers.py`: batch-6 adaptations of the
  batch-5 follow-up/dossier builders.
- `code/check_vanished_cutouts_batch6.py`,
  `code/check_vanished_round2_batch6.py`,
  `code/check_injection_batch6.py`: the cutout gate, sharp-plate
  round 2, and injection calibration pointed at the batch-6
  sessions.
