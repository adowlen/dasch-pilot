# Adjudication: APASS_J053847.5-444109 (field pic) - vanished flag

Date: 2026-12-22. Dossier: `van_pic_074_dossier.md`.

## Ruling: **KILLED** (resolved 2026-12-23, see below)

What is established:
- The star exists today: Gaia DR3 has it 0.4 arcsec from the
  catalog position at G = 13.023088, consistent with its APASS stdmag
  13.82. It did not vanish permanently.
- The DASCH absence is not cut-manufactured (late raw detections are
  zero) and not a field-wide coverage effect (field control in the
  dossier: only 1% of the
  field's screenable sources end before 1950).
- Proper motion (24.5 mas/yr, ~1.6
  arcsec since 1950) is too small to walk it out of the extraction
  window.
- The absence is statistically solid: 20.08 late
  detections expected if unchanged, zero observed.
- Cut 6 passes: none within 15 arcsec.

Open question: why does DASCH stop detecting a star that is still there
after 1949.9, across 48 deep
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

- Dec 23 rule (a) 45-arcsec neighbor flag: TRIPPED. Brighter refcat neighbor APASS_J053846.0-444043 at 31.1 arcsec, stdmag 12.38 (1.44 mag brighter than the target's 13.82). The cutout gate must therefore be read per camera and only on plates where the neighbor's image is narrower than the separation, and any halo-geometry survival requires synthetic-injection calibration before it is reported.
- VSX cross-match: attempted 2026-12-23 via vsx.aavso.org (query.votable route in code/crossmatch_vanished.py); the route returned HTTP 403 / dropped connections for all five batch-7 flags. Novelty is UNVERIFIED tonight, per the standing rule.
- Cutout gate: running as runs/2026-12-23-cutout-gate-batch7 (code/check_vanished_cutouts_batch7.py); outcome appended below when complete.

## Gate outcome (Davey, 2026-12-23): KILLED

Cutout gate (runs/2026-12-23-cutout-gate-batch7): the star is PRESENT on b 76111 (1952.2) and dsb 693 (1981.2); control plate present. Gate verdict DIES - extraction failure. No critique: killed on the project's own data checks. Final ruling: KILLED.
