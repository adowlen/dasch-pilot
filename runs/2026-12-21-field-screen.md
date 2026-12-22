# Field Screen Run Report - 2026-12-21

First real DASCH pilot screen, run at Alex Dowlen's direction ("Let's run
it", Dec 21, 2026). Purpose, per the pilot design: not to bet on one
signal class, but to measure candidate yield and false-positive / triage
rates across all three signal types (long-term trends and dimmings,
one-off eruptions, high-scatter variables) on one bounded field. This
report is that measurement. **No discovery is claimed for any source in
this run.** Every candidate the screen produced is accounted for below,
and every one is either refuted by evidence inside its own dossier or
left explicitly unresolved.

## Field

- **RY Cnc field**: the daschlab session built for the pilot's
  verification query (target V* RY Cnc, APASS reference catalog). The
  session's refcat extract holds **517 sources**; the screen fetched
  **all of them** - no subsetting was needed, which makes the
  look-elsewhere accounting exact rather than estimated.
- Field center approx. RA 130.0 deg, Dec +19.8 deg (Cancer); 13,431
  relevant exposures in the session.
- Why this field: it was already cached and verified end-to-end by the
  pilot, its extract size (517) sits in the target range, and using it
  makes this run directly comparable to the RY Cnc verification numbers.

## Method (as run)

Code: `code/run_field_screen.py` (fetch + cuts + statistics),
`code/analyze_screen.py` (noise model + candidate flags),
`code/build_dossiers.py` (dossiers). Per source:

1. Fetch the light curve via daschlab (one API query per source;
   ~4.8 s average fetch+process; the whole field took ~42 min of
   machine time on this VM, essentially all of it API fetch).
2. Quality cuts in the design's order, counted per cut **on detections
   only** (the corrected accounting from the dry run):
   DASCH standard AFLAGS (the same mask `apply_standard_rejections()`
   uses: bits 7/12/13/14/16, 1-based), then separation > 15 arcsec from
   the source's mean surviving position, then SUSPECTED_DEFECT.
3. Statistics on surviving detections: robust scatter vs an empirical
   noise model (median robust sigma in 0.5-mag bins of the field's own
   screened population), chi-square vs constant on error-bearing
   points, Stetson J/K on <= 5-day pairs, eruption search (points
   > 1 mag and > 5 sigma above the median, grouped within 1 yr,
   corroboration = >= 2 points on >= 2 distinct plates), faint episodes
   (same construction at > 1.5 mag below the median), and Theil-Sen
   century trends computed with all plates and with meteor-series
   plates excluded.
4. Candidate rules: scatter = excess scatter >= 2.0x the noise model
   AND reduced chi-square >= 3 on >= 30 error-bearing points;
   eruption / faint episode = a corroborated group; trend = both plate
   sets agree in sign, |slope| >= 0.005 mag/yr (0.5 mag/century) without
   meteor plates, 95% CI excludes zero. Candidacy required >= 100
   surviving detections.

## Headline numbers

| | |
|---|---|
| Refcat sources fetched | 517 (all) |
| Fetch errors | 0 |
| Light-curve rows processed | 1,858,345 |
| Detections (finite `magcal_magdep`) | 131,723 |
| Sources with no detections | 3 |
| Sources below the statistics threshold (< 20 surviving detections) | 395 |
| Sources screened (>= 20 surviving detections) | 119 |
| Candidate-eligible sources (>= 100 surviving detections) | **75** |
| Surviving detections, all sources | 56,550 |
| Median detection rejection rate (screened sources) | **55.5%** (10th-90th pct: 34-75%) |
| Candidate flags | 6 (4 eruption, 1 scatter, 1 faint episode, 0 trend) |
| Dossiers built | 5 |
| Candidates surviving dossier scrutiny as plausible unknowns | **0 confirmed; 1 unresolved** |

The rejection rate deserves a plain statement: DASCH's own standard
flags plus the design's two extra cuts remove over half of all measured
detections for a typical source in this field, and 85-98% for the
brightest stars. Any DASCH mining effort lives or dies on this cut
stage; the raw archive overstates its usable size by roughly 2x at the
detection level before any science cut is applied.

## Candidates

### Eruption (4)

| Source | n | Max dev | When | Plates | Dossier verdict |
|---|---|---|---|---|---|
| APASS_J084013.4+194644 (id 52) | 271 | +3.85 mag | Jan-May 1934 | i 52616, i 52738 | Artifact family (below) |
| APASS_J083911.3+194443 (id 252) | 162 | +3.41 mag | Feb 1934 | i 52705, i 52706 | Artifact family (below); no dossier built |
| APASS_J083920.2+193552 (id 461) | 123 | +2.86 mag | Jan 1934 | i 52582, i 52654 | Artifact family (below) |
| APASS_J083919.7+200311 (id 472) | 2,200 | +1.23 mag | Dec 1970-Mar 1972 | 6 dnr plates | Refuted: series offset (below) |

**The 1934 series-i family.** Three unrelated faint sources
(stdmag 14.3-15.1) each produced exactly two corroborating bright
points, all on **series "i" plates numbered 52582-52738, all in
Jan-May 1934**, and every deviant point carries the same AFLAGS value
8388736 (LARGE_DRAD + BAD_PLATE_QUALITY) - two bits that are **not** in
DASCH's standard rejection set. The dossiers add the controls: for
source 52, the adjacent same-series plate i 52617, taken the same night
as deviant plate i 52616, reads the source at its normal magnitude
(14.25 vs the deviant 13.25), and a same-night ma plate reads 14.47.
For source 461, ma plates bracketing the deviant i plates read ~15.0
throughout. So this is not a whole-series calibration offset: it is a
population of sporadically bad measurements of faint sources on one
plate series in one season, landing 2-4 mag bright with large position
residuals. The screen's corroboration rule (two plates) was satisfied
by construction and **failed to veto any of the three** - the plates
were different, but the series, season, flag signature, and failure
mode were identical. That is the single most valuable measurement in
this run. (The critique stage later widened the picture: the same flag
signature marks bad bright points on other series and in other
decades - see observation 7 - so the family is keyed to the flag
signature, with the 1934 series-i cluster its densest instance.)

**Source 472 (the deepest corroboration, and still wrong).** Six
points on six dnr plates across Dec 1970-Mar 1972 sit ~1.1-1.3 mag
above the source's median, with a seventh bright point on dnr in
Dec 1969. The dossier's nearest-in-time normal points kill it: on the
same nights, other series read the source normally - dnb 352 at 10.16
on the same night dnr 263 read 9.14 (adjacent exposure numbers,
13061 vs 13060); dnb 397 at 10.11 the same night dnr 308 read 9.01;
ir plates throughout read 10.1-10.4. The brightening exists only on
dnr plates. Two further smells: the source's APASS color is -89.84, a
placeholder value, so any color-term calibration for it is built on
garbage; and every point of this source carries AFLAGS
UNCERTAIN_CATALOG_MAG, with the dnr points additionally carrying
BAD_PLATE_QUALITY. A comparison star measured on the same dnr plates
(local_id 154) shows no offset, so the effect is source-specific - a
color/calibration interaction for this star on this series, not an
eruption and not a plate-wide offset. The cutouts of dnr 263 and
dnr 306 show only a weak central concentration (central 11x11 medians
5,593 and 4,508 vs border medians 4,671 and 4,433), consistent with a
real star image but far from decisive either way; the same-night
cross-series controls are what settle it.

### Scatter (1)

**T139800271 (id 274)**, a bright Tycho source (stdmag 7.62; DASCH
median 8.51). Excess scatter 2.05x, chi-square 3.1 on 166 error-bearing
points, Stetson J 0.04 (no correlated variability), Lomb-Scargle best
period 64.2 d at FAP 0.007 (weak). The honest read is a noise-model
failure, not a variable: 89.5% of this source's detections were
rejected, the bright end is where DASCH photometry is least stable
(its APASS magnitude and DASCH median disagree by ~0.9 mag), and the
field noise model has **no populated bins brighter than mag 9.5**, so
the "expected sigma" at mag 8.5 is an extrapolation from fainter
stars. Its trend even flips sign when meteor plates are removed
(+0.10 vs -0.21 mag/century) - the design's named failure case.

### Faint episode (1) - the unresolved one

**T139508061 (id 184)**, another bright Tycho source (stdmag 6.61;
DASCH median 8.12, a 1.5 mag disagreement). On 1932-12-01, two
consecutive h plates (3971, 3972) read it 1.88 and 1.57 mag below its
median - the shape of an eclipse, and also the shape of one bad night.
Stetson J is 1.58, the field's highest, but rests on only 7 close
pairs. Against it: 97.6% of this source's 4,350 detections were
rejected by the cuts, so the surviving 103 points are a heavily
filtered residue of a saturated-regime light curve, and no comparison
source was measured on the two h plates. This candidate is **neither
confirmed nor refuted**; it is the run's one open item. What would
settle it: the two plate cutouts (not fetched in this run), a catalog
identity for the star, and a check of other bright sources' behavior
on h 3971/3972 across neighboring fields.

### Trend (0)

No source met the trend bar. That bar is doing real work: 36 of the 75
eligible sources have Theil-Sen 95% CIs excluding zero, but the
largest such slope is only 0.27 mag/century (APASS_J083918.9+194803,
id 132, brightening). At n of several hundred to two thousand points,
"statistically significant" century trends of 0.1-0.3 mag are common
and are the size of the plate-series systematics the meteor-plate
cross-check exists to catch. RY Cnc itself (id 0) shows +0.19
mag/century (CI 0.13 to 0.24) - a real long-period variable's secular
drift is in that range, which is precisely why the size bar, not the
significance bar, has to govern this signal type.

## False-positive observations (the point of the run)

1. **Corroboration by plate count is not corroboration.** All four
   eruption candidates were single-series phenomena. Three shared a
   series, a season, and an AFLAGS signature; the fourth was confined
   to one series across 15 months. Upgrade: require corroborating
   points from **>= 2 different plate series**, and treat same-night
   points as one observation (source 184's pair would then not count
   as two).
2. **Two AFLAGS bits outside DASCH's standard set carry the signal.**
   Every 1934 deviant point carries LARGE_DRAD (bit 24) +
   BAD_PLATE_QUALITY (bit 8). Adding those two bits to the screen's
   cuts would have removed all three 1934 candidates at the cut stage.
   This is now a measured, field-specific fact, not a guess - but it
   should be re-measured on a second field before becoming permanent,
   because aggressive extra cuts also eat real events.
3. **Single bright points are common.** 30 of 75 eligible sources
   have at least one point > 1 mag above their median, and 26 have an
   uncorroborated "eruption group." Any screen without corroboration
   drowns: ~1 false alarm per 3 sources.
4. **The bright end (stdmag < ~9) is a different instrument.**
   Rejection rates 85-98%, catalog-vs-DASCH median offsets of
   0.9-1.5 mag, no noise-model bins. Both bright-end candidates
   (274, 184) are best explained by this regime, not by their stars.
   The screen should exclude stdmag < 9 sources, or build the noise
   model from a bright-source population across several fields, before
   trusting scatter/faint flags there.
5. **Chi-square significance is fragile at small error-bearing n.**
   Source 461's reduced chi-square of 50.3 rests on 27 error-bearing
   points and is driven by its two artifact points, whose formal rms
   (0.09-0.12 mag) makes them look ~25-sigma real. Formal DASCH errors
   do not capture the defect failure mode at all.
6. **Comparison-star controls have a coverage hole.** For the faint
   1934 sources, comparison stars of similar magnitude simply have no
   measurements on the deviant plates (they are non-detections there),
   so the same-plate control comes back empty exactly where it is most
   needed. The working control turned out to be nearest-in-time points
   on other series - which is what refuted 472.
7. **Best-group-only reporting hides outliers (found by the Helium
   critique of source 52).** The screen stored only the single best
   eruption group per source, so an uncorroborated +4.87 mag point in
   source 52 (1914, mc 5077, same 8388736 flag signature) never
   reached its dossier's deviant table and was only caught because the
   critique cross-checked the dossier's stated magnitude range.
   Upgrade: record and dossier **every** flagged point per source,
   with its group and corroboration status. Relatedly, the artifact
   family is wider than the 1934 cluster that first revealed it: the
   same flag signature marks bad bright points on other series and in
   other decades (mc in 1914), so the veto should key on the flag
   signature and cross-series corroboration, not on the 1934 pattern
   specifically.

## Helium critiques

The top two dossiers (472 and 52, in dossier-build order) went through
the critique stage on the free tier. Both critiques were served by
`gemini-helium` (verified in each response's `model_version`), finish
STOP, ~38k and ~43k thinking tokens. Full texts:
`candidates/src_472_eruption_dossier.critique.md` and
`candidates/src_052_eruption_dossier.critique.md`. Per the pipeline
rules, Davey adjudicated each load-bearing claim against the data
before writing this section; the verification outcomes are stated with
each verdict.

**Source 472 - Helium verdict: KILL. Adjudication: substantiated.**
Helium independently reached the dossier's own conclusion (single-series
offset, not an eruption) and sharpened it: the dnr/dnb same-night
differences are constant at 1.05 +/- 0.07 mag across five date pairs
(tighter than independent plates should allow), the series are
segregated with Fisher p ~ 1.2e-4, and there is a second, smaller tier
offset between the "normal" series themselves (dnb 10.15 vs ir 10.35).
Its factual claims checked out where checkable: AFLAGS 524416 decodes
as bits 2^19 + 2^7 (UNCERTAIN_CATALOG_MAG + BAD_PLATE_QUALITY; verified
against daschlab's photometry.py), and its statement that dnr/dnb are
the Damon North Red / Blue series is **verified** in daschlab's series
table ("Damons North Red", "Damons North Blue") - the mundane
explanation is a red star measured on red vs blue emulsions with a
sentinel APASS color that defeated the pipeline's own color check.
Helium's #1 missing-evidence item - do dnr plates outside the window
also read bright? - is answerable from data already on disk, and Davey
checked: source 472 has 25 surviving dnr points spanning 1969-1981
with median 9.26, vs dnb median 10.14 (n=163) and ir median 10.07.
The offset is permanent, not episodic; the "eruption window" was just
where six dnr points happened to clear the flag thresholds together.
Helium also flagged, correctly, that comparison star local_id 323
brightens +0.38 mag on its one dnr plate - consistent with a
color-dependent dnr offset across stars, and a detail the dossier
reported without noticing. KILL stands on the data, not on the
critique's say-so.

**Source 52 - Helium verdict: KILL. Adjudication: substantiated, and
it caught a real screen defect.** Helium's mundane explanation (two
plate-specific defects sharing the LARGE_DRAD + BAD_PLATE_QUALITY flag
signature; same-night contradiction by i 52617 and ma 3430; a quiescent
rh plate mid-window) matches the dossier evidence, and its bit
decoding (8388736 = bits 24 + 8, 1-based) agrees with Davey's
independent decoding from daschlab source. Its sharpest catch is one
Davey missed: the dossier's own post-cut range line (9.45 to 14.76)
contains a **9.45 mag surviving point, +4.87 mag above the median -
brighter than the claimed eruption peak** - that appears nowhere in
the deviant-points table. Davey verified it from the saved arrays:
1914.21, plate mc 5077, AFLAGS 8388736 (the same flag signature),
rms nan. It was invisible because the screen records only the *best*
eruption group per source; this point formed an uncorroborated group
of one and was silently dropped from the record. That is a screen
defect, now documented (see observation 7 below): dossiers must list
every flagged point, not just the winning group. Follow-up measurement
Davey ran on the critique's prompting: across all 75 eligible sources'
53,868 surviving points, points carrying the LARGE_DRAD bit deviate
> 1 mag bright at 1.6%, vs 0.14% for all points - an ~11x enrichment,
with 16 such points beyond 3 mag. The flag signature is a measured
artifact marker in this field, not a coincidence of three dossiers.
(One Helium suggestion is noted but not adopted as an explanation: an
asteroid interloper near opposition could in principle fake a
single-plate brightening, but it does not explain the shared flag
signature across sources, series, and decades - 1914 mc, 1934 i -
whereas the defect family does.)

**Net critique-stage result:** 2 dossiers critiqued, 2 KILL
recommendations, both substantiated on adjudication, one genuine
screen defect found. The stage earned its place in the pipeline on
its first real run.

## Yield estimate for scaling up

Per field of this size and character (517 refcat sources, ~13,400
exposures, mid-galactic-latitude):

- Machine cost: ~42 min of API-bound fetch on this VM; statistics are
  seconds. At bulk-database speeds (the scale-up path in
  pilot-design.md) the fetch term disappears and a field screens in
  minutes; the binding constraint becomes triage, not compute.
- Funnel: 517 sources -> 119 screened (23%) -> 75 eligible (14.5%) ->
  6 flags (8% of eligible) -> 5 dossiers -> 0 confirmed discoveries,
  1 unresolved.
- Triage load: ~1 dossier per 15 eligible sources; dossiers are
  auto-built in ~2 min each; Helium critique is reserved for the top
  1-2 per field. A human reading five dossiers spends roughly an hour
  per field at this flag rate - acceptable, and the flag rate should
  fall once upgrades 1, 2, and 4 above are in (they address 5 of this
  run's 6 flags).
- Discovery yield, honestly: this field produced no confirmed unknown.
  One field is one draw; the YZ Cephei precedent (one survivor from
  218,695 light curves searched for long dimmings) says the genuine
  rate for the rarest signal types is of order 1 per 10^5 sources.
  The commoner variable types (the scatter/trend populations) will
  yield more, but mostly known variables until the VSX cross-match
  works. The screen's near-term value is calibration: it now has
  measured false-positive rates per signal type, which is what the
  design asked this run to produce.

## Limitations of this run

- **VSX/GCVS cross-match failed.** astroquery's Vizier and SIMBAD
  endpoints returned 404 from this environment, so no dossier could
  check whether its source is a known variable. "Not a known variable"
  is **not** established for any candidate here; the dossiers record
  the failed attempt verbatim. This is the first thing to fix before
  the next field - without it, every dossier's section 8 is a hole.
- **Logbook class was masked** for the exposures used, so the
  red-emulsion check (class digit "2") could not be performed; the
  dossiers print the class as masked rather than guessing.
- **Cutouts were fetched for 2 of 5 dossiers** (472, 52), and the
  cutout summary used is crude (central vs border medians on an
  835x835 cutout). It corroborated nothing and refuted nothing; the
  decisive evidence in both dossiers was tabular. A centroided,
  source-centered cutout metric is needed before cutouts can carry
  their designed gate role.
- **Vanished-star / non-detection analysis was not run.** The faint
  screen used detections only; a real disappearance lives in the
  limiting-magnitude rows, and the design's deep-limit sanity cut was
  not implemented in this run. The dimming side of the run is
  therefore trend-only.
- **One field, one epoch mix.** The 1934 series-i family might be
  specific to this field's plate coverage. Every quantitative rate
  above is a single-field measurement.

## Files

- `runs/2026-12-21-field-screen/stats.jsonl` - per-source statistics
  for all 517 sources.
- `runs/2026-12-21-field-screen/screen_summary.json` - noise model,
  candidate lists, top-scatter table.
- `runs/2026-12-21-field-screen/candidates/` - surviving-point arrays
  (.npz) for every source with >= 100 surviving detections.
- `runs/2026-12-21-field-screen/dossier_index.json` - dossier index.
- `candidates/src_472_eruption_dossier.md`, `src_052_`, `src_461_`,
  `src_274_scatter_`, `src_184_faint_episode_dossier.md` - the five
  dossiers, with critiques alongside the two that were critiqued.
- `code/run_field_screen.py`, `code/analyze_screen.py`,
  `code/build_dossiers.py` - the run's code.
- Session cutouts: `session/cutouts/` (dnr 263, dnr 306, i 52616,
  i 52738).
