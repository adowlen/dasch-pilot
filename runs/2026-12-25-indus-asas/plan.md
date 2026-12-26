# Plan: the bounded ASAS test for the Indus star

Written 2026-12-25 before any light curve is fetched, on Alex's approval.
Claimed in sync as da-5. Rounds 1 and 2:
../2026-12-25-indus-followup/report.md, ../2026-12-25-indus-followup2/report.md.

## The test

Pull the modern optical light curve of APASS_J220044.7-542312 (ASAS J220045-5423.2)
from ASAS-3 (V band, roughly 2001 to 2009) and ASAS-SN (V and g, 2014 to present),
public survey archives only, no DASCH requests. Measure:

1. The pulsation: peak to peak amplitude folded at 108 days and at 216 days
   (alternating deep and shallow minima would show at 216), per survey and band.
2. The long term mean: seasonal (roughly yearly) median magnitudes across the
   full baseline; any wave of period about 800 to 3000 days and amplitude at
   least 0.4 mag in the mean; any repeat fade at least 0.8 mag below the
   pulsation floor.
3. Cross-check against the NEOWISE visit medians from round 1 where epochs
   overlap (a real obscuration fade should redden or at least not brighten
   in W1/W2; pulsation alone moves optical far more than infrared).

## Pre-registered outcomes (Neon round 2, reply 2, adopted unchanged)

Row 1: large normal pulsation (delta g at least about 1.1 mag, or delta V at
least about 0.9 mag, or clear alternating 216 day minima) AND a flat 25 year
mean (drift at most 0.15 mag): reading (c) rises to about 85 to 90 percent;
the characterization would be replaced and the candidate closed. (Alex's call.)
Row 2: a multi-year mean wave (period about 800 to 3000 days, mean amplitude
at least 0.4 mag) or a repeat aperiodic fade at least 0.8 mag below the
pulsation floor: the dust readings rise to about 85 percent (disk if periodic,
episodic if not); the candidate upgrades. (Alex's call.)
Row 3: small steady pulsation (delta g at most about 0.5 mag) and a flat mean
with no modern fades: the split narrows to about (b) 50 / (a) 20 / (c) 30;
the candidate stays open with a caveat, and the tiebreakers are the AllWISE
Atlas cutout check and the 1905 plate series zero point check.

Catalog amplitudes already on record (ASAS-SN 0.20 mag; VSX/ASAS 0.25 mag)
point at row 3, but catalog amplitudes are not the test: the seasonal means
and the folded shapes from the actual light curves decide.

## Method notes

- ASAS-SN bright end: the star is V about 11.4, near ASAS-SN's saturation
  knee; use the survey's own variable star light curve where possible and
  treat single wild points with robust statistics (medians, clipped ranges).
- ASAS-3 and ASAS-SN zero points differ; seasonal means are compared within
  each survey, and only the overlap-free shape is stitched, never raw levels.
- Amplitude means a robust peak to peak (5th to 95th percentile of the folded
  curve in phase bins), not the single deepest point.
