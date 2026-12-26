# Indus tiebreakers (da-6, 2026-12-25)

Both steps Alex approved on 2026-12-25, run the same evening.
Characterization note: the label was softened the same day at
Alex's delegation (see dossier): "possible dust-obscuration event
(wide-orbit circumbinary disk favored over single-star ejection)
vs. extreme halo-SRd blue-band minimum; unconfirmed."

## Step 1: AllWISE Atlas cutout check

Question: is the W3/W4 excess centered on the star and point-like,
or offset, extended, or a blend?

Catalog first (code/fetch_neighbors.py,
data/allwise_neighbors_90arcsec.csv): 30 other AllWISE sources
within 90 arcsec, but the nearest is 24.9 arcsec away and 2.45 mag
fainter than the star in W4 (about a tenth of its flux), with a
W3 signal to noise of only 2.2. Everything else is 33 arcsec or
more away and fainter. No catalogued neighbor can fake or shift
the excess; the W4 beam is about 12 arcsec wide and profile
fitting deblends at 25 arcsec routinely. The star's own flags are
clean (ext_flg 0, cc_flags 0000).

Images (code/fetch_cutouts.py, SkyView-served WISE Atlas
cutouts; code/analyze_cutouts.py): flux weighted centroids of the
star in each band, against its catalog position.

- W1: offset 0.63 arcsec; measured FWHM 6.2 vs PSF 6.1 arcsec.
  The method lands on a clean point source where one is expected.
- W3: offset 0.72 arcsec. Measured width 9.7 vs PSF 6.5 arcsec.
- W4: offset 0.12 arcsec. Measured width 14.4 vs PSF 12.0 arcsec.

Verdict: the excess is centered on the star to better than an
arcsecond in both excess bands. The blend and offset routes are
closed; the warm excess is the star's own. The widths read broader
than the PSF at W3 and W4, but the W3 stamp is background
dominated (background 391 vs peak 216 in the same units), so the
width is reported as inconclusive, not as extension: at 4.26 kpc
an arcsecond is 4,260 AU, and the 15 to 40 AU warm dust of the
earlier analysis would be unresolved regardless. Nothing here
changes the round 1 conclusion; it removes the last cheap way the
excess could have belonged to something else.

## Step 2: 1905 plate series zero point check

Question: could the 1905 fade be a zero point shift in the plate
series that happened to cover 1905? Method: the image check's own
measurements (runs/2026-12-24-indus-image-check/measurements.csv,
2,404 plate measurements of Indus and 26 comparison stars, each
expressed as offset from that star's own normal level), grouped by
plate series and era (code/analyze_zero_point.py).

Controls in the fade window, median offset by series:
- series a: -0.061 mag (n=156)
- series am: +0.071 mag (n=199; the same series reads +0.060
  after the window and is noisier in every era)
- series b: +0.029 mag (n=332)

Indus in the fade window, same plates, same estimator:
- series a: +1.849 mag (n=7)
- series am: +0.296 mag (n=5)
- series b: +0.576 mag (n=14)

Before and after the window Indus sits at its normal level in
every series, and deep control excursions are rare in all eras
(2 of 687 fade window control measurements exceed +1.0 mag, none
exceeds 1.5; before era maximum 0.78 in 667).

Verdict: a series zero point shift is excluded at the level that
matters. On series a, where Indus reads 1.85 mag faint, the
comparison stars on the same plates read 0.06 mag bright. The
fade is in the star, not in the plates. (The depth difference
between series here is the known camera difference from the image
check; this check's medians are a comparative estimator, not a
replacement for the image check's headline depths.)

## Where this leaves the candidate

Both cheap artifact routes against the two load bearing facts are
now closed: the modern excess belongs to the star, and the 1905
fade happened in the star. What remains open is the
interpretation, which is exactly where the softened label puts
it: a possible dust obscuration event, disk favored over single
star ejection, against an extreme halo SRd minimum, unconfirmed.
The next evidence that could move it is the Gaia XP spectrum
(spectral type and carbon versus oxygen chemistry), which waits
on an access route while CDS is down.
