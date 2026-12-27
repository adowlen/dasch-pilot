# Stage 5.2 plate inspection, top 5 of the v5 Channel 1 queue (2026-12-26)

Executed 2026-12-26 (evening, MST) under Alex's approval given in the
Space ("Check the top 5 first"). Plan and decision rules:
runs/2026-12-26-v5-run/stage52_prep.md, applied unsoftened. A candidate
dies if the star is at normal brightness on >= 2 faint nights, if a
plate defect sits on the star, if the signal resolves as a blend, or
if the whole field dips on the same plates. Escalation requires the
star visibly faint at dossier depth on >= 3 faint nights with clean
bracketing plates and steady neighbours; escalation leads to Stage
5.3 blind re-measurement and Helium critique, never to a claim.

## Method

Starglass cutouts (daschlab, 835x835 px) for the planned faint nights
plus bracketing normal nights in each candidate's best series. Per
night, the plate used is the deepest plate of that night in that
series with a sane pipeline magnitude (v5 nights collapse same-night
plates to a median). Each cutout was measured independently of the
DASCH pipeline photometry: WCS-registered aperture fluxes (r = 5 px)
for every refcat star in frame; the target's residual is computed two
ways - (A) against isolated neighbours within +-1.0 mag (saturation-
matched witnesses), (B) against a robust local log-flux/mag fit over
neighbours within +-2.0 mag - and the decision quantity is the
differential resid(faint) - resid(bracket) for the same star, which
cancels each star's constant catalog offset. Zoom renders of every
plate were also inspected by eye. Scripts: inspect_top5.py,
reanalyze.py, measure2.py in this directory; per-plate numbers in
measure2.json / reanalysis.json; zooms in png/.

## Request tally

25 cutout requests of the 150 cap (23 delivered, 2 null returns for
lib b 63581, whose cutout the service does not return; a substitute
faint night was used for lib_src_0133 instead). One selection error:
gru faint night 1944.467 first pulled plate am 23843 (a same-night
plate whose pipeline row carries no magnitude); the evidence plate
is am 23844, pulled as a correction and counted here. Evidence
cutouts per candidate: gru 5, tel 5, lib_0133 4, lib_0118 4, ind 4.

## Verdicts

### 1. gru_src_0018 (APASS_J223706.0-492519) - REJECTED_ARTIFACT (blend)
Plates: faint am 21721 (1941.425), am 23844 (1944.467), am 26404
(1947.602); brackets am 21061 (1940.745), am 28065 (1950.761).
The image at the catalog position is a merged pair on every usable
plate: the target (stdmag 12.7) and a neighbour of stdmag 12.8 about
36 arcsec north, their images touching/overlapping on the coarse am
patrol plates (annotated render: png/gru_annot_03208_am21721m0s0.
fits.png). Target axis ratio ~2.0-2.4 vs witness median 1.1-1.5.
Aperture flux at the catalog position does read fainter on the faint
plates (differential +0.4 to +1.0 mag by both methods) - that is the
merged pair's combined-light photometry moving, on exactly the one
series where the pair merges. The other series covering the window
show no fade (b: 45 nights, 0 faint, max resid +0.27; ax: 26 nights,
0 faint), so a real star-level fade is contradicted, and the
escalation bar (no blend) fails outright. Consistent with the
standing HIGH_RUWE flag (3.048). Dies as a blend.

### 2. tel_src_0189 (APASS_J201215.0-545913) - REJECTED_ARTIFACT (star normal on faint plates)
Plates: faint b 63716 (1938.720, dossier +1.37), b 63821 (1938.862,
+1.46), b 65447 (1940.432, +0.97); brackets b 61482 (1936.808) and
b 37704 (1907.499, pipeline mag exactly at the b-series baseline).
Measured differential vs brackets: ~0.0 mag by both methods on all
three faint nights (method A +0.00/+0.02/+0.03 against the 1907
bracket; method B within +-0.3 with no consistent sign). By eye the
target is a large saturated image on every faint plate, the same
size and darkness as on the brackets. The star is at normal
brightness on 3 of 3 faint nights; the b-series pipeline photometry,
not the star, was wrong. Dies under death rule 1, three times over.
This was the queue's highest duty cycle (f = 0.78) and deepest
median depth (0.97 mag): the plate images remove it completely.

### 3. lib_src_0133 (APASS_J152159.6-150456) - REJECTED_ARTIFACT (star normal on faint plates)
Plates: faint b 65793 (1940.641, +1.11, shared with lib_src_0118's
dossier), b 66356 (1941.255, +0.72), b 65222 (1940.274, +0.86,
shared; substituted for b 63581 / 1938.643, whose cutout the service
does not return); bracket b 58487 (1934.364).
Measured differential: +0.15 mag (method A, single witness; the
target is bright, stdmag 10.59, and comparably bright neighbours are
sparse in frame) against dossier depths of 0.72-1.11 mag. By eye the
target is a large saturated image on all three faint plates, as on
the bracket. Star at normal brightness on 3 of 3 faint nights. Dies
under death rule 1. On the shared plate b 65793 the image is trailed
but the target is at full brightness, so the shared night is not a
plate-level dip either; the fault is in the b-series photometry of
these plates, not in the plate images.

### 4. lib_src_0118 (APASS_J152121.3-153249) - REJECTED_ARTIFACT (star normal on faint plates)
Plates: faint b 65222 (1940.274, +0.55, shared), b 65836 (1940.658,
+0.92), b 73476 (1948.270, +0.63); bracket b 64107 (1939.235).
Measured differential: -0.01/+0.00/-0.04 mag (method A) and
-0.01/-0.05/-0.03 (method B) - zero on every faint night, by two
independent reductions. By eye the faint-plate images are identical
in size, darkness and even shape (same small eastward spike) to the
bracket image. Star at normal brightness on 3 of 3 faint nights.
Dies under death rule 1. The shared plate b 65222 (1940.274) shows
BOTH lib stars at normal brightness: no field-wide dip, and both lib
candidates die on their own images.

### 5. ind_src_0028 (APASS_J215654.0-544643) - AMBIGUOUS_HOLD (unchanged; pilot inconclusive)
Plates: faint b 36406 (1905.527, +0.71), b 40557 (1909.497, +0.89,
shared with ind_src_0162), b 28516 (1901.696, +0.39); bracket
b 27537 (1901.409).
The star is genuinely weak on the 1905 and 1909 plates (only a faint
smudge where the bracket shows a compact image), but the measured
differential is +0.22 to +0.42 mag (methods A/B), roughly half the
dossier depth, against witness scatter of 0.18-0.49 mag on these
century-old plates - not "visibly faint at dossier depth". The
1901.696 plate shows a diffuse, cloudy patch over the position
instead of a stellar image (defect-suspect), so that night counts
neither for nor against. Neither death rule (star NOT at normal
brightness on the two deep faint nights) nor the escalation bar
(>= 3 nights at dossier depth, clean plates) is met. The candidate
stays AMBIGUOUS_HOLD.
Cluster consequence (per the prep pack's pilot design): the pilot
neither convicts the ind early-1900s era (the two deep plates are
not defect plates and the star is weak on them) nor clears it (one
defect-suspect plate, depths below dossier). ind_src_0162 therefore
keeps its AMBIGUOUS_HOLD unchanged: no promotion, no demotion to a
single shared-plate check. Its shared plate with rank 5 (b 40557,
1909.497) was inspected at ind_src_0028's position only.

## Net

Top 5 decided: 4 killed (gru blend; tel, lib_0133, lib_0118 normal
on their faint plates), 1 stays ambiguous (ind_0028), 0 escalate.
No candidate goes to Stage 5.3, so no blind re-measurement and no
Helium critique are triggered by this run, and no discovery or
confirmed-fade claim is made for anything here. Of the 17-queue:
12 remain unexamined (ranks 6-17, with ind_src_0162's status
unchanged by the pilot), 66-20 = the full-queue budget arithmetic in
the prep pack is superseded by the actual spend of 25 requests;
125 of the 150 cap remain.
