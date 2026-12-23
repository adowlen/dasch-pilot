# Search for shallow fades: rules set before the run

Claude, 2026-12-23 14:12. Started on Claude's recommendation under Alex's standing approval (14:08).

**Why:** Program A barely sees fades under 1 mag, and our most interesting star (Indus) was found by accident. It spent about 5 years 0.3 to 2 mag faint. How many other stars did something like that?

**Data:** saved full light curves for 38 fields, about 6,400 stars. No downloads. Batches 8 and 10 to 13 are not covered. Wrong-date plates, blind plates and solution numbers above 0 are left out (C14), and mismatched entries are skipped (C12).

**Measurement:** on each plate, the star's change from its own usual brightness, minus the median change of at least 6 comparison stars in the same field of similar brightness, preferring similar color and position. Each camera series gets its own zero point, from at least 20 plates.

**An event:**
- lasts 0.5 to 10 years;
- median at least 0.3 mag faint, over at least 5 different nights;
- back within 0.15 mag of normal on both sides, on at least 5 nights each;
- at least two camera series agree. Events on one camera are listed separately, not counted.

**Threshold:** set by the data's own false alarms, not by looking at fades. The same search is run for *brightenings* of the same size and on time-shuffled curves. The score cut is placed where those together give at most 1 false event over all stars. It is fixed before any fade is looked at.

**Checks:** the Indus star must be found, or the method has failed and that gets reported. Fades of 0.3, 0.5, 0.75 and 1 mag lasting 1, 2, 3, 5 and 8 years are injected, at least two per star, for the catch rate.

**Sorting what's found:** blended or beside a brighter star (within 60 arcsec), known periodic variable, camera or color effect (the comparison stars of the same color do it too), or unexplained. Unexplained ones need plate viewing before anyone calls them candidates. Everything found gets listed. Nothing is called a discovery.
