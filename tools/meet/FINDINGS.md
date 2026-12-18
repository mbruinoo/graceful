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
