# Adjudication: N0331100528 (field cyg, local_id 242) - LPV new_lpv claim

**Ruling: KILLED on Davey's own data checks** (critique-stage.md outcome rule), 2026-12-22 campaign phase. The claim failed the pre-critique finalist gate the Dec 21 slice imposed on its own finalists, so no Helium critique was run: there was no surviving claim left to critique. The dossier, including the section-10 upgrade checks, stands as the record.

Claim as dossiered: new LPV, period 1233.9 d, folded amplitude 0.62 mag, FAP 1.25e-05 on 392 surviving detections.

## Findings

1. **BAD_PLATE_QUALITY sensitivity (finalist rule): SUBSTANTIATED against the claim.** Cutting AFLAGS bits 8/24 leaves 237 of 392 points; the rerun's best period is 107.7 d (a 91% shift), power 0.065, FAP 3.67e-01, folded amplitude 0.35 mag. The rule requires FAP < 0.01 at the claimed period within 5% with amplitude >= 0.5 mag: FAILED on every clause that applies.

2. **Depth censoring (OY Cyg rule): SUBSTANTIATED as a confound.** Measured magnitude tracks plate depth across the whole survivor set: Spearman(mag, limiting_mag_local) = 0.50; deep-plate median 14.09 vs shallow-plate median 13.88. At stdmag 14.31 the star sits at the plate threshold, so shallow plates register it only near maximum light - the exact mechanism that manufactured OY Cyg's fake brightening. Deep plates alone peak at 103.9 d (FAP 1.0e-4) against a claimed 1233.9 d; the quality-cut rerun is null (107.7 d, FAP 0.37). The long claimed period is an era/depth-mix artifact.

3. **bflags**: 139 of 392 survivors carry a blend-family bflag (BLEND 139, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0), including 1 of the 10 extreme points. Recorded; not the primary kill mechanism here.

4. **Identity is not the problem.** Gaia DR3 has the star at 0.2 arcsec (G 12.85); VSX still has no entry within 20 arcsec. The failure is plate photometry at threshold, not misidentification.

## Disposition

Closed. Not a candidate. If a future pass revisits this field, any new claim for this source must be built on deep plates only, pass the bit-8/24 sensitivity rule at its stated period, and carry a depth-censoring control.
