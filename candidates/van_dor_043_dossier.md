# Vanished-star dossier: APASS_J040645.5-515702 (field dor, local_id 43)

Program C piggyback on the 2026-12-23 DASCH dimming batch 10.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J040645.5-515702 at RA 61.68959, Dec -51.95050
(stdmag 12.76, color 0.47999998927116394) was detected on DASCH
plates from 1889.7 to 1948.6 and never
afterwards, despite 114 deep plate opportunities
(104 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1891; raw detections 120; good
  (post-cut) detections 60.
- Early: 43 detections; early deep detection fraction
  0.14; early median mag 12.74.
- Late: 0 detections (0 bright,
  0 faint) on 144 rows.
- Cut chain on detections: standard AFLAGS rejected
  45, separation >15 arcsec rejected
  2, SUSPECTED_DEFECT rejected 13.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: APASS_J040647.6-515701 at 19.7
  arcsec.
- Refcat entries within 15 arcsec (cut 6): none within 15 arcsec.
- Expected late detections if unchanged: 14.55
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 4 | 2 | 1 | 3 |
| 1890 | 51 | 27 | 11 | 14 |
| 1900 | 228 | 42 | 12 | 16 |
| 1910 | 134 | 4 | 1 | 2 |
| 1920 | 136 | 80 | 3 | 3 |
| 1930 | 345 | 147 | 11 | 11 |
| 1940 | 849 | 427 | 5 | 11 |
| 1950 | 55 | 32 | 0 | 0 |
| 1970 | 15 | 11 | 0 | 0 |
| 1980 | 74 | 71 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.2, 'G': 12.2, 'bprp': 0.64}, {'sep': 20.0, 'G': 11.61, 'bprp': 0.9}, {'sep': 23.3, 'G': 19.9, 'bprp': 2.15}]

Nearest source: 0.15 arcsec, G = 12.20479; proper motion
7.8 mas/yr (1950-to-Gaia-epoch displacement
0.5 arcsec; displacement since the last DASCH
detection 0.5 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field dor, 142 sources are
screenable-early; only 1% of them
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


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 2 raw detections after 1948.6 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1948.62, mag 12.90, a26462. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1948.62 (a26462), and no post-cut detection exists at any later date. The generator template is fixed.
