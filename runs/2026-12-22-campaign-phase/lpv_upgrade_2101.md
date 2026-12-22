
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 117 vs the screen's recorded 117 (match: True).

- **bflags blend check**: of 117 survivors, BLEND 8, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 11; 8 survivors carry a blend-family bflag, including 0 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 53 points; LS rerun: period 303.1 d (shift 118.7% vs baseline 138.6 d), power 0.286, FAP 6.14e-02, folded amplitude 0.56 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=70, median 14.73; shallow: n=47, median 13.86; Spearman(mag, lim) = 0.78 (p = 3.0e-25); deep-only LS: period 1100.6 d, FAP 9.73e-01, amplitude 0.31 mag on 70 points.
- **All-neighbors check (30 arcsec)**: no other refcat entry within 30 arcsec.
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 16 source(s) within 30 arcsec. Gaia DR3 2061510639109705728 at 0.0 arcsec, G 13.52, BP-RP 1.39, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061510639109709056 at 11.7 arcsec, G 20.36, BP-RP 2.07, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061510634806101760 at 17.3 arcsec, G 20.50, BP-RP 2.34, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061510639109707136 at 17.8 arcsec, G 17.57, BP-RP 2.57, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

