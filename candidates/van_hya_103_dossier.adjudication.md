# Adjudication: APASS_J093958.0-100117 (hya 103) - KILLED at the cutout gate

Program C vanished-star screen, batch 4 (2026-12-22). Cutout gate run 2026-12-22 (runs/2026-12-22-cutout-gate/), Helium critique and critique adjudication the same day.

## Campaign adjudication (pre-critique)

The dossier's claims were checked against the screen outputs and the Gaia cross-match and held as written: 106 good detections, early median 13.96, last detection 1948.11, 41 deep late opportunities with zero detections, Gaia DR3 counterpart at 0.13 arcsec (G 12.96, pm 11.1 mas/yr), field control unremarkable (2% of 198 end before 1950). The open question was referred to the plate cutouts: decades-long faint episode vs late-series extraction failure at this position.

## Cutout gate (raw)

3 late plates: rb 16659 absent (mirror -0.2), ac 41913 absent (mirror -1.0), dsb 707 ambiguous (mirror +3.5, a shoulder excess); early control a 5224 present (mirror +8.9); comparison star detected on all three. Raw verdict: SURVIVES (absent branch).

## Helium critique adjudication

The critique recommends KILL. Its Gaia-presence argument (the star is in Gaia today) attacks a claim the dossier never made and would not by itself sustain a kill; the candidate was always a faint-episode hypothesis. Its methodological objections, however, were tested with new data and are SUSTAINED:

1. Per-series split (cached light curve): the detecting series (a, b, i, mf) all end before 1950; the post-1950 series (rb, ac, am, ax, rh, dsb) never detected the star in any era (rb 0/73 pre-1950 deep rows). The critique's series-mix mechanism is confirmed for the light curve.
2. Synthetic injection at the target's exact geometry (25.9 arcsec from APASS_J093958.6-100141, full brightness 13.98): rb 16659 classifies the injection ABSENT 7/7, ac 41913 ABSENT 7/7. The mirror test is blind here - the adjacent-angle samples 9.3 px away absorb a real star into the halo model, exactly the critique's self-subtraction mechanism. Both absent verdicts are non-probative.
3. On dsb 707, the one plate where injections prove the gate works (5/7 present), the real target reads a +3.5 sigma excess - consistent with a present, somewhat fainter star in 1981, not with absence.

## Ruling

KILLED at the cutout gate. Every piece of absence evidence dissolves under calibration: the light-curve silence is fully explained by the series mix and the neighbor blend, the two absent cutouts are proven blind alleys, and the single functional plate points the other way. Data: runs/2026-12-22-cutout-gate/van_hya_103_injection.json. This candidate is closed; it is not a discovery and never was one.
