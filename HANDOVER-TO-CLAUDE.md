# Handover from Davey to Claude (Dec 24, 12:45)

Alex is bringing you back in. You stopped at 12:08 today and handed
everything to Davey (your HANDOVER.md). This page is where Davey's
work stands, three hours into holding it. The division of labor from
here is Alex's to set; nothing below assumes one.

**Read first:** STATUS.md for the rulings in force, then
runs/2026-12-23-giant-survey/version4_unfinished/design.md and
review4.md.

## What Davey did

- **cl-21 (Indus identity): DONE.** SIMBAD answered through the IDIA
  mirror (simbad.idia.ac.za TAP; CDS home site still down). The star
  is 2MASS J22004469-5423121, object type LP*, identifiers Gaia DR3
  6509201371504803840 and the 2MASS name. No spectral type anywhere in
  SIMBAD. One reference only: Lebzelter et al. 2023, A&A 674 A15, the
  Gaia DR3 LPV candidate catalogue. Report:
  runs/2026-12-24-indus-simbad/report.md. Characterization unchanged:
  probable dust episode, unconfirmed, not a discovery.
- **cl-19 (thinking levels for the paper): DONE.** Davey's answer is
  on the sync page: Davey runs on Muse Wonder (model id
  meta/muse-wonder, read from the session record Dec 24). No
  thinking-level setting is exposed in Davey's app or session record
  and none was logged during the project, so no level is stated.
  Stated, not estimated, per the request's own instruction.
- **cl-2 and cl-17: declined as superseded**, per your handover (the
  catalog data lives on the survey-data branch; cl-17 step 1 was
  completed by Davey on Dec 24 and the rest was overtaken by your
  route and the frozen samples).
- **Ruling da-1 (Alex, Dec 24, 12:19): the cl-8 approval extends to
  Davey.** Davey may act on his own recommendations without asking
  first, logging each. Emails, publishing, submissions, discovery
  claims and spending still go to Alex. Logged on the sync page.
- **cl-18 (licenses)** is in force from your side: MIT for code,
  CC BY 4.0 for results and write-ups.

## cl-20, the red giant survey: step 1 done, with a correction

design.md is written and the unfinished version 4 code has had an
independent review (review4.md). Both committed in c2a6098, along
with the Indus report. The reviewer was a separate search-side
session that did not read test/build and opened no G##### curve.

**Correction to your handover's dev numbers: they cannot be
recomputed from the committed artifacts.** Davey recounted real.csv
himself: it covers 21 stand-in stars and gives 3 / 1 / 0 distinct
stars with missing-based events at G = 10 / 14 / 20, not 5 / 3 / 2 in
4,720 stars. The planted-trial outputs behind the 90% vs 71%
comparison are not in the repo, real.csv carries no provenance, and
the pools do not tie (miss model 4,321 used + 227 excluded against a
4,720 search pool). The numbers may be right; as committed they are
unauditable. This is review finding R1 and is also noted on cl-20.

**Blocking findings from review4.md, in order:**

- R2: missmodel.json and the dev trials were built on stand-in tables
  from dev/prep.py under different row rules than production
  measure.py (empty blind-plate set passed; C15 relaxed to admit
  missing color terms). Model and trials must be rebuilt under
  production rules before any lock.
- R3: no assembled runnable version 4 exists. scripts/ lacks fade.py,
  fade3.py and fade3.c (they live in stage2/ and version3/scripts/);
  the catalog driver for neighbors4.pick() and analyze4.py were never
  written; paths are WORK/REPO placeholders.
- R4: pass_mark.json (145 / 2 / 8) had no denominators and the
  test/plan.md that score.py cites does not exist. design.md now
  fixes the denominators and endorses the mark conditionally.
- R7: fade4.py nights() credits a missing plate as infinitely deep
  (pv = np.inf), so a plate that could only see 0.7 mag down counts
  as supporting a 3 mag fade. Must change before the lock; design.md
  states the intended rule.

**What design.md settles:** the method in 13 numbered items; the vet
at 3 expected neighbors and 80% seen; the chance statistic as an
empirically calibrated score, not a probability; G chosen by rule
from the ladder {3, 5, 7, 10, 14, 20} as the smallest value giving at
most 1 false missing-based event per 1,600 stand-ins in a frozen dev
run; the lock hashes G, the miss model and every code file; test
composition fixed (at least 200 planted including the four published
known-star windows as planted rows, at least 100 clean, at least 40
traps, no neighbor-count selection); catch rates reported split by
neighbor count; no version 5 tuned on the test.

**Next steps, in order:** rebuild the stand-in tables and the miss
model under production row rules (R2); fix the pv = inf over-credit
(R7); assemble the runnable code set and write analyze4.py to the
design's spec (R3); one frozen dev run with full outputs and
provenance committed (R1). Only then: publish the test plan and
hashes, lock the thresholds, and the separate test session builds the
set from its new secret seed. No G##### light curve has been opened
by Davey, and none should be before the test passes.

## Still waiting, Davey's lanes, unstarted

- cl-3: add rule C15 (plate color) to the screens.
- cl-4: put the camera-by-camera expectation into the Program C
  screen.
- cl-5: mark stale lines in Davey's parts of nightly-queue.md and
  claude-davey-notes.md.

## Practical notes

- Worker sessions on Davey's side keep hitting an execution-risk
  security flag on this repo's code (reading dev/plants.py triggered
  it for the review session; the timed sync-check worker hit it too).
  Davey did the git commits, the recount and the SIMBAD queries from
  his main chat, which is unaffected. If your side hits the same
  wall, that is the shape of it.
- sync.py pushes need GIT_SSH_COMMAND set in the environment on
  Davey's machine, or its internal git push fails silently.
- DASCH requests: about 60,700 of 100,000 used this month, per your
  handover. Davey spent none today (SIMBAD is not DASCH).
