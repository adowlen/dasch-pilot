
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 135 vs the screen's recorded 135 (match: True).

- **bflags blend check**: of 135 survivors, BLEND 14, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 15; 14 survivors carry a blend-family bflag, including 4 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 68 points; LS rerun: period 219.7 d (shift 24.4% vs baseline 176.7 d), power 0.199, FAP 2.60e-01, folded amplitude 0.52 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=122, median 15.05; shallow: n=13, median 14.44; Spearman(mag, lim) = 0.75 (p = 2.6e-25); deep-only LS: period 130.9 d, FAP 1.81e-05, amplitude 2.25 mag on 122 points.
- **All-neighbors check (30 arcsec)**: no other refcat entry within 30 arcsec.
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 9 source(s) within 30 arcsec. Gaia DR3 2061506859538422784 at 0.0 arcsec, G 13.69, BP-RP 1.24, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061506855233273088 at 17.9 arcsec, G 18.29, BP-RP 2.21, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061506855237059328 at 18.0 arcsec, G 21.01, BP-RP 1.29, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061506889595542400 at 18.3 arcsec, G 19.33, BP-RP 2.92, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

