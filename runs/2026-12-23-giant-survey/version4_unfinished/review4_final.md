# Final review of version 4 before its frozen run (14:19, Dec 24)

A separate Claude agent, which wrote none of the code, reviewed the finished search against `design.md`. **Verdict: the search is sound, but not ready to lock** until these were fixed:

1. The frozen development run could be repeated almost unseen. Now a second start needs a stated reason, and every start is recorded in the lock.
2. The code and the design disagreed on when a fade "needs" its missing nights. The design was reworded (A4).
3. Survey tables could use older plate colors than the lock. The survey run now stops if they differ.
4. The locked pass mark wasn't enforced against the test set's copy. It is now.
5. Unknown camera names in the test set could crash the search mid-run. They're now checked first.

**Checked and sound:** the order of choosing G and then the depths; every fix asked for by the first review; a 22-star set with 0 to 10 neighbors, thin data and missing values; memory and number limits in the C code.

**Repeated fades.** In made-up stars with four to eight fades, 3,100 of 3,171 testable fades were found. 51 gave no event, 16 were in stars set aside as periodic, and 4 were found but scored as misses.
