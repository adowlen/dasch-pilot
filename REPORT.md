# Fades lasting years in DASCH light curves: upper limits and one candidate red giant

**Alex Dowlen** (ORCID: [0009-0007-3594-0288](https://orcid.org/0009-0007-3594-0288))

*Report, version 1.0, 25 December 2026. **Not peer reviewed, and no astronomer has checked it.** AI assistants did most of the work, as Section 7 explains. Anyone is welcome to use, check, correct or build on it. The text and results are under CC BY 4.0, which asks only for a credit to the source.*

## Abstract

We searched a century of Harvard plate photometry, from Data Release 7 of DASCH, for stars that faded for years and recovered. The sample is 8,769 stars of magnitude 10 to 14 in 57 fields away from the Galactic plane. Two searches, using detections and missing detections, together caught about 68% of simulated fades.

We found no confirmed fade of 1 magnitude or more that lasted 5 to 20 years and recovered. For sudden, steady fades of 1 to 2.5 magnitudes, fewer than about 0.06% of stars had one during the plate record (95% confidence). Taken separately, the limit is about 0.08% for the 6,410 dwarfs and 0.23% for the 2,194 red giants. The combined limit is tighter for fades starting before 1950 (about 0.04%) than for later ones (about 0.1%). It is much weaker than an existing DASCH rate for stars near the plane.

One red giant, APASS\_J220044.7-542312, faded by about 1.5 to 1.9 magnitudes in 1905 and 1906, too briefly to count against the limit. A blind-coded remeasurement of the same plates supports the fade; dust is a plausible cause, unconfirmed.

A separate search of 400 dusty and 1,226 plain red giants found no confirmed fade. For 1 magnitude fades lasting 3 years, that means at most 2.5% of the 296 dusty stars we could test and 0.5% of the plain ones (95% confidence); limits on shorter fades are weaker. The 104 most variable dusty stars could not be tested. The 1 mag upper limits apply to sustained, roughly constant-depth fades; recovery efficiency for intermittent or partially filled-in fades averaging less than 1 mag was not quantified. (Clarification added 2026-12-25, following the known fade audit in runs/2026-12-25-known-fade-audit/.)

## 1. Introduction

A star can fade for years when something passes in front of it, such as a disk around a companion or dust from the star itself. Such fades are rare and slow, so modern surveys of a few decades can miss them. The Harvard plates cover about a century. DASCH (Digital Access to a Sky Century @ Harvard) has scanned 429,274 of them, and its Data Release 7 (DR7) contains light curves for 252,458,490 catalog sources (Grindlay et al. 2012; Williams 2025). Laycock et al. (2010) and Tang et al. (2013) describe the photometry.

Tang et al. (2010) reported three K giants that varied by about 1 magnitude over 10 to 100 years. Liu (2026) searched 218,695 stars within 10 degrees of the Galactic plane, tested the search with simulated fades, and found one event: YZ Cephei, a Sun-like star that faded by 1.10 mag for about 17 years. That is 1.3 to 1.7 such fades per 100,000 stars per century.

So ours is not the first systematic search for DASCH fades, the first tested with simulated fades, or the first rate. As far as our literature check found, it differs in three ways. It also uses missing detections as a trigger. It covers fields away from the plane, and stars to magnitude 14. And it tests fades of 5 to 20 years, where Liu tested 1 to 2 and 12 to 20 years.

DASCH magnitudes also contain slow errors. Hippke et al. (2016) found trends or jumps of up to about 0.2 mag per century in most constant stars. Lund et al. (2016) traced apparent long-term dimming in F stars to the “Menzel gap”, the years after about 1953 with few plates. Fades of 1 magnitude are well above these errors; shallow ones are not.

Section 3 gives the main search, Section 4 the one candidate, and Section 5 a search of red giants that the candidate prompted. Appendix A covers stars that vanished or appeared. The data problems we met are described in a [companion report](https://github.com/adowlen/dasch-haze/blob/main/REPORT.md) (Report 1).

## 2. Data and sample

We used public DR7 light curves calibrated to the APASS catalog. All fields lie more than 20 degrees from the Galactic plane. A field is a 3 by 3 grid of patches, each 850 arcsec in radius, except one single-patch field around the star cluster M44.

A star was eligible if it had a catalog magnitude of 10 to 14, at least 100 usable detections, and at least 50 years between the first and last. This rule can drop stars that were faint for most of the record, as dust kept V854 Cen from 1890 to 1980 (Clayton 2026). We removed detections with DASCH’s standard warning flags, possible plate defects, detections more than 15 arcsec from the star’s mean position, and plates from the wide-angle meteor cameras.

This gave 8,803 catalog entries. We dropped 34 whose detections belong to a different position (Report 1), leaving 8,769, with no star counted twice.

## 3. Fades of 5 to 20 years

### 3.1 Two searches

**Detections.** The first search slides windows of 5, 8, 12, 16 and 20 years along each light curve. It flags a window whose median is fainter than the rest of the curve by at least 1.0 mag and eight standard errors, with at least 70% of points more than 0.5 mag faint, two cameras agreeing, and detections in half the years with no gap over 2.5 years.

**Missing detections.** A fading star also drops off many plates. In tests on 1,200 stars the first search caught 38% of simulated fades once those losses were included, against 70% when every detection was kept. The second search therefore counts absences. For each camera, on plates reaching at least 0.75 mag fainter than the star, it compares the number showing the star as normal with the number expected from other years. It flags a window when at least 8 normal plates were expected and 30% or fewer were found, with two cameras agreeing and normal plates on both sides. It omits plates on our list of wrong dates (Report 1).

### 3.2 Catch rate

We put two simulated fades into every star: 1 to 2.5 mag deep, 5 to 20 years long, sudden, flat and fully recovered. We removed detections at the rate real plates lose stars near their limit. Weighted by stars, the two searches together caught 68% (Table 1).

**Table 1. Stars and catch rate by group of fields**

| Fields | Stars counted | Simulated fades caught |
| --- | --- | --- |
| First 30 | 4,314 | 69% |
| 31 to 33 | 521 | 63% |
| 34 to 36 | 343 | 65% |
| 37 to 39 | 388 | 70% |
| 40 to 42 | 426 | 69% |
| 43 to 45 | 477 | 73% |
| 46 to 48 | 677 | 74% |
| 49 | 157 | 65% |
| 50 to 52 | 439 | 64% |
| 53 to 55 | 625 | 62% |
| 56 and 57 | 402 | 61% |
| **All 57** | **8,769** | **68%** |

Length mattered more than depth (Table 2).

**Table 2. Share of simulated fades caught, by length and depth**

| Length (years) | 1 mag | 1.25 | 1.5 | 2 | 2.5 | All |
| --- | --- | --- | --- | --- | --- | --- |
| 5 | 50% | 52% | 53% | 56% | 47% | 52% |
| 8 | 58% | 66% | 59% | 61% | 62% | 61% |
| 12 | 70% | 72% | 71% | 76% | 73% | 72% |
| 16 | 80% | 78% | 67% | 77% | 70% | 74% |
| 20 | 76% | 83% | 77% | 82% | 79% | 79% |

Outside that range the search weakens quickly. Separate simulations caught 63% of fades of 0.75 mag, 8% at 0.5 mag, under 1% at 0.3 mag, and 22% of 3-year fades. Fades starting from 1900 to 1949 were caught 85% of the time, later ones only 33%, because few plates exist from about 1953 to 1968.

### 3.3 Flags

The detection search produced one event (T592410861, 1.09 mag, 1967.5 to 1975.5), rejected because the star is very red and the cameras differ in color response.

The missing-detection search flagged 54 stars. An AI model viewed plates for each, and we judged 52 false alarms and one undecidable. The other is the candidate in Section 4, whose deep fade was too short to count here. The usual causes were merged images, glare from a bright star, and detections filed under a neighboring entry.

The viewer knew that each star had been flagged, so two reviewers then scored 852 image tiles blind to star, plate and date. Half of the sheets marked empty sky instead. Both saw a star on at least two plates inside the flagged years for 48 of the 54. Of the other 6, five are catalog entries with no star of their own, and one is a fast-moving star that had left its catalog position. They marked a star on 4.9% and 3.3% of the empty-sky tiles, below the 10% limit set in advance. This shows that the stars were visible, not that they were at normal brightness. The reviewers were AI models of the same kind as the first viewer (Section 7).

### 3.4 Result

Among 8,769 stars of magnitude 10 to 14 in 57 fields, we found no confirmed fade of 1 magnitude or more that lasted 5 to 20 years and fully recovered. For sudden, steady fades of 1 to 2.5 magnitudes, fewer than about 0.06% of stars had one during the plate record (95% confidence). The search has little sensitivity to fades beginning after 1950.

Stars multiplied by catch rates give 5,952 effective stars, and with no events the 95% limit is 3/5,952, or 0.050%. We quote about 0.06% to allow for gradual fades and for the viewing step. Table 3 gives other assumptions. Using the catch rates by start date in Section 3.2, the limit is about 0.04% for fades starting from 1900 to 1949 and about 0.1% for later ones.

One flagged star, described in Section 4, does appear to have faded, but its deep part lasted only 1 to 3 years. The rule of at least 1 mag for at least 5 years was in place on 21 December 2026, before that star was flagged. Had we counted it, the limit would be 0.080%.

**Dwarfs and giants.** The combined limit does not apply to giants alone. We sorted the stars with Gaia DR3, under a rule published before we fetched the data. Red giants have a BP-RP color of 0.95 or more and an absolute G magnitude brighter than 3.5, by a margin of two standard errors in parallax. The rule gives 6,410 dwarfs, which here include stars just leaving the main sequence and hot stars of any brightness, and 2,194 red giants. The other 165 stars have no match or cannot be told apart.

The searches caught 67% of simulated fades in the dwarfs and 70% in the giants. The limits are 0.070% for dwarfs and 0.19% for giants, or about 0.08% and 0.23% with the same allowance as above. For the 1,812 giants with K-type colors (BP-RP from 1.1 up to 1.8) the limit is about 0.28%, too weak to say how common the slowly varying K giants of Tang et al. (2010) are.

Moving the brightness line by 0.5 mag, moving the color cut by 0.05, or removing Gaia’s estimate of dust changes the limit for giants to between 0.18% and 0.21%, before the allowance. The sort agrees with Gaia’s surface gravities for 98% of the 6,571 stars that have one. The Indus star is a red giant; had it counted, the limit for giants would be 0.31%.

**Table 3. The 95% limit under other assumptions**

| Assumption | Limit |
| --- | --- |
| Sudden, steady, full recovery (as simulated) | 0.050% |
| Short ramps at each end | 0.054% |
| V-shaped | 0.061% |
| Slow recovery | 0.063% |
| Fade runs off either end of the record | 0.066% |
| Star stays 30% as faint afterward | 0.065% |
| Star stays 60% as faint afterward | 0.116% |
| Some real fades dismissed at the viewing step | up to 0.059% |
| V-shaped, with viewing losses | up to 0.079% |
| Depth of only 0.5 mag | 0.43% |

The limit is 6.4 fades per million star-years. Liu’s rate equals about 0.13 to 0.17, for a somewhat different kind of event, so our limit is about 40 to 50 times weaker. At his rate we would expect about 0.1 events, so finding none does not test his result; one expected event would need about 100,000 stars.

## 4. One candidate: a red giant in Indus

APASS\_J220044.7-542312 was flagged by the missing-detection search. Status: **“fade supported by a blind-coded remeasurement of the same plates; dust is a plausible cause, unconfirmed”**.

### 4.1 The star and its century of plates

The star is a red giant of catalog magnitude 13.09, already listed as a variable. ASAS-SN gives it a period of 108 days. Gaia spectra suggest a metal-poor giant of the Milky Way’s halo, though two color-based estimates disagree.

DASCH’s magnitudes put it 1.3 to 2.1 mag below normal on seven plates from two cameras in 1905 and 1906, relative to 11 to 16 comparison stars (Table 4). Five of the seven detections carry quality flags that our normal cuts reject. The two that pass, one on each camera, show the same fade. All seven plates are blue-sensitive (color terms -0.02 to 0.17).

**Table 4. The 1905 to 1906 fade in DASCH’s magnitudes**

| Plate | Year | Fainter than normal (mag) | Spread of comparison stars |
| --- | --- | --- | --- |
| B 36099 | 1905.39 | 1.47 | 0.10 |
| B 36237 | 1905.47 | 1.40 | 0.11 |
| A 7384 | 1905.51 | 1.39 | 0.06 |
| B 36406 | 1905.53 | 1.32 | 0.26 |
| A 7498 | 1905.72 | 2.05 | 0.19 |
| A 7501 | 1905.73 | 1.76 | 0.06 |
| A 7822 | 1906.52 | 1.97 | 0.08 |

It was not the only faint spell (Figure 1). The star was slightly faint by mid-1904, partly recovered from 1907.6 and normal by 1910.5. In DASCH’s magnitudes it was also about 0.9 to 1.0 mag faint on two plates in 1895, up to 0.9 mag faint on some plates from 1907 to 1910, and typically 0.5 mag faint in 1924. The plate images (Section 4.2) show a milder 0.4 to 0.7 mag in 1895 to 1896, and 1.2 mag on one 1922 plate. On 13 plates that pass a standard set of cuts, DASCH’s magnitudes put it at least 0.7 mag faint. All date from 1895 to 1924, and none of 673 from 1930 to 1989 does so.

That looks less like one event than some 30 years of irregular fading. The shallower spells could partly reflect how early plates record very red stars, so we rest nothing on them. No period explains the fades; today the star pulsates by about 0.2 mag every 108 days.

![The Indus star’s DASCH magnitudes from 1889 to 1989. All 13 plates at least 0.7 mag faint fall between 1895 and 1924.](report-figures/figure1.png)

**Figure 1.** Every plate at least 0.7 mag faint dates from 1895 to 1924. The star’s DASCH magnitudes, measured against comparison stars on the same plate, for 840 plates that pass the cuts. Open squares: five blue-sensitive plates from the 1905 to 1906 fade that carry quality flags.

### 4.2 Measuring the plate images

We then measured the star on cutouts from 116 plates, without using DASCH’s magnitudes for it. Plates and stars carried random codes, and the measuring code saw no dates or names. The rule, fixed before any image for this test was downloaded, was a fade of at least 0.30 mag and three times its uncertainty over 1904.4 to 1909.5, in two cameras separately, and in no control star.

The star passed; none of 26 steady stars did so in even one camera (Figure 2, Table 5). One of them, nearly as red (color 1.41 against 1.53), changed by -0.02 +/- 0.03 mag. A third camera, AM, did not pass (0.29 +/- 0.21), because most of its plates are too shallow. No neighbor within 60 arcsec could cause the fade.

![Two panels of brightness against year. The candidate drops by 1 to 2 magnitudes in 1905 and 1906; the steady stars do not.](report-figures/figure2.png)

**Figure 2.** Brightness on the plate images. Top: the candidate. Bottom: 26 steady stars. Shaded: the window set in advance. Camera AM is not shown.

**Table 5. Fade in magnitudes on the plate images, by aperture. Only the first row, an aperture chosen blind from two sizes, counts for the rule**

| Aperture | 1904.4-1909.5, A | 1904.4-1909.5, B | 1905.3-1906.6, A | 1905.3-1906.6, B |
| --- | --- | --- | --- | --- |
| 1.0 x image width (main) | 1.85 +/- 0.46 | 0.58 +/- 0.18 | 1.93 +/- 0.17 | 1.49 +/- 0.19 |
| 0.6 x image width | 2.05 +/- 0.71 | 0.52 +/- 0.17 | 2.14 +/- 0.14 | 1.43 +/- 0.20 |
| Fixed 8 pixels | 0.98 +/- 0.73 | 0.50 +/- 0.17 | 2 plates only | 1.42 +/- 0.18 |
| Re-centered on each star | 1.84 +/- 0.45 | 0.44 +/- 0.18 | 1.94 +/- 0.17 | 1.43 +/- 0.17 |

### 4.3 How firm this is

The pass over the full window is narrow. Camera B passes at 3.0 to 3.2 times its uncertainty, and each of the other three apertures falls short of three times in at least one camera. The clear signal is 1905.3 to 1906.6, but that window came from earlier work on the same star and rests on nine plates, two from one night. The code was blind, but the analyst knew the earlier claims. The plates are the same as before, and the AI assistants had already looked at some of them, so this is not an independent observation.

The author also judged 30 shuffled, undated plate pictures by eye, under a rule published beforehand. He marked the star fainter than both comparison stars on 9 of 9 plates from the fade, and brighter than both on 9 of 9 plates from other years. He never marked a steady red star on the same nine plates as faint. He had seen a labeled sheet of the star’s plates earlier that day, so this test was not perfectly blind.

This was also the most striking star among thousands searched. Plates from another observatory would be the best test.

### 4.4 Cause

Infrared data from 2010 show warm dust: the K - W3 color is 1.26, against a median of 0.09 and a maximum of 0.29 for 72 similar giants nearby. This says nothing direct about 1905, and so deep a fade would need dust more than 100 times thicker than today’s. We could not test whether the star reddened.

Dust along the line of sight is thought to have dimmed another pulsating giant, L2 Puppis (Bedding et al. 2002). A disk around an orbiting companion is an alternative: such disks are thought to have dimmed two other red giants for years at a time (Rodriguez et al. 2016; Tzanidakis et al. 2023), and dusty companions may cause the slow variations of about a third of pulsating red giants (Soszyński et al. 2021).

We found no published fade. SIMBAD, checked through a mirror on 24 December 2026, lists the star as 2MASS J22004469-5423121, a long-period variable, with no spectral type. Its one reference is the Gaia DR3 catalogue of long-period variable candidates (Lebzelter et al. 2023).

The star is not an event in Section 3, because its deep part lasted only about 1 to 3 years. In DASCH’s magnitudes it was at least 0.3 mag faint on all 15 plates that pass the cuts from 1904.4 to 1909.5.

## 5. Do dusty red giants fade more often?

To see whether dust could be behind fades like this one, we searched 1,626 other red giants. We found no confirmed fade, and so no evidence that dusty giants fade more often than plain ones. There were too few fades to rule it out.

### 5.1 Stars and search

The 400 dusty giants have a clear infrared excess (K - W4 of at least 0.55 after subtracting twice its error). The 1,226 plain giants have none (K - W4 plus its error under 0.40) and were matched to them in brightness, color, luminosity and declination. Of these, 362 were also matched in how much they vary, as partners to 154 of the dusty stars. Both samples were fixed before any light curve was opened.

When a star was missing from a plate, the search checked whether up to ten similar stars beside it on the same plate were seen. Fades had to reach 0.76 mag in calm stars, 0.91 in more variable ones and 1.93 in the most variable; the last two groups also had to stay faint for at least two years.

### 5.2 How well the search was tested

Two earlier versions failed preset tests on known fading stars and were never used on these samples. The final version found 188 of 200 test fades, against a required 165, and wrongly reported 1 of 100 ordinary stars and 1 of 40 trap stars, chosen to fool it. Those results flatter it:

- **Few real fades.** Nearly all of the test fades were simulated. Of four windows with real published fades, it found one, in a star that is not a red giant.
- **Few shallow fades.** Only about 1 in 14 of the simulated test fades was shallower than 1.5 mag.
- **A weak false-alarm check.** The ordinary stars came from those used to develop the search.
- **Different sky.** Over a third of the survey stars lie closer to the Milky Way than any field used in the test.

After the survey we ran the search on the Indus star, as planned. Under the rules for calm stars it found the 1904 to 1909 fade, at least 0.83 mag deep; under those for more variable stars the fade was too shallow to count.

### 5.3 Result

One fade was reported, in a dusty star (J045525.82+072139.1) in 1987, 1.0 magnitude deep on six nights. About 1.5 false alarms were expected among all the stars.

The image measurement could not decide, because only one camera had enough usable plates. That camera read the star 0.61 mag fainter inside the dates, but it read a check star with no reported fade 0.60 mag fainter too. Two blind AI reviewers, copies of one model, saw no fade, so it was rejected under a rule set beforehand. Had it counted, the comparison of dusty and plain stars would have given p = 0.12, far from the 0.01 we required.

**Table 6. Upper limits (95%) on 1 magnitude fades, by length. In brackets, the share of simulated fades caught**

| Sample | Stars | 1 year | 3 years | 8 years | 15 years |
| --- | --- | --- | --- | --- | --- |
| Dusty, testable | 296 | 6.2% (16%) | 2.5% (41%) | 1.9% (54%) | 1.6% (65%) |
| Dusty, most variable | 104 | none (0%) | none (0%) | none (0%) | none (0%) |
| Dusty, with a matched partner | 154 | 7.3% (27%) | 4.2% (47%) | 3.1% (63%) | 2.7% (71%) |
| Plain, matched in variability too | 362 | 2.4% (34%) | 1.6% (51%) | 1.2% (68%) | 1.05% (79%) |
| Plain, all | 1,226 | 0.7% (36%) | 0.5% (53%) | 0.35% (70%) | 0.3% (81%) |

No sample had a confirmed fade. Each limit in Table 6 is the largest share of its stars that could have had such a fade during the plate record. The limits cover the search only, not the image check after it, which was never tested on known fades. If the rejected fade was real, the limits for the testable dusty stars rise by a bit more than half, to 3.9% for 3-year fades.

### 5.4 What this cannot show

The 104 most variable stars, all of them dusty and a quarter of that sample, could not be tested: none of the 1 magnitude fades simulated in them was found. If dust causes fades, those may be the likeliest stars to have them. After about 1970 most of these stars were photographed by only one camera, and we count only fades seen by two.

The star in Indus was known before this search and is not counted in it. The search suggests that such fades are uncommon among the less variable dusty giants, but it cannot say whether dust caused that one.

## 6. Limits of the main search, and what was set in advance

Not tested, or poorly tested:

- **Some kinds of fade.** Fades of 0.5 mag or less, fades shorter than 5 years, partial recoveries, and most fades starting after 1950.
- **The viewing step.** We did not test whether the viewer would recognize a real fade.
- **Gaps.** Of 48 flagged stars examined, 33 still have 5 years or more with no normal measurement, mostly between 1953 and 1968.
- **The kinds of star.** Red giants are only a quarter of the sample, so their limit is about three times weaker than the one for dwarfs. We sorted the stars after the search had ended.
- **A full recalculation.** A second AI agent recalculated the result for 5,779 of the 8,769 stars. For the other 2,990 only counts were checked: 2,255 are in 14 fields whose light curves it lacked, 734 are in five fields saved only in part, and one is unexplained.
- **Other sky.** Fields were chosen for position and spacing, not at random. We set no stopping rule for the number of fields.
- **Color.** We adopted a cut on plate color (Report 1) after this search was finished, and have not repeated the search with it.

Table 7 shows which rules came before the results they judge.

**Table 7. What was set in advance**

| Step | When its rules were set |
| --- | --- |
| Detection search | 21 December 2026. Revised after its first run, on five fields, because simulations showed that one requirement rejected real fades |
| Missing-detection search | Before its first full run, on 23 December. A prototype had been run on 1,200 of the same stars, and one rule was added after the first 600 |
| Blind scoring of flagged stars | Before scoring |
| Image measurement of the Indus star | Before its images were downloaded. Some of the same plates had already been examined |
| The author’s viewing test | Before viewing |
| Red giant samples | Before any light curve was opened |
| Red giant search, final version | Before its test. The pass mark was raised from 145 to 165 beforehand |
| Rejection rule for a reported fade | Before its images were downloaded |
| Sorting into dwarfs and giants | Before the Gaia data were fetched, but after the search had ended |

Our public record of these rules begins on 23 December 2026. Dates before that rest on our own files.

## 7. How the work was done

AI assistants, directed by Alex Dowlen, produced most of the analysis code, nearly all of the plate viewing, the proposed rulings and most of the text. The two main assistants were Claude Opus 5.6 (Anthropic) and Muse Wonder (Meta). A third system, Gemini Helium (Google), run at its “xhigh” thinking level, criticized individual candidates but made no rulings. Claude’s thinking level was “high” when its session settings were checked on 24 December 2026; its earlier settings were not logged. Muse Wonder’s app shows no thinking-level setting, and none was logged.

The author set the direction, decided the main rulings and approved the result’s wording in Section 3.4. He viewed plate pictures for one test, of the star in Section 4. Every other judgment about what a plate shows was made by an AI model.

From the afternoon of 23 December 2026 he let Claude, and from 24 December also Muse Wonder, act on their own recommendations. That covers the status wording in Section 4, all of Section 5 including raising its pass mark, and in Appendix A the last four rulings and the camera-by-camera search. Nearly all of the work was done from 21 to 25 December 2026.

A separate AI agent, asked to break the results, found that an earlier claim (“no fades of 5 years or more”, limit about 0.05%) said too much, and the wording was changed. These checks, and the image measurement in Section 4, are not fully independent, because AI systems can share blind spots. No astronomer has reviewed this work.

Alex Dowlen is responsible for the content, including any errors. The AI systems are not authors.

## 8. Data and code

- Searches, rulings, code and plate lists: https://github.com/adowlen/dasch-pilot
- Light curves and plate images: https://dasch.cfa.harvard.edu/dr7/

The code is released under the MIT license, and our results and write-ups under Creative Commons Attribution 4.0. DASCH’s own data and plate images are not covered by these licenses.

## Acknowledgments

This work uses data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women’s History Initiative Pool.

This research was made possible through the use of the AAVSO Photometric All-Sky Survey (APASS; Henden et al. 2018), funded by the Robert Martin Ayers Sciences Fund and NSF AST-1412587. We also used the AAVSO International Variable Star Index (Watson et al. 2006) and light curves and classifications from ASAS-SN (Shappee et al. 2014; Kochanek et al. 2017).

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. The mission and its third data release are described in Gaia Collaboration (2016, 2023).

This publication makes use of data products from the Two Micron All Sky Survey (Skrutskie et al. 2006), which is a joint project of the University of Massachusetts and the Infrared Processing and Analysis Center/California Institute of Technology, funded by the National Aeronautics and Space Administration and the National Science Foundation. It also makes use of data products from the Wide-field Infrared Survey Explorer (Wright et al. 2010), which is a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by the National Aeronautics and Space Administration.

This research has made use of the NASA/IPAC Infrared Science Archive, which is funded by the National Aeronautics and Space Administration and operated by the California Institute of Technology, and of the SIMBAD database, operated at CDS, Strasbourg, France (Wenger et al. 2000).

## References

- Bedding, T. R., Zijlstra, A. A., Jones, A., et al. 2002, MNRAS, 337, 79. doi:10.1046/j.1365-8711.2002.05822.x
- Clayton, G. C. 2026, arXiv:2603.14085
- Gaia Collaboration, Prusti, T., et al. 2016, A&A, 595, A1. doi:10.1051/0004-6361/201629272
- Gaia Collaboration, Vallenari, A., et al. 2023, A&A, 674, A1. doi:10.1051/0004-6361/202243940
- Grindlay, J., Tang, S., Los, E., & Servillat, M. 2012, Proc. IAU Symp. 285, 29. doi:10.1017/S1743921312000166
- Henden, A. A., Levine, S., Terrell, D., et al. 2018, AAS Meeting 232, 223.06
- Hippke, M., Angerhausen, D., Lund, M. B., et al. 2016, ApJ, 825, 73. doi:10.3847/0004-637X/825/1/73
- Kochanek, C. S., Shappee, B. J., Stanek, K. Z., et al. 2017, PASP, 129, 104502. doi:10.1088/1538-3873/aa80d9
- Laycock, S., Tang, S., Grindlay, J., et al. 2010, AJ, 140, 1062. doi:10.1088/0004-6256/140/4/1062
- Lebzelter, T., Mowlavi, N., Lecoeur-Taibi, I., et al. 2023, A&A, 674, A15. doi:10.1051/0004-6361/202244241
- Liu, B. 2026, arXiv:2612.10405
- Lund, M. B., Pepper, J., Stassun, K. G., et al. 2016, arXiv:1605.02760
- Rodriguez, J. E., Stassun, K. G., Lund, M. B., et al. 2016, AJ, 151, 123. doi:10.3847/0004-6256/151/5/123
- Shappee, B. J., Prieto, J. L., Grupe, D., et al. 2014, ApJ, 788, 48. doi:10.1088/0004-637X/788/1/48
- Skrutskie, M. F., Cutri, R. M., Stiening, R., et al. 2006, AJ, 131, 1163. doi:10.1086/498708
- Solano, E., Villarroel, B., & Rodrigo, C. 2022, MNRAS, 515, 1380. doi:10.1093/mnras/stac1552
- Soszyński, I., Olechowska, A., Ratajczak, M., et al. 2021, ApJL, 911, L22. doi:10.3847/2041-8213/abf3c9
- Tang, S., Grindlay, J., Los, E., & Laycock, S. 2010, ApJL, 710, L77. doi:10.1088/2041-8205/710/1/L77
- Tang, S., Grindlay, J., Los, E., & Servillat, M. 2013, PASP, 125, 857. doi:10.1086/671760
- Tzanidakis, A., Davenport, J. R. A., Bellm, E. C., & Wang, Y. 2023, arXiv:2306.12409
- Villarroel, B., Soodla, J., Comerón, S., et al. 2020, AJ, 159, 8. doi:10.3847/1538-3881/ab570f
- Watson, C., Henden, A. A., & Price, A. 2006, SASS, 25, 47
- Wenger, M., Ochsenbein, F., Egret, D., et al. 2000, A&AS, 143, 9. doi:10.1051/aas:2000332
- Williams, P. K. G. 2025, arXiv:2501.12977
- Wright, E. L., Eisenhardt, P. R. M., Mainzer, A. K., et al. 2010, AJ, 140, 1868. doi:10.1088/0004-6256/140/6/1868

## Appendix A. Stars that vanished or appeared

We also looked for stars that disappeared for good during the plate record, or appeared. We found none without an ordinary explanation. The closest study we found compared Palomar plates with modern catalogs (Solano et al. 2022), and an earlier one compared the USNO-B1.0 catalog with Pan-STARRS (Villarroel et al. 2020). We found no DASCH version.

**First screen.** This looked for stars detected by 1935 but never from 1950 on, on plates deep enough to show them. Of 55 flags, 51 were ruled out, 4 were closed because the plates cannot settle them, and none is open. The screen wrongly assumed that late cameras were as sharp as early ones, and all the flags that survived the first checks came from this. Each of the last four sits beside a much brighter star, and only sharp cameras listed the two separately. The sharpest series has no rows for them after 1948.7.

We viewed early and late plates of all four under preset rules (Table 8). Two of the three ways of measuring were added after the first results; the preset one alone gives 4 and 6 normal plates for the first two stars, not 6 and 7, and the same rulings.

**Table 8. The last four flags**

| Star | Late plates reading normal, of 12 | Ruling |
| --- | --- | --- |
| S2100101335 (Apus) | 6 | Ruled out: visible at normal brightness |
| APASS\_J073432.5-824650 (Chamaeleon) | 7 | Ruled out: visible at normal brightness |
| APASS\_J020503.8-494055 (Eridanus) | 0; visible on 3, but measured too bright | “Undecided” under the rule; ruled out on judgment |
| S012301255 (Hydrus) | 0 | Closed: hidden in a neighbor’s glare |

**Camera by camera.** We then worked out the expected detections for each star on each camera, for 6,392 stars: 38 full fields, plus one star from another field. A star was flagged as vanished if it was listed at least 5 times before some year and never after it, with at least 10 years and 8 expected detections after it, and a chance probability under 1 in 100,000. “Appeared” is the mirror image. We made three changes to the preset rules, one after a preset check failed, all before the flag list was opened. The search caught 77% of 1,500 simulated losses and 82% of 1,500 simulated arrivals.

Seven stars were flagged:

- **Libra, APASS\_J152100.8-153213 (“vanished” after 1942.4).** DASCH recorded it at its place on four later plates, from 1946 to 1978, which quality cuts had removed.
- **Hydrus, APASS\_J013247.2-595109 (“appeared” in 1924.5).** It moves about 0.17 arcsec a year. On plates from 1890.7, 1902.8 and 1910.9 it is visible 16.1, 14.6 and 13.8 arcsec from its catalog place, too far to be matched.
- **Five stars in one corner of the Chamaeleon field (“appeared” from 1903 to 1907).** Each has 41 to 71 earlier detections near normal brightness that quality cuts had removed.

With no unexplained case, the 95% limits are 0.062% of stars like these vanishing for good between 1940 and 1980, and 0.060% appearing for good between 1900 and 1940.

These limits describe survivors. Most light curves were kept only for stars with at least 100 detections spread over 50 years, so stars that vanished before about 1940, or appeared after it, were usually never in the sample. In strong glare the catch rate fell to 40% for losses and 57% for arrivals.

## Appendix B. Searches that failed their own checks

Two related searches failed preset checks and were dropped (Table 9). Two early versions of the red giant search also failed (Section 5.2).

**Table 9. Failed searches**

| Search | Preset check | Outcome |
| --- | --- | --- |
| Shallow fades, 0.3 mag or more, 5,776 stars | Must recover the Indus star | Missed it. No limit is claimed |
| Period changes in faint Mira variables, 103 stars | 52 successes | 15 successes, from too few plates after 1968 |
