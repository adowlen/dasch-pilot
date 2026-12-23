<!-- Critique of van_hya_103_dossier.md via gemini.py: model_version=gemini-helium, finish_reason=CONTINUATION, usage={"promptTokenCount": 3487, "candidatesTokenCount": 4901, "totalTokenCount": 69023, "promptTokensDetails": [{"modality": "TEXT", "tokenCount": 3487}], "candidatesTokensDetails": [{"modality": "TEXT", "tokenCount": 4901}], "thoughtsTokenCount": 60635, "serviceTier": "standard"} -->

# Critique: APASS_J093958.0-100117 (field hya, local_id 103)
Dossier: van_hya_103_dossier.md
Critiqued: 2026-12-22
Critic: Gemini Helium (xhigh thinking)

## Verdict recommendation
**KILL.** The dossier's own Gaia DR3 cross-match places an intact `G = 12.96`, `BP-RP = 0.98` star at `0.13 arcsec` from `APASS_J093958.0-100117` (chance coincidence `1.9e-5`), directly falsifying `candidate_vanished` / `SURVIVES (absent branch)`. Meanwhile, the post-1950 DASCH non-detections sit inside a `~5–12 sigma` halo from a `1.07`-mag-brighter neighbor `25.9 arcsec` away on just three under-documented cutouts (`rb 16659`, `ac 41913`, and a `3.5 sigma` excess on `dsb 707`), following an unexamined 1919/1920 cliff that already dropped deep detections from `95.7%` to `20.2%`, and the dossier fails its audit on missing cutouts, light curve, witness metrics, series breakdown, VSX check, and an irreconcilable `0.35` baseline fraction.

## Strongest mundane explanation
**Primary (explaining both the "vanished" flag and the post-1950 dropout): a live star blended into the halo of `APASS_J093958.6-100141` across a plate-series/resolution shift, compounded by a compromised cutout mirror test.**

1. **The star did not vanish.** Gaia DR3 contains a `G = 12.959474`, `BP-RP = 0.98` source at `0.13 arcsec` (`0.09 px` at `1.44 arcsec/px`) with proper motion `11.1 mas/yr` (`0.73 arcsec` since 1950, `1.27 arcsec` since 1901.4, `1.42 arcsec` since 1888.1 — all `< 1.0 px`). Comparing the target and its `25.9 arcsec` neighbor `APASS_J093958.6-100141` (`stdmag = 12.91`, Gaia match at `25.7 arcsec` with `G = 12.08`, `BP-RP = 0.83`): the target has `stdmag - G = 13.98 - 12.96 = +1.02 mag` vs the neighbor's `12.91 - 12.08 = +0.83 mag`. The `+0.19 mag` offset tracks the target's `+0.15 mag` redder `BP-RP` (`0.98` vs `0.83`), consistent under general stellar photometry with a blue-band `stdmag` (and APASS `color = 0.79`). APASS `stdmag = 13.98` also matches DASCH `early median mag = 13.96` to `0.02 mag`. The dossier never acknowledges this contradiction.
2. **Every post-1950 cutout sits inside the bright neighbor's halo, unlike the single early control.** The neighbor is `1.07 mag` brighter in `stdmag` (`10^(0.4*1.07) = 2.68x` flux; `10^(0.4*0.88) = 2.25x` in `G`) at `25.9 arcsec` (`18.0 px`), placing its center only `14.0 px` (`20.1 arcsec`) from the edge of the target's `r = 4 px` (`5.76 arcsec`) aperture. On the lone early control `a 5224` (`1901.4`), `ap_sig = 9` and `mirror_sig = 8.9`, implying `~0 sigma` halo contribution (assuming a common noise scale — the dossier omits the formula). On all three post-1950 cutouts, `ap_sig - mirror_sig` implies substantial neighbor halo right at the target position:
   - `rb 16659` (`1950.4`): `ap_sig = 12`, `mirror_sig = -0.2` (`~12 sigma` halo).
   - `dsb 707` (`1981.2`): `ap_sig = 11`, `mirror_sig = 3.5` (`~7.5 sigma` halo — **and** a `3.5 sigma` excess over it).
   - `ac 41913` (`1951.2`): `ap_sig = 4`, `mirror_sig = -1.0` (`~5 sigma` halo).
   In addition, `peak = no` on **all four** plates including `a 5224`, leaving the peak/prominence finder completely unvalidated.
3. **The 12-angle mirror ring can self-subtract a real star on broad-PSF plates.** Twelve evenly spaced angles sit `30 deg` apart on a `25.9 arcsec` circle around the neighbor. The `±30 deg` adjacent-angle samples lie at chord distance `2 * 25.9 * sin(15 deg) = 13.41 arcsec` (`9.31 px`) from the target center — leaving an edge-to-edge gap of only `9.31 - 8.0 = 1.31 px` (`1.89 arcsec`) outside the `r = 4 px` target aperture. Under general plate/PSF behavior, even a `12 arcsec` FWHM Gaussian (`sigma = 5.10 arcsec = 3.54 px`) puts `exp(-(5.31/3.54)^2 / 2) = 32.5%` of peak target flux at the nearest edge of each `±30 deg` aperture, inflating the halo model and crushing `mirror_sig`. Asymmetric coma, guiding trails, diffraction spikes, or photographic density compression/saturation inside the bright neighbor's wing would further distort `mirror_sig`.
4. **The pre-1950 detection history already broke in 1920, long before 1948.1.** Deep detection fraction was `22/23 = 95.7%` in 1880–1919, then plunged to `66/327 = 20.2%` in 1920–1949 (`p ~ 1.4e-13`; see Statistical objection 2), while `94/200` (`47.0%`) of raw detections failed cuts (`54` `standard AFLAGS`, `4` `separation >15 arcsec`, `36` `SUSPECTED_DEFECT`). The dossier reports zero plate-series counts, so it cannot rule out a series-mix hypothesis (general plate-archive behavior to check against headers/WCS scales): `a`-series/higher-resolution plates achieving `~96%` detection and patrol series (`rb`, `ac`, `dsb` — the dossier itself describes `dsb` as a "patrol-plate pattern") yielding `~0%` extraction due to neighbor blending, making up `~79%` of 1920–1949 deep opportunities and `100%` of the 41 post-1950 ones (`25/41 = 61.0%` are in the 1980s, where `dsb 707` actually reads `3.5 sigma`, dismissed only by citing an unseen adjudication for `hya J093932`).

**Secondary mundane explanation (only if `rb 16659` and `ac 41913` truly survive visual, PSF, and matched-witness checks): a temporary, ordinary fading episode of a surviving star, not a vanishing.** Because `rb 16659` (`1950.4`) and `ac 41913` (`1951.2`) are only `0.8 yr` apart (just `2.3` and `3.1 yr` after `1948.1`), genuine faintness on both plates — followed by `stdmag = 13.98` in APASS and `G = 12.96` in Gaia DR3 — is consistent with a recovering fading event such as an R Coronae Borealis / dust-fading variable, a long-period eclipsing binary, or a VY Scl-like prolonged low state (compatible with moderate `BP-RP = 0.98`, `color = 0.79`; unlike a typical red Mira). With VSX, modern synoptic surveys, Gaia DR3 variability/parallax/RUWE, IR colors, and even the 1888–1948 light curve all missing, ordinary astrophysics is completely untested.

## Statistical objections
1. **Irreconcilable `early deep detection fraction = 0.35` inflates significance by `4,500x–8,300x`.**
   Summing the decade table yields:
   - 1880–1919: `det on deep / deep opp = (1+6+12+3)/(1+6+13+3) = 22/23 = 0.9565` (`good det = 35`)
   - 1880–1929: `25/37 = 0.6757` (`good det = 39`, matching `Early: 39 detections`)
   - 1880–1939: `52/172 = 0.3023` (`good det = 68`)
   - 1880–1949: `88/350 = 0.2514` (`good det = 106`)
   - 1920–1949: `66/327 = 0.2018` (`good det = 71`)
   No contiguous cumulative pre-1950 window gives `0.35` (nor does `106/350 = 0.303`). Recomputing the chance of `0` detections in `41` late deep opportunities (`12+0+4+25 = 41`):
   - At the unverified `p = 0.35`: `(1 - 0.35)^41 = exp(41 * ln(0.65)) = exp(-17.662) = 2.14e-8`
   - At full pre-1950 `p = 88/350 = 0.2514`: `(1 - 0.2514)^41 = exp(-11.873) = 6.98e-6` (one-sided Fisher's exact test vs `0/41`: `p = 1.49e-5`)
   - At immediately preceding 1920–1949 `p = 66/327 = 0.2018`: `(1 - 0.2018)^41 = exp(-9.243) = 9.68e-5` (**4,520x** larger than at `0.35`). One-sided Fisher's exact test (66/327 vs 0/41): `C(327,66)/C(368,66) = prod_{k=0..40} (302-k)/(368-k) = exp(-8.634) = 1.78e-4` (**8,340x** larger than at `0.35`; two-proportion pooled `z = 0.2018 / sqrt(0.17935 * 0.82065 * (1/327 + 1/41)) = 3.18`).

2. **An unaddressed 1919/1920 cliff (`p ~ 1.4e-13`) dominates the entire detection history — and `1948.1–1949.9` is missing.**
   Comparing 1880–1919 (`22/23 = 95.7%`) against 1920–1949 (`66/327 = 20.2%`) gives a pooled two-proportion `z = (0.9565 - 0.2018) / sqrt(0.25143 * 0.74857 * (1/23 + 1/327)) = 8.06` and one-sided Fisher `p ~ 1.4e-13` — nine orders of magnitude stronger than the 1949/1950 drop (`1.78e-4`). Non-deep detections show a similar collapse: `8/59 = 13.6%` in the 1890s (`13/772 = 1.68%` in 1880–1919) vs `5/1273 = 0.39%` in 1920–1949 (`1/253` in 1920s, `2/421` in 1930s, `2/599` in 1940s), so `0/352` late non-deep rows (`393 - 41 = 352`) is completely expected (`352 * 5/1273 = 1.38` expected; `P(0) = 0.25`). Also, the claim states `41` deep opportunities "after its last detection" (`1948.1`), yet `12 + 0 + 4 + 25 = 41` comes strictly from 1950–1989; `1.9 yr` of the `178`-deep-opportunity 1940s (`1948.1–1949.9`) is unaccounted for.

3. **Look-elsewhere correction is absent, and even `N = 198` (field `hya` alone) breaks significance.**
   - Using `N = 198` screenable-early sources in `hya` alone:
     - `1920–1949` binomial (`9.68e-5`): `1 - (1 - 9.68e-5)^198 = 0.0190` (`~2.1 sigma` one-sided).
     - `1920–1949` Fisher (`1.78e-4`): `1 - (1 - 1.78e-4)^198 = 0.0346` (`~1.8 sigma` one-sided).
     - `1880–1949` binomial (`6.98e-6`): `0.00138` (`~3.0 sigma` one-sided); Fisher (`1.49e-5`): `0.00295` (`~2.75 sigma` one-sided).
   - This is "dimming batch 4," so total `N_screened` across the campaign is omitted and likely far larger than `198`. Illustratively, at `N_screened = 2,000`, `1 - (1 - 9.68e-5)^2000 = 0.176` (`18%`) and `1 - (1 - 1.78e-4)^2000 = 0.300` (`30%`). Moreover, the dossier's own field control reports `2%` of `198` (`~4` sources; exact integer omitted) ending before 1950, so this target is not even unique inside `hya`.

4. **Non-independence and temporal/series clustering invalidate `N = 41` as i.i.d. trials.**
   In 1950–1989, `25/41` (`61.0%`) of deep opportunities cluster in the 1980s, `12/41` (`29.3%`) in the 1950s (alone `(1 - 0.2018)^12 = 0.067`), `0` in the 1960s, and `4/41` (`9.8%`) in the 1970s (alone `0.406`). Only three series (`rb`, `ac`, `dsb`) appear in the late cutouts, versus `a` for the control. If detection probability depends strongly on plate series (e.g., `~96%` on `a`-like plates vs `~0%` on blended patrol plates), the effective number of unblended post-1950 trials can be `0`, not `41`.

5. **Unmatched field control.**
   The `198` screenable-early control sources in `hya` are not stratified by `stdmag` (note `Bright-end regime: False`) or by proximity to a brighter neighbor (`<= 26 arcsec` to a `>= 1 mag` brighter star). An unmatched control cannot rule out a magnitude- and crowding-dependent dropout across late series.

6. **Cutout `ap_sig` / `limiting_mag_local` inconsistency and Gaia chance-alignment arithmetic.**
   - On `a 5224` (`lim = 15.01`, `1.03 mag` deeper than `stdmag = 13.98`, i.e., `10^(0.4*1.03) = 2.58x` limiting flux), `ap_sig = 9` implies `9 / 2.58 = 3.49 sigma` at the limiting mag. Purely illustrative linear scaling (caveat: ignores photographic density nonlinearity, PSF width vs fixed `r = 4 px`, and local background noise elevation near the neighbor) predicts `~30 sigma` on `rb 16659` (`lim = 16.30`, `8.47x`), `~18 sigma` on `dsb 707` (`lim = 15.74`, `5.06x`), and `~13 sigma` on `ac 41913` (`lim = 15.42`, `3.77x`). Observed `ap_sig = 12`, `11`, `4` (and `mirror_sig = -0.2`, `3.5`, `-1.0`) — especially `ac 41913` having less than half `a 5224`'s `ap_sig` despite being `0.41 mag` *deeper* — indicates either severe local sensitivity/PSF/halo-model failure or genuine dimming in 1950–1951 (not vanishing).
   - Given the single other `G <= 13` Gaia DR3 source in the `30 arcsec` cone (`25.7 arcsec`, `G = 12.08`), the chance alignment probability of an unrelated `G <= 13` star within `0.13 arcsec` is `0.13^2 / 30^2 = 1.88e-5` (`~1 in 53,000`), even before folding in the magnitude/color match.

7. **No per-point error bars, empirical noise model, or magnitude-trend statistic.**
   The dossier reports zero individual magnitudes or photometric error bars, does not state how many of the `106` good detections even carry a usable error bar, and uses no empirical field noise/dropout model for `stdmag ~ 14.0` stars with a `~12.9 mag` neighbor at `~26 arcsec`.

8. **Under-sampled cutout gate (`3/41 = 7.3%`) with clustered dates and an arbitrary `4 sigma` cutoff.**
   Two of the three late cutouts (`rb 16659` at `1950.4`, `ac 41913` at `1951.2`) are only `0.8 yr` apart, leaving a `30.0 yr` gap to `dsb 707` (`1981.2`). The single plate checked in 1960–1989 (`dsb 707`) reads `3.5 sigma` — just `0.5 sigma` below `"present"` (`>= 4 sigma`) and `1.5 sigma` above `"absent"` (`<=
