
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 117 vs the screen's recorded 117 (match: True).

- **bflags blend check**: of 117 survivors, BLEND 85, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 77; 85 survivors carry a blend-family bflag, including 3 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 46 points; LS rerun: period 646.7 d (shift 472.8% vs baseline 112.9 d), power 0.328, FAP 6.35e-02, folded amplitude 0.48 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=87, median 14.78; shallow: n=30, median 14.25; Spearman(mag, lim) = 0.75 (p = 2.7e-22); deep-only LS: period 112.9 d, FAP 4.07e-03, amplitude 2.49 mag on 87 points.
- **All-neighbors check (30 arcsec)**: N03311001106 at 12.8 arcsec (stdmag 15.03, BRIGHTER than target); N033110044511 at 15.2 arcsec (stdmag None); N03311005543 at 26.0 arcsec (stdmag 18.01); N033110044294 at 26.2 arcsec (stdmag None); N033110044199 at 28.9 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 16 source(s) within 30 arcsec. Gaia DR3 2061518404410546304 at 0.1 arcsec, G 13.75, BP-RP 1.07, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518404411770752 at 6.5 arcsec, G 20.31, BP-RP 2.20, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518400109375616 at 7.3 arcsec, G 19.96, BP-RP 2.14, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518404410548608 at 11.6 arcsec, G 19.62, BP-RP 3.21, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

