# Adjudication: N033300071466 (field cyg, local_id 1714) - LPV new_lpv claim

**Ruling: KILLED on Davey's own data checks** (critique-stage.md outcome rule), 2026-12-22 campaign phase. The claim failed the pre-critique finalist gate the Dec 21 slice imposed on its own finalists, so no Helium critique was run: there was no surviving claim left to critique. The dossier, including the section-10 upgrade checks, stands as the record.

Claim as dossiered: new LPV, period 91.1 d, folded amplitude 2.32 mag, FAP 1.14e-04 on 81 surviving detections.

## Findings

1. **BAD_PLATE_QUALITY sensitivity (finalist rule): SUBSTANTIATED against the claim.** Cutting AFLAGS bits 8/24 leaves 29 of 81 points, too few for an LS rerun at all. The rule requires the signal to persist: FAILED.

2. **Depth censoring (OY Cyg rule): SUBSTANTIATED as a confound.** Measured magnitude tracks plate depth across the whole survivor set: Spearman(mag, limiting_mag_local) = 0.87; deep-plate median 14.84 vs shallow-plate median 13.50. At stdmag 15.47 the star sits at the plate threshold, so shallow plates register it only near maximum light - the exact mechanism that manufactured OY Cyg's fake brightening. On deep plates alone there is no periodicity at all (best period 115.6 d, FAP 0.92). The BAD_PLATE_QUALITY cut leaves only 29 of 81 points, too few for a rerun. The Dec 21 period-changer kill of this source (adjudicated, substantiated) stands independently; the new-LPV claim dies with it.

3. **bflags**: 7 of 81 survivors carry a blend-family bflag (BLEND 7, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0), including 1 of the 10 extreme points. Recorded; not the primary kill mechanism here.

4. **Identity is not the problem.** Gaia DR3 has the star at 0.1 arcsec (G 12.91); VSX still has no entry within 20 arcsec. The failure is plate photometry at threshold, not misidentification.

## Disposition

Closed. Not a candidate. If a future pass revisits this field, any new claim for this source must be built on deep plates only, pass the bit-8/24 sensitivity rule at its stated period, and carry a depth-censoring control.
