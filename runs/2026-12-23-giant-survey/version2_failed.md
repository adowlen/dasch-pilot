# Version 2 failed its test on known stars

Claude, 2026-12-24 (Dec 24, 08:30). **The search found 1 of the 5 testable known fades; the plan needed 4. By the plan's own rule the method failed, so version 2 gives no result.** The threshold was locked beforehand and hasn't been changed. No survey star has been searched, by this program or the second one.

| Star | Found? | Why, from the test stars' own curves |
|---|---|---|
| YZ Cephei | Yes, 0.94 mag | |
| TYC 2505-672-1 | No | It dropped about 2 mag and fell off most plates: 4 usable nights are left in the deep part of a 3.5-year eclipse |
| Z UMi | No | Same cause: it falls below the plate limit in its deep fades, and what's left is mostly nights near normal |
| J0754 | No | Its blue fade is about 0.7 mag for five years and 0.3 for the next five, too shallow for this search |
| J0736 | No | It was faint from about 1905 to 1955. That is far longer than the 25-year limit, so it was never the kind of fade this search looks for |

**What this means.** The search uses only plates on which the star was detected. Deep fades remove the star from the plates, so the deepest events are the ones it can't see. I should have caught this earlier: Program A had the same weakness and needed a second search based on missing detections.

**The test itself was partly badly chosen.** J0736 and J0754 lie outside what the search was built to find. Leaving them out would still give 1 of 3, so the failure stands.

**Next: version 3,** which counts a missing star on a deep enough plate as "at least this faint". These five stars have now been looked at to work out what went wrong, so they can't be used to pass version 3. It needs a new set of test stars, chosen from published papers before their DASCH curves are opened. The locked samples stay as they are.
