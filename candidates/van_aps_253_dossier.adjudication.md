# Adjudication: S2100101335 (field aps) - vanished flag

Date: 2026-12-22. Dossier: `van_aps_253_dossier.md`.

## Ruling: **UNRESOLVED - live candidate**

What is established:
- The star exists today: Gaia DR3 has it 0.88 arcsec from the
  catalog position at G = 12.645684, consistent with its APASS stdmag
  13.20. It did not vanish permanently.
- The DASCH absence is not cut-manufactured (late raw detections are
  zero) and not a field-wide coverage effect (field control in the
  dossier: only 0% of the
  field's screenable sources end before 1950).
- Proper motion (54.6 mas/yr, ~3.6
  arcsec since 1950) is too small to walk it out of the extraction
  window.
- The absence is statistically solid: 45.45 late
  detections expected if unchanged, zero observed.
- Cut 6 passes: none within 15 arcsec.

Open question: why does DASCH stop detecting a star that is still there
after 1949.6, across 150 deep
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

## Amendment (Davey, 2026-12-23, batch 16): gate, pair-light, critique

Cutout gate SURVIVES both rounds (0 present on 9 plates, early
control PRESENT), but every classified gate plate is from
1950.4-1951.6. Pair-light: calibration imperfect (pre-cutoff merged
10.70 sits between the pair prediction 10.51 and neighbor-alone
10.87); the post-cutoff merged level, 10.51, lands exactly on the
pair-present prediction. Helium critique (gemini-helium, xhigh,
finish STOP): KILL recommended. VSX 404: novelty UNVERIFIED.

Adjudication, claim by claim:
- "Early deep fraction 0.30 undefined / irreproducible": NOT
  SUSTAINED. The screen record defines its early scope:
  early_deep_rows = 165, fraction = 0.30303, expected late =
  0.30303 x 150 sane = 45.45 exactly. Helium again summed the full
  decade table instead of the screen's early window.
- "Detections collapse after 1919, not after 1949 - a series-mix
  artifact": SUSTAINED, and it is the leading mundane explanation.
  36 of the 45 pre-1950 deep detections sit in 1890-1919 on only
  47 deep plates (77%); the 1920-1949 deep rate is 9/639 = 1.4%,
  at which the late zero is unremarkable (lambda ~ 2.1). One sharp
  early series ending around 1919 reproduces the table.
- "Gate plates prove absence only at 1950.4-1951.6": SUSTAINED.
- "Post-cutoff merged light equals the pair-present prediction":
  SUSTAINED as stated; the pre-cutoff calibration mismatch keeps
  it short of decisive.
- PM displacement 3.6 arcsec stands as a partial contributor.

## Ruling after critique: **UNRESOLVED**

The KILL is not sustained on its headline arithmetic, but the
series-mix objection is strong and uneliminated. Open question:
which series produced the 1890-1919 detections, and is the star
absent on sharp gate plates from the 1960s-1980s? Decisive next
tests: per-series split of the early detections, and a gate pass
on later-decade sharp plates with injection calibration at this
25.7-arcsec bright-neighbor geometry. Gaia DR3 has the star today
at G = 12.65, so the claim would be a faint episode, not a
permanent disappearance. NOT a discovery.

## Final ruling, 2026-12-23 14:08

**KILLED.** Visible at normal brightness on 6 late plates, 1950s to 1980s. Decisive test: `runs/2026-12-23-vanished-decisive-test/report.md`. Ruled under Alex's standing approval of Claude's recommendations, 2026-12-23 14:08.
