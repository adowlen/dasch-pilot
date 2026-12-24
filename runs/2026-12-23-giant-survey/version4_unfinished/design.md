# Version 4 of the fade search: design

Written Dec 24, 2026, by the search-side session, before any survey star
was searched and before the test set existed. This is the design the code
is judged against. Where the unfinished code disagrees with this page,
the disagreement is named here and in review4.md, and it is settled
before the threshold lock, never after a result is seen.

Version 4 keeps version 3's runs, depths and guards. One thing changes:
how a night on which the star was missed is judged. Version 3 asked
whether the star itself is often missing (its rules 12 and 4), and that
rejected stars that fade again and again, because they are often
missing. Version 4 asks the star's neighbors instead: a missing night
counts only if similar stars beside the target, on the same plate, were
seen. Nothing in items 1 to 6 ever looks at the survey samples. The
samples stay sealed until the test in item 9 is passed.

## 1. Choosing the neighbors

For each target, neighbors are chosen from the DASCH APASS catalog only,
using catalog values alone: position and blue magnitude. The target's
light curve is never consulted, so the choice cannot be tuned to the
answer. A neighbor must be:

- within 0.7 degrees of the target and within 1.0 mag of its catalog
  magnitude;
- more than 60 arcsec from the target itself;
- itself clear of company: no catalog star within 60 arcsec of it that
  is less than 2 mag fainter than it (a companion that close and that
  bright could spoil its measurements).

Up to 10 are taken, nearest first in the score
sqrt((distance / 0.5 deg)^2 + (magnitude difference / 0.5)^2).
The weights 0.5 and 0.5 are arbitrary and are locked as written.
A star with fewer neighbors simply has fewer; nothing is substituted.

## 2. What a neighbor says about a plate

Each neighbor's own light curve is reduced to one line per plate: was
the neighbor expected on that plate, and was it seen.

- Expected means the same rule that makes a row of the target a missing
  row: the plate's limit is listed, the plate passes the solution and
  color-term rules (C14, C15), it is not a meteor-trail or wrong-date
  plate, its camera has at least 20 detections of the neighbor, and its
  limit, corrected by the camera's shift, reaches at least 0.7 mag
  fainter than the neighbor's normal level.
- Seen means any row of that plate in the neighbor's table carries a
  magnitude, flagged or not. A rejected row still proves the star was
  there.
- A neighbor serves only if its own detections are steady: the scatter
  of its detections (1.48 times the median absolute deviation) is at
  most 0.3 mag.
- A camera on which the neighbor itself is missed on more than 10% of
  its expected plates says nothing for that neighbor: its plates on
  that camera are dropped from the record. (With fewer than 20 expected
  plates on a camera, the neighbor's overall rate decides instead.)

## 3. The vet: when a missing night counts

A missing row of the target counts only on a vetted plate: at least 3
neighbors were expected on that plate (item 2) and at least 80% of the
expected neighbors were seen. Everywhere below, "missing night" means
a vetted one. A plate the neighbors cannot vouch for is silent: it is
neither a detection nor a miss.

## 4. How often a normal star is missed

The miss model gives, for a vetted plate, the chance that a normal star
is missed anyway. It is a table over:

- the margin: the plate's limit minus the star's normal level, in the
  bins whose edges are 0.7, 0.8, 0.9, 1, 1.2, 1.5, 2, 3, 5 mag;
- whether every expected neighbor was seen, or only the 80% the vet
  requires;
- a factor per camera, measured the same way.

The model is built from finished stand-in stars only, never from survey
or test stars, and stand-ins that are missed on 10% or more of their
vetted plates are left out of it (item 6 covers those stars instead).
The model's rates are never taken below the floor of 0.01, and never
above 0.9 after the camera factor. The floor, the bins, the factors and
the table itself are part of the lock (item 8): the exact model file is
hashed, and the search refuses to run on any other.

The model used at the lock must be built from stand-in tables made with
the same row rules as the survey's tables (item 13). The missmodel.json
written during development was not (see review4.md, R2) and is a
development artifact, not the lockable model.

## 5. The chance rule

Within a run of nights (item 7), let K be the number of missed
camera-nights and E the sum over the run's camera-nights of the chance
that a normal star is missed on each: the model's rate for that
camera-night (item 4), plus the star's own quiet rate for that camera
(item 6), capped at 0.95 per camera-night. A camera-night that the star
was seen on contributes its rate to E and nothing to K. When a
camera-night has several plates, the largest of their rates is used:
the weakest plate governs. That is deliberate and conservative, and it
is part of this design, not an accident of the code.

The rule's statistic is S = K ln(K/E) - K + E (zero when K <= E). A run
that needs its missing nights (item 7) counts only if S reaches the
locked level G. S is a score, not a probability. Its meaning comes from
the stand-ins and the test, nowhere else.

## 6. The star's own quiet rate

Some stars are missed more often than the model expects even when
nothing is fading: they sit near a plate edge, or their catalog place
is slightly off. Each star therefore carries its own extra rate per
camera, measured from its own record with the run being judged left
out:

- The star's camera-nights, in time order, are cut into blocks of whole
  calendar years holding at least 5 camera-nights each.
- A block's value is (misses - expected) / camera-nights, where
  "expected" is the model's rate alone.
- The camera's quiet rate is the middle block value, blocks weighted by
  their camera-nights (the upper of two if they tie), and never below
  zero.
- A camera with fewer than 3 blocks left gets the same number worked
  out over all the star's cameras together.

The median of blocks is the point. A star that faded in two years out
of forty has two bad blocks; the middle block is an ordinary year, so
its other fades do not raise the rate its next fade is judged against.
That is the direct answer to version 3's failure, and it is why no
global missing share of the star is ever used.

## 7. What counts as an event

Runs and depths are version 3's, unchanged: a run is a stretch of at
least 5 nights, 180 days to 25 years long, whose median sits at least
0.7 mag below the star's normal level; the level before and after must
agree with the run's own base within 0.25 mag; the brightest quarter of
the run must sit at least 0.25 mag below base; the depth must be at
least 3 times the star's scatter outside the run; and at least two
cameras must contribute nights.

Two further rules:

- Second camera: leaving out the run's most-used camera (each of them,
  if cameras tie), the remaining plates must have a median at least
  half the depth below base; and if the run needs its missing nights,
  at least 2 of those plates must individually reach half the depth. A
  missing plate reaches exactly its own limit and no more: it supports
  a fade only down to the magnitude it could have seen. (The unfinished
  code credits a missing plate as infinitely deep. That is a named
  disagreement; see review4.md, R7. The code is brought to this page
  before the lock, and the development numbers are then re-run.)
- Needing missing nights: a run needs them if it has at least one
  missing night and no more than half its nights are detections at
  least the full depth below base. Only a run that needs them must
  pass the chance rule (item 5). A fade carried by its detections alone
  is an event whatever its S, and its S is not quoted as a
  significance.

Events are reported deepest first, up to 40 non-overlapping runs per
star. A set of events that the periodic rule (three or more faint
spells with near-equal gaps) flags as one pulsator is set aside:
reported separately, never counted as an event, in the test or in the
survey.

## 8. Thresholds and the lock

One number is chosen at the lock: G, the level of item 5. Everything
else in items 1 to 7 is fixed by this page. G is chosen by rule, not by
taste:

- G is taken from the ladder 3, 5, 7, 10, 14, 20.
- It is the smallest ladder value at which a frozen development run
  over the finished stand-ins (at least 4,000 stars, tables built under
  item 13's rules, miss model of item 4) finds missing-based events in
  no more than 1 stand-in star per 1,600 searched.
- If no ladder value meets that rate, version 4 does not go to its
  test; that is a fail before the test, and it is reported as one.

The lock is a file in this folder, published before the test set is
built. It records: G; the hash of the miss model; the hash of every
code file the search runs (item 13); the compiler and flags used for
the C code; and the pass mark of item 10. After the lock, no constant
in items 1 to 7 changes. A change voids the lock and, if the test has
been built, the test.

## 9. The test

The test is built by a separate session that does not write or tune the
search, from a new secret seed the search side never sees. Its key
(which star is planted, clean or trap, and every planted fade) is
hashed with SHA-256 and the hash is published in this folder, with the
test plan, before the search is run on any test input. The search side
receives test light curves in exactly the survey's formats and runs
them through the same entry point as the survey (item 13), once.

Composition, fixed here so the pass mark has a meaning:

- Planted stars: at least 200. Each carries exactly one target fade
  drawn from the same depth and length ranges as the development
  plants (0.7 to 3 mag, 0.5 to 15 years), planted in an ordinary
  stand-in. The known-star windows of Part A (RX Pup 1904.5-1909.5;
  HZ Her 1937.5-1945.5 and 1949.5-1957.5; V1223 Sgr 1937-1952, the
  windows whose plate counts were published in known_counts.csv) are
  entered in the key as planted rows whose target fades are those
  published windows, and count toward the 200.
- Clean stars: at least 100 unaltered stand-ins.
- Trap stars: at least 40, carrying the known traps of the earlier
  programs (blind plates, wrong dates, blends, plate-edge and
  catalog-position cases), built by the test session.
- No test star is chosen for having many neighbors. The neighbor-count
  distribution of the test set is published with the plan.

Scoring is score.py as written: a planted star is found if a reported
event shares at least 90 days with its target fade and at least half
the event's length falls inside the star's planted fades, each widened
by half a year. A clean or trap star is reported if it has any counted
event at all. score.py runs once; its verdict file is final. A search
run may be repeated only if it produced no events file at all (an
infrastructure failure), and any repeat is logged here.

## 10. The pass mark

The mark in test/pass_mark.json is endorsed, with the composition of
item 9 as its denominator:

- at least 145 of the planted stars found (at least 72.5% if the set
  is exactly 200; the plan restates the share for the set as built);
- at most 2 clean stars reported (at most 2%);
- at most 8 trap stars reported (at most 20% of 40; traps are built to
  bait the search, and some bait is expected to be taken, but the
  image check of step 5 in the survey's order of work is the second
  line of defense for exactly these).

If the built test is smaller than item 9 in any kind, the numbers above
are rescaled to the same shares before the lock, by the rule in this
item, and the rescaled mark is what is published. The mark never
changes after the lock.

## 11. Catch rates

Catch rates are measured two ways, both published:

- On the test's planted stars, by depth and length bins and by the
  groupings the key carries.
- On the development plants (repeated fades included), over the same
  grid, from the frozen development run of item 8.

Both are also reported split by how many neighbors each star has
(0-4, 5-7, 8-10). The development trials were run on neighbor-rich
stars, so their rates are an upper guide for neighbor-poor stars; the
survey's result must quote the rates beside the survey's own
neighbor-count distribution, not a single pooled number.

## 12. Pass and fail

Pass: the survey is unsealed and worked in the order already
published: catch rates, the search, comparison with the second
program, an image check of every counted event, two blind reviewers,
then the rates for dusty and plain stars. Nothing is called a
discovery at any point in that chain; what the survey can produce is a
rate, with its catch rates and false-alarm budget attached.

Fail (at the lock's stand-in rate, at the test, or on a voided lock):
the survey ends. Version 4 is reported as a method that did not work,
with the failing numbers published. There is no version 5 tuned on the
test, and the sealed samples are not searched by a successor method
under this project. That promise was made when version 4 was announced
and this page keeps it.

## 13. The search program (analyze4.py, to be written to this page)

One entry point runs the test and, later, the survey:

- It assembles the exact code set it runs (the fade, fade3 and fade4
  code, neighbors4, measure, and their companions) from this folder,
  verifies every file against the lock's hashes, and refuses to run if
  any differs, if the miss model differs, or if no lock file is
  present. G is read from the lock, never from a code default.
- Neighbor records and miss-model inputs come from tables built by
  measure.py's rules, the same rules for stand-ins, test stars and
  survey stars alike.
- For the test it writes one events file: code, start, end for every
  counted event (item 7), and nothing that was set aside. Set-aside
  events go to a separate file that score.py never sees.
- Every run writes its inputs' hashes, its code hashes, G, and the
  request count it used, to a run log in this folder.
- DASCH requests are spent through api.py, whose log is reconciled
  with the project's sync request ledger before any fetch phase, so
  the project's monthly cap, not the script's own cap, is the binding
  one. Neighbor downloads for survey stars happen only after a pass.

# Amendments (Claude, Dec 24, under Alex's standing approval)

Made before the frozen development run, before the lock, and before any
test star or survey star was searched. Each says what changed and why.

**A1 (13:15). Item 7: rules for variable stars are put back.** Item 7
says version 3's runs are unchanged but leaves out two of its rules.
Without them, pulsating giants would make false fades that ordinary
stand-ins can't show.

- Stars whose Gaia scatter is 0.08 mag or more need fades of at least
  2 years, not 180 days.
- The minimum depth is set for each scatter group (under 0.08, 0.08 to
  0.15, over 0.15) and is never under 0.7 mag. It comes from made-up
  pulsators by version 3's procedure, with at most 0.25 expected false
  fades per sample, using version 4's search on the plates and neighbor
  records of stand-ins.
- G is chosen first, by item 8's rule. The depths are then set at that
  G. Both happen in the one frozen run, and both go into the lock.
- Expected false fades from simulation and from unaltered stand-ins are
  reported separately.

**A2 (13:52). Items 9 and 10: the pass mark goes up, from 145 to 165 of
200 planted stars (82.5%).** At most 2 clean and 8 trap stars may be
reported, as before.

- Why: 145 was first worked out for 170 planted stars, where it meant
  85%. Out of 200 it means 72.5%. In the test session's practice sets,
  version 2, which failed its own test, would have passed that mark 19
  to 38% of the time and version 3 8 to 11%. At 165 both are under 0.1%.
- Cost to a good search: little. Two reference searches written by the
  test session passed 165 at least 98% of the time. A search that finds
  90% of these fades passes 99.6% of the time; one that finds 85%, 67%.
- Every target fade has enough plates to be found in principle: at
  least 10 useful nights on two cameras, with normal nights on both
  sides. That settles the worry that half the fades could not be tested.
- The test session has not read or run version 4's code, and the mark
  was chosen without knowing how version 4 does on such a set.

**A3 (13:52). Known limits of the test, stated in advance.** Its clean
stars come from the same finished stars used to develop the search, so
they are a weak check on false alarms; the unaltered stand-ins are the
main one. Few test fades are shallower than 1.5 mag, so a pass says
little about shallow fades. The search must be run without access to the
original curves of the test's stars, because comparing the two would
expose the planted ones.

The test plan is finished but stays unpublished until the lock, because
it says how many traps of each kind there are. Its SHA-256 now:
`668e30d0ac0326535181f5c934d653b69a6397c79b94a25d125468abf5925dbc`

**A4 (14:19). Item 7: when a run needs its missing nights.** The page says
"detections at least the full depth below base". It should say
"detections at least 0.7 mag below base", which is version 3's rule and
what the code has always done. The words were wrong, not the code. This
matters: read literally, the page would send more events to the chance
rule. Missing-night events are therefore those in which no more than
half the nights are detections at least 0.7 mag below base.

**A5 (14:19). Missing Gaia scatter** puts a star in the lowest scatter group.

**A6 (14:19). A known loss.** The periodic rule sets a star aside when three
or more fades happen to be evenly spaced. In the reviewer's made-up stars
with three random fades, that happened to 23 of 500. The rule stays; the
loss is stated.

**A7 (14:19). Neighbors stay at 10 per star.** That may take about 36,000
requests for the survey, more than half of a month's allowance. If
version 4 passes, part of the download may wait for the new month.
