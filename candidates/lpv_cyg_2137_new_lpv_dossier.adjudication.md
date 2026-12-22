# Adjudication: N03330001153 (field cyg, local_id 2137) - LPV new_lpv claim

**Ruling: KILLED on Davey's own data checks** (critique-stage.md outcome rule), 2026-12-22 campaign phase. The claim failed the pre-critique finalist gate the Dec 21 slice imposed on its own finalists, so no Helium critique was run: there was no surviving claim left to critique. The dossier, including the section-10 upgrade checks, stands as the record.

Claim as dossiered: new LPV, period 176.7 d, folded amplitude 1.15 mag, FAP 1.23e-04 on 135 surviving detections.

## Findings

1. **BAD_PLATE_QUALITY sensitivity (finalist rule): SUBSTANTIATED against the claim.** Cutting AFLAGS bits 8/24 leaves 68 of 135 points; the rerun's best period is 219.7 d (a 24% shift), power 0.199, FAP 2.60e-01, folded amplitude 0.52 mag. The rule requires FAP < 0.01 at the claimed period within 5% with amplitude >= 0.5 mag: FAILED on every clause that applies.

2. **Depth censoring (OY Cyg rule): SUBSTANTIATED as a confound.** Measured magnitude tracks plate depth across the whole survivor set: Spearman(mag, limiting_mag_local) = 0.75; deep-plate median 15.05 vs shallow-plate median 14.44. At stdmag 15.45 the star sits at the plate threshold, so shallow plates register it only near maximum light - the exact mechanism that manufactured OY Cyg's fake brightening. Deep plates alone peak at 130.9 d (FAP 1.8e-5) - the window-cluster value, not the claimed 176.7 d. The Dec 21 period-changer kill of this source (adjudicated, substantiated) stands independently; the new-LPV claim dies with it.

3. **bflags**: 14 of 135 survivors carry a blend-family bflag (BLEND 14, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0), including 4 of the 10 extreme points. Recorded; not the primary kill mechanism here.

4. **Identity is not the problem.** Gaia DR3 has the star at 0.0 arcsec (G 13.69); VSX still has no entry within 20 arcsec. The failure is plate photometry at threshold, not misidentification.

## Disposition

Closed. Not a candidate. If a future pass revisits this field, any new claim for this source must be built on deep plates only, pass the bit-8/24 sensitivity rule at its stated period, and carry a depth-censoring control.
