# DASCH DR7 Bulk Access: How to Get the Light-Curve Database

Researched Dec 21, 2026, from official DASCH documentation. Purpose: the
scale-up path for this project once per-source daschlab API sessions stop
being enough. Every claim carries its source URL.

## Bottom line

**Bulk access is by request, not self-serve, and DASCH actively
discourages it.** The S3 buckets holding the bulk files are not publicly
accessible; the files are delivered only "with prior arrangement." The
prescribed route is a two-step ask on the DASCH Astrophysics email list:
first request an API rate-limit increase, and only if that is genuinely
insufficient, follow up with a bulk-access request. There is no funded
support for bulk users - anyone going this route is on their own with
the formats.

Sources: https://dasch.cfa.harvard.edu/data-access/ (Bulk Access
section), https://dasch.cfa.harvard.edu/dr7/bulk-formats/

## The contact point

- **DASCH Astrophysics email list**: `dasch@gaggle.email`
  (listed on the DASCH sitemap: https://dasch.cfa.harvard.edu/sitemap/)
- **Join page**: https://gaggle.email/join/dasch@gaggle.email
  (name + email form; this is the list the Data Access page links to for
  both the rate-limit request and the bulk request)
- The documentation page states the sequence explicitly: "Before
  seeking access to the bulk data, contact the DASCH Astrophysics email
  list to request an increase to your API rate limit, and follow up with
  a request for bulk access if it truly seems necessary."
  (https://dasch.cfa.harvard.edu/dr7/bulk-formats/)

Per this project's standing instructions, no email has been sent and
no list has been joined; this file is research only.

## Why DASCH pushes back on bulk

Quoted/paraphrased from the Data Access and Bulk Data Formats pages:

- The bulk files "are formatted in ways that are less user-friendly than
  what comes out of the APIs" - custom binary formats for photometry,
  DynamoDB typed JSON for the catalog dumps.
- Transferring terabytes is expensive and inconvenient (their words:
  "the expense and inconvenience of transferring terabytes of data").
- "Unfortunately there is not currently funding for anyone to be able
  to provide support to users who wish to explore the DASCH bulk data
  products. You should expect to have to figure a lot of things out on
  your own." (https://dasch.cfa.harvard.edu/dr7/bulk-formats/)

## What bulk products exist

All S3 URLs below are from the Bulk Data Formats page
(https://dasch.cfa.harvard.edu/dr7/bulk-formats/). The buckets are in
`dasch-prod-user` and are **not publicly readable**; URLs are published
"for reference" only.

### 1. Photometry data (the light curves themselves)

Custom binary format; these are the files behind the
`POST /dasch/dr7/lightcurve` and `platephot` API endpoints.

| Component | APASS | ATLAS |
|---|---|---|
| Photometry payload (`mags/*`) | 165,007 files, ~7.2 TiB total | 165,007 files, ~8.6 TiB total |
| S3 prefix | `s3://dasch-prod-user/dasch-dr7-phot-apass/mags/*` | `s3://dasch-prod-user/dasch-dr7-phot-atlas/mags/*` |
| Limiting-mag payload (`limiting.dat`) | 23,968,216,608 B (~23 GiB) | 29,562,366,048 B (~28 GiB) |
| Limiting-mag index (`lim_aws.idx`) | 2,637,248 B (~2.5 MiB) | 2,637,248 B (~2.5 MiB) |
| Mega-index (`megaindex.idx`, for per-plate extraction) | 675,865,548 B (~645 MiB) | 675,865,548 B (~645 MiB) |

Notes:

- The Data Products page gives the same headline sizes: "The entire DR7
  APASS lightcurve database is about 7.2 TiB of data, while the ATLAS
  database is about 8.6 TiB."
  (https://dasch.cfa.harvard.edu/dr7/data-products)
- APASS is the catalog DASCH says "should be preferred by nearly all
  DR7 users"; ATLAS photometry "can result in discontinuities and false
  long-term trends" - disqualifying for this project's trend work. Plan
  on APASS only; skip the 8.6 TiB ATLAS set.
  (https://dasch.cfa.harvard.edu/dr7/data-products)
- The photometry files are organized for per-source light-curve
  extraction, keyed by offsets stored in the reference catalog dump
  (below). Per-plate / per-exposure queries (the only way to get
  uncataloged transient photometry) require restructuring the files
  locally first - the Bulk Data Formats page says so explicitly.

### 2. Reference catalog dumps (required companion)

Without these, the photometry files are unusable: the refcat rows carry
the file-offset information that locates each source's light curve in
the `mags/*` payload files. Format: gzipped JSON Lines in AWS DynamoDB
typed JSON.

| Dump | Size | Rows | S3 URL |
|---|---|---|---|
| APASS | 11,564,842,182 B (~11 GiB) | 287,864,850 | `s3://dasch-prod-user/dasch-dr7-dumps/apass_dynamodb_data.jsonl.gz` |
| ATLAS | 34,155,080,603 B (~32 GiB) | 992,637,840 | `s3://dasch-prod-user/dasch-dr7-dumps/atlas_dynamodb_data.jsonl.gz` |

(The Data Products page rounds these to ~10.5 GiB and ~31.5 GiB.)
Tiny sample files of both dumps are publicly downloadable from the
Bulk Data Formats page - the only self-serve bulk artifact available.

### 3. Plates table dump

- Single file, gzipped JSON Lines, DynamoDB typed JSON:
  `s3://dasch-prod-user/dasch-dr7-dumps/plates_dynamodb_data.jsonl.gz`
- 1,052,530,528 B (~1.0 GiB), 556,406 plate records.
- Same content as the `queryexps` API: exposure metadata, logbook data,
  astrometric solutions.

### 4. Also available in bulk, undocumented formats

Per the Bulk Data Formats and Data Products pages, also obtainable via
the same list request, but not needed for light-curve screening:

- Plate scan mosaics (FITS): corpus ~200 TiB
- Photometric calibration ASDF files: ~10.8 TiB
- Plate and jacket photos: ~7.9 TiB
- Logbook photos: ~1.7 TiB
- Raw scan data: ~417 TiB (partly in S3 Glacier Deep Archive, 24-hour
  retrieval lead time)

## Sample code for the bulk formats

- **`pkgw/dasch-bulk-data`** (GitHub, MIT license, by Peter K. G.
  Williams): Rust examples parsing the plates dump
  (`plates_dump.rs`), the refcat dumps (`refcat_dump.rs`), and the
  photometry binaries (`phot_data.rs`), with runnable examples
  `extract_lightcurve` and `extract_exp_phot`.
  https://github.com/pkgw/dasch-bulk-data
- DASCH's own warning, repeated in the repo README: the sample code "is
  not designed to support efficient local analysis" and the examples
  "will be devastatingly inefficient" for real work. It is a format
  specification in code, not a pipeline. Budget real engineering time
  to write an efficient converter (bulk binary -> Parquet) from it.

## Other channels checked (no bulk light curves anywhere else)

- **Harvard Dataverse**: no DASCH DR7 photometry dataset found. DASCH
  states the archive is "too large to duplicate on generalist services
  like Zenodo or Dataverse (for now)." The one deposit that exists is
  the **DASCH Digital Inventory** (the ~34M-file catalog of the
  archive) on Zenodo, DOI 10.5281/zenodo.14563521, ~1 GiB compressed.
  (https://dasch.cfa.harvard.edu/dr7/data-products)
- **AWS Open Data Registry**: no DASCH entry found. The data lives in
  the project S3 bucket `dasch-prod-user`, which is private.
- **Virtual Observatory (GAVO, dc.g-vo.org)**: a TAP service
  (http://dc.g-vo.org/tap) republishes DASCH **plate metadata only**
  (tables `dasch.narrow_plates` / `dasch.wide_plates`, ObsCore +
  SIAP2 image access). No light-curve photometry.
  (https://dc.g-vo.org/tableinfo/dasch.narrow_plates,
  https://blog.g-vo.org/dasch-is-now-in-the-vo.html)
- **VizieR**: holds only small paper-specific tables derived from DASCH
  (e.g. individual stars' light curves published with papers), not the
  DR7 database.
- **Starglass** (starglass.cfa.harvard.edu): plate-level products and
  mosaics, explicitly *not* light curves. A free Starglass account does
  yield an API key for the "full" DASCH web API with higher rate limits
  than the anonymous "public" API - a self-serve middle path worth
  taking before any bulk request.
  (https://dasch.cfa.harvard.edu/data-access/,
  https://dasch.cfa.harvard.edu/dr7/web-apis)

## Terms, citation, restrictions

- **Access restrictions**: "As of 2024, all DASCH data access
  restrictions have been lifted." (Data Access page) No license text or
  terms of use for the bulk files is published; the arrangement is
  informal, via the list.
- **Citation** (https://dasch.cfa.harvard.edu/citing/):
  - Principal citation: Grindlay et al. (2012), "Opening the 100-Year
    Window for Time-Domain Astronomy," DOI 10.1017/S1743921312000166.
    No DR7-specific paper exists yet.
  - Suggested acknowledgment text: "This work has made use of data
    provided by Digital Access to a Sky Century @ Harvard (DASCH),
    which has been partially supported by NSF grants AST-0407380,
    AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received
    support from the Smithsonian American Women's History Initiative
    Pool."
  - If daschlab is used, cite its version DOI
    (`daschlab.get_version_doi()`).

## Realistic plan for the 128GB Mac Studio

Sizes for the APASS-only working set (the only set this project needs):

| Item | Size |
|---|---|
| APASS photometry payload (`mags/*`) | ~7.2 TiB |
| APASS limiting-mag payload | ~23 GiB |
| APASS refcat dump | ~11 GiB |
| Plates dump | ~1 GiB |
| Indexes (lim + megaindex) | ~0.7 GiB |
| **Raw total** | **~7.25 TiB** |

Plan:

1. **Storage**: an 8 TB external SSD is the bare floor and leaves no
   room to work; a 16 TB volume (or 2x 8 TB) is the realistic buy, so
   the raw bulk files and the derived Parquet tables can coexist.
2. **Slices, not the whole sky, first**: the `mags/*` payload is split
   into 165,007 files keyed by sky region (the sample code addresses
   them by GSC bin index). Once access is arranged, download the
   refcat dump first (11 GiB), filter it to the target region, and
   pull only the payload files those sources' offsets point into.
   A regional slice is tens to hundreds of GB, not 7.2 TiB. The full
   APASS set is a later, optional completion step. (This slicing
   approach is our inference from the documented file layout and the
   `extract_lightcurve` example, not a DASCH-documented procedure.)
3. **Transfer**: mechanism is whatever the list arrangement produces
   (presumably S3 access to the named objects). At a sustained
   1 Gbps, 7.2 TiB is ~16 hours of pure transfer; realistically days.
   Regional slices bring this to hours.
4. **Conversion**: write an efficient Rust or Python converter from the
   custom binary format to Parquet, using `pkgw/dasch-bulk-data` as the
   format spec. Apply DASCH's standard rejections at conversion time
   and store the reject flags, matching the pilot pipeline.
5. **Screening**: 128 GB unified memory holds multi-million-source
   Parquet chunks in RAM for the vectorized Step 2 statistics from
   `pilot-design.md`. The Mac's internal SSD should hold the hot
   region; the external volume holds the archive.
6. **Cutouts stay online**: plate images are fetched per candidate via
   daschlab/API as now. Do not bulk-download mosaics (~200 TiB).

## Recommended sequence when we are ready

1. **First concrete step**: join the DASCH Astrophysics list
   (https://gaggle.email/join/dasch@gaggle.email) and post the
   documented first ask - an API rate-limit increase for large-scale
   daschlab harvesting, describing the screening project. In parallel,
   register a free Starglass account for the higher-limit API key.
2. Only if the raised API limits still cannot feed the screen, follow
   up on the same list with the bulk-access request, naming the
   specific products: APASS photometry payload + limiting files +
   APASS refcat dump + plates dump (~7.25 TiB total).
3. While waiting, build and test the binary-to-Parquet converter
   against the publicly downloadable tiny sample dump files from the
   Bulk Data Formats page, so the tooling is proven before any
   terabyte moves.
