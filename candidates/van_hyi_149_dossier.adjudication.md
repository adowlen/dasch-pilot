# Adjudication: S012301255 (field hyi) - vanished flag

Date: 2026-12-22. Dossier: `van_hyi_149_dossier.md`.

## Ruling: **UNRESOLVED - live candidate**

What is established:
- The star exists today: Gaia DR3 has it 0.31 arcsec from the
  catalog position at G = 11.684781, consistent with its APASS stdmag
  12.40. It did not vanish permanently.
- The DASCH absence is not cut-manufactured (late raw detections are
  zero) and not a field-wide coverage effect (field control in the
  dossier: only 1% of the
  field's screenable sources end before 1950).
- Proper motion (18.8 mas/yr, ~1.2
  arcsec since 1950) is too small to walk it out of the extraction
  window.
- The absence is statistically solid: 4.58 late
  detections expected if unchanged, zero observed.
- Cut 6 passes: none within 15 arcsec.

Open question: why does DASCH stop detecting a star that is still there
after 1948.7, across 117 deep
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

## Amendment (Davey, 2026-12-23, batch 14): gate, pair-light, critique

The steps listed above have now run. (1) Cutout gate: round 1 SURVIVES
(b 75594 1950.8 absent, am 28042 1950.7 absent, early control PRESENT);
round 2 on sharp series: combined 7 absent / 0 present on 9 late
plates, SURVIVES. All classified gate plates are from 1950.7-1950.8.
(2) Pair-light: LOW POWER at this geometry (the G = 8.09 neighbor at
22.4 arcsec dominates; expected vanishing signal ~0.17 mag) - merged
9.69 before vs 9.60 after neither confirms nor refutes. (3) Helium
critique (gemini-helium, xhigh, finish STOP): verdict recommendation
KILL. (4) VSX route failed (HTTP 404): novelty UNVERIFIED.

Adjudication of the critique, claim by claim:
- "Early deep fraction irreproducible (10/550 = 0.018, not 0.0436)":
  NOT SUSTAINED. Helium summed the dossier's full pre-1950 decade
  table, but the screen's early window is a defined scope: the screen
  record gives early_deep_rows = 252 and n_early_det = 11, and
  11/252 = 0.04365 exactly; expected late = 0.04365 x 105 sane late
  deep = 4.58 exactly. Same scope error as the eri2 critique.
- "The 1910s spike drives the baseline": SUSTAINED as a fragility
  objection. Four of the 11 early deep detections sit in the 1910s
  (4/11 deep plates); the 1920s-1940s deep rate is ~1%, at which the
  late 0/117 is unremarkable (Helium's Fisher p ~ 0.34 stands against
  that alternative baseline). The screen baseline is defined a priori,
  so this does not kill the flag, but the lambda = 4.58 figure is
  only as strong as the 1910s plates.
- "Gate plates prove absence only at 1950.7-1950.8": SUSTAINED. No
  classified plate is later than 1950.8, although 80 of the 117 late
  deep opportunities are 1970s-1980s plates.
- "Bright-neighbor halo / threshold mundane explanation not
  eliminated": SUSTAINED as uneliminated. 32 of 46 raw detections
  failed cuts; the star sits 22.4 arcsec from a 27x brighter star of
  the same color.
- Look-elsewhere and field-control matching objections: SUSTAINED in
  part (the 1% field control is not matched on magnitude or crowding).

## Ruling after critique: **UNRESOLVED**

The KILL recommendation is not sustained on its headline arithmetic,
but its fragility objections are. Open question: is the star absent
on sharp late plates from the 1960s-1980s (not only 1950.7-1950.8),
and do the 1910s early detections survive plate-level inspection?
Decisive next test: cutout gate on the sharpest 1970s-1980s deep
plates at this position, plus plate-level review of the four 1910s
deep detections. Until then the source stays a live candidate. It is
NOT a discovery and must not be described as one.

## Final ruling, 2026-12-23 14:08

**CLOSED.** Lost in its neighbor's glare on every late plate, and DASCH lists no later sharp plate. Decisive test: `runs/2026-12-23-vanished-decisive-test/report.md`. Ruled under Alex's standing approval of Claude's recommendations, 2026-12-23 14:08.
