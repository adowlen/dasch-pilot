<!-- Critique of symb_oy_cyg_dossier.md via gemini.py: model_version=gemini-helium, finish_reason=CONTINUATION, usage={"promptTokenCount": 8236, "candidatesTokenCount": 2566, "totalTokenCount": 73772, "promptTokensDetails": [{"modality": "TEXT", "tokenCount": 8236}], "candidatesTokensDetails": [{"modality": "TEXT", "tokenCount": 2566}], "thoughtsTokenCount": 62970, "serviceTier": "standard"} -->

# Critique: OY Cyg (APASS_J195443.9+391757 / ref 419544391391757)
Dossier: symb_oy_cyg_dossier.md
Critiqued: 2026-12-21
Critic: Gemini Helium (xhigh thinking)

## Verdict recommendation
KILL. The dossier's headline `+5.92 mag` peak comes from a single `rms = n/a` plate (`j 3149`, AFLAGS `277348480`) flagged with the pipeline's own `LARGE_DRAD+BAD_PLATE_QUALITY = YES` artifact signature, and the underlying `1945.82–1949.88` plateau (`~11.93 mag`) is directly indicted as a probable non-blue (red-emulsion/color-term) bandpass artifact on an extraordinarily red star (`color = 2.87`): all three bright plateau/isolated groups (`ir`, `j`, `mc`, `dnr`) sit at `11.62–12.44 mag`, the dossier's own control plate `mc 34810` reads `15.55 mag` on the exact same date (`1946-09-01`) as `ir 9001` (`11.43 mag`, a `4.12 mag` contradiction), and zero emulsion/logbook-class metadata or same-color comparison stars are provided. Even if the plateau were later shown to be genuine blue-band brightening, the dossier fails on audit alone (missing light curve, truncated comparison stars, undecoded AFLAGS, `20.1%` screen hit rate, and zero literature/masking coverage for a cataloged `ZAND` variable).

## Strongest mundane explanation
**Red-/yellow-emulsion bandpass contamination on a very red star (`color = 2.87`), overlaid with isolated plate defects (`j 3149`, `j 2396`, `ir 9001`) — followed by unmasked ordinary `ZAND` variability as the fallback.**

1. **The headline `+5.92 mag` eruption is a single flagged defect (`j 3149`).**
   `j 3149` (`1949-08-17`, `exp 16423`, mag `9.43`, `rms = n/a`) sets `15.353 - 9.43 = +5.923 mag`. It carries `AFLAGS = 277348480` and `artifact signature (LARGE_DRAD+BAD_PLATE_QUALITY) = YES`, and sits `3.01 mag` brighter than `j 2982` (`1949-05-29`, `12.44`) before it and `2.94 mag` brighter than `j 3325` (`1949-10-02`, `12.37`) after it. Its cutout summary is also anomalous (Section 7): `(central median 6217 - border 4063) / (peak 7663 - border 4063) = 2154 / 3600 = 0.60`, meaning the median pixel across an entire `11×11` box sits at `60%` of peak height (versus `573 / 2378 = 0.24` on `ir 9001`), consistent in general plate behavior with a bloated/saturated or extended emulsion flaw rather than an unsaturated stellar core. Likewise, `j 2248` (`1948-05-02`, `11.76`, `rms = n/a`) and `j 2377` (`1948-08-07`, `11.71`, `rms = n/a`) carry `AFLAGS = 8913024` and `artifact signature = YES` yet were left in Group 1. Removing only `j 3149` cuts the peak amplitude from `+5.92 mag` to `+4.21 mag` (`j 2396`, `1948-08-11`, `11.14`, itself a single-night `0.72 mag` spike bracketed by `j 2392` `11.86` the night before and `j 2402` `11.86` three nights later).

2. **A non-blue (red/yellow) emulsion offset explains ALL four groups simultaneously — including the multi-series overlap.**
   In general photographic-plate behavior, a star with `color = 2.87` appears dramatically brighter on red-emulsion exposures (logbook class digit `"2"`) or yellow-emulsion exposures than on blue plates. The dossier never labels the passbands of `stdmag` (`16.03`) or `color` (`2.87`), but `stdmag = 16.03` closely tracks VSX's blue photographic range (`14.8–16.2 p`). If `color = 2.87` is `B - V`, then `V ≈ 16.03 - 2.87 = 13.16 mag`, and `R` for a very red star lies roughly `1–2 mag` brighter still (`~11.2–12.2 mag`). Every single flagged group hits those magnitudes regardless of decade:
   - **Group 1** (`1945.82–1949.88`, `ir`, `j`, `mc`): `73` of `76` points lie in `11.62–12.44 mag` (median of all `76` points = `11.925 mag`, i.e. `4.11 mag` brighter than `stdmag = 16.03`, `3.43 mag` brighter than LC median `15.353`).
   - **Group 2** (`1968-09-19`, `dnr 118`): `11.68 mag` (`4.35 mag` brighter than `stdmag = 16.03`) — right inside Group 1's band.
   - **Group 3** (`1943-09-13`, `1943-09-16`, `mc 33074`, `mc 33080`): `11.99`, `11.93 mag` (`4.04–4.10 mag` brighter than `stdmag = 16.03`) — dead center of Group 1's band.
   - **Group 4** (`1966-08-19`, `dny 1355`): `13.39 mag` (`2.64 mag` brighter than `stdmag = 16.03`, within `0.23 mag` of `13.16`).
   *(Because the dossier omits plate-series bandpass/logbook-class metadata, any association of `dnr` with red and `dny` with yellow emulsions is flagged here as a hypothesis to verify against DASCH metadata, not an established fact from the dossier.)*

   The dossier's dismissal of red-emulsion contamination in Section 9 (*"red-emulsion caution applies to single-series red-plate brightenings (corroboration here spans multiple series by construction)"*) is **logically invalid**. Multiple cameras (`ir`, `j`, `mc`, and `dnr` in 1968) can all expose red/panchromatic plates, so multi-series corroboration only rules out a single-instrument defect, never a shared non-blue bandpass. Crucially, the two comparison stars (`N03030318094`, `N03030318813`) have **no reported colors**, so their near-median behavior on a subset of plates does not exclude a color-dependent/red-emulsion offset.

3. **Direct same-night contradiction: `ir 9001` (`11.43 mag`) vs. `CONTROL mc 34810` (`15.55 mag`).**
   Section 7 reports `CONTROL mc 34810` on **`1946-09-01`** at `mag 15.55` — the **exact same calendar date** as `ir 9001` (`1946-09-01`, `11.43 mag`), and `1–3` days before `ir 9020` (`1946-09-02`, `11.96`) and `ir 9029` (`1946-09-04`, `11.92`). That is a **`4.12 mag` (`44.5×` flux) disagreement** on a single night, ignored by the dossier. A blue-vs-red emulsion difference on `1946-09-01` (with `ir 9001/9020/9029` red and `mc 34810` blue) explains this instantaneously; a genuine multi-year outburst cannot sit at `15.55 mag` on `1946-09-01` while at `11.43–11.96 mag` on `1946-09-01` through `1946-09-04`. (Alternatively, if `mc 34810` itself is miscalibrated or mis-dated — note its `central excess = 1066 ADU` and `peak = 6367 ADU` both exceed `ir 9001`'s `573 ADU` and `6043 ADU` despite being nominally `4.12 mag` fainter — that destroys Section 7's control check.)

4. **Shared undecoded `AFLAGS` across all 80 flagged points.**
   Every single one of the `80` flagged detections carries `524416 = 2^7 + 2^19` (0-based bits 7 and 19; 1-based bits 8 and 20):
   - `524416` (`2^7 + 2^19`): `70` rows (`67` in Group 1, `2` in Group 3, `1` in Group 4).
   - `1572992` (`2^7 + 2^19 + 2^20`): `1` row (`dnr 118`, Group 2).
   - `8913024` (`2^7 + 2^19 + 2^23`): `2` rows (`j 2248`, `j 2377`, both `artifact signature = YES`).
   - `268959872` (`2^7 + 2^19 + 2^28`):
