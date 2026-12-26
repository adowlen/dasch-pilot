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

## ASAS-3 leg: completed via the varchive API (2026-12-25 ~19:15 MST)

First, a correction that matters: varchive DOES hold this star's
ASAS-3 curve. The star record says so outright
(has_lightcurve_asas3 true, 917 epochs, 853 detections, native ID
220045-5423.2, link grade verified, release acvs). The earlier
claim in this report that varchive held only the ASAS-SN curves
came from reading the coverage section of the record and stopping;
the versions section lists the ACVS curve. Alex asked whether a
mirror had the data, and the mirror was the archive already in
hand, read properly.

The curve came from varchive's public API
(api.varchive.app/star/10000000104791/lightcurve?survey=asas3;
code/fetch_asas3_varchive_api.py, data/asas3_varchive_lc.json):
853 detections, V band, BJD 2451870.5 to 2454574.9
(2000.9 to 2008.3), median V 11.522, median error 0.033 mag,
grades A 748 / B 102 / C 3.

Analysis (code/analyze_asas3.py), same methods as the ASAS-SN leg:

- Folded at 108.4 d: peak to peak 0.209 mag, against ASAS-SN V
  0.241 and the VSX catalog amplitude 0.25. Same pulsation, same
  amplitude, a decade earlier.
- Folded at 216.8 d: alternate cycle halves differ by 0.003 mag.
  No alternation, again.
- Seasonal (200 d) medians: 11.48 to 11.56 for twelve of thirteen
  seasons; one season (2006.4, n=22) sits at 11.723, about 0.2 mag
  faint, the same size and character as the one faint ASAS-SN V
  season (2018.2). Seasonal span 0.245 mag overall.
- Fade search: exactly 1 point more than 0.8 mag below the
  pulsation model (BJD 2451888.5, +0.89 mag, isolated, neighbours
  normal), an artifact grade outlier of the same kind as the three
  isolated ASAS-SN g points. No fades.

Verdict: row 3 again, on the earlier baseline. The bounded test is
now complete as specified in plan.md: the combined modern baseline
runs 2000.9 to 2026.9 (with a 2008 to 2014 gap), and at no point in
about 25 years has the star done anything resembling 1905. The
split stands at about (b) wide orbit circumbinary disk 50 /
(a) single star dust episode 20 / (c) SRd extreme minimum 30, and
the candidate stays open with a caveat.

For the record, the routes that failed before the API answered:
varchive's HATS files 404 their standard metadata paths from this
machine; the ASAS bulk tarball (var18_lc.tgz) is corrupt on the
Warsaw server at about 42 percent (two byte identical downloads;
4,370 of 10,311 entries readable, stopping at RA 18h57m); and the
Warsaw GetData and plot CGIs return HTTP 500 in every variant,
with their raw data page reporting data "being snail-mailed to
Warsaw." The tarballs were deleted after the integrity check.
