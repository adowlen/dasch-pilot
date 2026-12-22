# Vanished-Star Screen Run Report - 2026-12-21

The non-detection analysis the first field screen did not run. That
screen's faint side used detections only (its report says so in its
limitations), so a real disappearance - which lives in the
limiting-magnitude rows - was invisible to it. This run implements
candidate 3 of `candidate-menu.md` (vanished stars, DASCH-native) on
the field already fetched for the field screen. **No discovery is
claimed. The screen produced one candidate flag; it was killed by
evidence at every subsequent stage, and the most valuable output is
the measured failure mode.**

## Data

- **RY Cnc field, cached pilot session** - all 517 APASS refcat
  sources, read directly from `session/lightcurves/*.ecsv`. No new
  API calls for the screen itself.
- 1,858,345 light-curve rows total: 131,723 detections and
  **1,726,622 non-detection rows, every one carrying a finite
  `limiting_mag_local`** - the dataset this screen exists to use.
- Additional fields were considered and deferred, with the reason
  recorded: a fresh field costs ~42 min of API fetch (the field
  screen's measured rate), and this run showed the binding
  constraint is not field count but per-source early-era coverage
  (only 105 of 517 sources are screenable at all - see below). A
  second field would double a denominator whose single flag was
  fully explained by a known failure mode. Queued for the scale-up,
  not skipped silently.

## Method (as run)

Code: `code/run_vanished_screen.py` (statistic),
`code/crossmatch_vanished.py` (modern-catalog cross-match),
`code/build_vanished_dossiers.py` (dossiers + cutouts). Per source:

1. Good detections: finite `magcal_magdep` surviving the pilot's
   cuts in design order (DASCH standard AFLAGS mask; 15-arcsec
   separation; SUSPECTED_DEFECT), counted on detections only.
2. Established early brightness: median of good detections in the
   early window (year <= 1935), requiring >= 8 detections spanning
   >= 4 yr ("strong multi-epoch"). Sources failing this are
   **not screenable** for vanishing - most of the field.
3. Late deep opportunities: rows in the late window (year >= 1950)
   with `limiting_mag_local >= M_early + 1.0`. A source is flagged
   only if those plates should have seen it and did not: **zero
   good detections anywhere in the late window**, with coverage
   guards from the menu and pilot-design.md cut 5 (>= 8 deep
   opportunities, >= 5 plates, >= 3 series, >= 10 yr span, >= 5
   after the last detection; depth counted to M_early + 3.5 for the
   sanity band).
4. Faded class (secondary tail of the same statistic): >= 3 late
   good detections, all >= 1.5 mag fainter than M_early.
5. Regimes: APASS stdmag < 9 (the field screen's unreliable
   bright-end regime) is segregated into its own candidate class
   rather than mixed with the main list.
6. Survivors of the screen are cross-matched against modern
   catalogs (Gaia DR3 via the ESAC TAP service - the route that
   works from this environment; VSX returned HTTP 403, recorded).
   Kill rules are mechanical: APASS stdmag or Gaia G within 1.0 mag
   of M_early kills; a counterpart >= 1.5 mag fainter in both
   survives; no Gaia counterpart within 10 arcsec survives.
   Dossiers follow the critique-stage.md checklist; survivors go to
   Gemini Helium for blind critique and written adjudication.

## Headline numbers

| | |
|---|---|
| Sources screened | 517 (all) |
| Rows processed | 1,858,345 (131,723 detections; 1,726,622 non-detections with limits) |
| Screenable (strong early detections) | **105** (20.3%) |
| Not screenable (insufficient pre-1936 detections) | 412 |
| Vanished-class flags, main list | **0** |
| Vanished-class flags, bright-end (stdmag < 9) | 1 (source 251) |
| Faded-class flags | 0 |
| Survivors after Gaia/APASS cross-match | **0** |
| Dossiers built | 1 (the killed candidate, as a calibration exercise) |
| Helium critiques | 1 - KILL, substantiated on adjudication |

The screenable fraction is itself a headline: in this field, four
of five sources simply do not have the pre-1936 detection density a
vanishing claim needs, whatever their later coverage. The early era
is the scarce resource in DASCH, not the late era.

## Era detection table (105 screenable sources, aggregated)

Deep opportunity = a row whose limiting magnitude reaches at least
1 mag below that source's own early median brightness.

| Decade | Rows | Good detections | Deep opportunities | Detections on deep rows | Detection rate on deep rows |
|---|---|---|---|---|---|
| 1880s | 420 | 124 | 162 | 93 | 57% |
| 1890s | 5,130 | 1,454 | 2,064 | 1,182 | 57% |
| 1900s | 47,872 | 7,424 | 13,843 | 6,104 | 44% |
| 1910s | 66,653 | 9,557 | 17,745 | 7,741 | 44% |
| 1920s | 48,917 | 5,419 | 12,352 | 4,530 | 37% |
| 1930s | 95,820 | 14,482 | 34,945 | 12,013 | 34% |
| 1940s | 73,737 | 8,116 | 24,706 | 6,867 | 28% |
| 1950s | 25,831 | 842 | 7,434 | 688 | 9% |
| 1960s | 2,583 | 1,013 | 1,343 | 842 | 63% |
| 1970s | 11,769 | 3,824 | 5,731 | 3,163 | 55% |
| 1980s | 12,369 | 3,289 | 5,480 | 2,583 | 47% |

Two cautions on this table. The detection rate is measured against
each source's own brightness, so it mixes stellar and instrumental
effects by construction; and the 1950s dip coincides with this
field's thinnest row coverage between the 1940s and 1960s plate
mix - it is a property of the plate population, quoted here because
any future vanishing claim in this field must be tested against the
per-source version of this table, not against a global rate.

## The one candidate: T139529631 (local_id 251) - killed at every stage

A Tycho star, APASS stdmag 7.70, squarely in the bright-end regime
the field screen already flagged as a different instrument. The
screen's flag, on its face, was spectacular: 53 good early
detections (median 8.16) through 1946, then zero good detections
across **583 late plates reaching at least 1 mag deeper**, on 21
series over 40 years. It is also, in every particular, an artifact:

- **The star never left the plates.** The late window holds 514
  *raw* detections (median mag 8.87). The vanishing exists only
  after the cut chain: the standard AFLAGS mask passes 8 of the
  514, the separation cut removes 7 of those (saturated-image
  centroid scatter; median separation 16.3 arcsec), and
  SUSPECTED_DEFECT removes the last one - a mag 8.97 measurement of
  the star on series ir plate 12506 in **1972**, identified during
  adjudication (below).
- **The rejection rate moved, not the star.** Standard-AFLAGS
  pass rates for this source: 6.96% of raw detections pre-1950 vs
  1.56% post-1950 (pooled z = 4.72). At 98.6% overall rejection,
  the difference between "detected for a century" and "vanished"
  is a 5-point shift in how often a saturated star's measurements
  survive quality cuts.
- **The showcase absence plate shows the star.** The first
  "deep absence" plate (ac 41466, 1950, limit 14.80) carries a raw
  detection of the star at mag 9.12, flagged TOO_BRIGHT among nine
  set bits, and its cutout has stronger central signal (contrast
  +558) than the last-detection plate's cutout (-125).
- **Modern catalogs close it.** APASS stdmag 7.70 is *brighter*
  than the DASCH early median 8.16; Gaia DR3 has the star at
  1.06 arcsec with G = 6.18. Cross-match verdict: KILLED on both
  mechanical rules.
- **The tell was in the early era too.** Its early detection
  fraction on deep plates was 0.02 - when "present," it survived
  the cuts 2% of the time. A source barely detectable when present
  cannot be shown absent; screen v2 gates on this (adjudication,
  builder requirements).

**Helium critique: KILL, substantiated.** The dossier (built with
the kill evidence included, as a calibration exercise for the
critique stage on a vanishing claim) drew a KILL recommendation.
Adjudication (`candidates/src_251_vanished_dossier.adjudication.md`)
ruled every load-bearing claim: the critique independently derived
the rejection-rate shift (z = 4.72, recomputed and confirmed),
caught by arithmetic alone (8 - 7 = 1) the hidden 1972 survivor the
dossier's autopsy line had left unidentified, and flagged two real
dossier presentation defects (a post-cut span printed in the
pre-cut section; the early-window definition unstated) plus the
broken comparison-star section (a builder bug: NaN APASS stdmag
passed the magnitude filter vacuously, so all three "comparisons"
were unusable). One critique speculation (cutout pixel polarity)
was ruled unverifiable and unnecessary. Net: the critique stage
earned its place on this claim type too.

## False-positive observations

1. **The cut chain can manufacture a vanishing at the bright end.**
   Saturation drives rejection rates of 94-99%; small era-to-era
   shifts in those rates move a bright source's post-cut detection
   count between "a few" and "zero" with no stellar change at all.
   The stdmag >= 9 segregation caught this candidate by design;
   the early-detection-fraction gate (observation in the
   adjudication) is the second lock.
2. **"Zero detections" must always be quoted with its cut stage.**
   251 has zero *good* late detections, 8 post-AFLAGS late
   detections, and 514 raw late detections. Any vanishing claim
   that does not publish all three numbers is not yet a claim.
3. **Deep plates are the worst plates for bright stars.** The
   deep-opportunity definition (limit >= M_early + 1) selects
   exactly the plates where a bright source saturates hardest.
   For bright-end work the depth margin needs an upper bound as
   well as a lower one; the screen's sanity band (to M_early +
   3.5) counted 84 of 251's 583 opportunities as in-band - still
   all raw-detected.
4. **Aggregate era rates hide per-source regime changes.** The
   field's deep-row detection rate falls from 57% (1890s) to 28%
   (1940s) and 9% (1950s) before recovering - plate-mix effects at
   population level. Per-source era tables (as in the dossier) are
   the only honest denominator.

## Yield estimate for scaling up

- Machine cost: ~5 min for the statistic on cached tables (pandas
  parse dominates), seconds per cross-match. As with the field
  screen, triage - not compute - is the binding constraint, and
  this screen's flag rate is far lower: 1 flag per 105 screenable
  sources, and that flag was in the pre-segregated regime.
- The scarce resource is pre-1936 detections: 20% screenable here.
  Fields chosen for dense early coverage (the menu's piggyback
  plan on Candidates 1 and 5) raise that fraction; nothing else
  does.
- Discovery yield, honestly: zero survivors in this field, and the
  one flag was an archetype, not a near-miss. VASCO's null across
  600M objects says the true rate is very low; this run's
  contribution is a working DASCH-native statistic with measured
  failure modes, which is what candidate 3 needed before any
  larger run is worth its triage cost.

## Limitations of this run

- **One field.** Every rate above is a single-field measurement,
  and this field's plate mix (notably the thin 1950s) is not the
  archive's.
- **Fixed era split** (early <= 1935, late >= 1950). A star that
  faded in the 1940s gap, or after 1935 with sparse early coverage,
  is outside the design; the faded class found no flags under
  these windows either.
- **VSX unreachable** (HTTP 403; Vizier/SIMBAD 404 earlier). Gaia
  DR3 via ESAC TAP worked and carried the cross-match, but "not a
  known variable" is established by no route here.
- **Cutouts remain a crude metric** (central vs border medians,
  centroid offset) - the same caveat as the field screen. For 251
  the decisive evidence was tabular and catalog-level; a genuine
  survivor would still need the centroided cutout treatment before
  any claim.
- **Comparison-star builder bug** (NaN stdmag) invalidated the one
  dossier's comparison section; fixed as a v2 requirement in the
  adjudication, not yet in code.

## Files

- `code/run_vanished_screen.py`, `code/crossmatch_vanished.py`,
  `code/build_vanished_dossiers.py` - the run's code.
- `runs/2026-12-21-vanished-screen/stats.jsonl` - per-source
  statistics for all 517 sources, with per-decade era tables.
- `runs/2026-12-21-vanished-screen/screen_summary.json` - funnel
  and aggregate era table.
- `runs/2026-12-21-vanished-screen/crossmatch.json` - the one
  candidate's Gaia/APASS/VSX record and mechanical verdict.
- `runs/2026-12-21-vanished-screen/cutouts_251.json` - cutout
  summaries for the last-detection and first-deep-absence plates.
- `candidates/src_251_vanished_dossier.md` - the dossier, with its
  `.critique.md` (Helium, KILL) and `.adjudication.md` alongside.
