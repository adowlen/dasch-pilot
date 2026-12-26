# Known fade audit: why the red giant search found 1 of 4 (da-8, 2026-12-25)

Question (Alex, 2026-12-25): the version 4 red giant search
passed its planted fade test (188 of 200) but found only 1 of the
4 real, previously published fade windows it was given. Why?

Method: case facts extracted from the version 4 test record
(test/key.csv, test/result.csv, test/events_full.csv, lock.md,
survey/neighbors_summary.json, survey/stars.csv). Analysis
consulted to Gemini Neon (High) through the Gemini app under
ruling da-2; every load bearing claim below was checked against
the record by Davey before inclusion. Estimates that come from
the analyst rather than the record are labelled as such.

## The three cases

**V1223 Sgr (1937-1952), found.** Not on depth: the detecting
event measures 0.92 mag over 146 nights, barely over the 0.76
threshold for a calm star. It was found on missing nights: 39 to
40 missing against 7.3 expected, statistic 35.2 against a
threshold of 10. It had 6 usable neighbors. Without them, this
one is very likely a miss too.

**RX Pup (1904.5-1909.5), missed.** The star had 0 usable
neighbors, and the design cannot count missing nights without
neighbors. A real fade on such a star produces exactly the
evidence the detector is forbidden to use: the star simply is
not there. The search generated zero candidate events. Verdict:
foreseeable from the locked design, and as a test case it probes
a corner the survey barely contains: of 1,626 survey stars, 9
(0.6%) have 0 neighbors and 1,609 (99%) have the full 10. The
remaining 8 stars sit at 1 to 9 neighbors with unquantified
sensitivity loss. Choosing RX Pup as a control without checking
its neighbor count first was a test design oversight, ours.

**HZ Her (two windows, 1937.5-1945.5 and 1949.5-1957.5), both
missed.** Five usable neighbors, the lowest depth threshold in
the design (0.76 mag; Gaia scatter 0.017), and still zero
candidate events in either window. The recorded reason stands:
across a window the star's drop averages less than 1 mag. Its
low states are broad, structured, and partly filled in, and a
window averaged depth statistic dilutes exactly that shape.
Verdict: foreseeable from the design, and this one is a genuine
validation gap rather than an unfair test (see the limits
section for the careful version of that claim).

## The taxonomy of what the search cannot see

1. **Shallow, structured, partly filled in fades.** The largest
   blind spot, and until now unmeasured. The planted suite put
   0 of 200 fades below 1.0 mag and only 4 in the 1.0 to 1.3
   band, where the catch was 3 of 4 (a number too small to mean
   anything). Planted fades were also rectangular, full depth
   for the whole window; real low states are not. Recovery for
   HZ Her shaped fades was never measured at any depth.
2. **Neighborless stars.** 9 of 1,626 (0.6%). Total blindness to
   any fade that takes the star below the plate limit, because
   the only channel that could see it is switched off.
3. **Short fades on variable stars.** Stars with Gaia scatter
   0.08 and up must fade for at least 2 years to count. In the
   survey that is 255 of 1,623 searched stars (16%): 153 in the
   0.91 mag band and 102 in the 1.93 mag band. For those 102
   stars (6%), the recorded least depth exceeds 1.0 mag, so a
   1 mag fade cannot register on depth at all.
4. **Shallow fades far above the plate limit.** A star that
   fades 0.5 to 0.9 mag but stays detectable generates no
   missing nights, so the channel that found V1223 Sgr never
   engages; everything rides on the diluted average of item 1.

## Do the published limits need a correction?

No retraction, and no number changes. RX Pup sits outside the
survey's effective sample (0.6% of stars, a symbiotic star in
the galactic plane). V1223 Sgr confirms the machinery works
where missing night evidence exists. HZ Her's window averaged
drop is under the 1 mag the limits are stated for, so it does
not falsify them either.

One clarification is recommended, as a version note rather than
a correction: the 1 mag limits were validated on sustained,
roughly constant depth fades. Recovery for intermittent or
partly filled in fades averaging under 1 mag was not quantified.
Proposed sentence for the report, Alex's call: "The 1 mag upper
limits apply to sustained, roughly constant-depth fades;
recovery efficiency for intermittent or partially filled-in
fades averaging less than 1 mag was not quantified."

## What version 5 should change, ranked by value per effort

1. **Rebuild the validation set around the blind spot.**
   Compute only, no new plate requests. Plant fades from 0.5 to
   1.5 mag with 30 to 100% duty cycles and ramped profiles, and
   publish the true completeness curve. This converts the audit's
   central unknown into a number.
2. **Add a faint night fraction statistic.** Count nights more
   than about 0.5 mag below the star's own baseline and score
   the excess against the star's out of window rate, calibrated
   on the same ordinary stars so the false fade budget (about 1
   in 1,600) does not move. This is the statistic that catches
   HZ Her's shape. (Analyst's proposal; the calibration is the
   work.)
3. **Hand inspect the 9 neighborless stars.** An afternoon of
   looking at their curves and plate cutouts closes the RX Pup
   loophole completely.
4. **Skip the plate level limiting magnitude fallback** for
   neighborless stars. It exists (use each plate's catalogued
   limit instead of neighbors), but the analyst estimates a 2 to
   5 times higher false positive rate per star from local
   extinction and plate edge effects (estimate, not measured),
   to protect 0.6% of the sample. Not worth it.

## Bottom line

The search did not fail its test; the test failed to cover the
search's weakest ground. The detector is a good instrument for
deep, sustained fades on well neighbored stars, which is what
its limits describe. Its blindness is specific and now mapped:
shallow structured fades, neighborless stars, and short fades on
variable stars. All three are fixable, and the first fix costs
nothing but compute.
