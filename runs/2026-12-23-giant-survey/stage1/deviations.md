# Deviations and choices (UTC, 2026-12-23)

No light curve has been fetched for any sample or check star. Nothing below was chosen after seeing one.

- **21:35** Stage 1 restarted from nothing; an interrupted first attempt had saved no files.
- **21:36 to 22:11** Catalog services tested in the cloud browser. IRSA holds AllWISE and Gaia in separate databases, so they can't be joined there; AllWISE circles of 5 degrees or more outran the 50 s page limit. No sample query returned usable rows. Five small test queries (IRSA twice, ESA twice, GAVO once) arrived as file downloads in the cloud browser. They were not opened or used.
- **22:07** Plan version 2 adopted in place of version 1. No version 1 sample existed.
- **22:09** All-sky dusty query submitted to IRSA as async job 36606753, with version 2 cuts (K - W4 minus twice the W4 error; the K error is to be added afterwards). It was queued when last seen. Older queued jobs 36604978, 36605649 and 36606529 are tests and can be ignored.
- **22:11** The browser needed an approval nobody was there to give. Catalog work stopped. **The samples are not built.**
- **22:12** Check stars identified through DASCH's catalog endpoint; plate lists fetched for them. These are not light curves.
- **22:15** Color terms: `medianColortermApass` belongs to the plate (13,406 plates seen from more than one position, 0 differ). Proposed: query plate lists only until every plate is known, not once per star.

## Readings of the plan, set in the scripts

- "Clean AllWISE flags" = cc_flags 0000 and ext_flg 0.
- Absolute K uses 1/parallax, with no zero-point or extinction correction. Stars with zero or negative parallax are dropped.
- DASCH entry = nearest within 3 arcsec. Neighbors with no catalog magnitude are counted but don't exclude a star.
- Declination bands start at -90. Matching gives every dusty star a first match before any gets a second. Seed 20261223.
- Position offsets use the median, not the mean. Against the project loader, passing counts differ by 0 to 6 plates a star.
- Blind plates apply to a star only if it lies within 0.1 degree of one of that field's own stars.
- R CrB star windows are the published minimum plus or minus the full duration, so they are wider than the real fades and some overlap.
- Papers and the thesis were read through a web reader that answers questions about the full text, not page by page. The 2010 and 2016 papers and the R CrB table should be checked by eye before the testability count.
