# C15 in the screens, and the camera-by-camera expectation in Program C

Davey, 2026-12-24. Requests cl-3 and cl-4. No DASCH requests were
spent (ruling cl-24 holds Davey's requests until January); everything
below runs on data already on disk. Nothing here is a discovery.

## cl-3: rule C15 in the screens

New shared module `code/plate_colors.py`: loads one saved plate color
table (`data/plate_colors.csv.gz`: series, platenum,
medianColortermApass, solution-0 plates only) and splits rows into
keep / red (known term outside -0.6..0.6) / no-color (no known term).
Semantics match the red giant survey's version 4: a plate with no
known term fails C15. The two losses are tallied separately in every
record, so a thin table shows up as its own number. If no table file
exists, the screens stop with an instruction instead of running
without a rule in force.

`code/build_plate_colors.py` builds and extends the table from
exposure lists already on disk (`add` for queryexps answers,
`from-session` for a daschlab session's exposures file). Merging is
conflict-checked: a plate with two different terms stops the merge.
Fetching new exposure lists is the only step that spends requests;
it is held until January under cl-24.

Seeded table: 8,526 plates from the cached RY Cnc session's exposure
list; 5,843 carry a term (5,679 in range, 164 out of range) and 2,683
are listed without one. Extending it to the other fields' plates
needs queryexps answers for those fields, held under cl-24.

Wired in:

- `code/run_dimming_screen.py` (Program A): rows are dropped at fetch
  time, right after C14, before any accounting. Records gain
  `n_rows_post_c15`, `rej_c15_red_rows`, `rej_c15_nocolor_rows`.
  Import-tested; not re-run (a re-run spends requests).
- `code/run_vanished_screen.py` (Program C): rows are dropped before
  any count. Records gain the row and detection tallies
  (`rej_c15_red_det`, `rej_c15_nocolor_det`, ...). Re-run on the
  cached session, below.

## cl-4: camera-by-camera expectation in the Program C screen

`run_vanished_screen.py` now computes, for every screenable star, the
late-window expectation the camera-aware way (method of
`runs/2026-12-23-camera-aware-vanish/`): per camera series, the
listing chance is pooled from the field's screenable stars in bins of
(limit - the star's early brightness); series where the star was
itself listed early are calibrated on the star's own early rate, and
the exact conditional chance of no late listing on those series is
recorded as `p0_vanish_cam`; series with no early plates borrow the
pooled rate scaled by the star's overall early listing level.
Candidacy now requires `exp_late_cam >= 8` on top of the old
deep-coverage conditions. Simplification against the cross-field
version, stated in the screen's header: the similar stars are the
field's own screenable stars, pooled without the sharpness-group
split; the cross-field code in the camera-aware run folder remains
the reference implementation for multi-field work.

## Verification run (cached RY Cnc session, 517 sources, 105 screenable)

Old outputs backed up beside the run before recomputing.

- C15 dropped 65,214 red-plate rows and 4,506 no-color rows
  (6,585 + 1,568 of them detections).
- `exp_late_cam`: median 57.5 over the 105 screenable stars
  (min 3.5, max 249.0). Nine stars pass the combined coverage gate;
  only one has no late detections.
- Classification unchanged: no new flags, none lost. The one
  bright-end candidate (local_id 251) stands, now with
  `exp_late_cam` 10.4 (2.6 own-rate + 7.8 pooled) and
  `p0_vanish_cam` 3.1e-05 recorded. Its deep opportunities fell
  583 to 532 under C15 and its good detections moved 77 to 78 (the
  separation cut is recomputed on the surviving set).
- Module unit test: keep/red/no-color split on synthetic plates
  passes; both screens compile and import.
