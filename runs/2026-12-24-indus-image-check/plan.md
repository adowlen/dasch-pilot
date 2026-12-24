# Plan: did APASS_J220044.7-542312 really fade in 1904.4-1909.5? Written before any cutout was downloaded

2026-12-24. Independent image measurement. DASCH's calibrated magnitudes of the star are not used. Used from DASCH: the images and their sky positions, catalog magnitudes and colors of stars, and (only to choose plates) each plate's date, limiting magnitude and color term.

What I already knew: earlier write-ups claim a 1.3-2 mag fade in 1905.4-1906.5 and about 0.3-0.9 mag in 1904 and 1907-1909. So the analyst is not naive. The blinding is in the code and the choices below, fixed now.

## Plates
Solution number 0 only; color term present and within +/-0.6; not on the wrong-date list; no quality cut based on the target. Whether the pipeline detected the star is not used.
- Fade window 1904.4 <= year < 1909.5. Comparison: 1895.0-1904.4 and 1910.0-1935.0.
- Series A: every plate (limit missing for some near the plate edge; kept, these are always deep).
- Series B: every fade plate with limit >= 14.0. Comparison: all 1910-1935 plates with limit >= 14.0, plus 1895-1904 plates chosen by nearest limit to the fade plates (no replacement, seed 1), to reach 2 x the fade plates and at least 34.
- Series AM: fade plates with limit >= 13.6; comparison plates with limit >= 13.4, deepest first, up to 22. There are too few deep AM comparison plates to reach 2 to 1. Known shortfall.
- Two cutouts per plate, 20 arcmin wide: field 1 on the target; field 2 on APASS_J215721.0-543032 (13.43, color 1.41), 30 arcmin west: the reddest calm star of similar brightness in the project's census (overall scatter 0.075 mag). It is the main color control.

## Blinding
Each cutout is stored as pixels and sky coordinates only, under a random plate code (both fields share it). Stars get random codes too. The code-to-plate and code-to-star keys are separate files that the measuring script does not open. The curve needs catalog magnitudes, so stars are given to it with magnitude but no name or color. Measurements are written and hashed before unblinding.

## Measurement (same code for every star, no star treated specially)
1. Stars: catalog 10.5-15.6, at least 200 matches, inside +/-570 arcsec. "Isolated" = no catalog star brighter than m+2 within 30 arcsec.
2. Position: catalog + the plate's median offset (from bright neighbors, per field). No re-centering on single stars. (Target's proper motion is about 1.5 arcsec in 95 years, about 1 pixel: ignored; tested later.)
3. FWHM from the median profile of neighbors. Aperture radius = 1.0 x FWHM, within 4 to 16 pixels (1.44 arcsec each). Background: clipped median in a ring from 2.5 to 4 x radius, catalog stars masked. Noise: scatter of the same aperture on empty places.
4. Curve: instrumental magnitude as a smooth monotone (quadratic, robust) function of catalog magnitude, from isolated neighbors of both fields, with a free offset between fields, and never including the star being measured. Neighbors are used down to the magnitude where the median signal/noise falls to 4. The star's magnitude is read off the curve.
5. Signal/noise under 3: the value is the magnitude of a 3-sigma signal, marked as a limit (fainter than). In medians a limit counts at its value, which understates a fade.
6. A plate is dropped if fewer than 8 neighbors remain or the curve scatter is over 0.40 mag. This is decided without knowing the date.

## Controls
Every isolated star with magnitude 12.5-14.7 in either field is run through the same procedure as if it were the target (leave-one-out). At least 6, expected about 20, including the red control.

## Statistics
Fade D = median(fade window) - median(comparison), per star, per series; positive = fainter. Uncertainty = the larger of the bootstrap over plates (4000) and 1.2533 x 1.4826 x MAD / sqrt(n) of both groups in quadrature.

## Decision rule
**CONFIRMED AT THE IMAGE LEVEL** only if all four hold:
1. D >= 0.30 mag and D >= 3 x uncertainty in at least two series separately.
2. No control star meets test 1 (same sign, at least two series).
3. The red control's D, combined over the series that pass (inverse-variance), is under one third of the target's.
4. No catalog star within 60 arcsec could cause it (a blend makes a star brighter; checked by listing them).
**NOT CONFIRMED** otherwise. If D >= 0.30 is found in one series only, say so.

Reported also, not part of the rule: D for the deep part (1905.3-1906.6) and for 1904.4-1905.3 and 1906.6-1909.5 apart; comparison before and after apart; year-by-year medians; start, end, depth, gradual or not; a check with fixed apertures and re-centering; and a color slope (D of controls against color), extended to 1.53.
"Confirmed" here means the star's image was really fainter. It says nothing on cause, and it is not a discovery claim.

Requests: cap 250, 8 used before this plan (exposure list, two catalogs, five refused calls for too large a radius).

## Amendment, blind (added while cutouts were downloading; no code opened, no star or plate identified)
A code test on 14 coded plates showed that a radius of 1.0 x FWHM collects much background on plates with wide images. The radius for the main result will be either 1.0 x FWHM or 0.6 x FWHM (at least 3 pixels), chosen blind for the whole set: the one with the smaller typical leave-one-out error over all isolated stars, provided it keeps at least as many plates. Both are reported.

## Blind choice, 2026-12-24T14:37:14Z
Main result: radius 1.0 x FWHM (typical leave-one-out error 0.252 mag, 115 of 116 plates usable; 0.6 x FWHM gave 0.279 and 111). Files frozen before unblinding (sha256):
- meas_main.csv: c04ced8d248f7096e9c20175cc8ca4d369516318bb4dffa4f4714be469a2a995
- meas_small.csv: cc599c20c83d59b10cf14a942dd0053276447e836cd60a92f6c25d577f711218
- measure.py: ec71ad432822459e5ecc6c6f674e3c36940235418cb1ed04541c1cbf8c2366fb
- analyze.py: 6bceb624b17ef4c8570505e9ca3d83a3499585250d8ef387a83fc0f17d724917
