
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 330 vs the screen's recorded 330 (match: True).

- **bflags blend check**: of 330 survivors, BLEND 111, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 100; 111 survivors carry a blend-family bflag, including 4 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 184 points; LS rerun: period 191.6 d (shift 84.9% vs baseline 1269.3 d), power 0.094, FAP 1.42e-01, folded amplitude 0.51 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=112, median 14.69; shallow: n=218, median 13.97; Spearman(mag, lim) = 0.70 (p = 3.3e-49); deep-only LS: period 283.9 d, FAP 4.10e-03, amplitude 2.41 mag on 112 points.
- **All-neighbors check (30 arcsec)**: N03311001107 at 12.8 arcsec (stdmag 15.13); N033110044511 at 15.3 arcsec (stdmag None); N03311005543 at 20.7 arcsec (stdmag 18.01); N033110044496 at 29.8 arcsec (stdmag None).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 16 source(s) within 30 arcsec. Gaia DR3 2061518404410546560 at 0.1 arcsec, G 13.71, BP-RP 0.97, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518404411770752 at 10.5 arcsec, G 20.31, BP-RP 2.20, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518404410546304 at 12.9 arcsec, G 13.75, BP-RP 1.07, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061518404410548608 at 14.9 arcsec, G 19.62, BP-RP 3.21, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

