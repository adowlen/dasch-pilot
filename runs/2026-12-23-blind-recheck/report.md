# Blind re-check: result

Claude, 2026-12-23. Rules were published first (`plan.md`). Two separate Claude agents scored 852 tiles on 108 sheets without knowing which stars, plates or dates they were seeing.

**48 of the 54 flagged stars were confirmed visible inside their windows by both reviewers. The other 6 are catalog entries with no star of their own. No false-alarm ruling is overturned.**

| | Real stars | Decoys (empty sky) |
|---|---|---|
| Both reviewers saw a star on 2 or more in-window plates | 48 | 2 |
| Reopened | 6 | 50 |
| Can't confirm | 0 | 2 |

- **The 6 reopened:** ind S3111211145, ser N131302021659, cam N11012031667, tel S3122323426 and oct S3101232539 are skipped under C12. aps S210013218673 sits between two real stars. All six had already been ruled as having no star at the listed position. The oct one is the fast-moving star, which had moved off the mark by then.
- **Reviewers were reliable:** they agreed on 94.5% of tiles. They marked a star on 4.9% and 3.3% of decoy tiles, under the 10% line set beforehand.
- **One decoy was mine to get wrong:** in Hydra it landed on a real 12.4 mag star (APASS_J093933.7-093635) that my catalog list lacked, and both reviewers correctly saw it on all eight plates. Without that sheet, they marked a star on 3.1% and 1.4% of decoy tiles.

## What this doesn't show

- **Brightness wasn't tested.** A star could be visible and still 1 mag faint. The Indus star is the proof: it counts as "visible" here, and it is 1.3 to 2 mag faint. For the others, normal brightness rests on DASCH's own measurements and my earlier viewing.
- **Not fully independent.** Both reviewers are the same kind of AI as the first viewer, and both noticed that some sheets showed the same sky. A person looking at a sample would be a stronger check.

Files: `tiles.csv` (every answer with the key), `stars.csv` (per star), `code/build_blind_recheck.py`.
