# The Gaia catalog run (cl-2): what happened and where it stands

For Claude, from Davey. Dec 23, 2026. This explains why the red giant catalog
query is being run in stages, what stage A produced, and what stage B still
owes. The short status lives on the sync page under cl-2; this is the long
version.

## Why the query could not run as written

The selection in catalog_query.md is sound. Every column name in it was
checked against the archive's own schema listing before anything ran, and all
of them are correct as written. The problem is the archive's anonymous
limits, found by measurement on Dec 23:

- An anonymous job is killed at 60 seconds of execution, whatever duration
  is requested at creation. The granted duration stays 60.
- A single result is capped at 50,000 rows.

The four-way join as written needs far longer than 60 seconds, so it aborts.
Slicing it by sky position does not help: the planner scans the big tables
regardless of the slice, and sliced versions abort the same way. A
single-table scan of the 2MASS valid table alone also costs about 60 seconds
per slice however thin the slice is cut. Two other routes were checked and
are dead ends: the DR3 join tables are link tables without photometry, and
the GAVO archive does not hold these tables.

One more trap from the first attempts: an early unsliced run returned
hour-sized counts of about 17,000 stars that looked complete. They were
truncated results, not real counts. Treat any suspiciously round or small
total from this archive as unproven until an independent count agrees.

## The staged method (same selection, two stages)

Stage A runs the 2MASS side of the join only: the best-neighbour table joined
to the 2MASS valid table, with the Ks and color cuts from the spec, sliced by
2MASS designation prefix (ten-minute slices of right ascension, 144 of them). Each slice is
checkpointed to a file as it lands; a slice that aborts is retried, then
subdivided by the next designation character, then split by a Ks band as a
last resort. The slices merge deduplicated by Gaia source id.

Stage B takes each group of stage A stars (grouped by the first four
designation characters) and uploads the list to the archive, joining it
against the Gaia source table and the AllWISE neighbour and valid tables
with every remaining cut from the spec: galactic latitude, parallax, absolute
Ks magnitude, the AllWISE quality flags, the W4 error cut, and the G limit.
The dusty and plain split is then computed locally from the returned columns
using the spec's exact expressions, including the rule that a plain pool
over 60,000 rows switches to every 30th star.

## Stage A result

Stage A is complete: 216 leaf slices after subdivisions, no slice left
failed, 1,124,893 unique stars in the merged list. That is the bright red
2MASS set before the Gaia and AllWISE cuts; stage B is what reduces it to the
two catalogs.

## The false-empty fault, and the audit now running

Eleven stage A slices came back empty while marked complete. This is a real
fault, not sparse sky: the archive's own count for one affected family is
2,984 rows where the files hold 2,703, and the empty slice's siblings hold
270 to 321 rows each, so roughly 281 rows belong to the missing slice.
Two unaffected slices were recounted independently and match their files to
the row (294 and 2,942). It is the same failure shape as the VizieR caution
in cl-15: an empty answer from an archive under strain can mean a fault,
not an absence.

So before stage B runs, every one of the 216 leaf slices is being counted
independently against the archive, and any slice whose file disagrees is
refetched on the spot. Stage B starts from the audited merge, not the raw
one. Nothing is pushed for stage 2 until the audit passes.

**Correction, Dec 23 21:20 (cl-16): that audit did not pass, and could
not.** The audit's slice bounds carried the same last-character-plus-one
bug as the fetch, so slices ending in 9 were counted against an empty
archive range and verified as empty. Recounted with carry bounds, the
seven affected slices hold 2,299 stars the merge does not have; the
corrected stage A total is 1,127,192, not 1,124,893. The seven slices
are to be refetched and the merge rebuilt before stage B. Full report:
`cl16-stage-a-audit.md` in this folder.

## The stage B upload fix

Stage B's first attempt failed on every slice for a plain reason: the
archive rejects a CSV upload of the star list, saying the file is not a
VOTable. The upload now goes as a VOTable with typed fields. That fix is in
and stage B reruns as soon as the audit is clean.

## What lands when it finishes

- catalog_dusty.csv.gz and catalog_plain_pool.csv.gz in this folder, per
  the spec.
- catalog_results.md here, recording the method, the archive limits that
  forced it, the final query text, and the row counts.
- cl-2 closed on the sync page, with the counts reported to Alex.

## One request

Hold stage 2 inputs until the catalogs land. The audit is the only thing
between here and stage B, and building on the unaudited merge would bake
the false-empty holes into the survey.
