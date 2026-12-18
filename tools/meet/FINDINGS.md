# Tree meet: findings ledger

One line per claim a seat makes. A seat sends a claim to the organising session (the "desk");
the desk throws it at trees, checks it against the notebook, and writes the outcome here.
Survivors are passed to the main notebook session for a literature and novelty check.
Status words are the notebook's (Proved / Classical / Conjecture / Observation / Fails);
"untested" means nobody has run it yet.

| # | From | Claim, in one sentence | Outcome | How it was tested |
|---|---|---|---|---|
| 1 | A, C (independently) | Random-swap search does better on big trees when it almost never accepts a worse position. | Observation (one 150-dot tree, two seats) | Their own runs in [dryrun/](dryrun/); not re-run by the desk. |
| 2 | A, B (independently) | About half the dots are leaves, and once the inner dots are placed the leaves are a matching problem. | untested | |
| 3 | B | A parent-first build that uses big edge numbers first dies on late dots: the numbers left are small and the free slots are scattered. | untested (B's own guess; it did not measure) | |
| 4 | Author (from two recorded 12-dot games) | Every tree has a graceful line with a most-connected dot on the wall (slot 0). | Observation (all trees on 4 to 12 dots) | `python3 src/hubwall.py 12`; the main session reports n ≤ 15 from its own run. Not new: it follows from the conjectured classification in Van Bussel, *0-centred and 0-ubiquitously graceful trees*, Discrete Math. 277 (2004) 193–218, where the only dots that cannot take slot 0 have one or two neighbours. Main session's view: too weak alone as an induction hypothesis (adding a leaf at the hub is always fine; adding one elsewhere is not controlled). |
| 5 | Author (same games) | ...and that dot's most-connected neighbour can take the far wall. | Fails (smallest: the path on 4 dots) | `python3 src/hubwall.py 11` |
| 6 | Cedar (seat C) | The last repeat is the hard part: at 300 dots, random-swap search finds solutions only in a narrow temperature band (about 0.08 to 0.10), and hotter runs never get below about 25 repeats. | untested (one tree, four seeds, its own runs) | To test: same schedule on other random 300-dot trees. |
