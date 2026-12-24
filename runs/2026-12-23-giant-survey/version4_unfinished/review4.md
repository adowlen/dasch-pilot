# Review of the unfinished version 4 code

Dec 24, 2026. Reviewer: the search-side session, which did not write
this code. Scope: scripts/neighbors4.py, scripts/fade4.py,
scripts/fade4.c, missmodel.json, dev/ (common.py, prep.py, plants.py,
real.py), real.csv, and the inherited code they stand on (version 3's
fade3.py, stage 2's fade.py, scripts/measure.py, scripts/api.py,
test/score.py, test/pass_mark.json). test/build/ was not read, by rule.
No survey light curve was opened.

Method: static reading, plus arithmetic on the committed development
outputs. The development trials were not re-run in this session, so no
number below rests on a fresh execution; where a claim could not be
checked from the committed files, that is stated. Line numbers are for
the files as committed.

Findings are ordered by severity. R1 to R4 block the threshold lock.
R5 to R12 must be settled in the open, most of them before the lock.
R13 to R19 are small and are recorded so the paper can answer for them.

## Blocking

### R1. The development numbers cannot be checked from what is committed

HANDOVER.md reports, for unaltered stand-ins, false missing-based
events in 5 stars at chance level 10, 3 at level 14 and 2 at level 20,
out of 4,720 stars; and planted-fade catches of 90% (version 4) against
71% (version 3) for stars with eight planted 3 mag fades.

The only development output in the repo is real.csv (51 rows). Counting
it directly, distinct stand-ins with a version 4 event that needs its
missing nights: at G=10, three stars (APASS_J013624.8-602209,
APASS_J034327.9-772718, APASS_J052651.6-192425); at G=14, one
(APASS_J052651.6-192425); at G=20, none. Counting instead the events
found at G=3 whose recorded level reaches the threshold gives the same
three at 10 and none at 14. Neither counting gives 5, 3, 2. The planted
trials' outputs are not in the repo at all, so the 90% and 71% cannot
be checked in any way.

real.csv also carries no provenance: no code version, no neighbor
count setting, no date, and no denominator (the per-star info file
that dev/real.py writes beside its output, real_info.csv, is absent).
The miss model says its pool was 4,321 stars used and 227 left out;
the handover's search pool is 4,720. The three pools may all be real;
nothing committed ties them together.

This is not an accusation that the numbers are wrong. It is that the
lock of design item 8 must rest on numbers a reader can recompute, and
today it would rest on a summary. Fix: one frozen development run over
the assembled code set (R3), with its full outputs, its info file and
its settings committed, and the summary rewritten from those outputs.

### R2. The miss model and the trials were built under different row rules than the survey will use

dev/prep.py builds the stand-in tables that missmodel.json and every
development number come from. Two of its choices differ from
scripts/measure.py, which builds the survey's tables:

- prep.py passes an empty blind-plate set to measure.table (the call
  at prep.py line 20 passes (wrong, {}, {})), so no plate is excluded
  as blind; measure.py excludes the known blind plates through the
  c14 flag.
- prep.py then widens c15 to pass plates whose color term is missing
  (prep.py line 20, t['c15'] = t.c15 | t.color_term.isna()); measure.py
  fails those plates.

So the model's rates, the neighbor records' behavior, and the catch
and false rates were all measured on tables that keep plates the
survey will drop. The direction of the bias is mixed (kept blind
plates add expected-but-missed plates; kept colorless plates add
ordinary ones), which is worse than a clean bias in one direction: it
cannot be corrected by a factor. Fix, per design item 4: rebuild the
stand-in tables and the miss model under measure.py's rules, and
re-run the development trials on them, before the lock. If rebuilding
is refused, the plate-by-plate difference between the two rule sets
must be measured and published, and the lock must say why it is
negligible. Silence is not an option.

### R3. There is no runnable, definite "version 4" to lock

scripts/ does not contain fade.py, fade3.py or fade3.c, yet fade4.py
(lines 5 to 7) and neighbors4.py (line 6) import fade and fade3 from
their own directory; the copies that exist live in stage2/ and
version3/scripts/. test/known_count.py imports a plate_colors module
that is in no folder. The scripts address their data through the
placeholders WORK, REPO and GIANTS, and the driver that assembles the
catalog neighbors4.pick() consumes was never written, nor was
analyze4.py. As committed, the search cannot be run from this repo,
and two workers assembling it by hand could assemble different code.

Fix: assemble the exact code set in one place, write analyze4.py to
design item 13 (hash-checked against the lock, G read from the lock
only), and let the frozen run of R1 be the first run of that set.

### R4. The pass mark has no denominators

test/pass_mark.json fixes 145 planted found, at most 2 clean and at
most 8 traps reported. Nothing anywhere fixes how many planted, clean
or trap stars the test will contain; score.py's own header says the
mark is "fixed in plan.md", and there is no plan.md. 145 of 150 would
be a different test than 145 of 400. Design item 9 now fixes the
composition (at least 200 planted, 100 clean, 40 traps) and item 10
endorses the mark against those denominators, with a rescaling rule if
the built set is smaller. The test session builds to that, and the
plan it publishes restates the shares.

## Must be settled before the lock

### R5. A camera-night's expected rate is its weakest plate's, and nothing said so

fade4.py, Star.tally (line 38), takes, for each camera-night, the
maximum of the model's rates over the night's plates. Since the rate
falls as the plate's margin grows, the maximum is the shallowest
plate's rate: a night the star missed on three plates, one of them
very deep, is charged the miss chance of the shallowest. That raises E
and makes the chance rule harder to pass. It is conservative, and it
also guards against one plate with an anomalous limit setting the
night's evidence, so design item 5 adopts it. But it is a
consequential choice that existed only as an np.maximum.at in the
code. It is now written in the design; the lock inherits it knowingly.

### R6. The model's floor quietly caps the value of the deepest plates

missmodel.json's all-seen rates fall to 0.00086 at the largest
margins, but the model never returns less than the floor of 0.01
(fade4.py line 20, the clip in Model.__call__), and a low camera
factor makes it stronger: a plate on camera dsb (factor 0.3) at a
large margin is charged 0.01 against a measured 0.00026, about forty
times the measured rate. Deep plates are where real fades are proved;
charging them forty times over is a sensitivity decision, and it
currently sits inside a constant named floor. At the model rebuild
(R2), either justify 0.01 in the open or set the floor from the
stand-in counts (for instance, half a miss over the bin's plates), and
record the choice in the lock. Not after: the floor moves results.

### R7. The second-camera rule credits a missing plate as infinitely deep

In fade4.py, Star.nights (line 53) sets pv to infinity for missing
rows, and fade4.c's second() (lines 29 to 32) then counts a missing
plate of another camera as reaching at least half the run's depth,
whatever the plate could actually see. A plate whose limit is only
0.7 mag below the star's normal level (the least a missing row can
mean) counts as support for a 3 mag fade. Version 3's machinery
binned plates by depth; this is coarser, and it over-credits exactly
the plates the rule exists to cross-check. Design item 7 states the
intended rule: a missing plate supports a fade only down to its own
limit. Fix: pass the plate limit, not infinity, as a missing row's pv.
This changes development numbers, so it lands before the frozen run
of R1, and the design/code disagreement is closed in the open.

### R8. The quiet rate's blocks merge across the run it excludes

fade4.c, blocks() (lines 21 to 23): the judged run's camera-nights are
skipped without closing the calendar-year block in progress, so the
rows before and after the run within the same year form one block, and
a run crossing a year boundary can leave a fragment of under 5 nights
that is folded into a neighboring block (line 23's final-block rule).
The effect is small and its direction is mixed; the median over blocks
blunts it further. No fix required, but design item 6 describes the
rule as if blocks were clean, so this note is the record that they
are not, quite. If blocks() is ever touched for another reason, flush
the block at the skip.

### R9. Development catch rates are measured on neighbor-rich stars

dev/plants.py (last lines) draws its stars from those with at least 8
neighbors, and dev/prep.py's stand-ins all carry neighbor records.
The survey's stars were not so chosen: a star with 3 neighbors has
fewer vetted plates and a weaker chance rule. Catch rates from the
development pool are therefore an upper guide, silently. Design item
11 requires rates split by neighbor count and the survey's own
neighbor distribution published beside them. The test set, per item
9, is not neighbor-selected at all.

### R10. The model's tail bins are noise used raw

In missmodel.json, the not-all-seen rates at margins above 2 mag run
0.045, 0.056, 0.067, 0.042: not monotone, plainly small counts, and
the model interpolates nothing (fade4.py line 20 indexes the bin
directly). At the rebuild, merge the tail bins or publish the counts
per bin and smooth by a stated rule. The all-seen column is monotone
and looks well counted; the asymmetry suggests the tail of the
not-all-seen column rests on few plates, which are also the plates
nearest the vet's edge.

### R11. Camera factors carry no counts and no shrinkage

missmodel.json's camera factors run from 0.3 (dsb) to 2.943 (ax) with
no plate counts attached. A factor of nearly 3 on a camera with few
stand-in plates could be mostly noise, and it multiplies every rate
for that camera in every star's E. At the rebuild: publish the counts
and pull low-count factors toward 1 by a stated rule.

### R12. Two request ledgers, and only one of them is the project's

scripts/api.py keeps its own log and its own cap of 16,000 in the
work folder, counting attempts. The project's ledger (60,703 of
100,000 at the handover) lives in the sync log. A fetch phase run
through api.py alone could spend past the project's real headroom
while its own cap looks fine. Design item 13 requires reconciling the
two before any fetch phase. Also, api.py returns None on an HTTP 422
(answer too large); fetch_ref.py records that as a failure, which is
right, but a neighbor light curve lost that way silently thins a
star's neighbor set. Fetch phases should list, not just count, the
curves they failed to get.

## Small, recorded

### R13. Plate identity encoding could collide in principle

neighbors4.py, pid() (lines 26 to 31), packs a plate into one integer
from the first 6 characters of the series name, letters only, times a
million plus the plate number. Two series sharing their first 6
letters, or a plate number over 999,999, would collide. DASCH series
names are short and plate numbers fit, so this is a note, not a bug:
the assembled pipeline should assert the encoding is one-to-one over
the plates it actually uses.

### R14. The neighbor blend screen trusts catalog magnitudes that may be missing

neighbors4.py, pick() (lines 19 to 21): a companion within 60 arcsec
spoils a candidate only if its catalog magnitude is listed and less
than 2 mag fainter. A companion with no listed magnitude spoils
nothing. Rare, and the candidate pool is APASS-only while the screen
uses every catalog row; recorded for completeness.

### R15. The C library is compiled per machine, keyed by file time

fade4.py lines 11 to 15 (and fade3.py before it) compile the C code
with -march=native into a shared library named by the source's
modification time, in the temp folder. Floating-point results could
differ in the last bits between machines. The lock (design item 8)
records compiler and flags; that is enough.

### R16. The survey tables use a 15 arcsec position cut; the other screen's rule says 12

scripts/measure.py, table(): pass_std drops rows more than 15 arcsec
from the proper-motion-corrected position. Ruling cl-9 quotes 12
arcsec, but that ruling was made for the dimming screen's catalog
entries, a different pipeline. No conflict, but the paper should not
quote 12 for this survey. Design and reports for version 4 should say
15 where they mean this one.

### R17. score.py's hit rule is slightly generous, acceptably

test/score.py, hit(): the 90-day overlap must be with the target fade,
but the "half the event inside" fraction is counted against all the
star's planted fades widened by half a year, so an event mostly
covering a second, non-target plant still scores. For stars with one
target fade this can only help through the widened edges. It is the
test session's file, it is hashed before use, and the generosity is
small and fixed in advance. Noted, not contested.

### R18. A detection-only event still carries a chance "level"

fade4.c computes the statistic even when a run does not need its
missing nights (judge is called with G=0), and fade4.py's find()
records it as the event's level. Quoting that number for a
detection-only event would dress it as a significance it never had to
earn. Design item 7 forbids quoting it so. analyze4.py must follow.

### R19. The neighbor-record fallback can keep a bad camera on thin evidence

neighbors4.py, record() (line 45): a camera with fewer than 20
expected plates is judged by the neighbor's overall miss rate, so a
camera on which the neighbor is missed half the time survives if the
neighbor's overall rate is under 10% and that camera has 19 plates.
The vet (item 3) still requires the other neighbors to be seen on each
plate, which limits the harm. Recorded; no fix proposed.

## What was checked and holds

- The central anti-tuning property is real: pick() reads catalog
  values only, and the neighbor choice is made before, and without,
  the target's light curve (neighbors4.py lines 12 to 24).
- record()'s "expected" rule is the target's own missing-row rule with
  the same constants, including the 0.7 mag margin taken from fade3
  (neighbors4.py line 43), so a neighbor vouches only on plates where
  the target's miss would have counted. The symmetry the method
  promises is in the code.
- The chance rule cannot be gamed by the star's other fades the way
  version 3's rule 12 was: the judged run is excluded from the quiet
  rate (fade4.c, judge(), lines 27 to 28), and the rate is a median
  over year blocks, so a minority of bad years does not move it
  (fade4.c, blocks() and middle(), lines 21 to 26).
- judge()'s shortcut is sound: it computes the statistic first
  without the quiet rate and only pays for the full computation when
  that already passes, which is safe because the quiet rate can only
  raise E and lower the statistic.
- The miss model is built from stand-ins only, and thresholds are to
  be set on stand-ins and published before the search: the sealing
  discipline the project promised is the design the code was written
  to, even where the artifacts (R1) do not yet prove it.
- score.py enforces one try (it refuses to run if a verdict exists)
  and verifies the hashes of the key and its own file before scoring.

## Disagreements between this design and the code, in one place

1. Second camera: design says a missing plate supports a fade only to
   its own limit; the code uses infinity (R7). Code changes.
2. The chance level: design says G exists only in the lock; fade4.py
   line 8 carries a default of 10 that analyze4.py must never use
   (R3).
3. The miss model: design requires the lockable model be built under
   measure.py's row rules; the committed missmodel.json was built
   under prep.py's (R2). Model is rebuilt.
4. Tally's weakest-plate rule: code only, now adopted into design
   item 5 (R5). Design changes; code stands.
