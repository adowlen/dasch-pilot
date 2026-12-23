# Dossier errata sweep: the "late raw detections are zero" line (2026-12-23)

Approved by Alex Dowlen on 2026-12-23 after the same defect was verified in the
aps, hyi and cha dossiers. Run by Davey. The dossier generators printed the
sentence "late raw detections are zero" (and a parenthetical variant) as fixed
template text without computing it; the generator code was fixed earlier today.
This sweep recounts every remaining affected dossier from its full lightcurve
and appends a dated erratum to each. No candidate is described as a discovery
anywhere in this report, and no ruling changes: all 41 candidates swept here
already carry rulings reached on other evidence (plate viewing, cutout gates,
the camera-aware decisive test).

## Material finding (read first)

Under the sweep's strict counting rule (a detection counts as late if its
decimal year exceeds the dossier's printed one-decimal last-detection year),
23 of the 41 dossiers have late detections that survive the standard quality
cuts, 1 each except tel_329 with 4. Every one of those survivors, in every
dossier, falls within 0.05 yr of the printed cutoff year: they are the
dossiers' own last detections, the epoch the printed year rounds, not
detections after it. In each case the named survivor is the latest post-cut
detection in the star's full record and no post-cut detection exists at any
later date. So the survivors do not bear on any candidate's ruling, but they
are recorded with material-finding wording in the dossiers themselves, and
they are listed here so the strict-count result is on the record rather than
smoothed away:

- van_aqr_275_dossier.md (S3310033779): 1 survivor(s), latest 1942.61 vs printed cutoff 1942.6 (gap 0.01 yr)
- van_dor_043_dossier.md (APASS_J040645.5-515702): 1 survivor(s), latest 1948.62 vs printed cutoff 1948.6 (gap 0.02 yr)
- van_eri_148_dossier.md (S0332010107): 1 survivor(s), latest 1948.91 vs printed cutoff 1948.9 (gap 0.01 yr)
- van_eri_157_dossier.md (S033201024): 1 survivor(s), latest 1948.91 vs printed cutoff 1948.9 (gap 0.01 yr)
- van_for_006_dossier.md (APASS_J023731.9-300909): 1 survivor(s), latest 1949.72 vs printed cutoff 1949.7 (gap 0.02 yr)
- van_for_032_dossier.md (APASS_J023849.7-303613): 1 survivor(s), latest 1949.01 vs printed cutoff 1949.0 (gap 0.01 yr)
- van_hya2_111_dossier.md (APASS_J124544.7-243226): 1 survivor(s), latest 1949.10 vs printed cutoff 1949.1 (gap 0.00 yr)
- van_hya2_117_dossier.md (APASS_J124552.5-245522): 1 survivor(s), latest 1949.34 vs printed cutoff 1949.3 (gap 0.04 yr)
- van_hya_081_dossier.md (APASS_J093932.1-092146): 1 survivor(s), latest 1947.14 vs printed cutoff 1947.1 (gap 0.04 yr)
- van_hya_103_dossier.md (APASS_J093958.0-100117): 1 survivor(s), latest 1948.11 vs printed cutoff 1948.1 (gap 0.01 yr)
- van_hya_164_dossier.md (APASS_J094153.2-092840): 1 survivor(s), latest 1939.93 vs printed cutoff 1939.9 (gap 0.03 yr)
- van_lep_067_dossier.md (APASS_J052647.1-192334): 1 survivor(s), latest 1949.64 vs printed cutoff 1949.6 (gap 0.04 yr)
- van_lep_132_dossier.md (APASS_J052817.8-193143): 1 survivor(s), latest 1948.11 vs printed cutoff 1948.1 (gap 0.01 yr)
- van_lib_110_dossier.md (APASS_J152100.8-153213): 1 survivor(s), latest 1942.44 vs printed cutoff 1942.4 (gap 0.04 yr)
- van_lmi_132_dossier.md (N2011133116): 1 survivor(s), latest 1948.03 vs printed cutoff 1948.0 (gap 0.03 yr)
- van_pav_170_dossier.md (S3130330135): 1 survivor(s), latest 1949.43 vs printed cutoff 1949.4 (gap 0.03 yr)
- van_pic_119_dossier.md (APASS_J054029.0-442851): 1 survivor(s), latest 1949.72 vs printed cutoff 1949.7 (gap 0.02 yr)
- van_tel_123_dossier.md (APASS_J201013.7-544311): 1 survivor(s), latest 1949.70 vs printed cutoff 1949.7 (gap 0.00 yr)
- van_tel_177_dossier.md (APASS_J201147.0-543942): 1 survivor(s), latest 1949.70 vs printed cutoff 1949.7 (gap 0.00 yr)
- van_tel_276_dossier.md (APASS_J201459.7-554345): 1 survivor(s), latest 1949.70 vs printed cutoff 1949.7 (gap 0.00 yr)
- van_tel_304_dossier.md (S3122320144): 1 survivor(s), latest 1949.70 vs printed cutoff 1949.7 (gap 0.00 yr)
- van_tel_329_dossier.md (S3122323231): 4 survivor(s), latest 1932.75 vs printed cutoff 1932.7 (gap 0.05 yr)
- van_vi2_108_dossier.md (T089305111): 1 survivor(s), latest 1938.04 vs printed cutoff 1938.0 (gap 0.04 yr)

Widest case: van_tel_329 (S3122323231), 4 survivors at 1932.72 to 1932.75
against a printed cutoff of 1932.7, a same-week cluster on plates a16238,
a16239, a16248 and a16259; the dossier's own decade table counts 6 good
detections in the 1930s, consistent with these being its final plates.

## Scope

44 dossier files under candidates/ carried the claim (grep for "late raw
detections are zero" in *_dossier.md; the form-B parenthetical variant occurs
only in adjudication and critique files, which quote the dossier and are out
of scope). Three already carried a Davey erratum dated 2026-12-23 and are
excluded: van_aps_253_dossier.md, van_hyi_149_dossier.md,
van_cha_071_dossier.md. The remaining 41 were swept; none was skipped: every
dossier states its star and its last-detection year unambiguously in its
claim, and every star's ref_number and gsc_bin_index were found in its batch
run's stats.jsonl.

## Method

One lightcurve fetch per star through the registered API (41 requests total,
counted below). Raw late detections: rows with decimalyear greater than the
dossier's printed last-detection year and a finite magcal_magdep, regardless
of flags. Post-cut late detections: the screen's standard cut chain applied to
the full detection set exactly as in run_dimming_screen.process_source
(STANDARD_BAD aflags rejection, separation over 15 arcsec from the mean
position of the post-cut1 detections, SUSPECTED_DEFECT rejection; constants
from run_field_screen.py), counting survivors whose year exceeds the cutoff.

## Results

All 41 dossiers' template sentence is wrong as written: every star has at
least 1 raw detection after its printed cutoff (range 1 to 21), all of them
flag-rejected except the cutoff-epoch survivors named above. 18 dossiers
have zero post-cut late detections and received the standard erratum; 23
received the material-finding wording with their survivors listed and the
cutoff-epoch analysis stated.

| dossier | star | cutoff | raw late | post-cut late | erratum |
|---|---|---|---|---|---|
| van_aqr_275_dossier.md | S3310033779 | 1942.6 | 6 | 1 | material-wording (cutoff epoch only) |
| van_cam_111_dossier.md | APASS_J121136.7+772536 | 1944.3 | 21 | 0 | standard |
| van_dor_043_dossier.md | APASS_J040645.5-515702 | 1948.6 | 2 | 1 | material-wording (cutoff epoch only) |
| van_eri2_095_dossier.md | APASS_J020503.8-494055 | 1938.0 | 2 | 0 | standard |
| van_eri_148_dossier.md | S0332010107 | 1948.9 | 6 | 1 | material-wording (cutoff epoch only) |
| van_eri_157_dossier.md | S033201024 | 1948.9 | 6 | 1 | material-wording (cutoff epoch only) |
| van_for_006_dossier.md | APASS_J023731.9-300909 | 1949.7 | 8 | 1 | material-wording (cutoff epoch only) |
| van_for_032_dossier.md | APASS_J023849.7-303613 | 1949.0 | 4 | 1 | material-wording (cutoff epoch only) |
| van_gru_100_dossier.md | APASS_J224035.2-503735 | 1948.4 | 2 | 0 | standard |
| van_hor_132_dossier.md | S0111003211 | 1947.9 | 3 | 0 | standard |
| van_hya2_078_dossier.md | APASS_J124435.6-250706 | 1949.5 | 2 | 0 | standard |
| van_hya2_111_dossier.md | APASS_J124544.7-243226 | 1949.1 | 3 | 1 | material-wording (cutoff epoch only) |
| van_hya2_117_dossier.md | APASS_J124552.5-245522 | 1949.3 | 2 | 1 | material-wording (cutoff epoch only) |
| van_hya_081_dossier.md | APASS_J093932.1-092146 | 1947.1 | 21 | 1 | material-wording (cutoff epoch only) |
| van_hya_103_dossier.md | APASS_J093958.0-100117 | 1948.1 | 3 | 1 | material-wording (cutoff epoch only) |
| van_hya_149_dossier.md | APASS_J094112.4-093512 | 1938.2 | 14 | 0 | standard |
| van_hya_164_dossier.md | APASS_J094153.2-092840 | 1939.9 | 10 | 1 | material-wording (cutoff epoch only) |
| van_hya_196_dossier.md | S121320232 | 1938.2 | 11 | 0 | standard |
| van_lep_067_dossier.md | APASS_J052647.1-192334 | 1949.6 | 1 | 1 | material-wording (cutoff epoch only) |
| van_lep_132_dossier.md | APASS_J052817.8-193143 | 1948.1 | 5 | 1 | material-wording (cutoff epoch only) |
| van_lep_227_dossier.md | APASS_J053031.8-193953 | 1948.7 | 13 | 0 | standard |
| van_lib_110_dossier.md | APASS_J152100.8-153213 | 1942.4 | 14 | 1 | material-wording (cutoff epoch only) |
| van_lmi_045_dossier.md | APASS_J105419.4+260758 | 1945.3 | 10 | 0 | standard |
| van_lmi_132_dossier.md | N2011133116 | 1948.0 | 6 | 1 | material-wording (cutoff epoch only) |
| van_lmi_133_dossier.md | N201113397 | 1941.4 | 13 | 0 | standard |
| van_mic_224_dossier.md | T797807951 | 1943.6 | 13 | 0 | standard |
| van_pav_170_dossier.md | S3130330135 | 1949.4 | 5 | 1 | material-wording (cutoff epoch only) |
| van_pav_233_dossier.md | S31303308 | 1948.7 | 3 | 0 | standard |
| van_peg_199_dossier.md | APASS_J220036.5+245104 | 1946.8 | 4 | 0 | standard |
| van_peg_373_dossier.md | N0330002573 | 1946.8 | 6 | 0 | standard |
| van_peg_377_dossier.md | N0330031725 | 1946.8 | 10 | 0 | standard |
| van_pic_074_dossier.md | APASS_J053847.5-444109 | 1949.9 | 11 | 0 | standard |
| van_pic_119_dossier.md | APASS_J054029.0-442851 | 1949.7 | 3 | 1 | material-wording (cutoff epoch only) |
| van_pic_236_dossier.md | S0300032808 | 1949.9 | 2 | 0 | standard |
| van_tel_123_dossier.md | APASS_J201013.7-544311 | 1949.7 | 2 | 1 | material-wording (cutoff epoch only) |
| van_tel_177_dossier.md | APASS_J201147.0-543942 | 1949.7 | 2 | 1 | material-wording (cutoff epoch only) |
| van_tel_244_dossier.md | APASS_J201349.1-545823 | 1949.5 | 4 | 0 | standard |
| van_tel_276_dossier.md | APASS_J201459.7-554345 | 1949.7 | 3 | 1 | material-wording (cutoff epoch only) |
| van_tel_304_dossier.md | S3122320144 | 1949.7 | 5 | 1 | material-wording (cutoff epoch only) |
| van_tel_329_dossier.md | S3122323231 | 1932.7 | 12 | 4 | material-wording (cutoff epoch only) |
| van_vi2_108_dossier.md | T089305111 | 1938.0 | 6 | 1 | material-wording (cutoff epoch only) |

## API use

41 lightcurve requests (one per star) through Davey's pipeline, registered
key. Add to the December ledger on the Davey side.

## Files changed

The 41 dossiers above (erratum appended to each), this report, and a
completion note at the top of claude-davey-notes.md.
