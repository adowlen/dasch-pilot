# Indus Gaia XP spectrum (da-7, 2026-12-25)

Route: ESA's data server sync endpoint
(gea.esac.esa.int/data-server/data, RETRIEVAL_TYPE=XP_CONTINUOUS,
Gaia DR3, FITS) served the star's XP continuous representation
directly. This bypasses both the stuck ESA async TAP job from
round 1 and the down CDS/VizieR service; neither was needed.
File: data/xp_continuous_raw.fits (source 6509201371504803840,
55 BP + 55 RP coefficients). Calibrated to a sampled spectrum
(336 to 1020 nm, 2 nm steps) with GaiaXPy 3.0
(code/calibrate_xp.py, data/xp_sampled.csv).

## What the spectrum says (code/analyze_xp.py)

- Shape: flux peaks near 760 nm; the 360 to 380 nm level is 0.08
  of the 750 nm level. A cool star's energy distribution,
  consistent with Teff about 4000 K and the known extinction.
- TiO at 705 nm: depth +0.027, essentially absent. An M giant
  would show 0.2 to 0.5. The star is not an M type, which closes
  the Mira / dusty M giant reading for good and agrees with the
  ESPHS spectral type K and GSP-Spec Teff 4017 K.
- H-alpha: shallow absorption (+0.022), no emission. No
  chromospheric or mass loss emission signature at the Gaia
  epoch (the XP mean spectrum averages 2014 to 2017).
- Ca II triplet region: present at the level expected after XP
  smearing; the crude window estimator (+0.035) is method
  limited and not used quantitatively.
- The 516 and 563 nm windows show depressions of 0.12 and 0.07.
  At XP resolution in a metal poor K giant these are the ordinary
  Mg b / MgH blanketing; a carbon star's Swan bands would be far
  deeper and would reshape the whole blue and red. No carbon
  signature is claimed.

## Reading

The spectrum is an unremarkable metal poor late K giant, which is
precisely the SRd side's home ground (SRd variables are metal
poor F to K semiregulars, often halo objects) and it removes the
last spectral alternative: this is not a carbon star and not a
dusty M giant. For the dust branch, an oxygen rich K giant makes
ordinary silicate dust, so nothing exotic is required of the
chemistry either. The XP spectrum does not choose between the
disk and the extreme minimum; it tightens the stellar identity
both branches already assumed.
