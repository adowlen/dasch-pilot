# DASCH Pilot Design Note

First anomaly screen over DASCH DR7 light curves: find stars that blinked,
flared, erupted, or vanished across ~1880-1990. Design follows DASCH's own
*Lightcurve Reduction Guide* (https://dasch.cfa.harvard.edu/dr7/reduce-lightcurve/)
wherever it gives a procedure; everything else is labeled as our choice.

## Step 0: Ingest

Per field, open a daschlab session on the field center, pull the APASS
reference-catalog extract, then fetch the light curve of every source in the
extract (local IDs in the refcat table). daschlab caches everything on disk,
so ingest is a one-time cost per field. Verified working: RY Cnc field,
517 sources in the extract, target light curve 3,653 points over 104 years.

## Step 1: Quality cuts (DASCH-recommended)

DASCH's paradigm is rejection, not correction: points are excised via the
`reject` bit-flag column, and analyses ignore non-zero rejects.

1. `Lightcurve.apply_standard_rejections()` first. It rejects points with
   AFLAGS bits 7 (HIGH_BACKGROUND), 12 (LARGE_ISO_RMS),
   13 (LARGE_LOCAL_SMOOTH_RMS), 14 (CLOSE_TO_LIMITING), and
   16 (BIN_DRAD_UNKNOWN). On the RY Cnc verification curve this removed
   425 of 3,653 points (11.6%).
2. Astrometric cut: compute each point's separation from the source's mean
   position and reject beyond ~15 arcsec (`lc.reject.sep_above(15*u.arcsec)`);
   the guide says data typically go bad at 10-20 arcsec. This kills
   incorrect-WCS plates and spurious detections.
3. Plate-series cut for trend-sensitive work: reject meteor-series plates
   (`lc.reject.meteor()`), or keep narrow-field only
   (`lc.reject.not.narrow()`). Low-resolution (meteor/patrol) plates blend
   neighbors and can make a source look systematically brighter, and because
   plate series cluster in time (e.g. the 1950s-70s meteor campaigns) this
   manufactures false long-term trends - the single most dangerous artifact
   for this project.
4. Defect cut: reject points with AFLAGS `SUSPECTED_DEFECT`. Undetected
   plate defects (a dust speck at the source position) are a named DASCH
   known issue and the classic fake "eruption."
5. Deep-limit sanity: reject isolated upper limits far below the source's
   typical brightness; per the guide these come from incorrect astrometry
   or missing light-curve points, not from the star vanishing. A real
   "vanished star" claim must survive this cut plus a cutout inspection.
6. Source-splitting check: inspect the refcat extract for near-duplicate
   entries around each interesting source; blended groups can have their
   detections split across several light curves. Merge with
   `sess.merge_lightcurves()` before judging any candidate near a neighbor.
7. Color caution: plates whose logbook class contains the digit "2" used
   red-sensitive emulsions; a red star can fake a flare on those plates.
   Any single-plate brightening on a red-emulsion plate is presumed
   instrumental until corroborated.

Baseline expectation from the guide: per-point precision is ~0.15 mag RMS
at best. The screen must be built around that noise floor, not below it.

## Step 2: Anomaly statistics (our design)

Computed per source on surviving points of `magcal_magdep`:

- **Robust scatter**: median absolute deviation and IQR of magnitudes,
  compared against the scatter expected at that median magnitude from the
  field's own population (empirical noise model per magnitude bin).
  High excess scatter = variable candidate.
- **Chi-square vs constant**: reduced chi-square of points against the
  source median using per-point `magcal_magdep_rms`; flags sources whose
  variation is significant given their own error bars.
- **Stetson-style indices**: correlated residuals between near-in-time
  point pairs; robust against single bad points, sensitive to real
  smooth variability.
- **Eruption / one-off brightening**: sliding time windows (e.g. 1 yr);
  flag any window whose points sit >1 mag (and >5 sigma) above the
  source's global median, then require corroboration: at least two
  independent plates, or one plate plus a clean plate cutout
  (`sess.cutout()`) showing a real stellar image, plus AFLAGS on the
  deviant points free of defect/quality bits.
- **Long-term trend**: Theil-Sen slope over the full baseline with a
  bootstrap significance; computed twice, with and without meteor-series
  plates, and only trusted if both agree (see cut 3).
- **Periodicity**: Lomb-Scargle periodogram on the top scatter outliers;
  DASCH's century baseline resolves long periods no modern survey can.

## Step 3: Triage

Each flagged source gets a dossier: statistics, the deviant points with
their flags and plate metadata, neighbor/splitting context, and cutouts
of the key plates. An LLM reviews dossiers and ranks them; a human
eyeballs only the shortlist. No candidate is believed on statistics
alone - the cutout check is the gate, because DASCH's known issues are
mostly image-level, not table-level.

## Step 4: Adversarial critique (Gemini Helium)

Every dossier that survives triage goes to Gemini Helium for a blind
adversarial critique before any claim is made from it: Helium attacks
the candidate (defect explanations, misidentification, statistical
holes), Davey adjudicates each finding against the data, and the
critique never counts as a verdict on its own. Full design - dossier
checklist, blind protocol, adjudication and verification rules, free-tier
route - in `critique-stage.md`; prompt template in
`prompts/critique_prompt.md`; runner in `code/critique_candidate.py`.

## One-field pilot: compute and storage

Measured on this VM from the verification run:

- Session cache for one target field: ~3.5 MB; one light curve ~1 MB
  as ECSV.
- A dense pilot field (500-5,000 sources, ~100-3,600 points each):
  roughly 0.1-2 GB of tables, well under 5 GB total including candidate
  cutouts.
- Statistics are vectorized table operations: seconds per source,
  a full field screens in under an hour on one core of this VM.
- The pilot therefore needs no new hardware at all. Its purpose is to
  measure the false-positive rate of Steps 1-2 and the human triage
  load per field, which are the numbers the scale-up depends on.

## Scale-up path (when the 128GB Mac Studio arrives)

- Access mode changes: per-source API sessions are interactive-scale.
  Bulk work uses the DR7 light-curve database itself (the Dec 21, 2026
  research scan put the light-curve DB at ~7.2 TiB; the 678 TiB full
  archive is plate scans and is not needed). Bulk access is arranged
  through the DASCH Astrophysics email list.
- Store regional slices in columnar (Parquet) form; 128GB of unified
  memory holds multi-million-source chunks in RAM, so the Step 2
  statistics run as in-memory vectorized passes. Expected throughput
  is millions of sources per day for the statistical screen (estimate;
  the pilot exists to replace it with a measured number).
- The local open-weight model (gpt-oss-120b class) does dossier triage
  at zero marginal cost, around the clock; frontier API review is
  reserved for the top-ranked candidates and for write-ups.
- Plate mosaics are fetched only for shortlisted candidates, binned
  16x (unbinned mosaics can exceed 1 GB each); cutouts are the default.
- Publication route is the normal one DASCH documents: journal papers
  and AAVSO channels, citing DASCH DR7 and the daschlab DOI, with the
  DASCH acknowledgment text from their Cite & Acknowledge page.
