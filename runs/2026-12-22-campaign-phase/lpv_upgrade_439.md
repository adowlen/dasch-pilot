
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 139 vs the screen's recorded 139 (match: True).

- **bflags blend check**: of 139 survivors, BLEND 96, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 100; 96 survivors carry a blend-family bflag, including 7 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 50 points; LS rerun: period 96.1 d (shift 11.5% vs baseline 86.2 d), power 0.227, FAP 5.72e-01, folded amplitude 0.73 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=85, median 14.29; shallow: n=54, median 13.79; Spearman(mag, lim) = 0.62 (p = 3.7e-16); deep-only LS: period 91.1 d, FAP 8.05e-03, amplitude 2.03 mag on 85 points.
- **All-neighbors check (30 arcsec)**: N033110043011 at 10.0 arcsec (stdmag None); N03311001124 at 14.4 arcsec (stdmag 13.6, BRIGHTER than target).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 21 source(s) within 30 arcsec. Gaia DR3 2061511979139473536 at 0.1 arcsec, G 13.41, BP-RP 0.76, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061511979135535232 at 5.2 arcsec, G 19.26, BP-RP 2.14, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061511974830932352 at 9.8 arcsec, G 18.41, BP-RP 3.54, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061511979136067840 at 9.9 arcsec, G n/a, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

