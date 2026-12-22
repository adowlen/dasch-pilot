# Adjudication: src_251_vanished_dossier (T139529631)

Davey's ruling on the Gemini Helium critique of 2026-12-21
(`src_251_vanished_dossier.critique.md`, served by gemini-helium,
verified in the response's model_version; verdict recommendation:
KILL). Each load-bearing claim was checked against the light-curve
table, the cached session data, or the cross-match record before
being ruled on, per the verification rule in critique-stage.md.

**Outcome: candidate KILLED - on the data, not on the critique's
say-so.** The candidate was already killed twice before the critique
ran: by the modern-catalog cross-match (APASS stdmag 7.70 vs early
DASCH median 8.16; Gaia DR3 G = 6.18 at 1.06 arcsec) and by the
late-window cut autopsy (514 raw detections after 1950). The critique
independently reached the same conclusion and added two findings of
its own that check out.

## Rulings

1. **"514 of 587 late-window rows carry raw detections, median mag
   8.87" - SUBSTANTIATED.** Identical numbers from Davey's own
   autopsy of the cached light curve, run before the critique was
   read.
2. **AFLAGS pass-rate collapse, pre- vs post-1950 (93.04% rejected
   before, 98.44% after; z = 4.72) - SUBSTANTIATED.** Recomputed
   from the table: pass rates 265/3810 = 6.96% pre-1950 vs 8/514 =
   1.56% post-1950, pooled z = 4.72. The "vanishing" is substantially
   a change in the rejection rate of a saturated star's measurements,
   not a change in the star.
3. **The hidden eighth late survivor (8 - 7 = 1), removed only by
   SUSPECTED_DEFECT and omitted from the dossier -
   SUBSTANTIATED, and it is the critique's best catch.** The point
   is now identified: **1972.05, series ir plate 12506, mag 8.97,
   AFLAGS 101187584 (SUSPECTED_DEFECT set)**. At mag 8.97 it is the
   target itself, measured in 1972 - 22 years after the claimed
   disappearance. The dossier's autopsy line reported the count
   chain without identifying this point; that omission is a dossier
   defect, recorded here and fixed as a builder requirement below.
4. **Dossier internal inconsistencies (Section 2 prints the post-cut
   span 1903.88-1946.23 as the "pre-cut" span; Section 1's "53 good
   detections / 30.2 yr" vs 77 good detections overall, with the
   early-window cutoff unstated) - SUBSTANTIATED.** Both are
   presentation defects in the dossier builder: the pre-cut section
   printed post-cut span values, and the <= 1935 early window that
   produces the 53 was never stated in Section 1. Neither changes
   any number the claim rested on; both are fixed as builder
   requirements below.
5. **The showcase "first deep absence" plate (ac 41466) is a
   TOO_BRIGHT raw detection whose cutout shows stronger central
   signal than the last-detection cutout - SUBSTANTIATED.** From the
   dossier's own Section 5: the plate carries a mag 9.12 detection
   (removed by flags including TOO_BRIGHT and SUSPECTED_DEFECT) and
   its cutout contrast is +558 vs -125 for bi 2521. There was no
   pixel-level absence on the showcase plate; the absence was
   constructed by the cut chain.
6. **Comparison-star check broken (all three comparison sources
   have APASS stdmag NaN and no detection row on the plate) -
   SUBSTANTIATED.** A builder bug: NaN stdmag passed the
   |stdmag difference| <= 1.0 filter vacuously. The comparison
   section of this dossier carries no evidence either way.
7. **VSX check failed (HTTP 403) with no fallback -
   SUBSTANTIATED.** Recorded in crossmatch.json. VSX remains
   unreachable from this environment (Vizier/SIMBAD 404, VSX 403);
   Gaia DR3 via the ESAC TAP service is the working route.
8. **Proper motion (68.7 mas/yr, 6.87 arcsec/century) is too small
   to break the 15-arcsec separation cut by itself -
   SUBSTANTIATED.** The seven late separation-cut removals sit at a
   median separation of 16.3 arcsec: saturated-image centroid
   scatter, not proper motion.
9. **Secular decline in the good-detection rate before 1950
   (2.46% in the 1900s-1920s vs 1.45% in the 1930s-1940s, z = 2.25) -
   SUBSTANTIATED** as computed from the dossier's decade table.
   Further evidence that the post-cut detection rate is a moving
   instrumental quantity for this star.
10. **Cutout "inverted pixel polarity" speculation -
    UNVERIFIABLE, and unnecessary.** The contrast numbers are as
    reported; the mundane reading (a saturated blob whose centroid
    sits off the catalog position on bi 2521, radial offset 20.2 px,
    vs a more centered saturated image on ac 41466, 10.9 px) covers
    them without invoking polarity. Recorded as the one place the
    critique reached past its evidence; not load-bearing for the
    verdict.

## Builder requirements arising (screen v2)

- Dossiers must identify **every** late-window point that survives
  any two of the three cuts, by plate, date, magnitude, and AFLAGS -
  not just the aggregate chain counts. (Finding 3.)
- The pre-cut dossier section must report the **raw** detection span
  and per-era raw detection counts; window definitions (early <=
  1935, late >= 1950) must be stated in the dossier itself.
  (Finding 4.)
- Comparison-star selection must require finite APASS stdmag and a
  detection row on the plate in question. (Finding 6.)
- The vanished screen's candidacy gate now excludes the bright end
  by construction (APASS stdmag < 9 segregated, as run) **and** any
  source whose early deep-plate detection fraction is very low
  (251's was 0.02 - its "early detections" were already a filtered
  residue). A source that is barely detectable when present cannot
  be shown absent.
