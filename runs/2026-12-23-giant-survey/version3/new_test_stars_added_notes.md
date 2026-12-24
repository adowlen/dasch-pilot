# New dated fades: notes

**Result: short of the 4 to 8 asked for.** Two new stars are usable (SU Tau, ASASSN-24fw: four fades, three of them in 1890-1953). The C rows are weak and should not count as tests without better dates. No red giant qualified.

## Reading
Every page was read through WebFetch, whose small model answers questions about a page. I never saw raw page text, tables or figures. All numbers should be checked against the sources before use. No DASCH, StarGlass or light-curve data was queried. One summary (NSV 11154) did repeat a few Harvard magnitudes and limits from a published table.

## How start and end were set
- **SU Tau** (Harvard Circular; my reading of its number is 151, the scan says 51). start = first plate showing it faint, end = first plate back at or near full brightness.
  - 1898-99: last normal 1898-10-16, faint (<11.3 limit) 1898-12-15; 12.4 on 1899-11-25, full by 1900-02-15. The circular says Dec 1898 to Dec 1899. No trace on 1899-10-11 with 15.5 stars visible.
  - 1904-05: last normal 1904-04-12, faint (limit 11.8) 1904-09-15; 10.5 on 1905-08-31, 10.2 on 1905-09-08. So the start could be up to 5 months earlier. Depth is only a limit.
  - Normal between the fades and until 1908-04-16. Another fade began by 1908-11-05 (last normal 1908-04-16).
- **ASASSN-24fw.** Ends are not observed. They are the 2024-25 ends (MJD 60568, 60822; arXiv:2507.05367) moved back by one and two periods of 15,999 d. ATel 16919 gives mid-1937 at 2428699 (labelled MJD, must be JD) and about 8 months, which agrees.
  - Evidence is thin: arXiv:2507.03080 counts 3 measurements and 14 limits in 1937, 9 non-detections in 1981. The last 1937 ingress plate was about 1.2 mag down.
  - The 1981 fade is in the one-camera era. Coordinates are epoch J2016. mag is g; no blue value was found.
- **NSV 11154.** Table 5 gives a JD and a length ("best estimates"), and does not say whether the JD is the start or the middle. I took it as the start, because the summary says Table 1 has only limits from JD 2423981 to 2426507. If it is the middle, 1924-31 becomes about 1921-1927.
  - After 1931 it is only seen at V = 12.9 (brightest about 11.4), and the next decline is 1933, so "normal for years after" is not shown. The 1979 and 1984 fades are in the one-camera era. mag B is modern (2011).
- **AM Her.** "Extended minimum" of 3-4 years around JD 2433000-2434000; those round numbers are used as the ends. It flickers between states all the time, and the return falls near or in the 1953-69 plate gap.
- **V1223 Sgr.** Many separate drops, not one fade. "1937 and 1951" comes from a search-result extract of arXiv:astro-ph/0402548; the 1988 paper says only "about ten years". Calendar ends are placeholders for those years.

## Depends on Harvard plates
- All SU Tau, AM Her and V1223 Sgr dates.
- ASASSN-24fw: the period, so also both dates, uses DASCH data.
- NSV 11154: Harvard (DASCH) to 1989, with Sonneberg plates in the later years.
None is an independent check of the plates' dates.

## Left out
- WISE J005128.08+645651.7 (arXiv:2608.21923): about 1 mag centred May 1949, about 3.5 yr if like 2015. Too faint: its two quoted DASCH points are 14.83 and 15.31.
- SU Tau 1891 (start unknown, length undetermined) and 1908 (no end found).
- KU Cyg 1899-1904: only about 0.5 mag.
- XX Cam 1939-40: about 94 days.
- V854 Cen: 7th magnitude, faint for most of 1890-1980.
- MV Sgr: minima only in a figure. LS Peg: low states last days to months. KR Aur, S193 paper: scans gave no text.
- V381 Sco (6545 d period): no eclipse dates found. V409 Tau, Gaia17bpp, ASASSN-21co: published fades are recent or too shallow. RW Aur 1937: about 30 days.
- T Tau: fast 2-3 mag swings before about 1917, no single fade. R Aqr 1928-34: 6th-magnitude Mira. V725 Tau 1945-49 and S Dor: no depth or dates that fit.
- S Aps, RS Tel, V CrA, U Aqr, Y Mus, RT Nor: no published list of early minima could be opened. Jurcsik 1996 (Acta Astron. 46, 325) and Harvard Annals/Circulars are the best next place to look.
- Schaefer 2024 (arXiv:2312.01843): its bright-enough stars are already used, except R CrB (too bright).

## Access
About 60 web calls. SIMBAD (Strasbourg) was refused by this session's network settings, so coordinates come from the papers and pages named in the CSV. SU Tau's is good to about 0.1 arcmin.
