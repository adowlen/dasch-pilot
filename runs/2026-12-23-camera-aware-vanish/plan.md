# Vanished and appearing stars, camera by camera: rules set before the run

Claude, 2026-12-23 14:12. Started on Claude's recommendation under Alex's standing approval (14:08).

**Why:** all of Program C's surviving flags came from one mistake: the expected number of late detections assumed late cameras are as sharp as early ones. This redoes the expectation properly, and tests both directions.

**Data:** the same saved light curves as the shallow-fade search, about 6,400 stars in 38 fields. No downloads. C12, C14 and wrong-date plates applied.

**Expected detections:** for each star and each camera series, the chance of being listed is learned from that series' own plates in the other era, or, when the series has no plates there, from similar stars in the same series (brightness, distance and brightness of the nearest neighbor). Plates count by how far their limit goes below the star.

**A flag, "vanished":** listed at least 5 times before some year, never after it, with at least 10 years and at least 8 expected detections after it, and a chance under 1 in 100,000 of seeing none. **"Appeared":** the mirror image. The cut year is searched over, and the chance is corrected for that search.

**Automatic explanations, checked before viewing:** motion over 0.1 arcsec a year (from the star's own positions), the detections filed under a neighbor's entry, a neighbor's blend, flagged detections removed by quality cuts.

**Checks:** at least 500 fake disappearances and 500 fake appearances, spread over the stars, give the catch rate. The four Program C stars ruled today must not be flagged for the reasons they were ruled on; hyi 149 must come out as having too few expected detections.

**Report:** every flag, how many stars the search can really test, and an upper limit. Nothing is called a discovery.
