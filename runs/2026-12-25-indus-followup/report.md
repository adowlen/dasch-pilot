# Indus follow-up study: Gaia classification data and the WISE infrared record

Run: 2026-12-25-indus-followup. Claimed in sync as da-3. Plan: plan.md (written before
any fetch; its pre-stated outcome rules govern the readings below).
Target: APASS_J220044.7-542312 = 2MASS J22004469-5423121 = Gaia DR3 6509201371504803840.
Data: ESA Gaia TAP and NASA IRSA TAP only. No DASCH requests.

## What was fetched (data/)

- gaia_source.csv: the star's gaiadr3.gaia_source row, via IRSA's copy of the table
  (ESA's sync endpoint returned 503s and dropped connections all afternoon; the async
  endpoint accepted the astrophysical_parameters job but it sat in PENDING past a
  20 minute poll, so that table is still outstanding; with has_rvs = 0 it holds no
  GSP-Spec result in any case, only DSC probabilities and FLAME estimates).
- allwise_catalog.csv: AllWISE catalog row. cc_flags = 0000 (no contamination flags).
- allwise_mep.csv: 24 multiepoch photometry rows (2010 WISE epochs).
- neowise_singles.csv: 350 NEOWISE-R single exposures; 263 survive the quality filter
  (qual_frame > 0, saa_sep > 5, moon_masked = 0, errors < 0.25 mag).
- code/analyze_wise.py reduces the infrared record into 23 visits (clusters within
  60 days), 2010.3 to 2024.3.

## Gaia results

- has_xp_continuous = 1 and has_xp_sampled = 1: an XP spectrum exists.
  has_rvs = 0: no RVS spectrum, hence no Gaia spectroscopic classification exists;
  SIMBAD's bare LP* entry reflects a real absence, not an oversight.
- Parallax 0.2346 +/- 0.0132 mas (distance about 4.26 kpc), RUWE 0.937 (clean).
  Radial velocity 74.02 +/- 0.29 km/s. Proper motion (9.908, -11.914) mas/yr.
- Derived: total proper motion 15.50 mas/yr gives a tangential velocity of about
  313 km/s; at Galactic latitude about -48.7 degrees the star sits about 3.2 kpc
  below the plane. Total heliocentric speed about 322 km/s. These are halo
  kinematics by any cut, robust to the parallax zero point (about 280 to 290 km/s
  after a typical correction).
- GSP-Phot: Teff 4282 K, log g 1.28, [M/H] -0.06, A_G 0.40, photometric distance
  6.55 kpc (against the parallax's 4.26 kpc). The metallicity and extinction do not
  survive scrutiny: GSP-Phot [M/H] is documented to fail for metal poor luminous
  giants, A_G = 0.40 is far above the expected foreground at b = -48.7 degrees
  (about 0.05 to 0.10), and log g 1.28 at this luminosity implies a roughly
  2.3 solar mass star, inconsistent with an old halo giant. Working conclusion:
  the kinematics are trusted, the GSP-Phot metallicity is discarded. Whether the
  excess extinction is a fitting artifact or real circumstellar reddening today
  is an open, testable question (see next steps).

## WISE results, and a correction to the plan's framing

- Catalog: W1 7.946, W2 8.033, W3 6.769, W4 5.893; 2MASS K 8.029; K-W4 = 2.14,
  W1-W2 = -0.087, W2-W3 = 1.264.
- Time series: visit median W1 spans 7.899 to 8.045 (0.146 mag) over 14 years,
  W2 spans 0.105 mag, within visit scatter about 0.02 mag, linear trend
  +0.003 mag/yr, largest visit to visit jump 0.104 mag, W1-W2 steady between
  -0.06 and -0.12. The wander is consistent with the known 108 day pulsation
  sampled at random phases.
- Scope correction (from the Neon analysis pass, and correct): W1 and W2 measure
  the photosphere. The excess lives in W3 and W4 and corresponds to dust at
  roughly 250 to 400 K, which contributes under about 5 percent of the W2 flux
  and under half a percent at W1. A steady W1/W2 record therefore does NOT test
  the cool dust reservoir. What it does rule out is fresh hot dust (roughly
  700 K and up) forming during 2010 to 2024: zero events in 14 years, a 95 percent
  Poisson cap of 0.21 events per year, which is far weaker than the roughly
  90 year optical silence already on record. The plan's rule (b) survives only
  in that narrowed form. The cool shell itself is untested by this dataset.

## Independent analysis pass (Neon, per ruling da-2)

Gemini Neon (app, High) was given the dossier summary, the new data, and the
plan's pre-stated rules, and asked to be critical. Its challenges, in order of
weight:

1. The 1905 to 1906 ejecta cannot be the dust WISE sees. A shell expelled then
   at a typical 10 to 15 km/s would sit at about 220 to 330 AU in 2010, at an
   equilibrium temperature near 100 to 150 K, an order of magnitude too cold to
   produce the observed W3 to W4 excess ratio (which needs roughly 300 to 400 K
   dust at about 15 to 40 AU). The modern excess is therefore either much more
   recent than 1905, continuously replenished, or held in a long lived structure
   such as a circumbinary disk. Consequence: the K-W4 excess shows the star has
   warm dust near it now, but it can no longer be cited as straightforward
   support for the 1905 fade being a dust episode. The two facts are decoupled.
2. The period and luminosity sit off the standard LPV sequences. M_K is about
   -5.1, and a 108 day period there falls roughly a magnitude below the
   fundamental mode sequence; it lands near the ellipsoidal binary sequence,
   whose orbital periods are about twice the photometric period. VSX's listed
   216 day period, previously set aside as twice the true period with a wrong
   eclipse type, reads differently in this light: 216 days could be an orbital
   period and 108 days its ellipsoidal half. RUWE 0.937 does not exclude a
   1 to 3 AU binary at 4.26 kpc (0.2 to 0.7 mas of astrometric wobble).
3. The overall profile (halo kinematics, Teff about 4280 K, M_K about -5.1,
   108 day period, warm dust) matches a Population II SRd variable or a
   post-AGB star with a circumbinary disk better than a dust producing AGB
   giant. In a disk system, the 1905 to 1906 fade and the weaker 1895, 1907-08
   and 1924 dips could be disk edge obscuration events rather than single star
   dust puffs.
4. Hygiene: the W3/W4 excess should be vetted on the AllWISE Atlas images
   (centroids, point likeness) before further use. Partially answered already:
   the catalog row carries cc_flags = 0000.
5. The two cameras' fade depths (1.93 +/- 0.17 vs 1.49 +/- 0.19 mag) differ at
   1.7 sigma. If the passbands differed, the depth difference is a colour test
   of the fade (dust reddening vs grey occultation) that has not been exploited.

## Net assessment (Davey)

- Survives intact: the 1905 to 1906 fade itself (plate remeasurement), the halo
  nature of the star, the existence of a real warm dust excess near the star
  today (pending the Atlas image check), and the absence of any modern event.
- Weakened: the inferential chain "infrared excess, therefore dust producer,
  therefore the 1905 fade was dust." The middle link now needs the dust to be
  recent, replenished, or trapped, and the binary disk alternative explains the
  same facts at least as well.
- Unchanged by design: the characterization stays "probable dust episode,
  unconfirmed" until Alex rules otherwise. This run proposes, it does not enact.
  Two candidate revisions for Alex's call: (i) keep the wording and add the
  decoupling caveat; (ii) broaden to "probable circumstellar obscuration event,
  mechanism open (dust episode or disk), unconfirmed."

## Proposed next steps (not started; a new claim, Alex's word first)

1. The Gaia XP spectrum, which exists, read through externally calibrated
   catalogues (Zhang, Green and Rix 2023; Andrae, Rix and Chandra 2023) rather
   than GSP-Phot: metallicity, spectral class, carbon vs oxygen chemistry, and
   an extinction estimate to test the circumstellar reddening question.
2. AllWISE Atlas image cutouts for the W3/W4 vetting (minutes of work).
3. If the binary reading firms up: Gaia RV scatter metrics and any GALAH or
   RAVE archival spectrum.
