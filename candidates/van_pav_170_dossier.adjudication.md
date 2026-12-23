# Adjudication: S3130330135 (field pav) - vanished flag

Date: 2026-12-23. Dossier: `van_pav_170_dossier.md`. Batch 14 (check-tier).

## Ruling: **KILLED by the pair-light test**

What is established:
- Screen follow-up passed: lambda = 20.99 expected late detections,
  PM displacement 0.6 arcsec, field cliff 1.0%, cut 6 clean. Dossier built.
- Cutout gate round 1: INCONCLUSIVE (plate classes absent / present /
  absent, control ambiguous).
- Pair-light test (code/pair_light_batch14.py,
  runs/2026-12-23-pair-light-batch14): neighbor at 22.6 arcsec,
  stdmag 13.06; pair predicted 12.35, neighbor alone 13.39 (48 plates).
  The merged image reads 12.66 on 382 plates before the 1949.4 cutoff
  and 12.69 on 101 plates after - unchanged. Camera am agrees
  individually (12.67 before, 12.70 after). If the star had vanished,
  the merged light would have dropped ~0.7 mag to the neighbor-alone
  level; it did not move.

The star's light is still in the merged image after its claimed
vanishing. The flag is an extraction artifact. No Helium critique was
needed. It is NOT a discovery and must not be described as one.
