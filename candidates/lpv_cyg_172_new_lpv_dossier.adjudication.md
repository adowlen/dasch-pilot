# Adjudication: N03311001106 (field cyg, local_id 172) - LPV new_lpv claim

**Ruling: KILLED on Davey's own data checks** (critique-stage.md outcome rule), 2026-12-22 campaign phase. The claim failed the pre-critique finalist gate the Dec 21 slice imposed on its own finalists, so no Helium critique was run: there was no surviving claim left to critique. The dossier, including the section-10 upgrade checks, stands as the record.

Claim as dossiered: new LPV, period 1269.3 d, folded amplitude 1.25 mag, FAP 1.51e-07 on 330 surviving detections.

## Findings

1. **BAD_PLATE_QUALITY sensitivity (finalist rule): SUBSTANTIATED against the claim.** Cutting AFLAGS bits 8/24 leaves 184 of 330 points; the rerun's best period is 191.6 d (a 85% shift), power 0.094, FAP 1.42e-01, folded amplitude 0.51 mag. The rule requires FAP < 0.01 at the claimed period within 5% with amplitude >= 0.5 mag: FAILED on every clause that applies.

2. **Depth censoring (OY Cyg rule): SUBSTANTIATED as a confound.** Measured magnitude tracks plate depth across the whole survivor set: Spearman(mag, limiting_mag_local) = 0.70; deep-plate median 14.69 vs shallow-plate median 13.97. At stdmag 15.03 the star sits at the plate threshold, so shallow plates register it only near maximum light - the exact mechanism that manufactured OY Cyg's fake brightening. Deep plates alone peak at 283.9 d (FAP 4.1e-3) - the same ~285 d peak the series-demeaned curve preferred on Dec 21 - and not at the claimed 1269.3 d. The claim as stated is dead in every clean subset; the 284 d deep-only peak is a different, weaker claim and is recorded as a watch note in the campaign queue, not carried as a candidate.

3. **bflags**: 111 of 330 survivors carry a blend-family bflag (BLEND 111, CORRECTED_FOR_BLEND 0, DEBLEND_OVERFLOW 0), including 4 of the 10 extreme points. Recorded; not the primary kill mechanism here.

4. **Identity is not the problem.** Gaia DR3 has the star at 0.1 arcsec (G 13.71); VSX still has no entry within 20 arcsec. The failure is plate photometry at threshold, not misidentification.

## Disposition

Closed. Not a candidate. If a future pass revisits this field, any new claim for this source must be built on deep plates only, pass the bit-8/24 sensitivity rule at its stated period, and carry a depth-censoring control.
