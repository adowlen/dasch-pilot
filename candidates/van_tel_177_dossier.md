# Vanished-star dossier: APASS_J201147.0-543942 (field tel, local_id 177)

Program C piggyback on the 2026-12-23 DASCH dimming batch 12.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J201147.0-543942 at RA 302.94570, Dec -54.66170
(stdmag 13.89, color 0.5899999737739563) was detected on DASCH
plates from 1890.7 to 1949.7 and never
afterwards, despite 68 deep plate opportunities
(68 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 2727; raw detections 153; good
  (post-cut) detections 101.
- Early: 84 detections; early deep detection fraction
  0.42; early median mag 13.85.
- Late: 0 detections (0 bright,
  0 faint) on 192 rows.
- Cut chain on detections: standard AFLAGS rejected
  42, separation >15 arcsec rejected
  4, SUSPECTED_DEFECT rejected 6.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S312201012904 at 8.1
  arcsec.
- Refcat entries within 15 arcsec (cut 6): S31220102553 at 13.8 arcsec (stdmag 18.389999389648438); S312201012904 at 8.1 arcsec (stdmag 17.940000534057617).
- Expected late detections if unchanged: 28.42
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 4 | 0 | 0 | 0 |
| 1890 | 77 | 16 | 15 | 16 |
| 1900 | 367 | 40 | 32 | 37 |
| 1910 | 291 | 6 | 6 | 8 |
| 1920 | 254 | 52 | 3 | 5 |
| 1930 | 520 | 85 | 20 | 21 |
| 1940 | 1022 | 144 | 12 | 14 |
| 1950 | 42 | 8 | 0 | 0 |
| 1970 | 54 | 24 | 0 | 0 |
| 1980 | 96 | 36 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.1, 'G': 13.24, 'bprp': 0.75}, {'sep': 7.1, 'G': 20.45, 'bprp': 0.41}, {'sep': 8.9, 'G': 18.9, 'bprp': 0.7}, {'sep': 9.6, 'G': 19.62, 'bprp': 1.19}, {'sep': 13.5, 'G': 19.79, 'bprp': 0.97}]

Nearest source: 0.05 arcsec, G = 13.2362585; proper motion
3.4 mas/yr (1950-to-Gaia-epoch displacement
0.2 arcsec; displacement since the last DASCH
detection 0.2 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field tel, 300 sources are
screenable-early; only 3% of them
have their last detection before 1950 (median last detection
1989.7). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-7 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 2 raw detections after 1949.7 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1949.70, mag 13.75, b75069. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1949.70 (b75069), and no post-cut detection exists at any later date. The generator template is fixed.
