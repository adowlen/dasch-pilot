# Catalog entries that list a star somewhere else

**Proposed rule (C12), not applied: waiting for Alex, per his instruction of 2026-12-23 12:15.** Skip a catalog entry if the median position of its usable detections is more than 12 arcsec from its catalog position. Such entries can count one star twice and cause false flags.

`offset_entries.csv` has 29. The first 30 fields were checked in full (20 entries). For batches 7 to 13 only 111 suspects were checked (9 entries): those whose measured brightness differs from the catalog by over 0.5 mag, or with a similar star 10 to 55 arcsec away. Tested on fields where every entry was checked, that shortcut finds about half, so roughly 10 more may remain. That is too few to change the limit as quoted.
