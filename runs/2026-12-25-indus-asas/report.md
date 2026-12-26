# The bounded ASAS test: ASAS-SN leg complete, ASAS-3 leg blocked

Run: 2026-12-25-indus-asas. Claimed in sync as da-5 (still open, see the end).
Plan and pre-registered outcome rows: plan.md. Rounds 1 and 2:
../2026-12-25-indus-followup/report.md, ../2026-12-25-indus-followup2/report.md.

## ASAS-SN (fetched and analysed)

Sky Patrol V3, star 154907731 (unique Gaia crossmatch, 0.03 mas), official
asassnV3 client, anonymous download. 6,140 usable points after quality cuts
(detected, mag_err < 0.15): V band 930 points, 2014.3 to 2018.7; g band 5,210
points, 2017.7 to 2026.9. Data: data/asassn_lc.csv. Analysis:
code/analyze_asassn.py. All statistics robust (medians, phase bin medians).

- Pulsation amplitude, folded at 108.4 days, peak to peak of phase bin
  medians: V 0.241 mag, g 0.143 mag. Both far below the row 1 thresholds
  (delta V at least 0.9, delta g at least 1.1) and inside row 3's bound
  (delta g at most 0.5).
- Alternation test, folded at 216.8 days: the two halves' deepest bins
  differ by 0.062 mag in V and 0.005 mag in g. No alternating deep and
  shallow minima. The 216 day period produces nothing the 108.4 day
  period does not explain better.
- Long term mean: seasonal (200 day) medians span 0.060 mag in g over
  9 years (drift +0.036 mag) and 0.202 mag in V over 4.4 years (one
  marginally faint season, 2018.2, about 0.18 mag off level at n = 90,
  consistent with phase sampling). No wave anywhere near the row 2
  threshold (period 800 to 3000 days, mean amplitude at least 0.4 mag).
- Repeat fades: zero V points and three g points (of 5,210) sit more than
  0.8 mag below the pulsation model. The three g points are isolated
  single epochs (residuals +1.49, +2.63, +1.80 mag at BJD 2458634,
  2459015, 2459439) with no faint neighbours; a real obscuration fade
  lasts days to weeks and would appear as a cluster. Read as artifacts,
  not events.

## Verdict against the pre-registered rows

On the ASAS-SN baseline (2014 to 2026) the result is row 3, unambiguously:
small steady pulsation and a flat mean with no modern fades. Per the
adopted table the split narrows to about (b) wide orbit circumbinary
disk 50 / (a) single star dust episode 20 / (c) SRd extreme minimum 30,
and the candidate stays open with a caveat. The tiebreakers named in
row 3 are the AllWISE Atlas cutout check and the 1905 plate series
zero point check.

One consequence worth stating plainly: normal modern minima reach only
about 0.3 to 0.4 mag in photographic terms (0.24 mag in V times the
1.3 to 1.6 m_pg scaling from round 2), so the 1905 event at 1.5 to
1.9 mag is four to six times deeper than anything the star has done in
twelve years of modern monitoring. Whatever happened in 1905, it was
not this star's ordinary behaviour scaled up a little.

## ASAS-3 leg: retried on Alex's word (2026-12-25 ~19:05 MST), still unreachable

Correction to the first version of this section: varchive does not
hold an ASAS-3 curve for this star. Its coverage record lists only
the ASAS-SN collections (g and V); the ASAS-3 connection is the
period source (gls_asas3_v) and the VSX cross identification. The
916 epoch figure belongs to the ASAS-SN side, not an ACVS curve
varchive serves.

Alex approved the retry. Five routes were tried:

1. varchive HATS files: the data server 404s the standard metadata
   paths (hats.properties, partition_info.csv); LSDB cannot read
   the collections from this machine.
2. The ASAS bulk archive (var18_lc.tgz, the V band variables
   tarball for RA 18 to 24 h, 105 MB): downloaded twice, byte
   identical both times, and the gzip stream is corrupt on the
   server at about 42 percent (4,370 of 10,311 entries readable,
   stopping at RA 18h57m, well short of 22h00m). The corruption is
   in the served file, not the connection. Tarballs deleted after
   the integrity check.
3. The catalog CGI (asas_cat_input): the first POST died to a local
   service restart; the second was silently redirected http to
   https, which dropped the POST body and queried a default star;
   the third, POSTed directly to https, ran correctly and located
   the star (220045-5423.2), though the catalog search itself
   reports the star as not in the photometric catalog.
4. The variable page's GetData CGI (asas_cgi_get_data): returns
   HTTP 500 in every variant tried (POST https, GET, POST http).
   The companion plot CGI (asas_plot_raw_all) also 500s, and the
   raw query endpoint serves image cutouts only and reports its
   data "being snail-mailed to Warsaw." The ASAS-3 data backend
   for this star is down on their side.
5. The star's ASAS-3 light curve therefore remains unfetched. The
   row 3 verdict above stands on the ASAS-SN 2014 to 2026 baseline
   and does not depend on this leg. If the Warsaw backend recovers,
   the extension to about 25 years can still be run from
   code/fetch_asas3_catalog.py plus the GetData form on the
   variable page.
