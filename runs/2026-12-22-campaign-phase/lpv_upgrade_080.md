
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 213 vs the screen's recorded 213 (match: True).

- **bflags blend check**: of 213 survivors, BLEND 35, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 8; 35 survivors carry a blend-family bflag, including 3 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 122 points; LS rerun: period 311.7 d (shift 76.2% vs baseline 176.9 d), power 0.143, FAP 5.27e-02, folded amplitude 0.37 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=126, median 14.61; shallow: n=87, median 14.31; Spearman(mag, lim) = 0.66 (p = 7.9e-28); deep-only LS: period 111.5 d, FAP 1.38e-04, amplitude 1.13 mag on 126 points.
- **All-neighbors check (30 arcsec)**: N033110045570 at 14.5 arcsec (stdmag None); N03311007478 at 21.9 arcsec (stdmag 16.45); N033110045546 at 26.3 arcsec (stdmag None); N033110045334 at 29.5 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 21 source(s) within 30 arcsec. Gaia DR3 2062264354327247872 at 0.1 arcsec, G 13.53, BP-RP 0.99, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264388682582912 at 7.9 arcsec, G 21.01, BP-RP 1.98, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264350026527104 at 9.6 arcsec, G 19.38, BP-RP 2.54, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264384382457344 at 10.7 arcsec, G 17.63, BP-RP 1.87, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

