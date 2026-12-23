# Adjudication: APASS_J054029.0-442851 (field pic) - vanished flag

Date: 2026-12-22. Dossier: `van_pic_119_dossier.md`.

## Ruling: **KILLED** (resolved 2026-12-23, see below)

What is established:
- The star exists today: Gaia DR3 has it 0.08 arcsec from the
  catalog position at G = 12.008424, consistent with its APASS stdmag
  13.06. It did not vanish permanently.
- The DASCH absence is not cut-manufactured (late raw detections are
  zero) and not a field-wide coverage effect (field control in the
  dossier: only 1% of the
  field's screenable sources end before 1950).
- Proper motion (4.0 mas/yr, ~0.3
  arcsec since 1950) is too small to walk it out of the extraction
  window.
- The absence is statistically solid: 38.24 late
  detections expected if unchanged, zero observed.
- Cut 6 passes: none within 15 arcsec.

Open question: why does DASCH stop detecting a star that is still there
after 1949.7, across 118 deep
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

- Dec 23 rule (a) 45-arcsec neighbor flag: TRIPPED. Brighter refcat neighbor APASS_J054029.6-442912 at 21.5 arcsec, stdmag 12.10 (0.96 mag brighter than the target's 13.06). The cutout gate must therefore be read per camera and only on plates where the neighbor's image is narrower than the separation, and any halo-geometry survival requires synthetic-injection calibration before it is reported.
- VSX cross-match: attempted 2026-12-23 via vsx.aavso.org (query.votable route in code/crossmatch_vanished.py); the route returned HTTP 403 / dropped connections for all five batch-7 flags. Novelty is UNVERIFIED tonight, per the standing rule.
- Cutout gate: running as runs/2026-12-23-cutout-gate-batch7 (code/check_vanished_cutouts_batch7.py); outcome appended below when complete.

## Gate + pair-light outcome (Davey, 2026-12-23): KILLED

Cutout gate rounds 1-2 read absent on all 8 late plates, but the early control plate (a 10830, 1913.9) classified absent despite a 116-sigma aperture excess at the position - the classifier cannot separate this star from its 21.5-arcsec brighter neighbor, so the gate survival is unvalidated. Pair-light test (runs/2026-12-23-pair-light-batch7/pair_light.csv): the merged image with APASS_J054029.6-442912 reads 11.49 on 84 plates after 1949.7 vs 11.62 before, against a neighbor-alone level of 12.10; camera am has plates on both sides (55 before at 11.59, 8 after at 11.50). No fade; the star's light was still there. Final ruling: KILLED on the pair-light test. No critique: killed on the project's own data checks.
