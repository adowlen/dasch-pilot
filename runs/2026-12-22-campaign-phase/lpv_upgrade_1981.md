
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 166 vs the screen's recorded 166 (match: True).

- **bflags blend check**: of 166 survivors, BLEND 24, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 11; 24 survivors carry a blend-family bflag, including 0 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 87 points; LS rerun: period 81.9 d (shift 41.0% vs baseline 138.6 d), power 0.196, FAP 5.49e-02, folded amplitude 0.73 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=110, median 14.78; shallow: n=56, median 14.54; Spearman(mag, lim) = 0.63 (p = 5.1e-20); deep-only LS: period 152.6 d, FAP 1.18e-04, amplitude 1.55 mag on 110 points.
- **All-neighbors check (30 arcsec)**: N0333000106715 at 19.8 arcsec (stdmag None); N0333000106602 at 24.5 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 17 source(s) within 30 arcsec. Gaia DR3 2061509848835710976 at 0.2 arcsec, G 13.95, BP-RP 1.07, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061509848831801728 at 1.0 arcsec, G 15.19, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061509917551282688 at 5.2 arcsec, G 20.62, BP-RP 1.80, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061509913250040704 at 13.4 arcsec, G 18.25, BP-RP 2.60, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

