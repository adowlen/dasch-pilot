# Literature check: the Indus star and the long-fade search

Written by a separate Claude agent, 2026-12-23. Claude checked the Liu 2026 and L2 Puppis abstracts against their arXiv pages; the L2 Puppis numbers (140 days, 2 mag, 5+ years) come from the agent's reading of the paper, not the abstract.

SIMBAD was down on two tries. VizieR's Harvard mirror, IRSA, HEASARC and VSX answered.

## 1. The star

**It is a metal-poor halo giant that pulsates and has dust. I found no published mention beyond catalogue entries, and no record of a fade.**

| Property | Value | Source |
|---|---|---|
| Metallicity | [M/H] about -0.95 (two methods: -0.97, -0.94), uncalibrated | [Gaia DR3 spectra](https://irsa.ipac.caltech.edu/TAP/sync?FORMAT=HTML&QUERY=SELECT+*+FROM+gaia_dr3_astrophys_param+WHERE+source_id=6509201371504803840) |
| Temperature, gravity | about 4,020-4,110 K, log g 0.55-1.34 | Same |
| Radial velocity | +74.0 ± 0.3 km/s; varies by 3.8 km/s over 920 days | [Gaia DR3](https://irsa.ipac.caltech.edu/TAP/sync?FORMAT=HTML&QUERY=SELECT+*+FROM+gaia_dr3_source+WHERE+source_id=6509201371504803840) |
| Luminosity | about 600-950 Suns | My estimate from K |
| Motion | About 260-300 km/s relative to the Sun's neighbourhood; almost no Galactic rotation | My calculation, 3.6-4.3 kpc |
| Variability | Semiregular, 108.1 days, 0.24 mag | [ASAS-SN, II/366](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=II/366) |
| 9 microns, 2006-07 | 0.070 ± 0.019 Jy, about 1.9 times the bare star (my estimate); under 2 sigma | [AKARI at IRSA](https://irsa.ipac.caltech.edu/) |

- **Spectral type:** none published that I could find. Gaia's automatic label is just "K".
- **VSX:** the 216-day eclipsing type comes straight from [ASAS](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=II/264). It is twice the real period.
- **Conflict:** two Gaia colour-based estimates give near-solar metallicity (-0.06, +0.14). The second flags itself unreliable. The halo motion backs the spectra.
- **Carbon-rich?** No sign, not ruled out. It isn't in the galactic carbon-star catalogue or the Gaia carbon-enhanced candidate list. J-K is 0.95.
- **Not listed in:** RAVE DR6, GALAH DR3, GCVS, Skiff's spectral types, Cape Photographic Durchmusterung, or IRAS (expected: too faint).

**Best class: a yellow semiregular ("SRd") halo giant.** [Giridhar, Lambert & Gonzalez 1999](https://arxiv.org/abs/astro-ph/9907389) analyse a near twin, WY And: 108 days, [Fe/H] -1.0.

## 2. Comparison

**[Tang, Grindlay, Los & Laycock 2010](https://doi.org/10.1088/2041-8205/710/1/L77)** (the fourth author is Laycock, not Servillat):

- **Found:** 3 K2 giants among about 120,000 objects near M44. One declined 1 mag over a century, one dropped around 1930 and took 10 years to recover, one dipped from the 1930s to the 1950s.
- **Rate:** 3 in about 5,000 K giants, or 0.06%. My 95% range is 0.01-0.18%.
- **Cause:** unsettled. They lean towards a helium-burning change inside the star, with dust as the alternative. Two reddened as they faded. They set dust aside partly because such faint giants shouldn't make it.

| | Tang's three | Ours |
|---|---|---|
| Metallicity | -0.3 to -0.9 | About -0.95 |
| Luminosity | About 160 Suns (their model) | 600-950 Suns |
| Fade | A decade to a century, about 1 mag | 1-3 years, 1.3-2 mag, repeated |
| Infrared excess | Hint in one | Strong |

**Closer matches:**

- **[L2 Puppis](https://arxiv.org/abs/astro-ph/0207485)** (Bedding et al. 2002): oxygen-rich, 140-day period, about 2 mag fainter in V for 5+ years while the pulsation carried on. Blamed on dust. It already had a thin dust shell near 350 K. The authors knew of no other non-symbiotic oxygen-rich case.
- **KIC 4644922** ([Tang's 2012 thesis](https://dasch.cfa.harvard.edu/publications/thesis_bound_20120510.pdf), ch. 7): DASCH again, 129 days, 2.5 mag fade from the 1890s to the 1960s, blamed on dust. Much dustier.

**Background:**

- Dust output jumps once periods pass [about 60 days](https://arxiv.org/abs/1605.02622) (abstract).
- [Metal-poor giants do make dust](https://pos.sissa.it/207/026/pdf) when they pulsate, often without the usual silicate signature.
- [Long secondary periods](https://arxiv.org/abs/2204.02832) repeat regularly. Our irregular fades don't fit.
- Disk eclipses also fade giants for years: [TYC 2505-672-1](https://arxiv.org/abs/1601.00135) and [Gaia17bpp](https://arxiv.org/abs/2306.12409), both 4.5 mag (abstracts).

Dust fits best, unproven.

## 3. Novelty

| Question | Closest work | Answer |
|---|---|---|
| (a) DASCH search with injections and a rate | [Liu 2026](https://arxiv.org/abs/2612.10405) | Done: 218,695 stars, one event (YZ Cep, 1.1 mag, 17 years), 1.3-1.7 per 100,000 stars per century |
| (a) Driven by non-detections | None found | Seems new |
| (b) Vanished stars | [Solano et al. 2022](https://doi.org/10.1093/mnras/stac1552) (VASCO, Palomar plates) | Limit under 1 in a billion over 70 years; no injection test found. No DASCH version found |
| (c) Limits for ordinary stars | Liu; [ZTF](https://arxiv.org/abs/2508.03964) and [ASAS-SN](https://arxiv.org/abs/2507.19594) dipper searches | Liu is the only century-scale rate I found |

**Not new:** the first systematic DASCH fade search, injection tests on DASCH, or the first rate. Liu has all three. Our limit is also far weaker: at his rate we'd expect about 0.1 events in 8,769 stars, so finding none is no surprise.

**New, as far as I found:**

1. **Missing plates as a trigger,** beside the usual detection search. Liu needs at least 8 detections per window, or 30 per 5-year bin. By my reading, a star that drops off the plates would slip through.
2. **Sky and brightness.** He stayed within 10° of the Galactic plane, north of -25°, B 10-13.5. Ours is away from the plane and reaches 14.
3. **Length.** He tested 1-2 and 12-20 year fades; ours covers 5-20.

**Two cautions:**

- The project's ruled wording is now about 0.06%, not 0.05%.
- Tang's 0.06% is for K giants only. We can't test it until we count the K giants in our sample.

## What I read

- **Main text, through a page-reading tool that condenses:** Tang 2010, Bedding 2002, Giridhar 1999, Soszyński 2022, McDonald's 2013 review, Solano 2022, Liu 2026, thesis chapters 3 and 7. Check exact wording before quoting.
- **Abstract or extract only:** everything else.
- **Not reached:** SIMBAD, the full VizieR listing (I queried about 25 named catalogues), Gaia's carbon index, and WISE brightness after 2010.

## What this means for the project (Claude)

- **Program A won't find a Liu-type event at this size.** At his rate and our 68% catch rate, one expected event takes about 100,000 stars. We have 8,769. More fields of the same kind mostly tighten a limit that is already weaker than his.
- **The better question is about red giants.** Tang's three, KIC 4644922, L2 Puppis and our Indus star are all giants. A search aimed at red giants, above all dusty ones, has a real chance of finding more, and could give a rate nobody has published as far as we found.
