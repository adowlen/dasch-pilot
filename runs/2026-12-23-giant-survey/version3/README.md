# Red giant survey, version 3: locked before its one test (Dec 24, 09:28)

**Update, 09:29: version 3 failed its test.** See `result_failed.md`.

The search now counts a missing star as "at least this faint". Everything below was fixed before the brightness of any test star or survey star was looked at.

- **Rules:** `design.md`, 18 items. **Review:** `hostile_review.md`.
- **Test:** `new_test_plan.md`. Six known fading stars can be tested; five must be found. One try.
- **Locked thresholds:** `threshold.json`, SHA-256 `979d993baa72e75f8f79d97d9f3e8fb8a675a496036c14c20fd836ba9201f037`. A fade counts from **0.70 mag** in calm stars, **0.83** in moderately variable ones and **1.39** in strongly variable ones. The last two groups must also last 2 years.
- **False alarms to expect:** 0.22 simulated among dusty stars and 0.03 among plain ones, plus about 1.2 in all 1,626 stars (0.15 to 4.45), judging by 2 false fades in 2,636 ordinary stars.

**How often stars go missing on plates deep enough to show them** (`missrates.csv`):

| sample | stars | missing |
|---|---|---|
| dusty stars with a plain partner | 154 | 3.1% |
| their plain partners' sample | 362 | 2.5% |
| dusty, strongly variable | 95 | 17.6% |

The matched samples are close, so missing stars shouldn't tilt that comparison much. Strongly variable dusty stars are different: 34 of 95 go missing on over 10% of deep plates, so the search ignores missing nights in them. It will catch few fades there, and the catch-rate test will show how few.
