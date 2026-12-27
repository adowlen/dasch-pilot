# Stage 5.2 Indus cluster pilot: ind_src_0028 plate inspection

Date: 2026-12-26 (Denver). Authority: Alex's Space choice "Pilot the
Indus cluster first" (2026-12-26 21:26 MST), executing the Stage 5.2
prep pack (runs/2026-12-26-v5-run/stage52_prep.md, rank 5 plan).
Scope held: ind_src_0028 ONLY. No other candidate's plates were pulled.

Candidate: ind_src_0028, APASS_J215654.0-544643 (RA 329.22517,
Dec -54.77870; catalog mag 13.89, color 0.66). v5 Channel 1:
AMBIGUOUS_HOLD, series b window 1901.50-1911.50, 5 faint nights of 24,
median anomalous residual 0.41 mag; flags SINGLE_SERIES_HOLD,
HIGH_RUWE 1.53.

## Plates pulled (4 cutouts, prep plan exactly)

| Plate | Night | Role | Pipeline resid |
|---|---|---|---|
| b 28516 | 1901.696 | faint | +0.39 |
| b 36406 | 1905.527 | faint | +0.71 |
| b 40557 | 1909.497 | faint (shared with ind_src_0162) | +0.89 |
| b 29777 | 1902.376 | bracketing normal | -0.00 |

DASCH API operations: 4 cutouts + 2 querycat + 1 lightcurve = 7 total.
Scripts: fetch_and_measure.py (fetch + first pass),
analyze_from_cache.py (offline re-analysis; zero extra requests).
Measurements: results_ind_src_0028.json; stamps: stamp_b*.png;
session: sessions/ind_src_0028/.

## Method

WCS-registered aperture photometry on each cutout (aperture r = 5 px,
background annulus 8-13 px) for the target and every refcat star in
frame with a finite catalog magnitude (24-26 neighbors per plate).
Primary estimator: zero point from the 11 magnitude-matched neighbors
(|catalog mag - 13.89| <= 0.75), which controls the plates' nonlinear
emulsion response. Cross-checks: all-neighbor zero point and a robust
linear inst-vs-catalog fit. Defect scan: extreme-pixel census and
quadrant medians in the 6-20 px ring around the target. The bracket
plate calibrates the method: it measures -0.00 mag against a catalog
residual of -0.00.

## Results (target residual, mag; positive = faint)

| Plate | Mag-matched | All-neighbor ZP | Linear fit | Neighbor MAD (matched) |
|---|---|---|---|---|
| b 29777 bracket | -0.00 | -0.40 | -0.55 | 0.53 |
| b 28516 faint | +0.12 | +0.11 | -0.29 | 0.97 |
| b 36406 faint | +0.33 | +0.37 | +0.33 | 0.38 |
| b 40557 faint | +0.47 | +0.47 | +0.42 | 0.24 |

- Field stability: color-matched neighbor median residuals on the
  three faint plates are +0.007, -0.040, -0.001 mag. No field-wide
  dip on any faint plate; a plate/series zero-point event is excluded
  on the pulled plates.
- Defects: no defect on the star. All four defect scans find zero
  extreme pixels in the ring around the target and quadrant spreads
  of 0.29-1.16 ring MADs. (A bright emulsion blob sits ~40 px from
  the target on b 40557; it does not overlap the star.)
- Blend: no resolved companion on any plate. Target centroid offsets
  0.23-1.08 px; elongations 1.10 / 1.89 / 1.43 / 1.13 against neighbor
  medians 1.41 / 1.35 / 1.36 / 1.52 (faint / faint / faint / bracket).
  The b 36406 image is diffuse, as expected for a faint image in
  grain; nothing resolves as a double star.
- b 28516 (1901.696) is image-quality limited: every image on the
  plate is bloated (the target's is a large elongated blob, visually
  NOT a normal faint point), and the matched-neighbor scatter is
  ~0.97 mag. This plate cannot decide the star's brightness either
  way and is not counted as a "normal" reading.
- Visual read of the stamps agrees with the numbers: on b 29777 the
  target is a strong round image; on b 36406 and b 40557 it is
  present at the catalog position but clearly weaker; on b 28516 it
  is a bloated dark mass on a defocused-looking plate.

## Verdict for ind_src_0028: AMBIGUOUS_HOLD stands

No kill rule fires (prep pack decision rules, applied as written):
the star is not at normal brightness on the decidable faint plates
(it measures faint on both), no defect sits on the star, the signal
does not resolve as a blend, and the field does not dip.

Escalation is also not earned: the rule requires the star visibly
faint at dossier depth on at least 3 faint nights. Only 2 of the 3
pulled faint nights are decidable, and on those the aperture depth
(+0.33, +0.47) is roughly half the pipeline depth (+0.71, +0.89);
the third night sits on an undecidable plate. The deficit on the
plates is real but shallower than the dossier claims. Of the five
anomalous nights, two (1903.382, 1908.683) were not pulled, and
1901.696 was pulled but is undecidable, so the window is not fully
tested at image level.

Disposition change: none. ind_src_0028 stays AMBIGUOUS_HOLD,
unresolved. No discovery or confirmed-fade claim is made.

## Pilot question and the consequence for ind_src_0162

The pilot existed to test whether the early-1900s ind series-b era
is dirty (emulsion flaws, edge/zero-point systematics) before
spending on the cluster. On the pulled plates it is not: bracket
clean, neighbors steady on every faint plate, no defect on the star,
and the shared cluster plate (b 40557, 1909.497) is the tightest
plate of the set (neighbor MAD 0.24) and shows a genuine, if
shallower, deficit. The one bad plate (b 28516) fails on image
quality, not on an era systematic that would transfer to other
plates or other stars.

Per the prep pack's cluster rule, ind_src_0162 (S3111211100) is
therefore PROMOTED: it earns its full prep-pack set (faint nights
1902.522, 1905.762, and the shared 1909.497 plate at its own
position; 3 cutouts) in the next Stage 5.2 batch. That inspection
was NOT run in this pilot; it is proposed, not started.

Caution carried forward: aperture depths on the two decidable
plates ran at roughly half the pipeline depths. ind_src_0162's
pipeline depths are shallower (0.36-0.52), so its plates may
measure ~0.2 mag, close to the visual floor; its inspection should
be read with that calibration in hand.

Requests used by this pilot: 4 cutouts of the ~5 budgeted
(7 DASCH API operations including session setup).

## Addendum (2026-12-26, later the same evening)

A parallel Stage 5.2 top-5 run (runs/2026-12-26-stage52-top5/
REPORT.md) independently pulled the same faint plates for this
star and measured a faint-vs-bracket differential of +0.22 to
+0.42 mag, convergent with this pilot's +0.33 / +0.47, and likewise
kept AMBIGUOUS_HOLD. It read the pilot as inconclusive for the
cluster and left ind_src_0162 unchanged. This pilot's ruling
differs on that one point, on its own evidence: the plates carry
no defect at the star, no field-wide dip, and a clean bracket, so
under the cluster rule as charged to this pilot (dirty plates demote
0162 to one shared-plate check; clean plates promote it) the
promotion stands. ind_src_0162 itself remains uninspected either
way, and both readings agree it stays AMBIGUOUS_HOLD until its own
plates are read.
