
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 148 vs the screen's recorded 148 (match: True).

- **bflags blend check**: of 148 survivors, BLEND 34, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 35; 34 survivors carry a blend-family bflag, including 1 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 71 points; LS rerun: period 90.5 d (shift 43.5% vs baseline 160.0 d), power 0.156, FAP 7.18e-01, folded amplitude 0.49 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=102, median 14.76; shallow: n=46, median 14.38; Spearman(mag, lim) = 0.71 (p = 8.1e-24); deep-only LS: period 130.2 d, FAP 2.80e-04, amplitude 1.49 mag on 102 points.
- **All-neighbors check (30 arcsec)**: N0333000108437 at 12.7 arcsec (stdmag None); N033300071261 at 23.0 arcsec (stdmag 18.21); N0333000108664 at 27.1 arcsec (stdmag None); N033300071641 at 27.5 arcsec (stdmag 18.7); N033300071259 at 29.8 arcsec (stdmag 18.11).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 23 source(s) within 30 arcsec. Gaia DR3 2061508852403251712 at 0.2 arcsec, G 13.72, BP-RP 1.06, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508852399726592 at 6.2 arcsec, G 20.54, BP-RP 1.77, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508646240829696 at 8.1 arcsec, G 19.62, BP-RP 2.33, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508852404620288 at 9.7 arcsec, G 20.99, BP-RP 1.73, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

