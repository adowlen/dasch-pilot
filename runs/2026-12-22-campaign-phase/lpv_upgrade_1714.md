
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 81 vs the screen's recorded 81 (match: True).

- **bflags blend check**: of 81 survivors, BLEND 7, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 3; 7 survivors carry a blend-family bflag, including 1 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: only 29 points survive the extra cut; no LS rerun possible. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=42, median 14.84; shallow: n=39, median 13.50; Spearman(mag, lim) = 0.87 (p = 4.1e-26); deep-only LS: period 115.6 d, FAP 9.22e-01, amplitude 0.65 mag on 42 points.
- **All-neighbors check (30 arcsec)**: no other refcat entry within 30 arcsec.
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 13 source(s) within 30 arcsec. Gaia DR3 2061511017066857856 at 0.1 arcsec, G 12.91, BP-RP 2.03, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061510982703739648 at 10.8 arcsec, G 21.17, BP-RP 2.49, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061511012765512064 at 13.6 arcsec, G 20.33, BP-RP 2.41, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061510978404450816 at 15.3 arcsec, G 19.33, BP-RP 2.38, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

