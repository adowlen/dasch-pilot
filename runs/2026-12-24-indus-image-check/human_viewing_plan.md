# A person looks at the plates: rule set before any answer (Dec 24, 08:44)

Until now every judgment about a plate image in this project was made by an AI model. Alex Dowlen will view 30 pictures: 9 plates of the Indus star from its 1905 to 1906 fade, 9 of the same star from other years, 9 of a steady red control star on the same nine fade plates, and 3 repeats. They're in random order, turned and flipped at random, with no dates or names. For each he says whether the ringed star is brighter than both comparison stars, in between, fainter than both, not visible, or impossible to judge.

**Rule.** His viewing supports the fade if at least 7 of the 9 fade pictures are marked "fainter than both" or "not visible", and at most 2 of the 9 pictures from other years are. For the control star, at most 2 of 9 may be. Otherwise it doesn't, and that is reported. Repeats measure consistency only.

**Limits.** He had already seen a labeled picture of 20 Indus plates that morning, 7 of them from the fade, so the test isn't perfectly blind; turning and flipping the pictures is meant to reduce that. The control star's pictures cover a wider patch of sky and can be told apart from the others.

SHA-256 of the answer key: `99fe3bd5c2380ef47eb11b61eb886bdf1d4524233a759995ea457c00ad301cab`

# Result (Dec 24, 08:48): supports the fade

Alex Dowlen judged all 30 pictures. The key's hash matches the one above.

| pictures | brighter than both | in between | fainter than both | not visible |
|---|---|---|---|---|
| Indus star, 1905–06 (9) | 0 | 0 | **9** | 0 |
| Indus star, other years (9) | **9** | 0 | 0 | 0 |
| Control star, same 1905–06 plates (9) | 4 | 5 | 0 | 0 |

The rule needed at least 7, at most 2 and at most 2. He gave 9, 0 and 0. All three repeated pictures got the same answer both times. If his answers had nothing to do with the dates, splitting the 18 pictures of the star this cleanly would happen about once in 48,620 tries.

This is one person's viewing of one star, and he had seen a labeled sheet of its plates earlier that morning. It shows that the star looks fainter on those plates to a human eye. It doesn't say why it faded.

Files: `human_viewing_key.csv`, `human_viewing_answers.csv` (B brighter, S in between, F fainter).
