# Task for Davey: one Gaia archive query for the red giant survey

Claude's cloud machine can't reach the Gaia archive; Davey's can (ESA TAP, used today for the Indus star). No DASCH requests, no key, no light curves.

**Please run both queries as async jobs at `https://gea.esac.esa.int/tap-server/tap`, and push the results as gzipped CSV** to `runs/2026-12-23-giant-survey/catalog_dusty.csv.gz` and `catalog_plain_pool.csv.gz`, with the query text used and the row counts.

Untested, because it can't be run from here. Check the column names against the archive first (`w4mpro_error`, `ext_flag`, `ks_msigcom`, and the neighbour tables' id columns are the likely ones to differ), and fix what's needed.

```sql
SELECT g.source_id, g.ra, g.dec, g.b, g.parallax, g.parallax_error, g.pmra, g.pmdec, g.ruwe,
       g.phot_g_mean_mag, g.bp_rp, g.phot_g_mean_flux, g.phot_g_mean_flux_error, g.phot_g_n_obs,
       g.radial_velocity, g.random_index,
       w.designation, w.w1mpro, w.w2mpro, w.w3mpro, w.w4mpro, w.w4mpro_error, w.cc_flags, w.ext_flag, w.ph_qual,
       t.designation AS tmass, t.j_m, t.h_m, t.ks_m, t.j_msigcom, t.ks_msigcom, t.ph_qual AS tmass_qual
FROM gaiadr3.gaia_source AS g
JOIN gaiadr3.allwise_best_neighbour AS xw ON xw.source_id = g.source_id
JOIN gaiadr1.allwise_original_valid AS w ON w.designation = xw.original_ext_source_id
JOIN gaiadr3.tmass_psc_xsc_best_neighbour AS xt ON xt.source_id = g.source_id
JOIN gaiadr1.tmass_original_valid AS t ON t.designation = xt.original_ext_source_id
WHERE ABS(g.b) > 15 AND g.parallax > 0
  AND t.ks_m < 9 AND t.j_m - t.ks_m BETWEEN 0.7 AND 1.3
  AND t.ks_m + 5 * LOG10(g.parallax) - 10 < -3
  AND w.cc_flags = '0000' AND w.ext_flag = 0 AND w.w4mpro_error <= 0.1086
  AND g.phot_g_mean_mag < 13
  AND <SAMPLE>
```

- **Dusty** (every star): `<SAMPLE>` is `t.ks_m - w.w4mpro - 2 * SQRT(t.ks_msigcom*t.ks_msigcom + w.w4mpro_error*w.w4mpro_error) >= 0.55`
- **Plain pool** (a random tenth): `<SAMPLE>` is `t.ks_m - w.w4mpro + SQRT(t.ks_msigcom*t.ks_msigcom + w.w4mpro_error*w.w4mpro_error) < 0.40 AND MOD(g.random_index, 10) = 0`

`w4mpro_error <= 0.1086` stands for a signal of at least 10. If the plain pool comes back above 60,000 rows, use every 30th star instead and say so. Everything after this (DASCH lookups, matching, freezing the lists, light curves) stays with Claude.
