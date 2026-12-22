# Adjudication: N03311007380 (field cyg, local_id 80) - LPV new_lpv claim

**Ruling: KILLED on Davey's own data checks** (critique-stage.md outcome rule), 2026-12-22 campaign phase. The claim failed the pre-critique finalist gate the Dec 21 slice imposed on its own finalists, so no Helium critique was run: there was no surviving claim left to critique. The dossier, including the section-10 upgrade checks, stands as the record.

Claim as dossiered: new LPV, period 176.9 d, folded amplitude 0.80 mag, FAP 2.40e-04 on 213 surviving detections.

## Findings

1. **BAD_PLATE_QUALITY sensitivity (finalist rule): SUBSTANTIATED against the claim.** Cutting AFLAGS bits 8/24 leaves 122 of 213 points; the rerun's best period is 311.7 d (a 76% shift), power 0.143, FAP 5.27e-02, folded amplitude 0.37 mag. The rule requires FAP < 0.01 at the claimed period within 5% with amplitude >= 0.5 mag: FAILED on every clause that applies.

2. **Depth censoring (OY Cyg rule): SUBSTANTIATED as a confound.** Measured magnitude tracks plate depth across the whole survivor set: Spearman(mag, limiting_mag_local) = 0.66; deep-plate median 14.61 vs shallow-plate median 14.31. At stdmag 14.71 the star sits at the plate threshold, so shallow plates register it only near maximum light - the exact mechanism that manufactured OY Cyg's fake brightening. Deep plates alone peak at 111.5 d (FAP 1.4e-4), not the claimed 176.9 d; the quality-cut rerun gives 311.7 d at FAP 0.053. No clean subset reproduces the claim.

3. **bflags**: 35 of 213 survivors carry a blend-family bflag (BLEND 35, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0), including 3 of the 10 extreme points. Recorded; not the primary kill mechanism here.

4. **Identity is not the problem.** Gaia DR3 has the star at 0.1 arcsec (G 13.53); VSX still has no entry within 20 arcsec. The failure is plate photometry at threshold, not misidentification.

## Disposition

Closed. Not a candidate. If a future pass revisits this field, any new claim for this source must be built on deep plates only, pass the bit-8/24 sensitivity rule at its stated period, and carry a depth-censoring control.
