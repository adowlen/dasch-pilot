# Known-variable cross-match: DASCH v5 unresolved candidates

Date: 2026-12-26. Annotation pass (da-1) filling the KNOWN_VARIABLE triage check marked NOT_RUN in the v5 run of 2026-12-26. No candidate disposition is changed by this table.

Scope: the 18 unresolved Channel 1 survivors (12 ESCALATE_TO_ALEX + 6 AMBIGUOUS_HOLD) from runs/2026-12-26-v5-run/SUMMARY.md.

Method: cone search on the dossier position (J2000) for each candidate, 10 arcsec primary radius, widened to 30 arcsec only when the 10 arcsec search returned nothing (noted per catalog in the table text). A catalog entry counts as a match only at separation <= 10 arcsec; entries found only in the widened search are reported as nearby different stars, not matches. Catalogs: VSX (VizieR B/vsx/vsx), GCVS (VizieR B/gcvs/gcvs_cat; the older table name B/gcvs/gcvs no longer exists), SIMBAD object type (otype).

Service notes: the CDS Strasbourg endpoints were down throughout 2026-12-26 (VizieR votable 404, SIMBAD page unavailable), so VizieR was queried via the CfA Harvard mirror (vizier.cfa.harvard.edu) and SIMBAD via the Harvard mirror (simbad.harvard.edu). The SIMBAD Harvard TAP was intermittently saturated ('TAP service too busy'); every star was retried until answered, and all 18 SIMBAD queries ultimately succeeded, so no catalog is UNREACHABLE in the final results. Positive controls: the same routes recover omi Cet in VSX (type M, period 331.3 d) and GCVS (type M, period 331.96 d), and VSX/SIMBAD agree on the one hit below.

Result: 1 of 18 is a catalogued variable (KNOWN_VARIABLE); 17 have no match in any of the three catalogs (NO_MATCH); 0 unreachable.

| Source (position used, deg) | Ref | Disp. | VSX | GCVS | SIMBAD | Verdict |
|---|---|---|---|---|---|---|
| aqr_src_0129 (314.90283, -5.57717) | APASS_J205936.7-053438 | ESCALATE_TO_ALEX | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | UCAC2  29932713; otype *; sep 0.01 arcsec | NO_MATCH |
| aqr_src_0147 (314.98972, -4.59239) | APASS_J205957.5-043533 | ESCALATE_TO_ALEX | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | BD-05  5431; otype **; sep 0.18 arcsec | NO_MATCH |
| aqr_src_0183 (315.18782, -5.07826) | APASS_J210045.1-050442 | ESCALATE_TO_ALEX | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | BD-05  5435; otype *; sep 0.01 arcsec | NO_MATCH |
| lib_src_0133 (230.49824, -15.08225) | APASS_J152159.6-150456 | ESCALATE_TO_ALEX | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | BD-14  4185; otype *; sep 0.01 arcsec | NO_MATCH |
| um3_src_0139 (201.47060, 64.75511) | APASS_J132552.9+644518 | ESCALATE_TO_ALEX | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | TYC 4167-760-1; otype *; sep 0.01 arcsec | NO_MATCH |
| crt_src_0065 (169.92523, -15.03622) | APASS_J111942.1-150210 | ESCALATE_TO_ALEX | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | BD-14  3303; otype *; sep 0.02 arcsec | NO_MATCH |
| crt_src_0142 (170.46433, -14.87252) | APASS_J112151.4-145221 | ESCALATE_TO_ALEX | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | BD-14  3309; otype *; sep 0.01 arcsec | NO_MATCH |
| lep_src_0072 (81.71480, -19.40708) | APASS_J052651.6-192425 | ESCALATE_TO_ALEX | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | TYC 5923-81-1; otype *; sep 0.00 arcsec | NO_MATCH |
| tel_src_0028 (301.68686, -54.82173) | APASS_J200644.8-544918 | ESCALATE_TO_ALEX | ASASSN-V J200644.86-544918.3; type L; sep 0.16 arcsec; max 11.91 V, min 12.56 V | no match (searched to 30 arcsec) | 2MASS J20064486-5449183; otype LP*; sep 0.01 arcsec | KNOWN_VARIABLE (VSX type L; SIMBAD otype LP*) |
| tel_src_0189 (303.06240, -54.98702) | APASS_J201215.0-545913 | ESCALATE_TO_ALEX | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | CD-55  8421; otype *; sep 0.02 arcsec | NO_MATCH |
| aps_src_0106 (255.66716, -81.33444) | APASS_J170240.1-812004 | ESCALATE_TO_ALEX | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | CD-81   641; otype *; sep 0.01 arcsec | NO_MATCH |
| ser_src_0132 (228.47508, 19.68182) | N131302060 | ESCALATE_TO_ALEX | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | no object within 10 arcsec; nearest is TYC 1489-1161-1 at 18.37 arcsec (different star, not a match) | NO_MATCH |
| lib_src_0118 (230.33873, -15.54697) | APASS_J152121.3-153249 | AMBIGUOUS_HOLD | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | BD-15  4086; otype *; sep 0.03 arcsec | NO_MATCH |
| vi2_src_0077 (205.40915, 7.60594) | APASS_J134138.2+073621 | AMBIGUOUS_HOLD | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | HD 119181; otype *; sep 0.05 arcsec | NO_MATCH |
| gru_src_0018 (339.27510, -49.42197) | APASS_J223706.0-492519 | AMBIGUOUS_HOLD | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | TYC 8449-959-1; otype *; sep 0.02 arcsec | NO_MATCH |
| hyi_src_0159 (23.48225, -60.01053) | T885016561 | AMBIGUOUS_HOLD | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | HD   9758; otype *; sep 0.03 arcsec | NO_MATCH |
| ind_src_0028 (329.22517, -54.77870) | APASS_J215654.0-544643 | AMBIGUOUS_HOLD | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | no SIMBAD object within 30 arcsec | NO_MATCH |
| ind_src_0162 (330.57558, -54.97614) | S3111211100 | AMBIGUOUS_HOLD | no match (searched to 30 arcsec) | no match (searched to 30 arcsec) | UCAC4 176-221671; otype *; sep 0.02 arcsec | NO_MATCH |

Notes on individual rows:
- tel_src_0028 is the one hit: VSX lists ASASSN-V J200644.86-544918.3 at 0.16 arcsec, type L (slow irregular variable), range 11.91 (max) to 12.56 (min) mag in V, no period given; SIMBAD independently gives the same object (2MASS J20064486-5449183) object type LP* (long-period variable) at 0.01 arcsec. A cross-match note has been appended to its dossier.
- ser_src_0132: SIMBAD has no object within 10 arcsec of the dossier position; the nearest SIMBAD object, TYC 1489-1161-1 at 18.37 arcsec, is a different star and is not a match.
- ind_src_0028: no SIMBAD object within 30 arcsec at all; VSX and GCVS also empty to 30 arcsec.
- aqr_src_0147: the SIMBAD object at the position, BD-05 5431, carries otype '**' (double/multiple star), not a variable classification; VSX and GCVS have no entry. Verdict NO_MATCH stands, with the double-star classification noted for the January plate inspection.
- All other SIMBAD identifications are ordinary stars (otype '*') within 0.05 arcsec of the dossier positions, confirming the positions themselves are sound; none carries a variable object type, and neither VSX nor GCVS lists any of them (both searched to 30 arcsec).
