# Adjudication: N033300071482 (field cyg, local_id 985) - LPV new_lpv claim

**Ruling: KILLED on Davey's own data checks** (critique-stage.md outcome rule), 2026-12-22 campaign phase. The claim failed the pre-critique finalist gate the Dec 21 slice imposed on its own finalists, so no Helium critique was run: there was no surviving claim left to critique. The dossier, including the section-10 upgrade checks, stands as the record.

Claim as dossiered: new LPV, period 160.0 d, folded amplitude 0.79 mag, FAP 1.28e-03 on 148 surviving detections.

## Findings

1. **BAD_PLATE_QUALITY sensitivity (finalist rule): SUBSTANTIATED against the claim.** Cutting AFLAGS bits 8/24 leaves 71 of 148 points; the rerun's best period is 90.5 d (a 43% shift), power 0.156, FAP 7.18e-01, folded amplitude 0.49 mag. The rule requires FAP < 0.01 at the claimed period within 5% with amplitude >= 0.5 mag: FAILED on every clause that applies.

2. **Depth censoring (OY Cyg rule): SUBSTANTIATED as a confound.** Measured magnitude tracks plate depth across the whole survivor set: Spearman(mag, limiting_mag_local) = 0.71; deep-plate median 14.76 vs shallow-plate median 14.38. At stdmag 15.08 the star sits at the plate threshold, so shallow plates register it only near maximum light - the exact mechanism that manufactured OY Cyg's fake brightening. Deep plates alone peak at 130.2 d (FAP 2.8e-4) - the window-cluster value, not the claimed 160.0 d; the quality-cut rerun is null (90.5 d, FAP 0.72).

3. **bflags**: 34 of 148 survivors carry a blend-family bflag (BLEND 34, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0), including 1 of the 10 extreme points. Recorded; not the primary kill mechanism here.

4. **Identity is not the problem.** Gaia DR3 has the star at 0.2 arcsec (G 13.72); VSX still has no entry within 20 arcsec. The failure is plate photometry at threshold, not misidentification.

## Disposition

Closed. Not a candidate. If a future pass revisits this field, any new claim for this source must be built on deep plates only, pass the bit-8/24 sensitivity rule at its stated period, and carry a depth-censoring control.
