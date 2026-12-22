# DASCH Candidate-Observation Menu

Prepared for Alex Dowlen, Dec 21, 2026. Five concrete next runs, each
sitting in a gap the current DASCH literature leaves open. Costs are
grounded in the pilot's measured rates (below), not in guesses about
the archive. Every candidate runs through the existing pipeline:
quality cuts -> anomaly statistics -> dossier -> blind Gemini Helium
critique -> adjudication (pilot-design.md, critique-stage.md).

## Pilot rates these costs are built from

Measured Dec 21, 2026 on this VM (README.md, pilot-design.md):

- One daschlab field session: ~517 sources in the APASS reference
  extract; one light curve ~1 MB, up to ~3,650 points over ~104 years.
- DASCH standard rejections removed 425 of 3,653 points (11.6% of all
  rows; 39.8% of measured detections) on the verification curve.
- A dense pilot field (500-5,000 sources): ~0.1-2 GB of tables, under
  5 GB total including cutouts; statistics are seconds per source and
  a full field screens in under an hour on one VM core.
- API access is anonymous and unmetered; daschlab caches every fetch,
  so re-screening an ingested field costs no new API calls.
- Cost unit used below: **fields** (one daschlab session each),
  **fetches** (one light curve per source), VM core-hours, GB stored.

For scale: Liu's Dec 2026 dimming search (below) covered 218,695
stars in 9,000 random fields - roughly 420 pilot-fields' worth of
sources. Nothing on this menu needs that scale to produce a result.

## Who is already working DASCH (the taken ground)

- **Liu 2026** (arXiv:2612.10405, Dec 7, 2026): first systematic DASCH
  search for completed years-long dimmings. Sample: 218,695 stars,
  **10 < B < 13.5, fields within 10 deg of the Galactic plane**,
  injected-event sensitivity to **1.0-2.5 mag dimmings lasting
  12-20 yr**. One survivor: YZ Cep (1.1 mag, 1924-1940). Everything
  outside that box - off-plane, fainter, shorter, smaller - is
  unsearched by him.
- **Branthin Labs** (Dec 2026): asteroid precovery on Harvard plates.
  Scanned **the ~3,000 brightest minor planets**, found 9 asteroids on
  12 plates (1907-1947), positions sent to the Minor Planet Center.
  Their own closing line: more will turn up, because they scanned
  only the brightest ~3,000, checking plates one by one.
- **Contact-binary eclipse timing** (recent work noted in our scan):
  century-baseline period-change timing for contact binaries is an
  active seam; a generic "period changes over a century" run would
  collide with it.
- **DASCH collaboration era** (Tang, Grindlay, Laycock et al.,
  2009-2013): variable searches were commissioning-era, **M44 field
  only**, on early data releases (large-amplitude variables, the three
  K-giant long-term variables, DASCH J0757's slow nova). DR7 (Dec 29,
  2024) has never had an equivalent all-sky-class screen.
- **VASCO** (Villarroel et al.): vanishing/appearing sources, but
  built on **USNO B1.0 (POSS plates, ~1949-1957) cross-matched
  against Pan-STARRS** - a two-epoch catalog comparison, not a
  DASCH light-curve search. Their headline result across 600M
  objects was no confirmed vanishing star, plus large transient
  candidate lists.
- **Single-object eruption notes**: DASCH J0757 (ApJ 2012) and the
  V840 Cen note (RNAAS 2025; two unreported outbursts, 1932 and
  probably 1984, found by hand on one star's DR7 curve). Proof the
  eruptions are in there; nobody has screened a whole class for them.

---

## Candidate 1 - The off-plane dimming search (Liu's missing half)

- **Observation:** Run Liu's experiment where he did not: search for
  12-20 yr, >=1 mag dimmings at Galactic latitude |b| > 20 deg.
- **Target:** All DASCH sources with B 10-14 in high-latitude fields;
  ~100-300 fields, ~50,000-150,000 sources (high-latitude fields are
  sparser than plane fields).
- **Why it is open:** Liu's sample was explicitly plane-only
  (|b| < 10 deg) and bright-only (B < 13.5). His paper frames itself
  as the first systematic DASCH dimming search; the off-plane sky,
  where an occulting-disk event is not buried in plane crowding and
  extinction, is untouched.
- **Method:** Liu-style sliding-window dimming detector on our Step 2
  statistics, meteor-series plates excluded and the trend required
  to survive with and without them (pilot-design.md cut 3);
  injection-recovery tests on our own fields to state completeness
  the way Liu did (his corrected pipeline caught 43-59% of injected
  events; ours must publish its own number).
- **Cost:** 100-300 field sessions and fetches; ~50-300 GB of tables
  worst case (sparse fields run well under the 2 GB/field ceiling);
  ~100-300 VM core-hours of screening, parallelizable across agents;
  triage and Helium critique only on the shortlist (Liu's 218,695
  stars produced one survivor - expect a shortlist in the tens).
- **What a hit looks like:** A YZ Cep analog off the plane - a star
  faint in every season for a decade-plus on plates deep enough to
  detect it throughout, confirmed on cutouts and against
  comparison stars. Even a clean null is a result: it extends Liu's
  occurrence rate ((1.3-1.7) x 10^-5 per star per century, plane) to
  the high-latitude population.
- **Publication route:** ApJ/AJ paper (or RNAAS for a single object),
  citing DASCH DR7 and the daschlab DOI per DASCH's Cite &
  Acknowledge page; candidate filed with AAVSO VSX.

## Candidate 2 - Eruption archaeology on the symbiotic-star class

- **Observation:** Pull the DASCH curve of every catalogued Galactic
  symbiotic star and screen for unreported outbursts.
- **Target:** The known symbiotic catalog (a few hundred objects,
  VSX/GCVS cross-matched), B ~10-16 at quiescence; ~300-2,000 fetches
  including close neighbors for the splitting check.
- **Why it is open:** Every DASCH eruption discovery so far is a
  one-star paper found by hand - J0757 in 2012, V840 Cen's 1932
  outburst in 2025 (41 plates, four telescopes, sitting unreported
  for 93 years). Symbiotic outbursts recur on decades timescales with
  1-3 mag amplitudes: exactly the signal our eruption window is
  built for, and exactly the class nobody has screened whole.
- **Method:** Existing eruption screen (sliding 1-yr windows,
  >1 mag and >5 sigma above the source median), with the two-plate
  corroboration rule and the red-emulsion caution applied per
  pilot-design.md; known outburst epochs from the literature masked
  first, so anything left is by construction unreported.
- **Cost:** The cheapest run on this menu. ~300-2,000 fetches, a few
  GB, single-digit VM core-hours. Feasible before any new hardware.
- **What a hit looks like:** A brightening episode on multiple plates
  from multiple series, absent from the object's published history -
  the V840 Cen 1932 pattern. One hit is an RNAAS note; several hits
  are a class paper on the true outburst duty cycle of symbiotics.
- **Publication route:** RNAAS per object; AAVSO VSX history
  revisions; ApJ if the class yield is high.

## Candidate 3 - Vanished stars, DASCH-native

- **Observation:** Find sources solidly detected early in the plate
  era that are absent from deep later plates and from every modern
  catalog - a vanishing search built on century light curves, not a
  two-epoch catalog diff.
- **Target:** Sources with repeated detections at B < 14 before
  ~1930 in fields this project has already ingested (piggyback on
  Candidates 1 and 5), extended to ~100-500 dedicated fields if the
  piggyback yield justifies it.
- **Why it is open:** VASCO searched USNO/POSS vs Pan-STARRS and
  found no confirmed vanishing star in 600M objects - but that
  method cannot distinguish "faded gradually over 60 years" from
  "catalog artifact," and it has only two effective epochs. A DASCH
  version requires the source to be present across many plates and
  years, then absent across many deep plates, with the deep-limit
  sanity cut and mandatory cutout inspection (pilot-design.md
  cuts 5 and Step 3) doing the work VASCO's cross-match could not.
  No DASCH-native vanishing search has been published.
- **Method:** Per-source epoch detection fractions (detected vs
  limiting magnitude per decade), requiring the late-epoch plates to
  reach at least 1 mag deeper than the source's early brightness;
  Gaia DR3 / APASS / Pan-STARRS counterpart check; cutouts of the
  last-detection and first-deep-absence plates are the gate.
- **Cost:** Near-zero marginal cost as a piggyback on fields already
  fetched for Candidates 1 and 5 (the curves are cached); a
  dedicated 100-500 field version costs the same per-field rates as
  Candidate 1. The real cost is triage: expect a long candidate list
  dominated by high-proper-motion stars and plate artifacts, which
  is what the dossier + Helium stage is for.
- **What a hit looks like:** A source present for decades, then gone
  on deep plates, no modern counterpart to B ~21+ - a failed-
  supernova / direct-collapse candidate of the kind VASCO was built
  to find. Realistic outcome is a vetted candidate list plus a
  defensible upper limit; both are publishable, and the candidate
  list itself is a community resource.
- **Publication route:** ApJ/MNRAS in the VASCO paper tradition;
  candidates shared with the VASCO collaboration's channels and
  AAVSO. (Framing discipline: this is a vanishing-star search. The
  claim made is only ever what the plates and catalogs show.)

## Candidate 4 - Asteroid precovery, the faint half

- **Observation:** Extend Branthin's plate precovery from the ~3,000
  brightest minor planets to the next brightness tiers - numbered
  asteroids ranked ~3,000-30,000 by absolute magnitude.
- **Target:** Numbered main-belt and Mars-crossing asteroids whose
  predicted plate-era brightness crosses the Harvard plate limits
  (B ~14-15 on the deep series); ephemerides from JPL.
- **Why it is open:** Branthin states the gap himself: only the
  brightest ~3,000 scanned, plates checked one by one, "thousands of
  plates still to go through." The un-scanned population is ~10x
  larger. Honest caveat: Branthin is actively working this seam
  (finds published Dec 3-10, 2026), so this is the one candidate
  with a live competitor; our edge is automation, not the idea.
- **Method:** This is plate work, not light-curve work - a new code
  path. For each asteroid x plate-epoch: JPL ephemeris at the plate
  midpoint, keep pairs within the plate footprint and above its
  limiting magnitude, then inspect the DASCH cutout at the predicted
  position for a source (or trail) matching the predicted motion,
  with same-field control plates where the spot must be empty.
  Survivors measured astrometrically against Gaia DR3.
- **Cost:** Dominated by plate-metadata and ephemeris queries plus
  cutout downloads, not by the statistics pipeline: budget a few
  hundred MB per hundred candidate pairs and days of wall-clock for
  the first 1,000 asteroids while the tooling is built. Per-object
  cost falls steeply once the checker exists.
- **What a hit looks like:** A confirmed precovery extends an
  asteroid's observed arc by 10-60+ years (Branthin's nine extended
  arcs by 10.1-63.7 yr). Arc extensions of that size materially
  improve orbits, including for near-Earth objects.
- **Publication route:** The fastest credit on this menu: positions
  submitted to the Minor Planet Center in ADES format (as Branthin
  does), published by the MPC; no journal paper required per find,
  with a methods paper once the automated checker has a track
  record.

## Candidate 5 - A long-period-variable census outside M44

- **Observation:** Build a century-baseline census of long-period
  variables (Miras and semiregulars) in rich fields the DASCH team
  never screened, and flag secular period changers.
- **Target:** ~20-50 dense fields away from the M44 commissioning
  region (e.g. Cygnus and other plane fields outside the first field
  screen's footprint), red high-scatter sources with B ~10-15;
  ~10,000-100,000 sources screened, LPVs expected in the hundreds.
- **Why it is open:** DASCH's own variable census was M44-only and
  ran on commissioning-era data and catalogs. The big Mira
  period-change studies (e.g. Templeton et al.'s 547 Miras) are
  built on AAVSO *visual* estimates, not DASCH's homogeneous plate
  photometry; Merchan-Benitez et al. (2023) assembled multi-database
  curves for 548 Miras but DASCH DR7 photometry at census scale is
  not in that literature. Contact-binary timing is taken (see
  above); the LPV seam next to it is not.
- **Method:** The pilot's scatter/Stetson screen to select variables,
  then Lomb-Scargle on the survivors (DASCH's baseline resolves
  100-1,000 day periods and their drift); period measured in
  era-split halves to catch secular change, with the meteor-plate
  trend guard applied. Cross-match against VSX so known objects
  calibrate the screen and unknown ones stand out.
- **Cost:** 20-50 fields at pilot rates: ~20-100 GB worst case,
  ~20-50 VM core-hours of statistics plus periodograms on the
  variable subset only. Runs on current hardware.
- **What a hit looks like:** Two products: new LPVs with century
  light curves (AAVSO-filable immediately), and period-change
  outliers - the ~1-2% of Miras whose periods drift measurably,
  candidate thermal-pulse objects, where a century of plates says
  what 30 years of CCD data cannot.
- **Publication route:** AJ/ApJ census paper; per-object data to
  AAVSO VSX; period-change outliers as a follow-up note.

---

## Recommendation order

1. **Candidate 2 (symbiotic eruptions)** - cheapest, fastest to a
   first citable result, and it exercises the full pipeline
   (including the Helium stage) on a class with proven in-archive
   discoveries.
2. **Candidate 1 (off-plane dimmings)** - the flagship: direct,
   defensible complement to a two-week-old paper, with a publishable
   null.
3. **Candidate 3 (vanished stars)** - run as a piggyback on 1 and 5
   from the start; promote to a dedicated run only if the piggyback
   shortlist has anything that survives cutouts.
4. **Candidate 5 (LPV census)** - steady, low-risk yield; good
   second field program once the first screen's false-positive rate
   is measured.
5. **Candidate 4 (faint precovery)** - real and valuable, but it
   needs a new plate-level code path and has an active competitor;
   schedule it as the tooling project, not the science opener.

## Sources

- Pilot measurements: this folder's README.md and pilot-design.md
  (Dec 21, 2026).
- DASCH field assessment: ~/workspace/research_notes/science-
  compute-neglect-scan-20261221-2323/report.md, section 1 (DR7:
  429,274 plates; 23,574,404,199 measurements of 252,458,490
  sources; light-curve DB ~7.2 TiB; route via daschlab, no
  gatekeeper).
- Liu, B. 2026, arXiv:2612.10405 - sample limits (218,695 stars,
  10 < B < 13.5, within 10 deg of the plane; 12-20 yr, 1.0-2.5 mag
  injections; one survivor, YZ Cep; rate (1.3-1.7) x 10^-5 per star
  per century).
- Branthin Labs, Dec 2026 - nine asteroids on 1907-1947 plates;
  ~3,000 brightest minor planets scanned; positions to the MPC.
  https://branthinlabs.com/research/harvard-asteroids/
- Villarroel, B. et al. 2020 (VASCO I, arXiv:1911.05068) and VASCO
  project summaries - USNO B1.0 vs Pan-STARRS, ~150,000 preliminary
  no-counterpart candidates from 600M objects, no confirmed
  vanishing star.
- Tang, S. et al. 2012, ApJ 751, 99 (DASCH J0757); Liller-object
  note 2025, RNAAS (V840 Cen, DOI 10.3847/2515-5172/aec2de);
  Tang, S. et al. 2010, ApJL 710, L77 (K-giant long-term variables,
  M44).
