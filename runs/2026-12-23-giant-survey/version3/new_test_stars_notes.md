# Known fading stars, dates fixed from the literature (24 Dec 2026)

No DASCH query was made, no DASCH light curve was opened, and nothing under /home/claude/giants was opened.

**Count.** 28 rows, 16 stars. 24 fades on 14 stars have published dates, a published depth of 1 mag or more and a length of 180 days or more. The other four rows are there for reference: R Lep 1950-61 (no depth), DY Cen 1906-08 (no depth), XX Oph 1921-22 (depth 0.5-1.2) and MV Lyr 1979-89 (ends after 1985).

**Plate gap.** Schaefer 2024 gives Harvard coverage as about 1889-1954 and 1969-1989. Four counted fades lie wholly in the gap: UV Cas 1954-56, V Hya 1959-63, R Lep 1959-60, XX Oph 1966-68. That leaves 20 fades on 12 stars that the plates can test. HZ Her 1949.5-57 is only partly covered.

## Rules for start and end
- Published months: middle of the month. Published decimal years: as printed.
- Bare years "Y1 to Y2": Y1.5 to Y2.5, each good to 0.5 yr. A single bare year is treated the same way.
- Schaefer 2024 gives the JD of the faintest point and a duration (time more than 1.5 mag below maximum). Start and end are the JD minus and plus half the duration. The true start can be anywhere from JD minus duration to JD, so the error is half the duration.
- Exception, VZ Sgr about 1910: centring would put the start in 1907, but the same paper lists 59 maximum-light points for 1907-08. The start is placed at 1909.6, midway between 1908.5 and the faintest point (1910.66); the end is 2595 d later.
- Kijbunchoo 2011 (V742 Lyr): JD taken as the start and the printed approximate length added. The column is headed only "JD", so "start" is my reading.
- V383 Sco: published mid-eclipse plus and minus half of 11% of 4900 d. The 11% is the authors' general figure, not a length measured for each eclipse.

Grades: A = both ends good to about half a year; B = year-level, or one end inferred or disputed; C = weak.

## Not independent of Harvard plates
- V742 Lyr dates come from published DASCH photometry (Kijbunchoo 2011).
- VZ Sgr and UX Ant come from Schaefer 2024, which mixes DASCH and by-eye Harvard magnitudes. The table does not say which was used for a given fade.
- HZ Her, V383 Sco and XX Oph 1921 come from older or by-eye Harvard work. DY Cen is by-eye Harvard work. RX Pup photometry is from Pickering 1914 and Yamamoto 1924; the paper does not name the plates.
- Independent of Harvard: PU Vul, TT Ari, SV Sge, UV Cas, V651 Mon (start also confirmed on Harvard plates), V Hya, R Lep, XX Oph 1950 and 1967, MV Lyr.

## Cautions
- "full text" in the read column means the page was fetched and read by the fetch tool's summary model. I did not see the printed tables. Schaefer Table 5 was pulled from two copies (arXiv and the journal): VZ Sgr and UX Ant agreed; V742 Lyr came out scrambled in the arXiv copy, so the journal copy was used. Check these rows by eye before publication.
- Fades reported in visual light may be deeper or shallower in blue. This matters most for V Hya, R Lep and XX Oph, where a companion or pulsation also changes the light.
- V Hya and R Lep pulsate by 1.5 mag or more, so compare like phases. Their B values are visual magnitude plus B-V. V Hya at visual 8.5 would be B 13.9, past the 13.5 limit.
- HZ Her swings between about 13 and 15 every 1.7 days when active. In a fade it stays at 14.3-14.8, so the average drop is less than the 1.3 mag drop at maximum.
- V651 Mon had 16-day eclipses on top of the fade and was not steadily faint. In January 1983 its maximum was B 13.0 and its minima B 15.3-16.0.
- PU Vul was near B 15-16 before its 1978-79 outburst. The bright state before the fade lasted only about a year.
- UX Ant's length (329 d) and depth are firm; the minimum date can be off if the true minimum was missed.
- PU Vul (B 9.0) is just brighter than the requested 9.5. TT Ari and V651 Mon have V only.
- RX Pup coordinates come from its ASAS name (good to about 0.1 arcmin). V383 Sco was converted from galactic coordinates; the paper prints no sign, and b = -6.0999 matches the BAA position. The other positions are from the ApJ 739 37 Table 1, Kijbunchoo 2011, Wikipedia, ASAS, arXiv:1910.02090 or the GSFC TT Ari page.

## Looked at and left out
- SU Tau, V CrA, RS Tel, S Aps, UW Cen, RT Nor, RZ Nor, WX CrA, GU Sgr, V348 Sgr, MV Sgr, V482 Cyg, DY Per: no source I could read gave both a date and a length before 1986.
- RY Sgr, R CrB: too bright. V854 Cen: too bright and its published history is a DASCH curve.
- W Men, HV 12842: too faint (B 14.1-14.25).
- AM Her 1980: the low state is only documented for 82 days. R For 1983 and W Aql 1968-82: no depth or end date found. S Dor 1964-65: no start or end. R CrA and CQ Tau: did not recover.
- V3795 Sgr and Z UMi: excluded as asked.
- Not readable from here: Manella 1980 (JAAVSO 9, 18), "SV Sagittae 1899-1979", from Harvard plates, and the ADS scans, including Jurcsik 1996. Manella would probably add earlier SV Sge fades.
