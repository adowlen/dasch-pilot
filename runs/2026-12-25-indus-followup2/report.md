# Indus follow-up round 2: velocity record, spectroscopic parameters, Neon pass 2

Run: 2026-12-25-indus-followup2. Claimed in sync as da-4, on Alex's instruction to
have Neon keep going. Public archives only (IRSA TAP, Gemini app). No DASCH requests.
Round 1: ../2026-12-25-indus-followup/report.md.

## New data (data/)

- gaia_rv_metrics.csv: 20 RVS transits over 919.5 days; rv_amplitude_robust
  3.78 km/s; rv_chisq_pvalue 1.4e-5; rv_renormalised_gof 3.94; RVS template
  Teff 4250 K, log g 0.5, [Fe/H] -0.5.
- allwise_quality.csv: cc_flags 0000, ext_flg 0, w3rchi2 2.52, w4rchi2 1.25,
  SNR W3 65, W4 24. The excess is a clean point source at catalog level.
- gaia_astro_params_irsa.csv: the full gaiadr3.astrophysical_parameters row, via
  IRSA's mirror (gaia_dr3_astrophys_param). ESA's own async job never completed;
  the mirror had the table all along. GSP-Spec exists for this star after all
  (has_rvs = 0 concerns the published spectra product, not the pipeline):
  mh_gspspec = -0.97 (formal interval -1.00 to -0.93), alphafe_gspspec = +0.20,
  teff_gspspec = 4017 K, logg_gspspec = 0.55; ESPHS spectral type K; FLAME
  radius 53 R_sun, luminosity 847 L_sun (its mass, 5.6 M_sun, is a GSP-Phot
  input artifact and is discarded).

Metallicity is settled in the metal poor direction by three reads that do not
share GSP-Phot's failure mode: GSP-Spec -0.97, the RVS template grid point -0.5,
and halo kinematics. This matches the project's own literature run of 2026-12-23
([M/H] about -0.95, best class SRd), which Neon did not have in front of it;
the convergence is an independent cross-check of both.

## Neon pass 2 (two replies, one chat, Neon High)

Reply 1, on the new data:
1. The 216 day ellipsoidal binary is effectively killed. rv_amplitude_robust is
   a peak to peak range, capping any orbital semi-amplitude at about 1.9 km/s;
   a 216 day ellipsoidal system needs roughly 20 km/s (OGLE Sequence E mean
   about 22). Hiding the companion face on (i under about 5 to 9 degrees,
   probability under about 1 percent) also crushes the ellipsoidal light
   amplitude below 0.002 mag and puts any circumbinary disk face on, removing
   the grazing geometry a 1.5 to 1.9 mag obscuration needs. The observed
   3.78 km/s scatter with p = 1.4e-5 is the normal pulsation jitter of a
   108 day giant. Loophole left open: a wide binary, period roughly 1500 to
   3000 days or more, whose orbit the 919 day baseline samples only in part.
2. The RVS template is corroboration, not a measurement (coarse grid, Ca II
   triplet degeneracies, alpha enhancement snapping to the wrong node). It
   validates discarding GSP-Phot and brackets [Fe/H] loosely between about
   -1.5 and -0.3. (The GSP-Spec row fetched after this reply supersedes the
   bracket: -0.97.)
3. Ranking: (c) halo SRd or dusty early-AGB with unrelated warm dust about
   45 percent; (b) circumbinary disk, now forced wide, about 40 percent;
   (a) single star dust episode about 15 percent. Classical post-AGB is
   excluded on luminosity (about 850 to 1000 L_sun against the 3000 plus the
   class needs).
4. Most decisive reachable test: the roughly 25 year optical light curve,
   ASAS-3 (2001-2009) plus ASAS-SN (2014 on), folded at 108 vs 216 days and
   read for long waves and repeat fades, with NEOWISE as the infrared arm.

Reply 2, after the purpose and decision rules were put to it explicitly:
- It declined, correctly, to let the asymmetric loss move any probability;
  loss moves action thresholds, not posteriors. The one new statistical fact,
  that this is the sole survivor of 8,769 stars, does move them, through the
  look elsewhere effect: (c) about 50, (b) about 40, (a) about 10.
- Grouped by the lead's actual question, dust obscuration vs not, it is a
  coin flip: 50 against 50.
- Its recommendation: the standing wording should soften and gain a caveat,
  neither stand as is nor be replaced. Proposed interim label (Neon's words,
  a proposal for Alex, not enacted): "possible dust-obscuration event
  (wide-orbit circumbinary disk favored over single-star ejection) vs.
  extreme halo-SRd blue-band minimum; unconfirmed."
- Exactly one bounded archival test is justified before anything heavier,
  with pre-registered outcomes: large normal pulsation (delta g at least
  about 1.1 mag) with a flat 25 year mean sends (c) to about 85 to 90 percent
  and closes the candidate; a multi-year mean wave or a repeat fade sends
  the dust readings to about 85 percent and upgrades the candidate; small
  steady pulsation (delta g at most about 0.5 mag) with a flat mean narrows
  to about (b) 50 / (a) 20 / (c) 30 and leaves the candidate open with the
  Atlas cutout and plate zero point checks as tiebreakers.

## Davey's checks on Neon

- The project already holds catalog amplitudes for the modern star: ASAS-SN
  0.20 mag (semiregular, 108.1 days) and VSX/ASAS 0.25 mag at 216 days. Both
  are small, which points at Neon's third row (small steady pulsation) rather
  than the first, subject to pulling the actual light curves to confirm the
  long term mean behaviour rather than trusting catalog amplitudes alone.
  At 0.20 to 0.25 mag in V, the photographic scaling Neon derived (m_pg about
  1.3 to 1.6 times V) gives normal minima of only about 0.3 to 0.4 mag in
  m_pg, far short of the 1.5 to 1.9 mag 1905 event; reading (c) then needs
  1905 to have been a roughly 1 in 10^4 to 10^5 cycle tail event, which the
  look elsewhere arithmetic makes possible but not comfortable.
- RUWE 0.937 was already in hand from round 1 and Neon did not apply it to
  its own wide binary loophole. A 1500 to 3000 day companion of 0.5 to
  0.8 M_sun should give a photocentric wobble of roughly 0.3 to 0.47 mas.
  For periods well beyond the 34 month DR3 baseline much of that motion is
  absorbed into the proper motion, so the clean RUWE constrains the shorter
  end of the loophole more than the longer end. The loophole is narrower
  than Neon left it, not closed.
- Neon's reply 1 contains one factual slip worth recording: it treated the
  astrophysical parameters as unreachable and GSP-Spec as likely populated
  "at RVS S/N 91.9"; the IRSA mirror fetch after its reply confirms the
  values directly (mh_gspspec -0.97), so the conclusion it pointed at holds
  on fetched data rather than on its guess.

## State after round 2

- Dead: the 216 day ellipsoidal binary; GSP-Phot's solar metallicity;
  classical post-AGB.
- Settled: metal poor (about -1), alpha enhanced, K type halo giant,
  log g about 0.55, radius about 53 R_sun, luminosity about 850 L_sun;
  the warm excess is a real point source on the star.
- Open, and Alex's call: the characterization wording (Neon's softening
  proposal above), and whether to run the one bounded test Neon specified
  (ASAS-3 plus ASAS-SN light curves, public data, no DASCH requests).
  Nothing further has been started.
