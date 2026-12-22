
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 196 vs the screen's recorded 196 (match: True).

- **bflags blend check**: of 196 survivors, BLEND 147, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 147; 147 survivors carry a blend-family bflag, including 6 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 67 points; LS rerun: period 228.6 d (shift 26.5% vs baseline 311.2 d), power 0.268, FAP 1.18e-02, folded amplitude 0.37 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=113, median 14.17; shallow: n=83, median 13.66; Spearman(mag, lim) = 0.66 (p = 1.1e-25); deep-only LS: period 311.4 d, FAP 3.30e-05, amplitude 1.58 mag on 113 points.
- **All-neighbors check (30 arcsec)**: N0331100530 at 15.3 arcsec (stdmag 14.98); N0331100529 at 15.4 arcsec (stdmag 13.91, BRIGHTER than target); N033110044574 at 22.8 arcsec (stdmag None); N03311005906 at 24.3 arcsec (stdmag 17.46).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 18 source(s) within 30 arcsec. Gaia DR3 2061513284809577856 at 0.1 arcsec, G 12.53, BP-RP 1.49, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513284805712384 at 2.3 arcsec, G 17.20, BP-RP 1.58, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513284805711360 at 8.2 arcsec, G 19.87, BP-RP 2.14, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061513280508342400 at 9.5 arcsec, G 19.49, BP-RP 2.33, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

