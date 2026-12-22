# Adjudication: N0331100486 (field cyg, local_id 185) - LPV new_lpv claim

**Ruling: KILLED on Davey's own data checks** (critique-stage.md outcome rule), 2026-12-22 campaign phase. The claim failed the pre-critique finalist gate the Dec 21 slice imposed on its own finalists, so no Helium critique was run: there was no surviving claim left to critique. The dossier, including the section-10 upgrade checks, stands as the record.

Claim as dossiered: new LPV, period 433.5 d, folded amplitude 0.71 mag, FAP 1.84e-10 on 315 surviving detections.

## Findings

1. **BAD_PLATE_QUALITY sensitivity (finalist rule): SUBSTANTIATED against the claim.** Cutting AFLAGS bits 8/24 leaves 167 of 315 points; the rerun's best period is 244.5 d (a 44% shift), power 0.125, FAP 1.83e-02, folded amplitude 0.74 mag. The rule requires FAP < 0.01 at the claimed period within 5% with amplitude >= 0.5 mag: FAILED on every clause that applies.

2. **Depth censoring (OY Cyg rule): SUBSTANTIATED as a confound.** Measured magnitude tracks plate depth across the whole survivor set: Spearman(mag, limiting_mag_local) = 0.78; deep-plate median 14.58 vs shallow-plate median 13.75. At stdmag 14.49 the star sits at the plate threshold, so shallow plates register it only near maximum light - the exact mechanism that manufactured OY Cyg's fake brightening. Deep plates alone peak at 622.8 d (FAP 4.6e-3) against a claimed 433.5 d, despite the strongest formal FAP of the 18 on the full sample (1.8e-10). Formal significance on the raw population was depth-censoring structure, not a period.

3. **bflags**: 99 of 315 survivors carry a blend-family bflag (BLEND 99, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0), including 3 of the 10 extreme points. Recorded; not the primary kill mechanism here.

4. **Identity is not the problem.** Gaia DR3 has the star at 0.4 arcsec (G 13.93); VSX still has no entry within 20 arcsec. The failure is plate photometry at threshold, not misidentification.

## Disposition

Closed. Not a candidate. If a future pass revisits this field, any new claim for this source must be built on deep plates only, pass the bit-8/24 sensitivity rule at its stated period, and carry a depth-censoring control.
