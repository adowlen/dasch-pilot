# DASCH nightly screen - 2026-12-23 (dimming batch 12 + Program C piggyback)

Continuous mode (Alex's direction, 2026-12-23 only), chained after
batch 11. Fields are Tier 1 #13-15 of
runs/2026-12-23-program-a-field-plan.md - the last Tier 1 fields.
Program B: no screen - known-Mira direction awaiting Alex. Free
routes only; nothing is described as a discovery anywhere.

## Program A batch 12 - 3 fields, zero events

- cam (181.5, +77.8, b +39.1): 2,141 census, 161 fetched, 146 eligible
- tel (302.6, -55.2, b -33.1): 7,851 census, 337 fetched, 266 eligible
- equ (318.7, +3.8, b -29.3): 7,371 census, 308 fetched, 270 eligible

Batch totals: 806 fetched, 682 eligible, 525,551 sliding windows
tested. **Zero dimming events under detector v1 and v2.**
Injection recovery (v2): 132/159 = 83.0% overall.
Near misses (watch items only, all below the 1.0 mag bar): cam
N110120075 0.617 mag; tel S3122320146 0.589 mag; equ
APASS_J211718.1+032300 0.792 mag. Wrong-date audit re-run over
all batches (runs/wrongdate-audit-2026-12-23.json).

## Missing-plate search on batch 12 (Claude's C7)

`code/run_missing_plate_batch.py runs/2026-12-23-dimming-batch12`:
682 eligible, **11 flags on 10 stars**, combined catch rate
**73.5%** on 1,364 injections (v2 44.1%, missing-plate 72.6%).
The flags (missing_plate_flags.csv in the batch folder): cam
APASS_J121245.1+773516 (1933.5-1959.0, 231 missing of 252 deep),
cam N11012031667 (1944.5-1962.5, 129/134; saved-curve median
12.91 vs stdmag 10.56), equ APASS_J211302.8+030909
(1963.0-1983.5, 70/73), equ APASS_J211415.9+041116
(1960.0-1981.5, 52/60), equ APASS_J211447.9+032755
(1961.0-1982.5, 44/51), equ APASS_J211611.7+042750
(1957.0-1977.5, 52/55), equ APASS_J211624.2+030956
(1911.0-1928.5, 20/26), tel APASS_J200759.5-554422
(1947.0-1960.5, 163/169), tel APASS_J200855.1-554053
(1949.5-1957.5, 30/32), tel APASS_J201306.1-554257
(1949.0-1958.0, 75/80), tel S3122323426 (two windows,
1905.0-1921.5 and 1929.0-1934.5; median 13.39 vs stdmag 12.10).

**PENDING: these flags are awaiting Claude's plate viewing and
Alex's ruling, per the standing rule. Batch 12's 682 eligible do
NOT count toward the cumulative behind the ~0.10% limit.**
Cumulative Program A stays 4,334 eligible / 30 fields / ~0.10%.

## Program C - vanished piggyback on batch 12

806 band sources screened, 748 screenable-early, **11 flags**
(9 of them in tel). VSX returned HTTP 403 for all: novelty
UNVERIFIED. **All 11 KILLED on the project's own data checks; no
Helium critiques were needed.**

- At the follow-up checks (4): tel S3122010579 and tel
  S3122320134 KILLED on weak statistics (lambda 2.90 and 2.72)
  compounded by cut 6 flux-filing neighbors; tel S3122011129 and
  equ N0020021159 KILLED on cut 6 (brighter neighbors at 11.4 and
  14.5 arcsec detected until 1989.7 and 1950.8, the src_033
  configuration). No dossiers built for these four.
- By pair-light (6, all tel): APASS_J201013.7-544311,
  APASS_J201147.0-543942, APASS_J201349.1-545823,
  APASS_J201459.7-554345, S3122320144, S3122323231 - merged light
  unchanged (in several cases brighter) after the claimed
  vanishing, against neighbor-alone levels 0.2-0.9 mag fainter;
  dossiers and adjudications in candidates/van_tel_*.
- At the cutout gate (1): cam APASS_J121136.7+772536 is PRESENT
  on two late deep plates (dnb 230, 1969.0; ir 12793, 1975.4) -
  an extraction failure. Dossier in candidates/van_cam_111_*.

Field caution: five of tel's nine flags share a last-detection
date of 1949.5-1949.7 - a plate-mix boundary in that far-south
field, not five independent vanishings; the pair-light kills
confirm the light never left in any of them.

**Cumulative Program C flags: 45 (41 killed, 3 closed, 1
unresolved).** December API total (Davey pipeline): ~20,835 of
100,000; combined with Claude's ~20,710, ~41,545 (~42%).
