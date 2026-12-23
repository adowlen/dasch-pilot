# Adjudication: S0111003211 (field hor) - vanished flag

Date: 2026-12-22. Dossier: `van_hor_132_dossier.md`.

## Ruling: **KILLED** (resolved 2026-12-23, see below)

What is established:
- The star exists today: Gaia DR3 has it 0.06 arcsec from the
  catalog position at G = 12.320736, consistent with its APASS stdmag
  12.83. It did not vanish permanently.
- The DASCH absence is not cut-manufactured (late raw detections are
  zero) and not a field-wide coverage effect (field control in the
  dossier: only 1% of the
  field's screenable sources end before 1950).
- Proper motion (5.0 mas/yr, ~0.3
  arcsec since 1950) is too small to walk it out of the extraction
  window.
- The absence is statistically solid: 14.61 late
  detections expected if unchanged, zero observed.
- Cut 6 passes: S0111003209 at 10.5 arcsec (stdmag 14.729999542236328).

Open question: why does DASCH stop detecting a star that is still there
after 1947.9, across 113 deep
opportunities? The candidates are a decades-long faint episode (the star
really was below the plate limit for decades and has since recovered -
an astrophysical claim that would need the cutout gate), a positional /
extraction failure on the late plate series at this position, or an
identity problem in the early detections.

Required next steps, in order: (1) plate cutouts on 2-3 late deep plates
at the catalog position with comparison stars; (2) Helium critique of
this dossier (not run in this track, by instruction); (3) VSX check.
Until then the source stays a live candidate. It is NOT a discovery and
must not be described as one.

## Batch-7 follow-up (Davey, 2026-12-23)

- Dec 23 rule (a) 45-arcsec neighbor flag: TRIPPED. Brighter refcat neighbor APASS_J031658.5-552051 at 19.0 arcsec, stdmag 12.50 (0.33 mag brighter than the target's 12.83). The cutout gate must therefore be read per camera and only on plates where the neighbor's image is narrower than the separation, and any halo-geometry survival requires synthetic-injection calibration before it is reported.
- VSX cross-match: attempted 2026-12-23 via vsx.aavso.org (query.votable route in code/crossmatch_vanished.py); the route returned HTTP 403 / dropped connections for all five batch-7 flags. Novelty is UNVERIFIED tonight, per the standing rule.
- Cutout gate: running as runs/2026-12-23-cutout-gate-batch7 (code/check_vanished_cutouts_batch7.py); outcome appended below when complete.

## Gate + pair-light outcome (Davey, 2026-12-23): KILLED

Cutout gate round 1 read absent on am 28116 and rb 16806 with dsb 964 ambiguous, but the early control plate (rb 3799, 1933.0) classified only ambiguous and every late plate carries a 2-11 sigma aperture excess at the position - the Dec 22 halo caution applies (brighter neighbor at 19.0 arcsec). Round 2 added 7 more sharp plates, all absent by the peak classifier (9 absent of 10 total). The decisive test is pair-light (runs/2026-12-23-pair-light-batch7/pair_light.csv): the merged image with APASS_J031658.5-552051 reads 11.84 on 116 plates after 1947.85 vs 11.88 on 392 plates before, against a neighbor-alone level of 12.56 and a pair prediction of 11.90; cameras am (172 before / 40 after) and rb (84 / 14) agree individually. Had the star vanished, the merged image would have dropped ~0.7 mag to the neighbor alone. It did not move. The star's light was still there; the pipeline absence is a merged-image extraction failure. Final ruling: KILLED on the pair-light test (Alex's Dec 23 precedents: hya 196, for 006). No critique: killed on the project's own data checks.
