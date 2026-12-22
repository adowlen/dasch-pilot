
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 194 vs the screen's recorded 194 (match: True).

- **bflags blend check**: of 194 survivors, BLEND 62, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 52; 62 survivors carry a blend-family bflag, including 2 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 104 points; LS rerun: period 103.8 d (shift 20.9% vs baseline 131.2 d), power 0.155, FAP 8.74e-02, folded amplitude 0.79 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=110, median 14.50; shallow: n=84, median 14.15; Spearman(mag, lim) = 0.69 (p = 1.5e-28); deep-only LS: period 111.6 d, FAP 8.46e-04, amplitude 1.75 mag on 110 points.
- **All-neighbors check (30 arcsec)**: N0333000108330 at 14.4 arcsec (stdmag None); N0333000108437 at 22.0 arcsec (stdmag None); N0333000108139 at 23.8 arcsec (stdmag None); N03330001468 at 27.6 arcsec (stdmag 14.52, BRIGHTER than target).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 23 source(s) within 30 arcsec. Gaia DR3 2061508852403252352 at 0.1 arcsec, G 13.57, BP-RP 0.97, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508852399269120 at 4.7 arcsec, G 19.10, BP-RP 2.09, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508848102017920 at 6.0 arcsec, G 19.40, BP-RP 2.20, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2061508646241570816 at 6.5 arcsec, G 21.18, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

