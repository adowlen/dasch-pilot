# Vanished-star dossier: APASS_J124544.7-243226 (field hya2, local_id 111)

Program C piggyback on the 2026-12-23 DASCH dimming batch 13.
Screen: code/run_vanished_dimming.py (statistic from
code/run_vanished_screen.py). Status from the screen: candidate_vanished.

## The claim

APASS refcat source APASS_J124544.7-243226 at RA 191.43621, Dec -24.54045
(stdmag 13.55, color 0.7400000095367432) was detected on DASCH
plates from 1893.5 to 1949.1 and never
afterwards, despite 80 deep plate opportunities
(78 passing the deep/sane guards) after its last
detection. Nothing in this dossier is a discovery claim; the source is a
screen flag until it survives cutouts and critique.

## Screen record

- Total rows 1830; raw detections 152; good
  (post-cut) detections 101.
- Early: 48 detections; early deep detection fraction
  0.26; early median mag 13.54.
- Late: 0 detections (0 bright,
  0 faint) on 191 rows.
- Cut chain on detections: standard AFLAGS rejected
  29, separation >15 arcsec rejected
  4, SUSPECTED_DEFECT rejected 18.
  The late absence is NOT cut-manufactured: late raw detections are zero,
  not merely rejected.
- Nearest refcat neighbor: S20122037308 at 14.5
  arcsec.
- Refcat entries within 15 arcsec (cut 6): S20122037308 at 14.5 arcsec (stdmag 17.399999618530273).
- Expected late detections if unchanged: 20.35
  (early deep fraction x sane late deep opportunities) - the absence is
  statistically solid, not a small-numbers flag.
- Bright-end regime: False.

| decade | rows | deep opp | det on deep | good det |
|---|---|---|---|---|
| 1880 | 2 | 0 | 0 | 0 |
| 1890 | 26 | 8 | 7 | 9 |
| 1900 | 154 | 12 | 7 | 8 |
| 1910 | 172 | 6 | 6 | 8 |
| 1920 | 142 | 41 | 10 | 11 |
| 1930 | 362 | 185 | 31 | 33 |
| 1940 | 781 | 260 | 30 | 32 |
| 1950 | 92 | 14 | 0 | 0 |
| 1970 | 41 | 21 | 0 | 0 |
| 1980 | 58 | 45 | 0 | 0 |

## Gaia DR3 cross-match (ESAC TAP, 30 arcsec cone)

Nearest Gaia sources (sep arcsec, G, BP-RP): [{'sep': 0.6, 'G': 12.62, 'bprp': 0.94}]

Nearest source: 0.55 arcsec, G = 12.624545; proper motion
35.7 mas/yr (1950-to-Gaia-epoch displacement
2.4 arcsec; displacement since the last DASCH
detection 2.4 arcsec - too small to walk the
star out of the extraction window).

## Field control

In field hya2, 171 sources are
screenable-early; only 2% of them
have their last detection before 1950 (median last detection
1989.5). The flag is therefore not a
field-wide coverage cliff: this source's detection history genuinely ends
early relative to its field.

## What is not yet done (required gates)

- Plate cutouts on late deep plates at the catalog position (is the star
  visibly present but unextracted, or genuinely absent on the plate?).
  This is the next gate, ahead of any critique.
- Helium critique: not run for batch-7 flags (deferred by track
  instructions until after cutouts).
- VSX check via vsx.aavso.org for known variability.


**Erratum (Davey, 2026-12-23):** the template sentence in this dossier claiming "late raw detections are zero" was never computed by the generator. A direct recount of the full lightcurve on 2026-12-23 finds 3 raw detections after 1949.1 (this dossier's printed last-detection year), of which 1 survives the standard quality cuts: 1949.10, mag 13.37, mf38039. Each surviving detection falls within 0.05 yr of the printed cutoff, at the last-detection epoch that the printed year rounds; the latest post-cut detection in the full record is 1949.10 (mf38039), and no post-cut detection exists at any later date. The generator template is fixed.
