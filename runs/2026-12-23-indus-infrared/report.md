# Infrared look at the Indus star (APASS_J220044.7-542312)

Claude, 2026-12-23, at Alex's direction. A candidate only, not a discovery. No DASCH requests.

## Result

**The star has warm dust around it today.** That makes a dust cloud crossing the star the leading explanation for the 1905 to 1906 fade. It doesn't prove it.

| | This star | 72 similar giants within 6 degrees: median | Highest of the 72 |
|---|---|---|---|
| K - W3 (12 microns) | 1.26 | 0.09 | 0.29 |
| K - W4 (22 microns) | 2.14 | 0.18 | 0.62 |

- **Dust supplies** about 66% of its light at 12 microns and 83% at 22 microns.
- **Dust temperature:** about 400 K, from those two bands alone. Silicate emission near 10 microns would change this.
- **Total dust light:** about 1% of the star's. There is no excess at 3.4 or 4.6 microns.
- **Data quality:** the match is within 0.1 arcsec, with no contamination or extended-source flags, and all four WISE bands have the best quality grade.

## Why this fits

The modern pulsation period is 107.5 to 108.4 days (Davey's test). McDonald & Zijlstra 2016 (arXiv 1605.02622) find that dust production in evolved giants rises sharply once the period passes about 60 days. Later work takes K - [22] above 0.55 as the mark of substantial mass loss; this star is at 2.14. A dusty giant with this period is ordinary. I read these results in search extracts, not the full papers.

## What it doesn't show

- **Today's dust is thin.** At about 1% of the star's light, spread evenly it would dim the star by roughly 0.01 mag. A 1.3 to 2 mag fade needs a clump more than 100 times thicker, in front of the star, for a year or more.
- **The dust was measured in 2010.** It says nothing direct about 1905.
- **No color test is possible.** All seven faded plates are blue, so we can't check whether the star also reddened.

## SIMBAD: still down

Tried about 12:35 to 12:45 Denver. The main site returns its outage page and the South African mirror (simbad.idia.ac.za) times out. Spectral type and literature are still owed. One web search on the star's ASAS and 2MASS names found nothing about it.

## Proposed status, for Alex

Keep it as an open candidate, and change its description from "unexplained" to **"probable dust episode, unconfirmed"**. A spectral type, or a published note that it has faded before, would be the next real evidence.

## Method

AllWISE with 2MASS from NASA IRSA (`allwise_p3as_psd`). Comparison stars: within 6 degrees, K 7.3 to 8.5, J - K 0.85 to 1.05, no contamination flags. The star's own light at 12 and 22 microns is taken from the comparison medians. Values: `infrared.csv`.
