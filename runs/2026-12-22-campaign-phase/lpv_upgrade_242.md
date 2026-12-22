
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 392 vs the screen's recorded 392 (match: True).

- **bflags blend check**: of 392 survivors, BLEND 139, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 91; 139 survivors carry a blend-family bflag, including 1 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 237 points; LS rerun: period 107.7 d (shift 91.3% vs baseline 1233.9 d), power 0.065, FAP 3.67e-01, folded amplitude 0.35 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=134, median 14.09; shallow: n=258, median 13.88; Spearman(mag, lim) = 0.50 (p = 3.4e-26); deep-only LS: period 103.9 d, FAP 1.01e-04, amplitude 1.64 mag on 134 points.
- **All-neighbors check (30 arcsec)**: N0331100521 at 29.3 arcsec (stdmag 15.63).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 18 source(s) within 30 arcsec. Gaia DR3 2061513319169324160 at 0.2 arcsec, G 12.85, BP-RP 1.10, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513319165998464 at 7.6 arcsec, G 20.89, BP-RP 1.67, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513314860915456 at 9.7 arcsec, G 19.97, BP-RP 2.74, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513314868789632 at 15.1 arcsec, G 20.76, BP-RP 1.82, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

