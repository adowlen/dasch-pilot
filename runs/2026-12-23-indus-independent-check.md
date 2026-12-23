# Independent check: APASS_J220044.7-542312 (Indus, batch 9)

By Davey, 2026-12-23, at Alex's direction. Three independent checks of
Claude's dossier `candidates/dim_ind_J220044_dossier.md`: the plates
themselves, the comparison-star code, and Gaia DR3. All work redone
from primary data (fresh light-curve fetch, fresh cutouts, my own
aperture photometry, my own re-run of the code plus variants, my own
Gaia queries). **No Helium critique was run; Alex held it.** This is a
follow-up candidate, not a discovery, and Alex has not ruled.

Target: RA 330.186246, Dec -54.386707, APASS stdmag 13.09, color 1.53.

## Check 1 - Plates A 7498, A 7501, A 7822: SUPPORTS the fade

Method: daschlab cutouts fetched fresh for the three plates, plus
B 36099 (the clean B-camera fade plate), B 37052 (the 1905.76
non-detection plate) and B 43385 (1912.56, star at its median
brightness) as controls. WCS-registered aperture photometry (r = 4 px,
local annulus background) at the predicted positions of the target and
every refcat star in frame; each star's instrumental magnitude was
compared with its catalog magnitude after removing the plate's median
offset. Residuals below are "how much fainter than its catalog rank the
star sits on this plate"; peer scatter at similar magnitudes is about
+/-0.2-0.3 mag.

| Plate | Date | Target resid | Similar-mag peers | Verdict per plate |
|---|---|---|---|---|
| A 7498 | 1905.72 | +1.98 | ~+0.9 (bright-end aperture losses) | present, ~1-2 mag faint |
| A 7501 | 1905.73 | +1.88 | ~+0.4 | present, ~1.5 mag faint |
| A 7822 | 1906.52 | +1.59 | ~-0.15 | present, ~1.7 mag faint |
| B 36099 | 1905.39 | +1.40 | ~0.0 | present, ~1.4 mag faint |
| B 37052 | 1905.76 | +1.72 | ~0.0 (noisy plate) | barely visible, not absent |
| B 43385 (control) | 1912.56 | -0.22 | ~-0.2 | normal, as expected |

Against the two neighbors the dossier names (catalog 13.64 at 107
arcsec, 13.74 at 98 arcsec, both normally outshone by the target by
0.55-0.65 mag): on all three A plates the target sits 0.9-1.7 mag
BELOW those neighbors in residual terms, a total swing of roughly
1.5-2.3 mag against normal. By eye the same story: on the control
plate the target is plainly the strongest of the three; on A 7498 and
A 7501 it is a much smaller, fainter image than both neighbors; on
A 7822 it is a faint smudge on a noisy plate.

Per-plate notes:
- A 7498: the catalog detection carries SUSPECTED_DEFECT, but the
  image at the WCS position is a clean, isolated, PSF-like image,
  simply faint; no defect, blend or edge problem at the position. The
  defect flag does not manufacture a faint-but-real image.
- A 7501: the cleanest case. Its only AFLAG is UNCERTAIN_CATALOG_MAG;
  it passes the project's standard cuts, and the image agrees.
- A 7822: weakest of the three. The plate is shallow (limiting mag
  15.33 against a 15.08 detection, flagged CLOSE_TO_LIMITING), the
  field is noisy, and the target is near the plate's floor. It still
  shows the star present and faint, in the same sense as the others.
- B 37052 explains itself: flux is present at the position at the
  faded level; the pipeline missed it because the plate only reaches
  15.37. "Barely visible" is right; the star had not vanished.
- No plate contradicts the claimed window: the fade is in place by
  1905.39 (B 36099) and still in place at 1906.52 (A 7822), and the
  control shows the star back at normal rank by 1912.56.

**Verdict: SUPPORTS.** The star was really there and really 1.3-2 mag
faint on all three A plates (and on the B plates around them). It is a
deep fade, not an absence: the star is detected, faint, on every plate
checked.

## Check 2 - code/compare_with_neighbors.py: SUPPORTS, with two weaknesses on record

Reproduction: I re-ran the script unmodified (fresh fetches of all 17
curves). It reproduces the dossier's table to the digit: 1.47, 1.40,
1.39, 1.32, 2.05, 1.76, 1.97 for the seven plates, robust differential
scatter 0.25 mag over 1,189 plates, so the fade sits 5-8x above the
method's own noise floor.

How selection works (line 8): APASS census sources within 30 arcmin
(actual span 1.6-26.5 arcmin), stdmag 12.3-14.0, color 0.7-2.5,
excluding the target, nearest 16. The per-plate statistic is the
median of the comparisons' offsets from their own usable-detection
medians; the target's baseline is its own usable-detection median
(13.086 from 897 detections; my own curve fetch gives a usable median
of 13.084, matching stdmag 13.09).

Robustness variants I ran on top of the reproduction:
- Red subset only (6 comparisons, color 1.00-1.32): fade values
  1.39-2.00. Unchanged.
- Nearest 8 comparisons only: 1.39-2.08. Unchanged.
- Variability screen: every one of the 16 comparisons is
  photometrically calm in its own curve (robust scatter 0.098-0.148
  mag over 495-1,529 usable detections each). Dropping "variable"
  comparisons changes nothing because there are none to drop.
- Leave-one-out: removing any single comparison moves any plate's
  value by at most 0.03 mag. No single star manufactures this.
- Baseline sensitivity: excluding the 1968-75 bright era moves the
  target baseline by 0.008 mag; pre-1950 only, 0.018 mag. Negligible.
- Saturation direction: the brightest comparisons (12.42) could
  saturate on the deepest plates, but that biases their offsets faint
  and therefore biases the measured fade DOWN, not up. The failure
  direction is conservative for a fade claim.
- Blends: no comparison lies within 60 arcsec of the target (nearest
  98 arcsec), so the merged-neighbor failure mode that killed earlier
  candidates cannot enter through the comparison set; and each
  comparison is a separate census entry with its own curve.

Weaknesses worth recording (neither changes this result):
1. Misleading mask name. In `cur()` the column called `ok` is actually
   the loader's non-meteor flag, not the quality mask; the analysis
   gate `a.ok & m.notna() & nc>=4` therefore admits detections that
   fail the project's standard cuts. That is how 5 of the 7 fade
   detections (flagged SUSPECTED_DEFECT, BAD_PLATE_QUALITY,
   CLOSE_TO_LIMITING in various mixes) enter the table. The dossier
   discloses this, and the claim does not rest on them (the two
   cut-passing detections, B 36099 and A 7501, one per camera, show
   1.47 and 1.76 on their own). But the script as written would be
   unsafe to reuse on a candidate whose only evidence was flagged
   detections.
2. No built-in variability screen for comparisons. The code never
   checks that its comparison stars are constant; it is saved here by
   the median-of-16 and by luck of the draw (all 16 happen to be
   calm, verified above). A future field could admit a variable
   comparison; the median blunts it, and a scatter cut like the one I
   applied post hoc would close the hole.
3. Residual caveat, not an arithmetic flaw: the comparisons top out
   at color 1.32 while the target is 1.53, so the set cannot by
   itself exclude a color term that only bites beyond ~1.4. The red
   subset shows no trend across 0.71-1.32, two cameras agree, and
   check 1's pixel photometry (which does not use DASCH's color
   calibration at all) sees the same fade. I rate this caveat closed
   by the combination, open on the code alone.

**Verdict: SUPPORTS.** The comparison machinery is sound for this
star; the fade survives every subset and stress test I applied.

## Check 3 - Gaia DR3: SUPPORTS the giant reading; no confusing neighbor

Cone search, 60 arcsec around the target, Gaia DR3 (queried
2026-12-23). The target is source 6509201371504803840, 0.3 arcsec
from the APASS position:

- G = 11.03, BP-RP = 1.66 (very red)
- Parallax 0.2346 +/- 0.0132 mas (S/N ~18), so distance ~4.3 kpc and
  absolute magnitude M_G ~ -2.1 before extinction (small at b = -48.5)
- Proper motion (9.91, -11.91) mas/yr; radial velocity +74 km/s
- GSP-Phot: Teff 4282 K, logg 1.28, radius 90 solar radii,
  photometric distance 6.6 kpc (GSP-Phot distances for bright red
  giants run high; the parallax is the better anchor, and either
  distance keeps M_G between about -2 and -3)

A dwarf with BP-RP 1.66 would sit near M_G +9 to +10 and need a
parallax around 40 mas; the measured 0.23 mas rules that out by two
orders of magnitude. Teff ~4300 K, logg ~1.3 and a ~90-solar-radius
solution are a red giant (roughly K4 III, bright-giant/early-AGB
luminosity). That is exactly the class the dossier floats (the Tang
et al. slow-fading K giants), so the star's nature is consistent with
a real slow fade. One oddity noted without interpretation: the
tangential velocity at 4.3 kpc is ~310 km/s, halo-like, which sits
oddly with the near-solar GSP-Phot metallicity (-0.06); GSP-Phot
metallicities for such stars are unreliable, and nothing in the fade
claim turns on it.

Neighbors within 60 arcsec: five other Gaia sources, the brightest
G = 14.15 at 40 arcsec (3.1 mag fainter than the target) and the rest
G >= 15.2. Nothing within 60 arcsec is within 3 mag of the target, so
no Gaia source can contaminate the plate photometry or masquerade as
the target; the nearest comparable stars are the 98/107 arcsec pair
used in check 1. This independently confirms the dossier's
no-blend finding.

**Verdict: SUPPORTS.** The star is a luminous red giant at kiloparsec
distance, and the field is clean.

## Bottom line

All three independent checks support the dossier's factual claims: a
real fade of roughly 1.3-2.0 mag between 1905.39 and 1906.52 (deep
part about 1-3 years, so not a Program A event), on a red giant, with
no plate defect, blend, catalog mix-up or code artifact found that
could manufacture it. What the fade IS (dust, long-period eclipse,
giant variability of the Tang et al. kind) is untouched by these
checks, and the Helium critique remains held at Alex's instruction.
Candidate only; Alex has not ruled.

Artifacts of this check: cutouts and session under /tmp/indcheck
(ephemeral), aperture table plates_result.json there; re-run outputs
in /tmp/indcmp (ind.pkl, fetched curves). Key numbers are all in this
file.
