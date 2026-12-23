# Dimming-event dossier: T592410861 (field lep, src_index 265)

Program A dimming batch 5, 2026-12-22. Detector v1 and v2 both
return one event for this source - the only event in the batch.
This dossier records the event and the array-level evidence that
kills it. Nothing here is a discovery claim.

## Identity

- APASS refcat source T592410861, RA 82.044593, Dec -20.397071
  (field lep center 82.0, -20.0; galactic b = -27.0 deg).
- APASS stdmag 11.11, color 1.98 - a very red source, at the edge of
  the project's red-source caution class (color >= ~2).
- Gaia DR3 (ESAC TAP, 10 arcsec cone): one source 0.12 arcsec away,
  G = 8.18, BP-RP = 2.01, PM 5.0 mas/yr. Not present in
  gaiadr3.vari_summary (0 rows); VSX novelty UNVERIFIED (the VSX web
  route is Cloudflare-blocked from this environment, per the
  documented cross-match limits).

## The event as returned

- Span 1967.5-1975.5; best window 1967.5-1972.5 (5.0 yr).
- Depth 1.087 mag: in-window median 11.67 vs out-of-window median
  10.58. Significance 10.1 sigma; 8 in-window points; cover fraction
  0.6; frac_faint 0.88; completed (returns to baseline after).
- Series depths: dsr 1.159, dsy 0.878. The two-series corroboration
  is dsr + dsy only.

## The light curve by era and series (saved survivor array)

- 1889-1950 (1,092 non-meteor survivors): median 10.58, carried by
  series ac/am/rb/mf and others. No dsr or dsy plates.
- 1950-1967 (36 points): median 10.59.
- Event window 1967.5-1975.5 (8 points): ALL points are dsr (5) or
  dsy (2) except one - a dsb plate at 1971.97 reading **10.58, the
  normal level, in the middle of the claimed dimming**. The dsr/dsy
  points read 11.40-11.90.
- 1975-1990 (54 points): median 10.61, dsb-dominated.

## The decisive control: 1982-1984

A decade after the "event", dsb and dsr plates cover the star on the
same nights. dsb reads 10.36-10.95 throughout; dsr reads 11.56-11.73
on 1982.08, 1983.03, 1983.11, 1983.85, 1983.99, 1984.10. The dsr
series measures this star ~1.1 mag fainter than dsb whenever it
observes it - a series x color term on a very red star, not an
episode in the star's life. (Field-wide, the dsr-dsb offset is not
generic: across 55 lep sources with >= 4 points on both series the
median offset is -0.01 mag; the other two red sources, color
1.58-1.60, sit at -0.3. The offset grows steeply with color and
reaches +1.10 only for this reddest source, color 1.98.)

## Why the detector fired

The event window is exactly the interval in which dsr/dsy are the
only series covering the star (plus the one normal dsb point, which
the median-based detector absorbs: frac_faint 0.88 of 8). The
>= 2-series corroboration rule was satisfied by two series that
share the offset family, and no baseline-consistent series covers
the window except the single dsb point that contradicts the event.
