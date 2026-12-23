# DASCH nightly screen - 2026-12-23 (dimming batch 14 + Program C piggyback)

Continuous mode (Alex's direction, 2026-12-23 only), check-tier
extension (Alex, 2026-12-23 11:38). Batch 14 works the first three
far-south Tier 2 fields; their coverage check is resolved from the
real fetched plate counts below. The three spacing-check fields
(umi 6.0 deg from um3, ret 4.8 deg from hor, col 6.2 deg from pic)
fail the project's ~7-degree spacing practice (closest accepted
Tier 1 spacing was 7.7 deg) and are SKIPPED, not screened. Tier 3
corner fields remain unapproved. Free routes only; nothing is
described as a discovery anywhere.

## Coverage checks (far-south Tier 2)

- tuc (0.0, -59.8, b -56.2): census 3,204 patch rows, 2,962 unique
  sources - CLEARS. Comparable to screened southern fields.
- hyi (23.8, -59.8, b -56.5): census 2,683 patch rows, 2,458 unique
  sources - CLEARS.
- pav (315.6, -59.8, b -39.5): census 5,744 patch rows, 5,304 unique
  sources - CLEARS (richest of the three).

All three were screened. Coverage at dec -59.8 is thinner than
northern fields but workable; the dec -73 to -83 fields (batch 15-16)
are the real test.

## Program A batch 14 - 3 fields, zero events

- tuc: 137 fetched, 112 eligible
- hyi: 160 fetched, 134 eligible
- pav: 253 fetched, 194 eligible

Batch totals: 550 fetched, 440 eligible. **Zero dimming events
under detector v1 and v2.** Injection recovery (v2): 115/151 =
76.2% (tuc 37/52, hyi 39/48, pav 39/51). Near misses (watch items
only): tuc APASS_J000349.9-602530, 0.414 mag; hyi T885016561,
0.799 mag (cover 0.15, max gap 17.9 yr); pav S313033033, 0.731 mag.

## Missing-plate search on batch 14 (Claude's C7)

`code/run_missing_plate_batch.py runs/2026-12-23-dimming-batch14`:
440 eligible, **4 stars flagged**, combined catch rate **64.2%**
on 880 injections (v2 37.3%, missing-plate 61.5%). The flags:
hyi APASS_J013437.9-592413 (1949.0-1954.5, 44 of 49 deep plates
missing), pav APASS_J210157.8-590759 (1925.0-1947.5, 428 of 475),
pav S3130022120 (1922.0-1928.5, 53 of 58), pav S3130330456
(1917.5-1929.5, 47 of 51). **PENDING: the 4 flags are awaiting
Claude's plate viewing and Alex's ruling; batch 14's 440 eligible
do NOT yet count toward the cumulative behind the limit.**
Cumulative Program A stays 7,303 stars / 49 fields / ~0.06%
(per Alex's 2026-12-23 11:47 ruling counting batches 11-13;
batch 14 does not join until its flags are ruled).

## Program C - vanished piggyback on batch 14

550 band sources screened, 476 screenable-early, **3 flags** -
all 3 passed the follow-up checks (Gaia PM, weak statistics,
field cliff, cut 6) and were dossiered. VSX route failed
(HTTP 404): novelty UNVERIFIED for all three.

- pav S3130330135: KILLED by pair-light (gate INCONCLUSIVE;
  merged light 12.66 before vs 12.69 after the 1949.4 cutoff,
  neighbor alone 13.39 - the star's light is still there).
- pav S31303308: KILLED by pair-light (gate attempt blocked by a
  DASCH HTTP 429 before any plate was classified, and not retried
  because pair-light is decisive here: merged 11.99 before vs
  11.96 after, neighbor alone 12.41).
- hyi S012301255: **UNRESOLVED after adjudication.** Cutout gate
  SURVIVES in both rounds (7 absent / 0 present on 9 late plates,
  control present), but every classified gate plate is from
  1950.7-1950.8. Pair-light has no power (G = 8.09 neighbor at
  22.4 arcsec; expected signal ~0.17 mag). Helium critique
  recommended KILL; on adjudication its headline arithmetic claim
  is NOT sustained (it summed the full pre-1950 decade table,
  10/550, instead of the screen's defined early window, 11/252 =
  0.04365, lambda = 4.58 exactly - the eri2 scope error), but its
  fragility objections ARE sustained: 4 of the 11 early deep
  detections sit in an anomalous 1910s decade, and absence is
  proven only at 1950.7-1950.8, not across the 1960s-1980s.
  Open question and decisive next test (sharp 1970s-1980s gate
  plates + plate-level review of the 1910s detections) in
  candidates/van_hyi_149_dossier.adjudication.md. Gaia DR3 has
  the star today at G = 11.68, so the claim would be a
  decades-long faint episode, not a permanent disappearance.
  Dossier: candidates/van_hyi_149_dossier.md.

**Cumulative Program C flags: 52 (47 killed, 3 closed, 2
unresolved).** December API total (Davey pipeline): 23,048 of
100,000 (batch 14 added 1,574 counted: 787 dimming + 750 vanished
+ 28 gate cutouts + ~9 pair-light estimate).

## Amendment (2026-12-23 12:29)

RULED by Alex: all 4 missing-plate flags in this batch are false
alarms, and batch 14 counts. With C12 applied (30 offset entries
left out across the counted batches), Program A stands at 7,742
stars in 52 fields, upper limit ~0.06%. Rulings:
runs/2026-12-23-dimming-batch14/missing_plate_rulings.csv.
