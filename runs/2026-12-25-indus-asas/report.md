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

## ASAS-3 leg: blocked, not run

varchive holds the ACVS curve (916 epochs, 852 detections, link grade
verified) but its HATS collections cannot be read from this machine
(their data server does not answer the metadata requests LSDB makes;
two techniques tried). The ASAS site's own catalog CGI timed out at
120 s on the query POST (the site is famously intermittent), and that
attempt also hit an unanswered approval prompt, so it has not been
retried. ASAS-3 (2001 to 2009) would extend the baseline from 12 to
about 25 years; the row verdict above does not depend on it, but the
test as specified in plan.md is not complete without it. da-5 stays
open pending Alex's word on retrying the fetch.
