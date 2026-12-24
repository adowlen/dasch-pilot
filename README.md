# Survey data (large files, kept off the main branch)

Measurement tables for the red giant survey: 1,626 **sealed** survey stars (`tables/G#####.csv.gz`), known stars (`CHK_`, `NEW_`) and the unopened test stars with neighbors (`T4_`), plus plate color terms.

**Don't open the G or T4 tables** until the steps in `HANDOVER.md` on the main branch say so.

To unpack: `sha256sum -c SHA256SUMS`, then `cat survey-data.tar.part-* | tar xf -`

The measurements come from DASCH (Harvard College Observatory) and stay under its terms: https://dasch.cfa.harvard.edu/citing/
