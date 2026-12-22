
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 161 vs the screen's recorded 161 (match: True).

- **bflags blend check**: of 161 survivors, BLEND 51, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 39; 51 survivors carry a blend-family bflag, including 3 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 85 points; LS rerun: period 1191.0 d (shift 627.0% vs baseline 163.8 d), power 0.215, FAP 1.99e-02, folded amplitude 0.98 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=116, median 14.69; shallow: n=45, median 14.41; Spearman(mag, lim) = 0.58 (p = 7.2e-16); deep-only LS: period 131.2 d, FAP 1.46e-04, amplitude 1.46 mag on 116 points.
- **All-neighbors check (30 arcsec)**: N033110015418 at 18.4 arcsec (stdmag 18.72); N033110052351 at 20.4 arcsec (stdmag None); N033110052764 at 24.7 arcsec (stdmag None); N033110015017 at 26.3 arcsec (stdmag 14.75, BRIGHTER than target).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 13 source(s) within 30 arcsec. Gaia DR3 2062272458920582016 at 0.1 arcsec, G 13.70, BP-RP 0.99, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463215240704 at 2.6 arcsec, G 19.32, BP-RP 1.33, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463225562752 at 18.1 arcsec, G 20.29, BP-RP 2.06, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062272463225561984 at 18.4 arcsec, G 16.15, BP-RP 2.09, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

