# Adjudication: APASS_J171544.5+620038 (local_id 33, dra field)

**Date**: 2026-12-22 (daytime screen). **Dossier**:
`candidates/src_033_vanished_dossier.md`. **Critique**:
`candidates/src_033_vanished_dossier.critique.md` (Gemini Helium,
xhigh, free tier; model_version verified `gemini-helium`,
finish_reason STOP, ~48,400 thinking tokens; first attempt HTTP 503,
retry landed).

## Ruling

**KILLED.** The candidate is a refcat blend / detection-assignment
artifact in a three-entry clump over two real stars. The cross-match
kill stands, and the adjudication checks below demonstrate the
mechanism directly: the clump's flux is present on the late plates,
filed under a neighboring refcat entry - including on the dossier's
own first deep-absence plate.

## Adjudication of the critique's claims

1. **No Gaia source within 5 arcsec of the candidate; the two Gaia
   sources pair with the two N-entries, and the refcat magnitudes are
   scrambled relative to position - SUBSTANTIATED, and sharper than
   the critique stated.** Measured from the census and the Gaia rows:
   Gaia 1438563462884405888 (G 13.27) sits 0.37 arcsec from refcat
   N1121302438 (stdmag 14.14); Gaia 1438575213914928640 (G 14.09)
   sits 0.19 arcsec from refcat N1121302437 (stdmag 13.27). The
   candidate entry (APASS 14.03) has no Gaia counterpart within
   5.4 arcsec. The critique's proper-motion arithmetic (22.35 mas/yr
   moves 5.4 arcsec in 242 yr, not over a catalog epoch gap) is
   correct; the dossier's "positional and proper-motion slop" phrase
   is withdrawn. The most economical reading: the candidate is a
   spurious or offset duplicate APASS entry generated between two
   real stars 13.2 arcsec apart, and the two N-entries carry each
   other's brightnesses.
2. **The cut-6 check tested the wrong neighbor; N1121302437 was
   omitted - SUBSTANTIATED, and decisive.** The dossier checked only
   the nearest entry (N1121302438). N1121302437 (7.8 arcsec, refcat
   stdmag 13.27) was fetched for this adjudication: 3,174 rows, 882
   raw detections, **521 good detections spanning 1896.60-1989.65,
   median mag 13.50, with 328 good detections in 1950 or later** -
   including a good detection on rh 15320 itself (1950.38, mag 13.59),
   the dossier's "first deep absence" plate. The clump did not
   vanish; its detections were assigned to this entry in the late
   era. The candidate's two raw late detections (1986.25, 1988.43,
   median 13.54) sit at the same brightness as this entry's late
   detections, consistent with occasional mis-assignment the other
   way.
3. **The dossier's 0.28 early deep fraction and ~45 predicted late
   detections contradict its own decade table (15/141 = 0.106, ~17
   expected) - SUBSTANTIATED as a dossier defect.** The 0.28 figure
   is the screen record's `early_det_frac_deep`, scoped to the
   statistic's early window (year <= 1935, 68 deep rows); the decade
   table counts detections on deep rows across 1890s-1940s (141
   rows). The dossier presented both without scoping either, and
   used 0.28 to predict the late yield. Under the table's own rate
   the expectation is ~17, and against the adjacent 1930s-1940s
   baseline (7/113) it is ~10. The "~45 predicted" line is withdrawn.
   Screen upgrade: dossier builders must reconcile the record's
   early-window statistics against the decade table before quoting
   either.
4. **Internal count/span contradictions (19 vs 25 good detections;
   39.0 yr vs 45.26 yr span) - SUBSTANTIATED as a dossier defect.**
   Both numbers are real but differently scoped: 19 and 39.04 yr are
   the statistic's early window (year <= 1935); 25 good detections
   span 1895.40-1940.66 (45.26 yr) overall. The dossier's Section 1
   presented the early-window figures as the whole-sample figures.
5. **Pre-1950 non-stationarity: the deep detection rate collapsed
   4.6x in the 1930s-1940s (28.6% to 6.2%), so the 1950 boundary is
   arbitrary - SUBSTANTIATED from the dossier's own table.** The
   "vanishing" is the tail of a detection-rate decay that began two
   decades earlier, the classic signature of an entry whose
   detections depend on a shrinking subset of favorable plates -
   consistent with the blend-assignment mechanism in ruling 2.
6. **The last-detection plate mc 31030 is itself a flagged blend row
   (CASE_B_BLEND + LARGE_DRAD + UNCERTAIN_CATALOG_MAG, none in the
   standard mask) - SUBSTANTIATED.** The dossier decoded the flags
   but did not weigh them; the candidate's anchor detection is
   exactly the class of row the blend hypothesis predicts.
7. **The rh 15320 cutout statistic shows no clean absence -
   SUBSTANTIATED** (the dossier itself recorded it as indecisive).
   With the clump unresolved at 5-13 arcsec, the center statistic
   cannot separate the entries; the critique's PSF-wing reading is
   plausible but not needed given ruling 2.
8. **The APASS kill rule (|stdmag - M_early| < 1.0) cannot by itself
   exclude a genuine long-duration fade-and-return - SUBSTANTIATED
   as a general caveat, moot here.** The kill does not rest on the
   rule alone: there is no Gaia counterpart at the candidate's
   position at all, and the flux is demonstrably present on late
   plates under the neighboring entry. Noted for future dossiers:
   the cross-match kill should cite the Gaia geometry, not just the
   APASS magnitude agreement.
9. **VSX route failed twice (RemoteDisconnected; HTTP 403) -
   recorded, moot.** Novelty was never established and is irrelevant
   post-kill; the route failure is logged in the run report.

## Screen upgrades recorded

- Cut 6 (source-splitting) must check **every** refcat entry within
  the separation-cut radius (15 arcsec), not only the nearest -
  specifically any entry brighter than the candidate. A candidate
  whose brighter neighbor's light curve is unexamined is not
  dossier-ready.
- Dossiers must reconcile the screen record's early-window
  statistics (year <= 1935 scope) against the decade table before
  quoting a detection fraction or a predicted late yield.
- Cross-match kills should state the Gaia geometry (counterpart
  presence/absence and separations), not only the APASS magnitude
  agreement.

**Disposition: candidate CLOSED.** Nothing about this source is a
discovery; it is a calibration case for blended refcat clumps, in the
same family as the Dec 21 bright-end case but with the opposite cut
signature (here the raw table itself is nearly empty late, because
the detections live under the neighbor's name).
