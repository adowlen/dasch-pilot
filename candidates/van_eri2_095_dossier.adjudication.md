# Adjudication: APASS_J020503.8-494055 (field eri2) - vanished flag

Date: 2026-12-22. Dossier: `van_eri2_095_dossier.md`.

## Ruling: **UNRESOLVED - live candidate**

What is established:
- The star exists today: Gaia DR3 has it 0.79 arcsec from the
  catalog position at G = 12.848992, consistent with its APASS stdmag
  13.78. It did not vanish permanently.
- The DASCH absence is not cut-manufactured (late raw detections are
  zero) and not a field-wide coverage effect (field control in the
  dossier: only 1% of the
  field's screenable sources end before 1950).
- Proper motion (50.4 mas/yr, ~3.3
  arcsec since 1950) is too small to walk it out of the extraction
  window.
- The absence is statistically solid: 4.16 late
  detections expected if unchanged, zero observed.
- Cut 6 passes: none within 15 arcsec.

Open question: why does DASCH stop detecting a star that is still there
after 1938.0, across 63 deep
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

## Critique and adjudication (2026-12-23, batch 8)

Helium critique (candidates/van_eri2_095_dossier.critique.md,
model gemini-helium, finish STOP): verdict recommendation KILL.

Adjudication, claim by claim:
- "The dossier silently drops the 1940s (666 rows, 130 deep opps)":
  NOT SUSTAINED as a dossier error. The screen's early/late eras
  exclude the 1940s by design (buffer decade between the early era
  and the late era, which starts 1950); the dossier's own decade
  table prints the 1940s in full, and they show 0 detections on 130
  deep opportunities - which, if those plates are comparable,
  strengthens the absence rather than weakening it.
- "Expected 4.16 cannot be reproduced": NOT SUSTAINED. The saved
  screen record gives early_deep_rows = 179 and
  early_det_frac_deep = 0.06704; 0.06704 x 62 = 4.16 exactly.
- Weak statistics: SUSTAINED. Lambda = 4.16 gives P(0) about 1.6%
  before any look-elsewhere correction, and the early deep
  detection fraction was only 6.7% - this star was marginal on
  DASCH plates from the start.
- Bright-neighbor halo: SUSTAINED as a live mundane explanation.
  T804508201 (stdmag 8.05) sits 33.3 arcsec away, outside cut 6's
  15 arcsec screen; the Dec 23 queue rule (a) now flags this
  geometry. The gate classified only 3 of 62 sane late plates
  (1 ambiguous) with no negative controls on early non-detection
  plates, so halo/threshold suppression on the post-1938 plate
  mix is NOT excluded.
- Pair-light power: SUSTAINED. Removing a 13.78-mag star from an
  8.05-mag blend changes the merged magnitude by about 0.006 mag;
  the test never had power here and its INCONCLUSIVE label stands
  as no evidence either way.

## Ruling after adjudication: **UNRESOLVED - live candidate**

The KILL is not sustained (its two headline arithmetic claims fail
verification), and the candidate does not clear either: the open
question is whether the post-1938 absence is extraction failure in
T804508201's halo on the post-1938 plate mix, or a real decades-long
faint episode on a star Gaia sees today at G = 12.85. Decisive next
test: cutout-gate negative controls on 1920-1939 non-detection deep
plates plus a larger late-plate sample. Novelty UNVERIFIED (VSX
HTTP 403). Not a discovery.

## Final ruling, 2026-12-23 14:08

**KILLED, on judgment.** Plainly visible at its place on 3 plates from 1950 and 1951, reading 0.5 to 0.7 mag bright, not faint. Decisive test: `runs/2026-12-23-vanished-decisive-test/report.md`. Ruled under Alex's standing approval of Claude's recommendations, 2026-12-23 14:08.
