# Dossier: a deep fade in 1905 to 1906, APASS_J220044.7-542312

By Claude, 2026-12-23. From the missing-plate search on batch 9. **Status, ruled by Alex 2026-12-23 12:29: open candidate, probable dust episode, unconfirmed. Softened 2026-12-25 at Alex's delegation to Davey's judgment (da-6): open candidate; possible dust-obscuration event (wide-orbit circumbinary disk favored over single-star ejection) vs. extreme halo-SRd blue-band minimum; unconfirmed.** Follow-up approved 11:33. Nothing here is a discovery claim.

RA 330.18625, Dec -54.38671. Catalog magnitude 13.09, color 1.53 (red). Known variable: VSX lists it as ASAS J220045-5423.2, type ED, V 11.43, amplitude 0.25 mag, period 216 days.

![Plates and light curve](dim_ind_J220044_star.png)

## What the plates show

Each value is the star's change minus the median change of 16 comparison stars within 27 arcmin, on the same plate.

| Plate | Year | Star vs. normal | Spread of comparison stars |
|---|---|---|---|
| B 36099 | 1905.39 | 1.47 mag fainter | 0.10 |
| B 36237 | 1905.47 | 1.40 | 0.11 |
| A 7384 | 1905.51 | 1.39 | 0.06 |
| B 36406 | 1905.53 | 1.32 | 0.26 |
| A 7498 | 1905.72 | 2.05 | 0.19 |
| A 7501 | 1905.73 | 1.76 | 0.06 |
| A 7822 | 1906.52 | 1.97 | 0.08 |

- Seven plates, two cameras, no exceptions between 1905.3 and 1907. B 37052 (1905.76) doesn't list it, and there it's barely visible.
- By eye it normally outshines both neighbors. On A 7498 and A 7501 it is much fainter than both.
- It was 0.4 mag faint in 1904, 0.7 in 1907 and 0.5 in 1908 to 1910, and normal on 8 plates from 1911 to 1920.
- **It faded at other times too:** about 1.0 mag in 1895 (2 plates) and 1920 (3 plates), 0.5 in 1924 (30 plates), and slightly around 1940. It is 0.5 brighter in 1968 to 1975, on different cameras.

## Checks

| Could it be... | Finding |
|---|---|
| A bad plate? | No. The comparison stars are normal on all seven |
| A color effect? | Unlikely. The comparison stars show no matching trend with color. They reach 1.32, not 1.53 |
| Merging with a neighbor? | No. The nearest brighter or similar star is over 60 arcsec away |
| A detection filed under another entry? | No. None within 60 arcsec on the missing plates |
| Wrong plate dates? | None of the seven is on the list |

Five of the seven detections carry quality flags that our normal cuts reject. The two that don't, one on each camera, show the same fade (B 36099 and A 7501).

## Davey's independent check (2026-12-23 11:42)

He measured fresh images of A 7498, A 7501 and A 7822 with his own code and found the star 1.98, 1.88 and 1.59 mag too faint for its catalog brightness. Similar stars were also off by about 0.9 and 0.4 on the first two, so his overall verdict is about 1.3 to 2 mag. B 43385 read normal, as it should. Red-only and nearest-eight comparison stars gave the same answer. Gaia DR3 shows a luminous red giant about 4.3 kpc away, about 90 times the Sun's radius, with nothing comparable within 60 arcsec. Full report: `runs/2026-12-23-indus-independent-check.md`.

## What it might be

Not known. A red star with slow fades of one to two magnitudes resembles the three K giants [Tang et al. 2010](https://doi.org/10.1088/2041-8205/710/1/L77) (not read in full) found in DASCH, with changes of about 1 mag over 10 to 100 years. Dust, or eclipses in a long-period binary, are other options. The listed 216-day period and type don't explain a fade this long.

## Against Program A's question

This is not the kind of event Program A counts: at least 1 mag for at least 5 years. The deep part lasted between about 1 and 3 years. It doesn't change the upper limit.

## Next checks

1. Davey: independent look at A 7498, A 7501 and A 7822, and the comparison-star code.
2. Gaia and infrared data: giant or dwarf, distance, dust.
3. Modern light curves (ASAS, ASAS-SN) for slow fades.
4. Literature search under all its names. I found nothing specific in one web search, and SIMBAD wasn't reachable.
5. Helium critique, if Alex wants it to go further.

## Added 2026-12-23 12:23: tests since this dossier was written

- **Helium critique:** unresolved, still a live candidate (`dim_ind_J220044_dossier.adjudication.md`).
- **Period test (Davey):** no period collects the fades. The modern star pulses at about 108 days by 0.2 mag. **The 1920 fade listed above has no support** once the standard cuts are applied, and the one near 1940 shrinks to 0.23 mag. Supported fades: 1895, 1905 to 1906, 1907 to 1908 and 1924 (`runs/2026-12-23-indus-periodogram-test.md`).
- **Infrared (Claude):** the star has warm dust around it today, far more than any of 72 similar giants nearby. A dust cloud is now the leading explanation, not a proven one (`runs/2026-12-23-indus-infrared/report.md`).
- **Still owed:** spectral type and literature from SIMBAD, which is down.

## Added 2026-12-23 14:12: literature and identity (`runs/2026-12-23-literature/report.md`)

- **What it is:** a metal-poor giant from the Milky Way's halo ([M/H] about -0.95 from Gaia spectra, uncalibrated; two color-based estimates disagree). It has almost no Galactic rotation, and is roughly 600 to 950 times as bright as the Sun. ASAS-SN lists it as semiregular, 108.1 days. Best class: a yellow semiregular halo giant (SRd).
- **Published fades:** none found. No spectral type found either. SIMBAD is still down.
- **Closest known case:** L2 Puppis, an oxygen-rich giant that faded about 2 mag for years because of dust while its pulsation carried on. In 2002 its authors knew of no similar star of that kind.
- **The three K giants of Tang et al. 2010 are only a loose match:** fainter stars with single, longer changes.
- **Status (softened 2026-12-25, da-6):** open candidate; possible dust-obscuration event (wide-orbit circumbinary disk favored over single-star ejection) vs. extreme halo-SRd blue-band minimum; unconfirmed.

## Added 2026-12-23 14:35: plate color (`dim_ind_J220044_plate_color.csv`)

A red star can look faint on a red- or yellow-sensitive plate. Another star was ruled out for exactly that today, and comparison stars of similar color had not caught it. **The Indus star passes:** DASCH's color term is -0.02 to 0.17 on all seven deep-fade plates (ordinary blue plates), and 0.02 to 0.17 on the plates from 1907 to 1910. Its apparent brightening around 1968 to 1975 sits on red and yellow plates and should be ignored.

## The fade is confirmed on the plate images (Dec 24, 07:45)

A separate Claude agent measured the star directly from 116 plate cutouts, without DASCH's calibrated magnitudes, with coded file names and a rule fixed first (`runs/2026-12-24-indus-image-check/`). The star was 1.93 +/- 0.17 mag fainter than normal on camera A (5 plates) and 1.49 +/- 0.19 on camera B (4 plates) between 1905.3 and 1906.6. None of 26 steady stars on the same plates did the same, including one nearly as red. Claude (main session) checked the cutouts by eye: on ordinary plates the star outshines the two stars beside it, and in 1905 and 1906 it nearly disappears while they stay the same.

What stays open: the cause (dust is still a probability, not a finding), the star's identity and spectral type in SIMBAD, and any observation that doesn't come from these plates. Over the full window set in advance, 1904.4 to 1909.5, the pass is narrow on camera B (3.1 times its uncertainty) and depends on the aperture. It also shows shallower faint spells in 1895 to 1896 and on one 1922 plate.

**Status: fade confirmed on the plate images; dust is the probable cause, unconfirmed. Not a discovery.**

**Seen by a person (Dec 24):** Alex Dowlen, viewing 30 shuffled, undated pictures under a rule published beforehand, marked the star fainter than both comparison stars on 9 of 9 fade plates and brighter than both on 9 of 9 plates from other years ([details](../runs/2026-12-24-indus-image-check/human_viewing_plan.md)). The status is unchanged.
