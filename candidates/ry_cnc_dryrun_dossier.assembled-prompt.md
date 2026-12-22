# Candidate dossier for adversarial critique

Dossier file: ry_cnc_dryrun_dossier.md

Critique this dossier under your standing instructions. Your full reply, in the template, is the deliverable.

---

# Candidate Dossier: V* RY Cnc - DRY RUN / FORMAT TEST

**Purpose of this dossier.** This is a dry run of the critique stage, not
a discovery claim. RY Cancri is a known variable star (it is the target
used in DASCH's own daschlab tutorial). The dossier exists to test two
things: whether this dossier format gives a critic what it needs, and
whether the rejection summary reported by the pilot pipeline is stated
completely and honestly. The "test signal" below is the single most
deviant surviving point in the light curve, presented as a candidate
would be, so the critique has something concrete to attack.

## 1. Target identity

- Target: V* RY Cnc (RY Cancri), known variable star.
- Reference catalog: APASS, via daschlab session; refcat extract near
  the target: 517 sources.
- Data: DASCH DR7 light curve, fetched 2026-12-21 via `daschlab`
  1.1.2 (`open_session -> select_target -> select_refcat("apass") ->
  lightcurve(0)`). No account or API key was required.
- Test claim (format evaluation only): one surviving point sits ~4.2 mag
  above the source median and would be flagged by the pilot's eruption
  screen as a candidate brightening. No claim is made that this point is
  a real astrophysical event.

## 2. Light curve, pre-cut

- Rows returned: 3,653 (64 columns), time span 1886.06 to 1989.92
  (~104 years).
- Rows with a measured `magcal_magdep`: 1,067. The remaining 2,586 rows
  carry a limiting magnitude (`limiting_mag_local`, present for all
  3,653 rows) and no measured magnitude - non-detection rows, not
  measurements of faintness.
- Measured magnitudes, raw: median 13.298, min 8.07, max 16.27.

## 3. Rejection summary

- DASCH `apply_standard_rejections()` was run (AFLAGS bits 7
  HIGH_BACKGROUND, 12 LARGE_ISO_RMS, 13 LARGE_LOCAL_SMOOTH_RMS, 14
  CLOSE_TO_LIMITING, 16 BIN_DRAD_UNKNOWN).
- Result: 3,228 rows kept, 425 rows rejected (11.6% of rows).
- **Gap, stated plainly:** the per-bit breakdown of the 425 rejections
  has not been extracted, and none of the further pilot cuts from the
  design note (separation cut, SUSPECTED_DEFECT cut, meteor-series
  handling, source-splitting check) have been run yet. The rejection
  summary as it stands is a single total for one cut stage only.
- Of the 3,228 kept rows, 642 carry a measured magnitude; kept
  detections: median 13.295, MAD 0.121 (robust sigma 0.180), range
  9.11 to 15.61.

## 4. Post-cut statistics (kept detections)

- Robust scatter: MAD 0.121 mag, robust sigma 0.180 mag - consistent
  with DASCH's stated best per-point precision of ~0.15 mag RMS, i.e.
  the bulk of the kept curve looks like noise around a median, as
  expected for this test target outside its variations.
- Chi-square vs constant median: only 159 of the 642 kept detections
  carry both a measured magnitude and a per-point `magcal_magdep_rms`.
  On those 159 points, reduced chi-square vs the median is 10.1.
  Any significance statement for this dossier therefore rests on at
  most 159 error-bearing points, and the dossier does not hide that.
- No Stetson indices, window statistics, trend fits, or periodograms
  have been computed for this dry run.

## 5. Deviant point (the test signal)

- Brightest kept point: year 1926.12, `magcal_magdep` 9.11,
  `magcal_magdep_rms` 0.144, plate series "ay", plate number 966,
  AFLAGS 8913024.
- Deviation from kept median: 13.295 - 9.11 = 4.19 mag, i.e. ~29 times
  its own stated error bar, on a single plate.
- The faintest kept points cluster at 14.2-15.6 across several series
  (ac, dnb, mc, rh) and decades; nothing about them is claimed here.
- No corroborating plate near 1926.12 has been identified or checked.
  The point has NOT passed the design note's eruption corroboration
  rule (two independent plates, or one plate plus a clean cutout).

## 6. Plate cutouts

- **None pulled.** No cutout of plate ay966 or any other plate has been
  inspected. Under the pipeline's own rules this dossier is not
  eligible to support a claim; it is included in the dry run so the
  critique can rule on the dossier's completeness as presented.

## 7. Comparison stars

- **None computed.** The 517-source refcat extract exists on disk, but
  no comparison source's light curve has been fetched or summarized.
  Whether other sources on plate ay966 also sit high is unknown.

## 8. Catalog cross-match

- Not performed for this dry run beyond the target's identity as the
  daschlab tutorial's known variable. No VSX/GCVS period or type is
  quoted, no nearest-neighbor distance or source-splitting check has
  been run, and the candidate point's plate emulsion class (red-emulsion
  caution) has not been checked.

## 9. Look-elsewhere accounting

- Sources screened to produce this "candidate": one. The target was
  hand-picked as DASCH's tutorial example, not produced by a field
  screen. No look-elsewhere correction is applicable or claimed; a
  real candidate dossier would state the screened population and the
  candidate's rank in it.
