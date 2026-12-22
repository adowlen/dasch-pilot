# Adjudication: N03311001122 (field cyg, local_id 439) - LPV new_lpv claim

**Ruling: KILLED on Davey's own data checks** (critique-stage.md outcome rule), 2026-12-22 campaign phase. The claim failed the pre-critique finalist gate the Dec 21 slice imposed on its own finalists, so no Helium critique was run: there was no surviving claim left to critique. The dossier, including the section-10 upgrade checks, stands as the record.

Claim as dossiered: new LPV, period 86.2 d, folded amplitude 0.87 mag, FAP 5.65e-03 on 139 surviving detections.

## Findings

1. **BAD_PLATE_QUALITY sensitivity (finalist rule): SUBSTANTIATED against the claim.** Cutting AFLAGS bits 8/24 leaves 50 of 139 points; the rerun's best period is 96.1 d (a 12% shift), power 0.227, FAP 5.72e-01, folded amplitude 0.73 mag. The rule requires FAP < 0.01 at the claimed period within 5% with amplitude >= 0.5 mag: FAILED on every clause that applies.

2. **Depth censoring (OY Cyg rule): SUBSTANTIATED as a confound.** Measured magnitude tracks plate depth across the whole survivor set: Spearman(mag, limiting_mag_local) = 0.62; deep-plate median 14.29 vs shallow-plate median 13.79. At stdmag 14.46 the star sits at the plate threshold, so shallow plates register it only near maximum light - the exact mechanism that manufactured OY Cyg's fake brightening. Deep plates alone peak at 91.1 d (FAP 8.0e-3), 5.7% from the claimed 86.2 d and outside the finalist rule's 5% tolerance, while the quality-cut rerun is null (96.1 d, FAP 0.57, 50 points). The claim does not survive either clean subset at its stated period.

3. **bflags**: 96 of 139 survivors carry a blend-family bflag (BLEND 96, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0), including 7 of the 10 extreme points. Recorded; not the primary kill mechanism here.

4. **Identity is not the problem.** Gaia DR3 has the star at 0.1 arcsec (G 13.41); VSX still has no entry within 20 arcsec. The failure is plate photometry at threshold, not misidentification.

## Disposition

Closed. Not a candidate. If a future pass revisits this field, any new claim for this source must be built on deep plates only, pass the bit-8/24 sensitivity rule at its stated period, and carry a depth-censoring control.
