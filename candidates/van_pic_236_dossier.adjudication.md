# Adjudication: S0300032808 (field pic) - vanished flag

Date: 2026-12-22. Dossier: `van_pic_236_dossier.md`.

## Ruling: **KILLED** (resolved 2026-12-23, see below)

What is established:
- The star exists today: Gaia DR3 has it 0.14 arcsec from the
  catalog position at G = 13.584398, consistent with its APASS stdmag
  13.88. It did not vanish permanently.
- The DASCH absence is not cut-manufactured (late raw detections are
  zero) and not a field-wide coverage effect (field control in the
  dossier: only 1% of the
  field's screenable sources end before 1950).
- Proper motion (6.9 mas/yr, ~0.5
  arcsec since 1950) is too small to walk it out of the extraction
  window.
- The absence is statistically solid: 5.35 late
  detections expected if unchanged, zero observed.
- Cut 6 passes: none within 15 arcsec.

Open question: why does DASCH stop detecting a star that is still there
after 1949.9, across 19 deep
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

- Dec 23 rule (a) 45-arcsec neighbor flag: TRIPPED. Brighter refcat neighbor APASS_J054133.3-444419 at 18.8 arcsec, stdmag 12.95 (0.93 mag brighter than the target's 13.88). The cutout gate must therefore be read per camera and only on plates where the neighbor's image is narrower than the separation, and any halo-geometry survival requires synthetic-injection calibration before it is reported.
- VSX cross-match: attempted 2026-12-23 via vsx.aavso.org (query.votable route in code/crossmatch_vanished.py); the route returned HTTP 403 / dropped connections for all five batch-7 flags. Novelty is UNVERIFIED tonight, per the standing rule.
- Cutout gate: running as runs/2026-12-23-cutout-gate-batch7 (code/check_vanished_cutouts_batch7.py); outcome appended below when complete.

## Gate + pair-light outcome (Davey, 2026-12-23): KILLED

Cutout gate rounds 1-2 read absent on all 4 late plates, but the early control plate (b 10335, 1893.7) classified absent and the late plates' aperture excesses (11-22 sigma) meet or exceed the control's (9 sigma) - the classifier cannot separate this star from its 18.8-arcsec brighter neighbor, so the gate survival is unvalidated. Pair-light test (runs/2026-12-23-pair-light-batch7/pair_light.csv): the merged image with APASS_J054133.3-444419 reads 12.60 on 71 plates after 1949.9 vs 12.64 on 112 before, against a neighbor-alone level of 12.91; camera am has plates on both sides (26 before at 12.58, 5 after at 12.64). Expected fade if vanished ~0.27 mag; observed 0.04. The star's light was still there. Final ruling: KILLED on the pair-light test. No critique: killed on the project's own data checks.
