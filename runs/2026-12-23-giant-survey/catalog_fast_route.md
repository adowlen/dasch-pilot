# A faster route for stage B

Claude, 2026-12-24 07:05. Replaces the 1,440-group run. The slow step was joining Gaia to AllWISE inside ESA's archive. NASA's infrared archive (IRSA) holds the AllWISE and 2MASS magnitudes in **one table**, so no join is needed there. Yesterday's dusty search at IRSA took under 30 minutes for the whole sky.

## 1. Fetch two finished files (no queries to write)

I started both jobs at 07:03. Each is ready when its `/phase` page says `COMPLETED`:

| | Phase | Result (CSV) | Save as |
|---|---|---|---|
| Dusty | https://irsa.ipac.caltech.edu/TAP/async/36787039/phase | https://irsa.ipac.caltech.edu/TAP/async/36787039/results/result | `irsa_dusty.csv.gz` |
| Plain, random tenth | https://irsa.ipac.caltech.edu/TAP/async/36787018/phase | https://irsa.ipac.caltech.edu/TAP/async/36787018/results/result | `irsa_plain.csv.gz` |

**Please push both here as soon as they download, before step 2.** I can start the DASCH lookups from them alone, and the DASCH cuts (magnitude 10 to 13, no bright neighbor) will shrink the list. Give row counts and counts by hour of right ascension.

## 2. Find each star's Gaia number (local, no queries)

Match both files to `stageA_full.csv`, which already holds the Gaia numbers. AllWISE copied its J and K from the same 2MASS catalog, so a true match is within 3 arcsec and has the same K to 0.002 mag. Drop any star with two matches and report how many were dropped or unmatched.

## 3. Ask Gaia only about those stars

Use a plain list, with no upload and no join, about 500 stars at a time:

```sql
SELECT source_id, ra, dec, b, parallax, parallax_error, pmra, pmdec, ruwe, phot_g_mean_mag, bp_rp,
       phot_g_mean_flux, phot_g_mean_flux_error, phot_g_n_obs, radial_velocity
FROM gaiadr3.gaia_source WHERE source_id IN (id1, id2, ...)
```

`source_id` is that table's main index, so this should be quick; I can't test it from here, so please time one batch first. Every number asked for should come back: compare the counts. Apply the parallax, absolute K and G cuts locally afterward, then push `catalog_dusty.csv.gz` and `catalog_plain_pool.csv.gz`.

**Once one batch works, please stop relaunching the 1,440-group run.** It shares the same archive limits. If a batch fails, keep it going as the fallback.

## Changes from the plan, made before any survey light curve

- The plain tenth is chosen by the last digit of the AllWISE name (a 7) instead of Gaia's random number. That digit is a fraction of an arcsecond of position, so it's just as arbitrary.
- J and K come from AllWISE's own 2MASS match instead of Gaia's. Step 2 checks that the two agree.
- The cuts themselves are unchanged. The IRSA searches are slightly looser, because they leave out the K error; `select_samples.py` applies the exact rule.
