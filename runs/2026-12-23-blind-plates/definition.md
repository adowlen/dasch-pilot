# Definition, fixed before any totals were computed

Written 2026-12-23, before running any verdict. Seen beforehand: the seven known plates and
how their rows are keyed (series, plate, mosaic, solution), nothing about how many others exist.

**Unit:** one field x series x plate x mosaic x solution (an "entry"). Meteor cameras left out.

**Star tests:** a row counts if the listed local limit is at least 1.5 mag fainter than the star.
Star magnitude = the fainter of its catalog magnitude and its own median, so neither a wrong
catalog value nor a brightened median makes a test look easier than it is. Entries in the
repo's offset list are left out. "Detected" = DASCH lists anything at all for the star,
even if a quality cut would reject it. That is the choice least likely to call a plate blind.

**Expected:** p = the star's own detected share on the other tested plates of that series,
pulled toward the star's share over all series (weight 4 plates). A star counts on that plate
only if p >= 0.7, which removes blends, very bright stars and stars at a camera's edge that
fail for their own reasons. Expected count E = sum of p; observed D = listed stars.

**Blind:** E >= 5 and D <= 0.1 E.
**Nearly blind (reported, not counted):** E >= 5 and 0.1 E < D <= 0.3 E.
**Testable:** E >= 5. All rates are per testable entry.

**Partial coverage:** a blind verdict is for one field. If the same entry is testable and not
blind in another field, it is marked "partial" (edge or patch), not a dead plate.

**Checks fixed now:**
1. All seven known plates should come out blind in pav.
2. Shuffle: detected/not is shuffled among the plates of the same star and series, which keeps
   every star's and camera's failure rate but breaks any link between stars on one plate.
   Blind entries in shuffled data = false positives. 20 shuffles.
3. Split halves: call plates blind from a random half of the stars (E >= 5 in that half), then see
   what share of the other half is listed there. True blind plates give about 0.
4. For the search: only entries called blind are removed; nothing else changes, same seeds.

## Change after the first run (disclosed)

The first run used the rule above as written: 622 blind entries of 80,482
(first printed as 624 because expected counts were rounded before the test). It also showed that
blind plates lower the "normal" share they are judged against (on the known pav plates 28 stars
qualified, against 45 once blind plates are left out). So p is now computed from entries not called blind or nearly blind,
and this is repeated until the list stops changing. Thresholds are unchanged. Both counts are reported.
The shuffle test shuffles only within plates that are not blind or nearly blind for the null rate,
and is also run on everything, as first planned.

Five more fields (gru hor pic crb ser) were added after the first run, from saved arrays that hold
non-detections but lack solution numbers and leave out rejected detections. They are counted separately.
