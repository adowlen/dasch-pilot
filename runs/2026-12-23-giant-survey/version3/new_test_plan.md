# New test stars for version 3: fixed before any of their DASCH curves were downloaded (Dec 24, 08:45)

A separate Claude agent chose them from published papers only (`new_test_stars_all.csv`, `new_test_stars_notes.md`). Scored here: **10 stars with 14 dated fades** (later 12 stars with 18; see the end) (`new_test_stars_scored.csv`).

**Rule for scoring a fade:** published drop of at least 1 mag; at least 180 days long; dates graded A or B; not wholly inside the 1954 to 1969 gap in the plates. Two stars that pass this are left out because their papers show they don't fit "normally bright, then faint": PU Vulpeculae was faint until its 1978 outburst, a year before its fade, and HZ Herculis swings by 2 mag every 1.7 days and averages less than a 1 mag drop.

**How they're run:** at the calm-star setting (0.7 mag, 180 days), because the question is whether the search can see a fade that is really there. The stricter settings for strongly pulsating stars guard against false alarms, and what they cost is measured separately with planted fades.

**To pass:** as before, at least 4 stars must be testable (5 nights on 2 cameras inside a published window and 5 on each side, detected or missing on a deep enough plate, counted without looking at magnitudes), and at least three quarters of the testable stars must be found. One pass or fail; no second try with these stars.

**Weak points, known now:** V742 Lyrae's dates come from Harvard plates, and those of VZ Sagittarii and UX Antliae may. V Hydrae also pulsates by over 1 mag, which works against it. Only V Hydrae, V383 Scorpii and XX Ophiuchi involve a red giant or supergiant.

## Which fades can be tested (08:47, before any brightness was looked at)

Counting plates only, **4 stars can be tested: TT Arietis (1982 to 1984), UX Antliae (1937), V Hydrae (1942) and XX Ophiuchi (1950).** That is the smallest number the rule allows, so 3 of the 4 must be found. If XX Ophiuchi's short, shallow fade (200 days, 1.4 mag) and one other are missed, version 3 fails.

| star | years | nights inside | of them with the star missing | cameras | before | after | testable |
|---|---|---|---|---|---|---|---|
| TT Ari | 1982.2–1984.7 | 36 | 36 | 2 | 1185 | 86 | yes |
| SV Sge | 1981.0–1982.9 | 18 | 11 | 1 | 1087 | 90 | no, one camera |
| UX Ant | 1937.1–1938.0 | 9 | 5 | 3 | 262 | 473 | yes |
| V742 Lyr | 1968.8–1973.7 | 7 | 7 | 1 | 227 | 181 | no, one camera |
| V742 Lyr | 1979.6–1980.6 | 8 | 7 | 1 | 283 | 124 | no, one camera |
| V742 Lyr | 1984.1–1985.2 | 17 | 13 | 1 | 326 | 72 | no, one camera |
| VZ Sgr | 1929.4–1931.1 | 0 | 0 | 0 | 0 | 0 | no, almost no usable plates |
| V651 Mon | 1981.9–1986.0 | 13 | 1 | 1 | 912 | 13 | no, one camera |
| V383 Sco | 1900.5–1901.9 | 8 | 4 | 1 | 3 | 603 | no |
| V383 Sco | 1927.3–1928.8 | 8 | 0 | 1 | 307 | 299 | no, one camera |
| V Hya | 1924.5–1926.5 | 0 | 0 | 0 | 38 | 236 | no plates |
| V Hya | 1942.5–1943.5 | 11 | 11 | 2 | 136 | 127 | yes |
| XX Oph | 1950.3–1950.8 | 18 | 0 | 4 | 1188 | 181 | yes |
| MV Lyr | 1979.7–1989.5 | 168 | 168 | 1 | 722 | 6 | no, one camera |

**What this count gives away.** The number of missing nights already hints that TT Arietis and V Hydrae faded. It was seen before the threshold was locked, but nothing about the search was changed after it, and the agent building the search was not told.

**A limit it shows about the survey.** After 1970 most of these stars were photographed by a single camera, so any fade then cannot be confirmed by a second one. The survey will miss real fades in those years.

## Two stars added (09:18, before their curves were downloaded)

The review found that a working search would pass with only 4 testable stars about 55 to 70% of the time, mainly because of V Hydrae. So a second literature search looked for more. It found two stars that meet the scoring rule: **SU Tauri** (fades of 1898 to 1900 and 1904 to 1905) and **ASASSN-24fw** (1937 and 1980 to 1981, dates set by its 15,999-day period). All four dates rest at least partly on Harvard plates. The pass mark is unchanged: at least 4 testable stars, and at least three quarters of them found. V Hydrae stays in, though it will probably be missed.

**Counted 09:19, plates only.** Both added stars can be tested, on all four fades:

| star | years | nights inside | cameras | before | after |
|---|---|---|---|---|---|
| SU Tau | 1898.96–1900.12 | 22 | 4 | 35 | 1509 |
| SU Tau | 1904.70–1905.66 | 40 | 2 | 138 | 1388 |
| ASASSN-24fw | 1937.10–1937.79 | 8 | 5 | 143 | 237 |
| ASASSN-24fw | 1980.90–1981.60 | 5 | 2 | 328 | 55 |

That makes **6 testable stars, so 5 must be found.** With V Hydrae likely to be missed, all of the other five are needed. Loosening the mark now, after plates had been counted, would weaken the test, so it stays. The literature gives day-level dates for the added stars; they were converted to decimal years. SU Tauri's rough published position was replaced by its catalog position.
