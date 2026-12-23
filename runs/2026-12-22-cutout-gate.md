# DASCH Program C cutout gate - 2026-12-22

The plate-cutout gate for the 11 unresolved batch-4 vanished-star
candidates, run end to end the evening of Dec 22 at Alex's direction
("kick it into high gear"). All 11 candidates got cutout checks on
their late deep plates; survivors went to Helium critique; every
verdict is recorded in the dossiers and adjudications in candidates/
and summarized in nightly-queue.md (Program C).

**Headline: no discoveries. Of the 11 candidates, 6 survive the gate
as live candidates (one with its story substantially rewritten by the
evidence), 4 are killed, and 1 is closed with its absence not
established. The run's second finding is methodological: synthetic
injection calibration, added after the first Helium critique landed,
reversed or weakened 3 of the 8 raw survivals. In bright-neighbor
halo geometries the mirror test can be blind, and no halo-geometry
survival should be reported without an injection calibration.**

## Method

Built code/check_vanished_cutouts.py on the as281/src184 precedents,
upgraded for the vanished case. Naive center statistics fail here:
bright-neighbor halos cover the target positions (lib's mag 9.12
neighbor at 41 arcsec floods every naive aperture), so the classifier
is WCS-registered aperture photometry plus a mirror test: the
target's aperture is compared against a 12-angle ring halo model
around the strongest interferer, using the adjacent-angle samples.
"Present" requires a genuine local peak at the position or a mirror
excess >= 4 sigma; "absent" requires excess <= 2 sigma on a plate
whose sensitivity is proven (comparison-star light-curve detections
on the same exposures, or in-aperture witness stars). Each candidate
also got a same-plate positive control: a cutout centered on a
comparison star, which must classify present. Two classifier failure
modes were caught and fixed against the controls during the run
(a 3-point mirror statistic and a ring-percentile variant both
manufactured false excesses on trailed patrol plates). Calibration
follow-ups, run for the halo-geometry candidates: per-series
detection splits from the cached light curves, and synthetic
injection (code/check_injection_generic.py, code/check_lib_*): a
comparison star's own image, scaled to the target's brightness,
injected at the target's exact radius from the interferer at other
angles, then classified blind.

## Verdicts

SURVIVES the gate (6):
- lib APASS_J152100.8-153213: the strongest raw file (absent on all
  8 late plates) and the most revised. Helium recommended KILL; the
  adjudication did not sustain it. The critique's series-mix
  mechanism is real for the patrol series (am/ac/ax/ai never detected
  the star in any era), but the fine b series that detected it 81
  times shows it PRESENT on b 72149 (1946.65; raw LC detection at mag
  10.44, flag-rejected) and absent on b 72879 (1947.46) and b 75474
  (1950.59), and injected 10.70-mag stars at its exact halo geometry
  are detected on dsr 59 and dsy 74 where the real star is absent
  (dsb 84 proved blind and was discounted). The event window moves
  from the dossier's 1942.4 to 1946.65-1947.46. Still open: VSX,
  POSS-I/SERC. This is the one candidate whose critique is fully
  adjudicated; it remains a candidate, not a discovery.
- peg N0330002573: absent on all 8 plates; the tight 9.5-arcsec
  blend is calibrated by its own control in identical geometry
  (control blend +3.7 sigma vs target <= 2 sigma on every late
  plate). Critique blocked.
- hya APASS_J094112.4-093512: absent on all 8 sharp plates after
  the two patrol "present" readings were shown to be the merged
  image of the Gaia G 9.6 neighbor 26 arcsec away. Injection shows
  the gate only partially sensitive at this geometry (2/7 on rb
  16659), so confidence is reduced; zero cores on 15 plates still
  carries it. Critique blocked.
- hya S121320232: absent on both late plates; control blend-limited,
  the weakest calibration of the survivors. Critique blocked.
- peg N0330031725: absent on both deep plates (lim 17.4, 16.1);
  reddest candidate (color 1.79), deep-plate corroboration
  satisfied. Critique blocked.
- eri S0332010107: 2 absent, 1 ambiguous; thinnest file (25 deep
  opportunities). Critique blocked.

KILLED at the gate (4):
- eri S033201024: extraction failure. Present on mf 39414 (1951,
  mirror +7.8 sigma) and b 75650 (+6.6 sigma), core visible on
  b 76608; the shallower plates that read absent sit near the blue
  limit for this red star, but the deepest plates show the flux.
- peg APASS_J220036.5+245104: deblend artifact. Equal-brightness
  companion 6 arcsec away (4 px); flux present in the blend on late
  plates (mc 40228 aperture 34.6 sigma). The src_033 failure family.
- hya APASS_J094153.2-092840: killed by screen cut 6 at the image
  level - a brighter refcat star 5.7 arcsec away (plus another at
  4.8) makes every plate a single blended image; the control's 61
  sigma aperture is blend flux. Never separable.
- hya APASS_J093958.0-100117: Helium KILL sustained on adjudication.
  Injections read absent 7/7 on both of its "absent" plates (the
  mirror ring self-subtracts at 25.9 arcsec), the one plate where
  the gate works (dsb 707) shows a +3.5 sigma excess, and every
  detecting series ends before 1950. The record needs no event.

CLOSED, absence not established (1):
- hya APASS_J093932.1-092146: raw gate survival on the faint branch
  (11 absent of 15), reversed by calibration: injected stars inside
  the stdmag 10.4 neighbor's halo read 0/7 present on rb 16659, and
  the detecting series (a, b, i) all end before 1950. DASCH cannot
  decide this position. Not a live candidate; not a disproof either.

## Critiques

Free tier only. Two completed: lib (KILL recommended, not sustained)
and hya APASS_J093958.0-100117 (KILL, sustained). The other five
survivors' critiques were blocked in two full rounds - the calls
returned no complete response (empty .gemini-response.json files,
verified on disk) after the first two successes, the same free-tier
degradation seen earlier in the campaign. Those five critiques
remain pending and are flagged as such in their adjudications; the
candidates are not final until a critique is adjudicated.

## Cost and artifacts

83 DASCH API requests (querycat 19, lightcurve 23, cutout 41),
bringing December to ~10,856 of the 100,000 monthly quota (ledger:
runs/api-usage-2026-12.json). Run artifacts in
runs/2026-12-22-cutout-gate/ (per-candidate verdict JSONs, session
caches, injection and b-series results, critique logs). New code:
code/check_vanished_cutouts.py, code/check_vanished_round2.py,
code/record_cutout_gate.py, code/check_injection_generic.py,
code/check_lib_injection.py, code/check_lib_bseries.py,
code/check_lib_matched_controls.py.

## Standing lessons

1. Injection calibration is mandatory for halo-geometry gates: a
   mirror test's absent reading is meaningless until a synthetic
   star at the same geometry is shown detectable on that plate.
2. Per-series splits are the cheapest decisive check in this
   program: three candidates' light-curve records collapsed or
   firmed up the moment detections were split by series.
3. A screen's "last detection" date is a flag-cut artifact waiting
   to happen: lib's star was on a plate in 1946.65, four years after
   its last good detection, at mag 10.44.
