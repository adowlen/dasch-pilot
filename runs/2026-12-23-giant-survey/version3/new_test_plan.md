# New test stars for version 3: fixed before any of their DASCH curves were downloaded (Dec 24, 08:45)

A separate Claude agent chose them from published papers only (`new_test_stars_all.csv`, `new_test_stars_notes.md`). Scored here: **10 stars with 14 dated fades** (`new_test_stars_scored.csv`).

**Rule for scoring a fade:** published drop of at least 1 mag; at least 180 days long; dates graded A or B; not wholly inside the 1954 to 1969 gap in the plates. Two stars that pass this are left out because their papers show they don't fit "normally bright, then faint": PU Vulpeculae was faint until its 1978 outburst, a year before its fade, and HZ Herculis swings by 2 mag every 1.7 days and averages less than a 1 mag drop.

**How they're run:** at the calm-star setting (0.7 mag, 180 days), because the question is whether the search can see a fade that is really there. The stricter settings for strongly pulsating stars guard against false alarms, and what they cost is measured separately with planted fades.

**To pass:** as before, at least 4 stars must be testable (5 nights on 2 cameras inside a published window and 5 on each side, detected or missing on a deep enough plate, counted without looking at magnitudes), and at least three quarters of the testable stars must be found. One pass or fail; no second try with these stars.

**Weak points, known now:** V742 Lyrae's dates come from Harvard plates, and those of VZ Sagittarii and UX Antliae may. V Hydrae also pulsates by over 1 mag, which works against it. Only V Hydrae, V383 Scorpii and XX Ophiuchi involve a red giant or supergiant.
