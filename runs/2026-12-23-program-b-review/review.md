# Program B: what to search next

By Claude, 2026-12-23, for Alex and Davey. A recommendation; the direction is Alex's call.

**Recommendation:** stop choosing fields and start choosing stars. Program B's best target isn't new variables in crowded fields. It's **period changes in known Miras that nobody has had enough data to track.** I tested this on 17 known stars and DASCH handled it well.

## Why the seven fields gave nothing

1. **The fields are poor hunting ground for DASCH.** Program B's stars are faint and crowded. The same kind of red star has far more usable data away from the plane.

| | Program B, 7 plane fields | Program A, 25 saved fields (red stars only) |
|---|---|---|
| Stars | 1,020 (4 with no color) | 1,082 |
| Median usable detections | 43 (Scutum) to 180 (Aquila); 4 in Vulpecula | 670 |
| Share of detections rejected, by field | 48 to 98% | |
| At magnitude 13 to 14: median detections | 222 | 487 |

2. **Miras are too rare for small blind fields.** ASAS-SN lists 11,251 Miras over the whole sky ([Gaia DR4 long-period variable paper](https://arxiv.org/abs/2612.06074), not read in full). That is about 0.3 per square degree, and one DASCH field covers about 0.2. So expect roughly one Mira per 15 to 20 average fields. The plane has more, but not enough to fix this.
3. **New ones are mostly already found.** Gaia DR3 alone lists 1.7 million long-period variable candidates ([Lebzelter et al. 2023](https://doi.org/10.1051/0004-6361/202244241), not read in full). VSX has 70 variables around our Cygnus center. The one possible Mira among them is magnitude 16 at its brightest, too faint for our screen.
4. **The search was never tested on a star with a known answer.** So "no finds" couldn't be told apart from "can't find".

## Testing it on known Miras

Rules were pushed before any data was fetched (`control_plan.md`). Results are in `known_miras.csv`. Code: `code/check_known_miras.py`.

| Test | Result | Needed |
|---|---|---|
| Recover the published period | **16 of 16** stars with 200+ detections, typically within 1.4% | 80% |
| See the right direction of a known change | **6 of 8** | 6 of 8 |

![Four known Miras](known_miras.png)

The rates agree with published ones too, in units of 0.0001 per year: R Aql -17.5 (published about -16), W Dra +11.7 (+10), Z Tau -14.0 (-11.5). R Leo and U Cnc come out steady.

- **The two misses:** LX Cyg and T Lyn. Both failed in windows where the signal is weak, mostly after 1950, when plates get scarce. LX Cyg also drifts to about 340 to 355 days there, close to a year, which is a seasonal artifact.
- **Not tested:** TY Cyg has only 23 usable detections because it's crowded.
- [Merchan-Benitez et al. 2023](https://doi.org/10.1051/0004-6361/202245593) say DASCH data alone is too thin for period work. For these stars, DR7 is not.

## The gap

- That study began with about 1,500 Miras and dropped all but 548, because the rest were too faint for amateur observers to have followed well. **That leaves roughly 950.** Harvard's plates don't depend on who was watching.
- Of its 548, 27 stars (about 5%) had periods that changed by more than 5%. If the same held for the other 950 and every one had enough plates, that would be about 45 stars. Many won't have enough, so expect fewer.
- [Templeton et al. 2005](https://doi.org/10.1086/431740) used 547 well-observed Miras and thought more big changes were unlikely to turn up *among well-observed stars*. The poorly observed ones are the open ground.
- Large changes matter because they can mark a thermal pulse, a brief stage in a dying star's life that is rarely caught.
- I found no DASCH survey of period changes in these fainter Miras, but I only ran a few searches. That needs a proper check before any claim.

## Options for Alex

| | What | Requests | My view |
|---|---|---|---|
| **A** | Period histories of neglected known Miras, by star | About 400 for a 100-star trial, about 4,000 for all | **Recommended.** Start with the trial |
| **B** | More blind fields, off the plane | About 100 per field | Low yield, for the reasons above |
| **C** | Close Program B, put the time into Program A | None | The fallback if the trial fails |

**The trial for A:** 100 known Miras picked by rule, not by eye (listed as Miras, not in either study above, brighter than about 13 at maximum, spread over the sky). It passes if at least half give a clear period in windows on both sides of 1953 to 1968, when few plates were taken. If fewer do, choose C.

**Needed first:** the list itself. The cloud workspace can't reach VSX or VizieR from code. Davey's machine can reach VSX.

**Rules it should start with**
- Use only windows with a clear signal (power 0.4 or more). I noticed this after the test, so it needs a fresh sample, which the trial provides.
- Never trust a period near one year.
- A change must show in at least three independent windows and two cameras, and be checked against the modern period (ASAS-SN or Gaia).
- Check VSX and the literature for each star before calling a change new.

## Limits

- The 17 stars are brighter than most of the 950, so this shows the method works, not how many of the 950 it will work on. That is what the trial is for.
- I first used a slightly wrong position for W Dra and corrected it from VSX, as the plan allowed.
- The papers were read through a tool's summary of their full text, so check exact numbers against them before reusing.
