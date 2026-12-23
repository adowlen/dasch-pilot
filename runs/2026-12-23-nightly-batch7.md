# DASCH nightly screen - 2026-12-23 (dimming batch 7 + Program C piggyback)

Run early at Alex's direction (09:21 MST) instead of the 23:56 slot.
Queue worked in order: Program A first (3 new off-plane fields),
Program C piggyback on the same fields, then the full candidate
pipeline (Gaia cross-match, dossiers, VSX attempt, cutout gate,
round 2, pair-light test) for the flags the piggyback produced.
Program B: no screen taken - its seven probed fields are screened
and the queue's next Program B step is a field-choice revisit, not
a screen. Free routes only; nothing is described as a discovery
anywhere in this report.

## Program A batch 7 - 3 fields, zero events

New fields, chosen >= 22 deg from every screened center, |b| > 30:

- hor (50.0, -55.0, b -51.3): 2,497 census, 163 fetched, 135 eligible
- gru (340.0, -50.0, b -56.1): 2,803 census, 165 fetched, 141 eligible
- pic (85.0, -45.0, b -31.0): 4,656 census, 290 fetched, 245 eligible

Batch totals: 618 fetched, 521 eligible, 388,033 sliding windows
tested. **Zero dimming events under detector v1 and v2.**
Injection recovery (v2, 60 trials per field): 120/154 = 77.9%
overall; 77/99 = 77.8% in the Liu box (12-20 yr) - in line with
batches 2-6 (78-86%).

Near misses (watch items only, all far below the 1.0 mag bar):
hor APASS_J031658.5-552051 0.350 mag; gru S3303101380 0.602 mag
(cover 0.15, fails the cover gate); pic T760913051 0.656 mag.
Wrong-date audit (full re-run, runs/wrongdate-audit-2026-12-23.json):
34 fields, 5,273 sources, 3,715 detections on listed plates; none
of the three near-miss stars carries a wrong-date detection in its
near-miss window.

**Cumulative Program A unchanged: 4,334 eligible across 30 fields,
0 surviving events, Poisson 95% upper limit ~0.10%.** Per Alex's
standing rule (2026-12-23), batch 7's 521 eligible stars do NOT join
the cumulative behind the limit until the missing-plate flags have
been viewed and ruled. The missing-plate search has run (below);
its flags are pending Claude's plate viewing.

## Missing-plate search on batch 7 (Claude's C7)

`code/run_missing_plate_batch.py runs/2026-12-23-dimming-batch7`,
from the saved arrays, no downloads: 521 eligible stars, **0 stars
flagged**. Injections: 1,042 trials, caught by detector v2 38.1%,
by the missing-plate search 61.1%, by **either 63.4%** (this
batch's combined catch rate, vs 68.8% measured archive-wide on
Dec 23). Outputs in the batch folder: missing_plate_flags.csv
(empty - no flags) and missing_plate_injections.csv. Because no
star was flagged there are no plates to view; the batch's pending
status in the queue is recorded as flags = none, awaiting Claude's
viewing/ruling step per the standing rule before the 521 count
toward the limit.

## Program C - vanished piggyback on batch 7

618 band sources screened, 562 screenable-early, **5 flags**.
All 5 passed the Gaia cross-match checks (counterpart at G
consistent with stdmag; PM displacement 0.3-2.0 arcsec; expected
late detections lambda 5.35-38.24; field cliffs 0.6-1.1%; cut 6
clean). All 5 trip the Dec 23 rule (a): a brighter refcat neighbor
within 19-30 arcsec. VSX: the vsx.aavso.org route returned HTTP
403 / dropped connections for all five - novelty UNVERIFIED
tonight. Dossiers in candidates/van_{hor_132,gru_100,pic_074,
pic_119,pic_236}_*.

Cutout gate (runs/2026-12-23-cutout-gate-batch7) + round 2 +
pair-light test (runs/2026-12-23-pair-light-batch7). **All 5
KILLED on the project's own data checks; no Helium critiques were
needed (the critique stage is for candidates that survive the
gate; these did not).**

- gru APASS_J224035.2-503735: KILLED at the gate - present on
  mf 39368 (1950.8) and dsb 389 (1972.7), control present.
  Pair-light confirms (merged 11.07 after vs 11.10 before, 11.36
  neighbor alone).
- pic APASS_J053847.5-444109: KILLED at the gate - present on
  b 76111 (1952.2) and dsb 693 (1981.2), control present.
- hor S0111003211: KILLED by pair-light. Gate rounds 1-2 read
  absent on 9 of 10 late plates, but the early control classified
  only ambiguous and every late plate carries aperture excess in
  the 19-arcsec brighter neighbor's halo, so the survival was
  unvalidated. Pair-light: merged image 11.84 on 116 post-1947.9
  plates vs 11.88 before and 12.56 neighbor-alone; am and rb
  agree on both sides. The star's light never left.
- pic APASS_J054029.0-442851: KILLED by pair-light. Gate read
  absent on all 8 late plates, but its control plate classified
  absent despite a 116-sigma aperture excess - the classifier
  cannot separate it from its 21.5-arcsec neighbor. Pair-light:
  merged 11.49 after vs 11.62 before, 12.10 alone; am on both
  sides. No fade.
- pic S0300032808: KILLED by pair-light. Gate read absent on
  all 4 late plates; control absent and late aperture excesses
  (11-22 sigma) meet or exceed the control's (9 sigma).
  Pair-light: merged 12.60 on 71 post-1949.9 plates vs 12.64
  before and 12.91 alone (expected fade ~0.27 mag, observed
  0.04); am on both sides (26 before, 5 after).

Method note: the peak-assignment classifier in the batch-6/7
gate script cannot separate a target from a brighter neighbor
inside ~30 arcsec - it calls the merged image "absent" on early
control plates too. For this geometry the pair-light test is the
decisive instrument, as it was for hya 196 and for 006. Future
gate runs on flagged candidates with a brighter neighbor within
45 arcsec should run pair-light first.

**Cumulative Program C flags: 26 (23 killed, 3 closed, 0
unresolved).** December API total (Davey pipeline): ~13,320 of
100,000 (~13%); combined with Claude's ~20,710, ~34,030 (~34%).
