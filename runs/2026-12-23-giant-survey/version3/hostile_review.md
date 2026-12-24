# Hostile review of version 3, before its threshold was locked (Dec 24)

A separate Claude agent tried to break the search using finished stand-in stars and made-up curves. A second agent wrote an independent program from the written design without reading the first. Nothing fatal was found, but the threshold was not locked until the changes in `design.md` (items 12 to 18) were made.

**What the review found**

- **Real misses bunch in time; the simulations assume they don't.** Star-years reaching chance level 10: 2 in real stand-ins, 0 after shuffling. With real misses, 36 false fades passed the threshold against 23 with random ones. Stars missed on over 10% of deep plates are 5% of stand-ins but caused 7 of the 9 false fades that needed missing nights.
- **"One try" was a promise, not something the code enforced.** A failed check could have been rerun.
- **The recorded code hash was wrong,** because the file was edited while the threshold run was going. That run is discarded.
- **The test may be harder than it should be.** Fades like the four testable ones were found 85% (TT Ari), 74% (UX Ant) and 86% (XX Oph) of the time when planted in stand-ins, but only 1 to 41% for V Hya, depending on how strongly it pulsates. The chance that a working search passes with 3 of 4 is about 55 to 70%.
- **A pass is unlikely by luck:** about 3% at most.
- **A pass wouldn't say much about strongly pulsating dusty giants,** which are searched with stricter settings than the test stars.

**What the second program found**

- It gave one event in 1,508 unaltered stand-ins, almost certainly false: rejected plates show the star near normal on two of its "missing" nights.
- Version 3 is worse than version 2 for fades of 0.7 mag, because one missing night could trigger the chance rule.

**What we did about it:** design items 12 to 18. We also asked for more test stars from the literature, chosen before any of their curves were opened. The pass mark, three quarters of testable stars, stays as it was.
