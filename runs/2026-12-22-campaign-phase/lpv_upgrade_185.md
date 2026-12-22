
## 10. Campaign upgrade checks (2026-12-22, coordinated campaign phase)

Checks added after the Dec 21 slice, per its limitations section and the Dec 22 adjudications (OY Cyg depth rule, src_033 all-neighbors rule, finalist BAD_PLATE_QUALITY rule, bflags blend read). Computed from the cached session light curve; survivor count recomputed with the screen's exact cut order: 315 vs the screen's recorded 315 (match: True).

- **bflags blend check**: of 315 survivors, BLEND 99, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0, NEIGHBORS 91; 99 survivors carry a blend-family bflag, including 3 of the 10 extreme points in section 5.
- **BAD_PLATE_QUALITY + LARGE_DRAD sensitivity**: cutting AFLAGS bits 8/24 leaves 167 points; LS rerun: period 244.5 d (shift 43.6% vs baseline 433.5 d), power 0.125, FAP 1.83e-02, folded amplitude 0.74 mag. Signal persists under the finalist rule: False.
- **Depth split (red-source rule)**: deep plates (limiting_mag_local >= 15.5): n=105, median 14.58; shallow: n=210, median 13.75; Spearman(mag, lim) = 0.78 (p = 2.0e-66); deep-only LS: period 622.8 d, FAP 4.57e-03, amplitude 1.43 mag on 105 points.
- **All-neighbors check (30 arcsec)**: N0331100489 at 15.2 arcsec (stdmag 14.49); N03311009139 at 15.3 arcsec (stdmag 16.65); N033110047054 at 16.9 arcsec (stdmag None); N033110047325 at 19.9 arcsec (stdmag None); N033110047324 at 22.0 arcsec (stdmag None); N03311009140 at 26.5 arcsec (stdmag 16.8); N03311008846 at 29.2 arcsec (stdmag 18.17).
- **Gaia DR3 cross-match (ESAC TAP, 30 arcsec)**: 27 source(s) within 30 arcsec. Gaia DR3 2062264663568327680 at 0.4 arcsec, G 13.93, BP-RP 1.03, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264663554475648 at 1.4 arcsec, G 17.25, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264663558736000 at 12.5 arcsec, G 18.78, BP-RP 3.07, phot_variable_flag=NOT_AVAILABLE; Gaia DR3 2062264663565280256 at 13.2 arcsec, G 20.26, BP-RP n/a, phot_variable_flag=NOT_AVAILABLE.
- **VSX re-check**: VSX (vsx.aavso.org query.votable): no entry within 20 arcsec.

