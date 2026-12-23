# Adjudication: S31303308 (field pav) - vanished flag

Date: 2026-12-23. Dossier: `van_pav_233_dossier.md`. Batch 14 (check-tier).

## Ruling: **KILLED by the pair-light test**

What is established:
- Screen follow-up passed: lambda = 30.53 expected late detections,
  PM displacement 1.2 arcsec, field cliff 1.0%, cut 6 clean. Dossier built.
- Cutout gate round 1 did not complete for this candidate: the DASCH
  session route returned HTTP 429 (Too Many Requests) before any plate
  was classified. The gate was not retried because the pair-light test
  below is decisive for this geometry and made the gate moot.
- Pair-light test (code/pair_light_batch14.py,
  runs/2026-12-23-pair-light-batch14): neighbor at 20.1 arcsec,
  stdmag 12.29; pair predicted 11.87, neighbor alone 12.41 (66 plates).
  The merged image reads 11.99 on 512 plates before the 1948.7 cutoff
  and 11.96 on 179 plates after - unchanged. Camera am agrees
  (12.01 before, 11.94 after). If the star had vanished, the merged
  light would have dropped ~0.45 mag; it did not move.

The star's light is still in the merged image after its claimed
vanishing. The flag is an extraction artifact. No Helium critique was
needed. It is NOT a discovery and must not be described as one.
