# Version 4 locked (Dec 24, 14:43), before the test set was built

- **Chance level G = 10,** the smallest value on the ladder that meets the written limit of 1 false missing-night fade in 1,600 ordinary stars. It gave 2 in 4,720, or 1 in 2,360.
- **Minimum depth:** 0.76 mag for calm stars (Gaia scatter under 0.08), 0.91 for 0.08 to 0.15, and 1.93 over 0.15. The last two groups must also last 2 years.
- **Expected false fades** among 400 dusty stars: 0.24 from made-up pulsators, and separately 0.27 (0.09 to 0.65) judging by ordinary stars. Among 1,226 plain stars: 0.01, and separately 0.96 (0.12 to 3.4).
- **Pass mark:** at least 165 of 200 planted fades found, at most 2 of 100 clean stars and 8 of 40 traps reported.
- **SHA-256 of the lock's contents:** `45180ff1c16f52c6eb2a187a9915a113783ad326b26282855250c0df3dfd145b`

**The frozen run** was started once, at 14:29, and finished at 14:42. Three small trials before it are listed in `dev_starts.jsonl`. Its outputs are in `dev_run/`.

**What to expect.** Among planted repeated fades with enough plates, the frozen run found about 80 to 95% at 1 mag or deeper. The test needs 82.5% on its own mix, so a pass isn't certain.

**Clean stars.** The frozen run lists 20 ordinary stars that gave an event. They were **not** removed from the pool of clean test stars: taking them out would make the test easier.

`test/plan.md` is the test plan, unpublished until now because it lists the traps. Its hash was published at 13:52 in amendment A3.
