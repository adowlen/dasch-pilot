
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 110 vs the screen's recorded 110 (match: True).

- **bflags blend check**: of 110 survivors, BLEND 22, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 18; 22 survivors carry a blend-family bflag, including 0 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 65 points; LS rerun: period 1067.3 d (shift 714.1% vs baseline 131.1 d), power 0.277, FAP 1.56e-02, folded amplitude 0.37 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=96, median 15.01; shallow: n=14, median 14.67; Spearman(mag, lim) = 0.59 (p = 1.1e-11); deep-only LS: period 131.4 d, FAP 1.16e-03, amplitude 0.73 mag on 96 points.
- **All-neighbors check (30 arcsec)**: no other refcat entry within 30 arcsec.
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 7 source(s) within 30 arcsec. Gaia DR3 2062272944261876608 at 0.1 arcsec, G 14.11, BP-RP 0.94, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272944255698432 at 3.2 arcsec, G 20.68, BP-RP 1.28, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272978615436672 at 11.3 arcsec, G 20.99, BP-RP 1.63, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272974322573312 at 14.6 arcsec, G 20.16, BP-RP 2.81, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

