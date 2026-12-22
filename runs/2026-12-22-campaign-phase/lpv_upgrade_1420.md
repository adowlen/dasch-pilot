
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 279 vs the screen's recorded 279 (match: True).

- **bflags blend check**: of 279 survivors, BLEND 116, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 101; 116 survivors carry a blend-family bflag, including 5 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 144 points; LS rerun: period 294.9 d (shift 76.1% vs baseline 1235.1 d), power 0.119, FAP 9.26e-02, folded amplitude 0.45 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=124, median 14.45; shallow: n=155, median 14.06; Spearman(mag, lim) = 0.69 (p = 1.5e-40); deep-only LS: period 107.9 d, FAP 5.34e-03, amplitude 1.23 mag on 124 points.
- **All-neighbors check (30 arcsec)**: N0331100417 at 26.3 arcsec (stdmag 14.95); N033110052351 at 27.3 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 13 source(s) within 30 arcsec. Gaia DR3 2062272463225558272 at 0.1 arcsec, G 13.59, BP-RP 0.92, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463215224064 at 0.9 arcsec, G 16.36, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463224035200 at 7.2 arcsec, G 20.93, BP-RP 1.78, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463219360128 at 12.4 arcsec, G 20.95, BP-RP 1.88, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

