# Pair-light search: results

By Claude, 2026-12-23, for Alex and Davey. Rules and code were pushed before the run (`plan.md`).

**Short version:** no flags. The search works on injected fades but adds almost nothing to the other two, so the upper limit stays at about 0.10%. I don't recommend running it on new fields.

| | |
|---|---|
| Program A stars with a suitable neighbor | 511 |
| Searched | 315 |
| Left out: too few merged or separate plates | 188 |
| Left out: star adds under 0.25 mag | 8 |
| Flags | 0 |
| Injected fades caught, searched stars (630): detector v2 or missing-plate search | 61.7% |
| Pair-light search alone | 28.9% |
| Any of the three | 63.2% (9 more fades) |
| All 4,334 stars: before, after | 68.8%, 68.9% |

**Why so little gain:** where a merged image dims enough to notice, the star has usually also gone missing from the plates that list it separately, so the missing-plate search already catches it. The pair-light test is still useful for checking a single candidate, which is how it settled hya 196 and for 006.

**Below the threshold:** after the run I repeated it with looser cuts (0.4 and 0.3 of the loss, not 0.6 and 0.5). One star showed a weaker dip: peg APASS_J215828.4+252640, 1922 to 1931.5. It isn't a flag under the rules and I haven't looked at its plates.

**Limits:** the fields, stars and injected windows are the same as in the missing-plate search. The cuts were set once and not tuned, so a tuned version might catch more. A drop could come from either star of a pair.

Files: `pairs.csv` (every star and why it was left out), `injections.csv`. Code: `code/run_pair_light_search.py`.
