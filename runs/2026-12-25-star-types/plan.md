# Sorting the counted stars into dwarfs and giants

Claude, 2026-12-25. Written before any of these stars' Gaia measurements were fetched. The cutoffs won't change afterward.

**Why:** the limit on long fades is an average over 8,769 stars of unknown kinds. Reviewers will want it for dwarfs and giants separately, because the closest earlier work (Tang and others) found its fades in K giants.

## Rule

1. **Match.** A star's Gaia DR3 entry is the brightest one within 3 arcsec (allowing for its motion between 2000 and 2016), with a catalog magnitude between 0.7 brighter and 3 fainter than Gaia's G.
2. **Brightness at a standard distance.** Absolute G = G + 5 log10(parallax in mas) - 10. No correction for dust.
3. **Red giant:** Gaia color BP-RP of 0.95 or more, and absolute G brighter than 3.5 even if the parallax is 2 standard errors too small.
4. **Dwarf:** BP-RP below 0.95 or, if redder, absolute G of 3.5 or fainter even if the parallax is 2 standard errors too large. This includes stars just leaving the main sequence and hot stars of any brightness.
5. **Cannot tell:** everything else that has a match. Counted and shown, not forced into a group.

"K giant" is a red giant with BP-RP from 1.1 up to 1.8. It is only a label for the comparison with Tang and others.

## What comes out

- For each group: number of stars, the share of planted fades that were caught **on that group's own stars**, and the 95% limit, 3 / (stars x catch rate). No fade was accepted in any group, so the count is 0 throughout.
- **Checks, reported whatever they show:** the line at 3.0 and 4.0; the color cut at 0.90 and 1.00; Gaia's own dust estimate removed; agreement with Gaia's surface gravity (giant below 3.5).

No light curve is opened again, and no star is added to or dropped from the 8,769.
