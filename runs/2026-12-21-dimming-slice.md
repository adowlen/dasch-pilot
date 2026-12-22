# Off-plane dimming slice - run report (2026-12-21)

First slice of candidate-menu item 1: replicate Liu 2026's DASCH
dimming search (arXiv:2612.10405; |b| < 10 deg, B 10-13.5, 12-20 yr
dimmings, one survivor in 218,695 light curves) in the gap he left,
|b| > 20 deg. This is a 5-field slice of the 100-300 field program,
run to validate the method off the plane and to measure completeness
by injection-recovery, not to assert it.

**Headline: zero candidates.** 413 eligible sources, 310,905 sliding
windows tested, no source in any field shows a sustained dimming of
>= 1 mag lasting >= 5 yr under either detector version (see the v1/v2
story below). The near-miss analysis shows the null is not a gate
artifact: the deepest dimming window anywhere in the slice is
0.77 mag. There are no dossiers and no Helium critiques in this run
because there were no surviving candidates to build them for.

## Fields screened

Each field is a 3x3 grid of 850-arcsec daschlab patches (1600-arcsec
spacing, ~1.2 sq deg) except rycnc, the pilot's single M44 patch
(~0.2 sq deg). All fields are at |b| > 20 deg by construction.

| field | centre (RA, Dec) | b (deg) | census sources | fetched B 9.9-14.1 | eligible |
|---|---|---|---|---|---|
| rycnc | 130.05, +19.85 | +32.5 | 517 | 45 | 43 |
| virgo | 187.00, +12.30 | +74.2 | 1,987 | 129 | 98 |
| coma | 194.90, +28.00 | +88.0 | 2,089 | 178 | 80 |
| leo | 152.50, +11.90 | +49.3 | 1,980 | 127 | 106 |
| sgp | 13.40, -27.60 | -89.3 | 1,738 | 105 | 86 |
| total | | | 8,311 | 584 | 413 |

Fetched light curves: 1,566,991 rows, 618,166 detections, zero fetch
errors. Eligibility (applied after cuts): APASS stdmag in [10, 14],
>= 100 surviving detections, >= 100 non-meteor surviving detections,
baseline span >= 50 yr.

## Method

Cuts, in the field screen's design order, with rejection accounting
on detections only (the corrected dry-run accounting): standard
AFLAGS set (HIGH_BACKGROUND, LARGE_ISO_RMS, LARGE_LOCAL_SMOOTH_RMS,
CLOSE_TO_LIMITING, BIN_DRAD_UNKNOWN), the ~15 arcsec separation cut,
SUSPECTED_DEFECT. Median per-field detection rejection rate:
38-76% (coma highest; its extract is the most crowded of the five).

Detector: sliding windows of 5, 8, 12, 16 and 20 yr (the slice
widens Liu's 12-20 yr range down to 5 yr; the window set used is
recorded here as required), stepped 0.5 yr, over non-meteor
surviving detections. A window is accepted when: median depth
>= 1.0 mag against the out-of-window median; significance >= 8
(median-based standard error); >= 70% of in-window points more than
0.5 mag fainter than the out-of-window median; detections in
>= 50% of the window's years; no detection gap longer than 2.5 yr;
>= 2 distinct plate series each contributing >= 2 in-window points
at >= 0.7 mag per-series depth (the field screen's core lesson:
corroboration must cross plate series, not just plates); and a
completion test (baseline on both sides, side medians within
0.35 mag) recorded per window. Accepted windows are merged into
events per source.

## Detector v1, the diagnosis, and v2

Detector v1 additionally required the median limiting magnitude of
all plates in the window to reach the dimmed level (a plate-depth
gate). On real data v1 found zero candidates. Injection-recovery
(below) then showed v1 recovered only 69 of 264 valid injections
(26%), and a gate-by-gate diagnosis of the 195 misses
(`code/diagnose_injections.py`) found the plate-depth gate was the
first failing gate for 117 of them: the median limit over all
plates in a window is dominated by shallow patrol plates and sits
typically ~1.9 mag shallower than the dimmed level, so the gate
rejected real events wholesale. That gate was mis-designed - the
detections a window is built from are themselves measurements on
plates that reached the dimmed level, and the per-point
CLOSE_TO_LIMITING rejection is already in the standard cuts.

Detector v2 drops the limiting-mag gate and keeps every other
criterion identical; the limiting-mag values are still recorded per
event for dossier scrutiny. v2 was re-run over the saved survivor
arrays (no refetch; `code/rescreen_dimming.py`). **v2 also finds
zero candidates on the real data.** The v1 stats remain on disk
(`stats.jsonl`); v2 in `stats_v2.jsonl`.

## Injection-recovery (completeness, measured)

60 trials per field (300 total, 264 valid after requiring >= 8
injected points), durations drawn from {5, 8, 12, 16, 20} yr,
depths from {1.0, 1.25, 1.5, 2.0, 2.5} mag, injected into real
eligible sources with no detected event, recovered when a detected
event overlaps >= 50% of the injected interval.

| detector | overall | Liu box (12-20 yr, 1.0-2.5 mag) |
|---|---|---|
| v1 | 69/264 (26%) | 43/169 (25%) |
| v2 | 215/264 (81%) | 137/169 (81%) |

v2 by duration and depth (recovered/valid): at >= 1.25 mag,
recovery is 85-100% at every duration. The weak corner is exactly
1.0 mag at long durations (12 yr: 3/11; 16 yr: 6/11; 20 yr: 2/11),
where real scatter dilutes the measured window median below the
1.0 mag acceptance floor. Per-field v2 recovery: rycnc 48/60,
virgo 49/57, coma 36/46, leo 44/51, sgp 38/50.

Stated approximation: injections shift measured points but do not
simulate dropout (DASCH carries no per-detection plate limit for
detections), so recovery at the faint/deep corner is optimistic.
Liu reported 43-59% completeness in his box with a per-season
faintness criterion; the numbers are not directly comparable.

## Near misses (the null is real, not a gate artifact)

For every eligible source, the single deepest window (any duration,
>= 8 points) was recorded regardless of gates
(`code/dimming_near_miss.py`). Deepest per field:

| field | source | window | depth (mag) | notes |
|---|---|---|---|---|
| rycnc | APASS_J084109.6+195119 | 1952-1960 (8 yr) | 0.34 | cover 0.38, 0 series |
| virgo | APASS_J123027.7+114654 | 1891-1899 (8 yr) | 0.49 | cover 0.75, 0 series |
| coma | T199520291 | 1969-1974 (5 yr) | 0.56 | cover 0.40, 0 series |
| leo | N202300142 | 1891-1899 (8 yr) | 0.77 | cover 0.88, all 10 points faint, 1 series at depth |
| sgp | S0011112135 | 1953.5-1969.5 (16 yr) | 0.57 | 8 points only, cover 0.06 |

Nothing in 413 sources comes within 0.23 mag of the 1.0 mag floor.
The closest object, leo's N202300142 (stdmag 12.18), is an 1890s
8-yr, 0.77 mag depression on 10 points from effectively one series:
below the depth floor and below the corroboration bar, and not
close on either. **Most interesting candidate: none.** The honest
runner-up is N202300142 as a watch item if a future, deeper pass
lowers the floor, not as a candidate now.

## What the null means

At the injection-measured mean completeness (~0.81), zero events in
413 eligible stars gives a Poisson 95% upper limit of ~0.9% of
B 10-14 off-plane stars showing a >= 1 mag, >= 5 yr dimming within
their DASCH baseline. That is a weak constraint, and it is fully
consistent with Liu's in-plane rate: at his raw rate (1 survivor
per 218,695 light curves) this slice would expect ~0.002 events.
The slice's product is the validated off-plane pipeline and the
measured completeness curve, not a competitive rate. The full
100-300 field program is what turns this into a rate measurement.

## Cross-match status

No candidates survived, so no candidate needed a novelty check. The
route itself was established and is documented here because the
full program will need it: AAVSO VSX is unreachable from this
environment (Cloudflare 403 on detail pages, the API, and cone
search alike, with browser headers), and CDS services (VizieR TAP,
SIMBAD) are unreachable (disconnects and 404s). The working
substitute is ESA Gaia TAP: DR3 cone searches plus
vari_classification_result give variability classification for
cross-matched sources. It is a substitute, not an equivalent:
**had any candidate survived, its VSX/GCVS novelty would have
stood as UNVERIFIED** on the Gaia check alone. The dossier builder
(`code/build_dimming_dossiers.py`) implements the Gaia check and
states this in every dossier it writes.

## Limitations

- Detection-based detector: a star whose dimmed level falls below
  every plate limit in its window leaves no detections to measure
  and is invisible to this slice by construction. Liu's per-season
  formulation, which also uses non-detections, covers part of that
  regime; a non-detection-aware variant is the main methodological
  gap to close before the full program.
- Windows cap at 20 yr. A longer event (say 30 yr) is caught only
  if a 20-yr sub-window still shows >= 1 mag against the
  out-of-window median, which requires the star to return to normal
  inside the baseline; a still-dimmed-at-1989 star reads as a level
  shift, not an event. YZ Cep's 17 yr sits inside the window set.
- The red-emulsion / logbook-class check could not run (logbook
  class is masked in the light-curve table), same as the field
  screen.
- Completeness at exactly 1.0 mag depth is poor for long windows
  (see above); the occurrence limit inherits the mean-completeness
  simplification.
- APASS refcat only; ATLAS photometry deliberately unused (DASCH
  warns it can manufacture false long-term trends).

## Files

- Code: `code/run_dimming_screen.py` (screen + detector v1/v2),
  `code/rescreen_dimming.py`, `code/run_dimming_injections.py`,
  `code/diagnose_injections.py`, `code/dimming_near_miss.py`,
  `code/build_dimming_dossiers.py` (unused this run: no
  candidates), `code/probe_dimming_fields.py`.
- Per-field data under `runs/2026-12-21-dimming-slice/<field>/`:
  census.json, stats.jsonl (v1), stats_v2.jsonl (v2),
  injections.json / injections_v2.json, injection_diagnosis.json,
  near_miss.json, survivor arrays in `arrays/`.
- No dossiers, no critiques: no candidates. Nothing submitted,
  registered, or published anywhere; public reads and free-tier
  Gemini only (Gemini was not needed: no dossiers to critique).
