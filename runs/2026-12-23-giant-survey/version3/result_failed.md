# Version 3 failed its test (Dec 24, 09:29)

**Found 2 of 6 testable stars; 5 were needed.** Version 3 won't be used. No survey star has been searched, so there is still no result on whether dusty red giants fade more often than plain ones.

| star | published fade | found? | why not |
|---|---|---|---|
| TT Ari | 1982–84 | yes, at least 3.2 mag | |
| ASASSN-24fw | 1937 | yes, at least 1.6 mag | |
| ASASSN-24fw | 1980–81 | no | not caused by any single rule |
| SU Tau | 1898–1900 | no | rules 12 and 4 together |
| SU Tau | 1904–05 | no | rule 12 alone |
| UX Ant | 1937 | no | rules 12 and 4 together |
| V Hya | 1942–43 | no | pulsation, and rules 12 and 4; expected |
| XX Oph | 1950 | no | only about 0.7 mag deep in blue, at the limit of the search |

**The fades are in the data.** On nights inside the published dates, SU Tau was typically 1.8 to 1.9 mag fainter than normal, UX Ant 2.2 mag and ASASSN-24fw 1.5 mag.

**What went wrong.** Rule 12 refuses fades that rest on missing nights if the star is often missing at other times. It was added after the hostile review to stop false alarms. But a star that fades again and again is also often missing: SU Tau on 24% of deep plates, UX Ant on 12% and V Hya on 28%. So the rule rejects the very stars the survey is looking for. Rule 4, the chance rule, has the same weakness, because other fades raise the number of misses it expects. The review said these rules could only hide fades, not invent them, and that is what happened. The planted-fade tests missed the problem because each planted star faded only once.

The rules were switched off one at a time after the verdict, to find the cause. That doesn't change the verdict.

## What comes next: version 4

A missing star means little by itself. It means much more if **similar stars beside it on the same plate were seen**. Version 4 will judge each missing night by the star's neighbors instead of by the star's own history.

- **Development** uses finished stand-ins, made-up curves with repeated fades, and the test stars above, which are now used up as tests.
- **The survey stays sealed.** Thresholds are again set on ordinary stars and published before any survey star is searched. Changing the method while the survey is sealed can't tilt its answer.
- **New test, written before version 4 is run on it:** known fades not opened so far, plus the real fade shapes of known stars planted into ordinary ones.
- **Last attempt.** If version 4 fails its test, the survey ends and is reported as a method that didn't work.
