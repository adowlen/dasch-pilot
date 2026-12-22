
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 158 vs the screen's recorded 158 (match: True).

- **bflags blend check**: of 158 survivors, BLEND 17, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 10; 17 survivors carry a blend-family bflag, including 2 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 68 points; LS rerun: period 226.9 d (shift 33.4% vs baseline 340.9 d), power 0.122, FAP 9.57e-01, folded amplitude 0.28 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=106, median 14.70; shallow: n=52, median 14.45; Spearman(mag, lim) = 0.51 (p = 1.3e-11); deep-only LS: period 342.5 d, FAP 2.62e-04, amplitude 1.77 mag on 106 points.
- **All-neighbors check (30 arcsec)**: N033110045545 at 25.2 arcsec (stdmag None); N033110045358 at 28.2 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 17 source(s) within 30 arcsec. Gaia DR3 2061513800205655808 at 0.1 arcsec, G 14.11, BP-RP 1.04, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513765845917696 at 4.1 arcsec, G 13.89, BP-RP 1.67, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513795904420864 at 5.0 arcsec, G 19.02, BP-RP 3.17, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513697122898816 at 5.5 arcsec, G 21.11, BP-RP 2.15, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

