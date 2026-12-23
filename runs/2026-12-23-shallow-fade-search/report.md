# Search for shallow fades: result

2026-12-23. Rules: `runs/2026-12-23-shallow-fade-search/plan.md`, fixed before the run.

**The method failed its own test. It did not find the Indus star (APASS_J220044.7-542312), which the plan said it must.** The rest of the search was finished anyway. It found no unexplained fade on two cameras, but that is not a clean null result.

## Why the Indus star was missed

- **Only one camera counts.** Series A, the second camera that saw the deep 1905 to 1906 fade, has 13 usable plates for this star. The plan needs 20.
- **No proven return to normal.** Only three usable nights follow the fade before an 11-year gap. The plan needs five.
- Five of the seven deep detections fail the quality cuts. With them put back, the fade shows on three cameras (1903.5 to 1909.5, 0.49 mag) but scores 4.9, under the cut of 5.65.

The cut was not changed after seeing this.

## What was searched

5,776 eligible stars in 38 fields. Skipped: 25 offset entries, and 4 stars with too few comparison stars.

## Threshold

Locked at 21:18:31 UTC, before any real fade was looked at. The score must exceed 5.65. Above that there are 0 brightenings and 0.25 events per run of shuffled curves, so about 0.25 false events are expected. The strongest brightening set the cut.

## Catch rate

One fade of each kind was put into every star (115,520 in all). Share found on two cameras:

| Depth | 1 yr | 2 yr | 3 yr | 5 yr | 8 yr |
|---|---|---|---|---|---|
| 0.3 mag | 5% | 8% | 8% | 6% | 4% |
| 0.5 mag | 17% | 27% | 31% | 34% | 35% |
| 0.75 mag | 17% | 26% | 29% | 34% | 34% |
| 1 mag | 15% | 23% | 27% | 30% | 31% |

For fades of 0.5 mag or more, the rate is 49% for stars brighter than magnitude 12 and 15% for those fainter than 13.5. Many fades have too few nights or one camera.

## What was found

| Category | Two cameras (counted) | One camera (listed only) |
|---|---|---|
| Blended or beside a brighter star | 0 | 1 |
| Known periodic variable | 1 | 0 |
| Camera or color effect | 0 | 0 |
| Unexplained | **0** | 4 |

The counted event is APASS_J110240.6+551427, 0.68 mag faint in 1943. The AAVSO variable star index lists it as a semi-regular variable with a 595-day period.

Four one-camera brightenings also pass the cut, so five one-camera fades are about what noise gives.

## One star worth viewing

**T936703801** (RA 58.1838, Dec -77.8623, magnitude 10.85, color 1.43) is steady for a century. It reads 0.4 to 0.75 mag faint on the AX camera from 1952.66 to 1953.02, and is normal at 1952.06 and by 1953.06.

- Comparison stars on the same plates are normal, including the red ones. Two very shallow AX plates read it bright; both are at their limit.
- A second camera agrees, on one plate the quality cuts reject: MF 40316 (1952.75) reads 1.2 mag faint, while 18 bright comparison stars read 0.01.
- The only neighbor within 60 arcsec is 5.8 mag fainter. The variable star index lists nothing within 3 arcmin.
- The faint nights span 0.36 years, and the fade could have lasted up to a year.

It doesn't count under the plan. Plates to view: MF 40316, AX 4755, 4779 and 4782, with AX 4827 and AM 28444 for comparison.

The other three are weak: two are contradicted by another camera in the same months, and one rests on five nights that disagree. See `events.csv`.

## Limit

None to quote, because the method failed its test. For the record, no events at a 30% average catch rate (0.5 to 1 mag, 2 to 8 years) would mean under 0.17% of stars, and only for fades that start and stop sharply, unlike the Indus star's.

## Where the plan was adjusted or left a choice

All set before any fade was looked at.

- Five early fields have no saved colors, so comparison stars there were matched on brightness and position only.
- Fades start and end on nights more than 0.15 mag faint. "Normal" uses the nearest 5 to 10 nights within 10 years. The 10-year limit was my choice.
- Cameras "agree" when each shows at least half the depth, on two nights or more.
- Meteor cameras were left out, as in earlier screens. The loader's error near RA 0 was fixed.

## Doubts

- The two-camera and 20-plate rules weaken the early years, where the Indus fade was.
- Quality flags may reject real faint detections. Both interesting stars show this.
- Brightenings outnumber fades at low scores (79 against 25 above 2), so noise is not symmetric and the false-event estimate is rough.

## Claude's follow-up, 14:34: T936703801 is ruled out, by plate color

- **It looked convincing.** On the clean plates of 1952.66 to 1953.02 it was the faintest of 42 stars, by 0.65 to 0.85 mag. Three cameras agreed. Other red stars and other bright stars on those plates were normal.
- **It's the plates.** DASCH lists a color term for each plate: near 0 for ordinary blue plates, near -1 or below for red- and yellow-sensitive ones. All 18 plates that show the dip have -0.93 to -1.57. The blue plates just before (1952.64) and just after (1953.06) read normal.
- **It happens every time.** On other red and yellow plates from 1936 to 1984 the star reads about 0.6 mag faint, and on about 5,000 blue plates it reads normal. It appears to be this one star's catalog color or magnitude that is off, which is why comparison stars didn't show it.
- Per-plate values: `T936703801_plates.csv`.

**New rule C15:** searches use only plates with a color term between -0.6 and 0.6. Any fade found any other way must have its plates' color terms listed.

**The Indus star passes this test.** Its seven deep-fade plates have color terms of -0.02 to 0.17, all ordinary blue. Its apparent brightening around 1968 to 1975 comes from red and yellow plates and is not real.
