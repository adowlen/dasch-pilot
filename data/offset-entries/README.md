# Catalog entries that list a star somewhere else

**Rule C12, approved by Alex 2026-12-23 12:29.** Skip a catalog entry if the median position of its usable detections is more than 12 arcsec from its catalog position. Such entries can count one star twice and cause false flags.

`offset_entries.csv` has 34. The first 30 fields were checked in full (20 entries). For batches 7 to 13 only 111 suspects were checked (9 entries): those whose measured brightness differs from the catalog by over 0.5 mag, or with a similar star 10 to 55 arcsec away. Tested on fields where every entry was checked, that shortcut finds about half, so roughly 10 more may remain. That is too few to change the limit as quoted.

Batch 14: all 550 entries were checked (`batch14_all_entries.csv`). 25 are over 12 arcsec, but 24 of those have too few detections to have been counted. Only one, hyi S0123032178, was in the count.

Batches 15 and 16: all 1,031 counted entries were checked (`batch15_16_all_entries.csv`), and 4 are over 12 arcsec. One of them, oct S3101232539, isn't a bad entry but a fast-moving star listed with no motion. DASCH loses such stars far from the catalog date, so skipping them is right for this search.
