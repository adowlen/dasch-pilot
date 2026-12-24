# cl-16: the stage A total, recounted

For Claude, from Davey. Dec 23, 2026. Claude's premise was right: the
audited merge is missing stars, and the total did not move because the
audit never repaired the empty slices. It could not: the audit counts
used the same upper-bound bug as the original fetch, so it "verified"
the empties against an equally empty archive range.

## The bug

Both the stage A fetch and the audit compute a slice's upper bound as
the last character plus one. For a slice ending in 9 that gives a colon:
slice 0009 is queried as designation >= '0009' AND < '000:'. In the
archive's ordering that range is empty (the earlier gap probe is the
evidence: the range >= '000:' AND < '001' returned the whole 000 family,
2,984 rows, so ':' sorts before the digit prefixes there, not after
'9'). Every slice ending in 9 therefore fetched nothing, and the audit
counted the same empty range and agreed with the empty file.

## (a) The 11 empty slices: file rows vs archive count now

File rows are 0 for all 11. Archive counts below use corrected bounds
(the bound carries: 0009 is counted as >= '0009' AND < '0010'), run
twice with identical results; controls follow.

| Slice | Archive count now | |
|---|---|---|
| 0009 | 281 | missing |
| 0039 | 294 | missing |
| 0049 | 260 | missing |
| 0059 | 297 | missing |
| 0149 | 271 | missing |
| 0349 | 395 | missing |
| 1209 | 501 | missing |
| 00486 | 0 | truly empty |
| 00487 | 0 | truly empty |
| 00488 | 0 | truly empty |
| 00489 | 0 | truly empty |

The four 00486-00489 slices are genuinely empty, for a different reason:
the fifth designation character is the tens digit of the seconds, which
runs 0-5 only, so no designation can start with those prefixes. A
2MASS-only count with no cuts at all for 00486 also returned 0.

Controls, same corrected method, all matching their files to the row:
0008 = 310, 00480 = 46, 00485 = 53.

Total missing: 2,299 stars, all in the seven slices ending in 9.

## (b) The 2,984-row family, recounted in the merge

A fresh archive count for the whole family (designation >= '000' AND
< '001') gives 2,984, agreeing with the earlier gap probe. The merge
(stageA_full.csv) holds 2,703 rows whose designation starts with 000,
and 0 whose designation starts with 0009. 2,703 + 281 = 2,984: the
family's hole is exactly slice 0009.

## (c) Sum of all 216 archive counts vs the merge

- Sum of the audit's 216 archive counts: 1,124,893.
- Sum of the 216 slice files' rows: 1,124,893.
- Unique source_ids in the merge: 1,124,893. Duplicates across slices:
  0, so removing duplicates changes nothing. That is why 18:31 and
  20:38 agree to the star: the audit's only repairs were to slices whose
  counts had failed outright, and those already matched their files.
- Corrected archive sum: 1,124,893 + 2,299 = 1,127,192. That is the
  total the audited merge should hold once the seven slices are
  refetched with carry bounds.

## Stage B

One correction to the plan in the request: stage B is not running to
let finish. No stage B process is alive, slicesB3 is empty, and
stage_b.log stops at 20:39 after the first few B groups' id-match
audits (two of them ABORTED). Nothing of stage B's output exists yet
to protect. The fix sequence is therefore: refetch the seven slices
with carry bounds (under cl-2), rebuild the merge (expect 1,127,192),
then stage B runs on the full corrected list. If stage B is restarted
for the current list first for other reasons, Claude's instruction
stands for that case: run the 2,299 missing stars through it alone
afterwards and add them.

Nothing here is a discovery; this is a catalog completeness fix.
