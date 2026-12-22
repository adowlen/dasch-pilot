
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 178 vs the screen's recorded 178 (match: True).

- **bflags blend check**: of 178 survivors, BLEND 20, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 3; 20 survivors carry a blend-family bflag, including 2 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 97 points; LS rerun: period 232.2 d (shift 77.4% vs baseline 130.9 d), power 0.094, FAP 9.86e-01, folded amplitude 0.24 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=107, median 14.70; shallow: n=71, median 14.42; Spearman(mag, lim) = 0.60 (p = 4.7e-19); deep-only LS: period 130.9 d, FAP 1.91e-05, amplitude 2.18 mag on 107 points.
- **All-neighbors check (30 arcsec)**: N03311006273 at 16.1 arcsec (stdmag 18.23); N03311006213 at 22.6 arcsec (stdmag 18.4).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 20 source(s) within 30 arcsec. Gaia DR3 2062264079449586432 at 0.1 arcsec, G 13.75, BP-RP 0.89, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264079449586560 at 2.8 arcsec, G 15.92, BP-RP 1.70, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264079441977344 at 3.7 arcsec, G 20.31, BP-RP 1.25, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264079441975936 at 5.8 arcsec, G 19.92, BP-RP 2.35, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

