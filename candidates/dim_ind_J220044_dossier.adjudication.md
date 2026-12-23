# Adjudication: APASS_J220044.7-542312 (field ind) - deep fade, batch 9

Date: 2026-12-23. Dossier: `dim_ind_J220044_dossier.md`. Evidence base
for the critique: the dossier plus Davey's independent check
(`runs/2026-12-23-indus-independent-check.md`: fresh cutout aperture
photometry, a re-run of `compare_with_neighbors.py` with stress
variants, and a Gaia DR3 cone query), appended to the dossier for this
critique at Alex's direction.

## What is established

- The fade is real on the plates. Seven plates on two cameras
  (1905.39-1906.52) show the star 1.32-2.05 mag faint against 16 calm
  comparison stars by the catalog differential method (reproduced to
  the digit on re-run), and independent aperture photometry on fresh
  cutouts - which uses none of DASCH's calibration - finds the star
  present and 1.3-2 mag faint at its WCS position on A 7498, A 7501,
  A 7822 and B 36099, with a normal-epoch control plate (B 43385)
  reading normal. It is a deep fade, not an absence.
- The star is a luminous red giant: Gaia DR3 source
  6509201371504803840, G = 11.03, BP-RP = 1.66, parallax
  0.2346 +/- 0.0132 mas (~4.3 kpc, M_G ~ -2.1), Teff 4282 K,
  log g 1.28, radius ~90 R_sun. The field is clean: nothing within
  60 arcsec is within 3 mag of the target in G.
- It is already a cataloged variable: VSX lists it as
  ASAS J220045-5423.2, type ED, V 11.43, amplitude 0.25 mag,
  period 216 d.
- It is NOT a Program A event: the deep part lasted ~1-3 years
  against Program A's >= 1 mag for >= 5 years criterion. The dossier
  says so itself; the critique agrees. Settled on all sides.

## Critique and adjudication (2026-12-23)

Helium critique (candidates/dim_ind_J220044_dossier.critique.md,
model_version verified gemini-helium, finish STOP, ~41,700 thinking
tokens): verdict recommendation NEEDS MORE EVIDENCE, and KILL for
Program A purposes.

Adjudication, claim by claim:

- Program A kill: SUSTAINED by agreement. The dossier concedes it;
  nothing to adjudicate.
- Primary mundane explanation - ordinary known-variable giant
  astrophysics (SRd, long-secondary-period / dusty giant, R CrB /
  DY Per-type fades): UNVERIFIABLE from the dossier. It is the live
  mundane explanation and it blocks any "unexplained event" framing,
  but the critique establishes none of it with data: no SIMBAD
  lookup, no ASAS/ASAS-SN curve, no periodogram, no IR photometry
  was run by either side. It converts into the decisive
  missing-evidence item below. The sub-claim that ASAS
  classifications often mislabel such giants as ED is general
  reasoning, labeled as such by the critique, and unchecked.
- The `ok`-mask bug admitting 5 of 7 flagged fade plates:
  SUSTAINED as fact - and it was disclosed by the independent check
  before the critique ran. Its implied consequence is NOT
  sustained: the claim does not rest on the flagged detections. The
  two cut-passing detections, one per camera (B 36099 at 1.47,
  A 7501 at 1.76), show the fade alone, and the flagged plates
  A 7498 and A 7822 are corroborated at the pixel level by
  Check 1's aperture photometry, which never touches the catalog
  detection layer the bug affects.
- "Applying the cuts shrinks the fade window from 1.13 yr to
  0.34 yr": arithmetic SUSTAINED for the cut-passing catalog subset
  (1905.39-1905.73); NOT sustained as a bound on the fade itself.
  A 7822 (1906.52) is faint at the pixel level, and B 37052
  (1905.76) shows flux at the faded level. The 0.34 yr figure
  describes which catalog detections pass quality cuts, not when
  the star was faint.
- Color term as the cause of the 1905-1906 fade (comparisons top
  out at color 1.32 vs the target's 1.53): REFUTED for the primary
  window. Check 1's raw aperture photometry applies no DASCH color
  calibration and sees the same fade; the red-only comparison
  subset shows no trend across 0.71-1.32; and the critique itself
  concedes a 0.21-mag color gap is unlikely to manufacture a
  1.5-2.0 mag fade on blue A/B emulsions. The caveat stays formally
  open on the comparison code alone, exactly as Check 2 recorded;
  the combination closes it.
- Emulsion / series systematics for the secondary epochs (saturated
  bright comparisons behind the 1968-1975 brightening; a clustered
  series campaign behind 1924's 30 plates): UNVERIFIABLE. No
  emulsion class digits or series IDs exist in the package for any
  epoch. These epochs are context, not the claim; both readings
  remain open and are missing-evidence items.
- Objection 1 (no significance test, no per-point error bars, no
  empirical noise model): SUSTAINED as dossier gaps. But the
  critique's own recomputation - z ~ 9.1 sigma for the cut-passing
  pair and ~17 sigma for all seven plates against the 0.25-mag
  differential scatter (arithmetic verified here) - corroborates
  the signal's size rather than undermining it. The valid residue
  is the uncomputed empirical tail rate for constant field stars
  at this magnitude and color: a missing-evidence item, not a
  refutation.
- Objection 2 (the target's 0.25-mag differential scatter exceeds
  the comparisons' 0.098-0.148 raw scatter by 0.20-0.23 mag in
  quadrature): arithmetic verified (sqrt(0.25^2 - 0.148^2) = 0.20;
  sqrt(0.25^2 - 0.098^2) = 0.23). SUSTAINED as fact: the star is a
  genuine low-amplitude variable, consistent with VSX's 0.25-mag
  amplitude. Neither document claimed it was constant - it is a
  cataloged variable - and 0.2-mag baseline variability does not
  bear on 1.3-2.0 mag fades.
- Objection 3 (no look-elsewhere accounting): SUSTAINED as a gap.
  The package gives no batch-9 denominator, no screened-source
  count, and no rank for this candidate (checklist item 9).
  Missing-evidence item.
- Objection 4 (292 of 1,189 analyzed detections, 24.6%, admitted
  despite failing standard cuts): arithmetic verified; SUSTAINED
  as a description of the script's gate - again, Check 2's own
  disclosure. The epoch split (May-Jul 1905 mean 1.395 vs
  Sep 1905-Jul 1906 mean 1.927, the three deepest all A-camera):
  arithmetic verified, observation SUSTAINED; the A-camera
  systematic interpretation is NOT sustained. Camera is confounded
  with time - the A plates are the later plates - so a fade
  deepening through 1905-1906 predicts the same pattern, and the
  one B-camera plate inside the deep window (B 37052) shows flux
  at the faded level, not a normal-brightness detection.
- Objection 5 (Check 1 discrepancies):
  - A 7498 amplitude (+1.08 after the critique's aperture-loss
    correction vs +1.98 raw residual vs 2.05 dossier):
    PARTIALLY SUSTAINED. The exact A 7498 amplitude carries
    ~ +/- 0.5 mag of method uncertainty. Every reading still gives
    a > 1 mag fade on that plate, and the dossier's value comes
    from the independent differential method.
  - Neighbor wording ("0.9-1.7 mag below the neighbors" vs "total
    swing 1.5-2.3 mag"): PARTIALLY SUSTAINED. Check 1's sentence
    conflates the residual gap with the swing against normal and
    does not reconcile cleanly as written; the critique's proposed
    transposition algebra is not the correct reconciliation
    either. Presentation flaw, immaterial: the load-bearing
    numbers (target residuals +1.59 to +1.98 against peer scatter
    +/- 0.2-0.3; dossier differentials 1.32-2.05) agree across two
    independent methods.
  - B 37052 "paradox" (forced photometry at ~14.81 on a plate
    whose stated limit is 15.37, yet the pipeline missed it):
    PARTIALLY SUSTAINED. The dossier's "the plate only reaches
    15.37" phrasing is loose, and Check 1 reports no SNR for the
    forced measurement. But forced aperture photometry at a known
    WCS position recovering flux that a blind pipeline missed is
    expected behavior, not a paradox, and B 37052 is corroborating
    only - the claim rests on the seven detections.
- Objection 6 (the table's "spread" estimator undefined, per-plate
  comparison count n unreported): SUSTAINED as a documentation
  gap. Bounded by the leave-one-out test (max shift 0.03 mag) and
  the subset re-runs, so immaterial to the result.
- Objection 7 (phase and Roche geometry against VSX P = 216 d):
  arithmetic verified in full (phases 0.00-0.91 across the window;
  a = 0.705-0.888 AU for 1-2 M_sun; a central eclipse of a
  58-90 R_sun giant lasts at most ~23-36 d, against >= 124 d of
  faded coverage). SUSTAINED - and it refutes the VSX ED
  classification as an explanation of this fade, agreeing with the
  dossier's own statement. This objection cuts against the
  critique's primary mundane explanation in its eclipsing form;
  what survives of that explanation is the non-eclipse classes,
  which is precisely what the decisive test below addresses. The
  278-day unsampled gap between 1905.76 and 1906.52 is a fair
  sampling note; the dossier claims plates at the window's ends,
  not continuous coverage.
- Objection 8 (Check 3 caveats): velocity arithmetic verified
  (mu = 15.49 mas/yr; v_t ~ 313 km/s at the 4.26-kpc parallax
  distance, ~322 km/s total; ~485/490 km/s at the GSP-Phot
  distance, which Check 3 already flagged as running high and did
  not use). Gaia RUWE unreported: SUSTAINED as a minor missing
  item, low weight against a parallax at S/N ~ 18. The blue-band
  neighbor point (the G = 14.15 source at 40 arcsec could be only
  ~1.06 mag fainter than the target in a blue band, up to
  ~0.35 mag if fully blended): the narrow factual point is
  SUSTAINED as a wording caveat on Check 3; the contamination
  implication is REFUTED for this evidence - 40 arcsec separation,
  resolved-plate aperture photometry with a local background
  annulus, the target measured faint at its own position, and the
  critique's own concession that it cannot manufacture a
  1.3-2.0 mag fade.
- Dossier audit (pre-cut light-curve statistics, sequential
  rejection table, per-point errors, emulsion/series metadata,
  secondary-epoch tables, look-elsewhere accounting all missing or
  prose-only; 3 of 7 fade plates without independent cutout checks;
  no A-series normal-epoch control cutout - Check 1's control
  B 43385 is B-camera; check artifacts left in /tmp; the
  1911-1920 vs 1920 dating tension unresolved; Tang et al. 2010
  cited unread): SUSTAINED, substantially in full. This dossier is
  a narrative summary, not a complete checklist dossier, and the
  record-keeping flaws are real. They do not manufacture the
  signal: the fade is corroborated by two independent methods, two
  cameras, and a clean Gaia field.
- Missing evidence list (critique items 1-7): adopted as the work
  list, with item 2 (periodogram / phase fold) and item 1 (modern
  light curves and catalog identity) as the decisive pair.

## Ruling: **UNRESOLVED - live candidate**

Not KILLED: the critique recommends NEEDS MORE EVIDENCE, not KILL,
and its artifact case fails on its own terms. It concedes the fade
is supported by two cut-passing detections on two cameras plus
pixel-level checks; its eclipse-geometry objection eliminates the
cataloged explanation rather than the fade; and its pipeline
objections are either pre-disclosed by the evidence package (the
`ok` mask), refuted for the primary window (the color term), or
confined to secondary epochs (1924, 1968-1975).

Not SURVIVES: the strongest mundane explanation - ordinary
variability of an already-cataloged red giant of the SRd /
long-secondary-period / dusty class - is untested, and under
critique-stage.md a candidate survives only when every
substantiated objection has been answered with data. The identity
tests have not been run, and the dossier audit gaps above are real.

Decisive next test: a periodogram and phase fold of the
century-long DASCH light curve on cut-passing detections only -
folded on the VSX 216 d period and a free 20-5,000 d search - read
together with the modern ASAS / ASAS-SN light curve and a SIMBAD
identity check. If the 1895, 1904-1910, 1920, 1924 and ~1940 fades
fold onto a period or a known semi-regular / long-secondary-period
cycle, the candidate dies as an unexplained event. If no period
organizes them and the modern record shows a quiet baseline at the
cataloged 0.25-mag amplitude, the unexplained reading is what
remains standing.

The star really faded by 1.3-2.0 mag in 1905-1906; what kind of
variable does that is an open question, not an answered one. This
is a candidate, not a discovery, and must not be described as one.
