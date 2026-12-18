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
| 7 | Organiser | A new leaf hung on a graceful line (leaf in the new end slot) can be absorbed in at most 4 swaps. | Observation (all trees on 4 to 7 dots, every graceful line, every leaf position; 8 and 9 dots sampled, 20 lines per tree) | `python3 src/leafrepair.py 7`, `python3 src/leafrepair.py 9 20` |
| 8 | Organiser | ...and 2 swaps are enough. | Fails (smallest: 6 dots plus a leaf needs 3). At 24 and 40 dots, 10 of 10 games checked need more than 2. | same commands; sizes 24 and 40 from a one-off exact two-swap check, not yet a repo command |
| 9 | Alder, Birch, Cedar (moves smoke test, 18 Dec) | Told to minimise swaps, all three wrote the same rule: try swaps without playing them, play the best, do not undo recent ones. All three said the format measures search, not insight. | Observation (3 seats, 1 round) | rules in [smoke/](smoke/) |
| 10 | Alder, Cedar (leaf round, 18 Dec) | Best-swap rules with 100 looks per move absorb a leaf up to about 16 dots and fail from 24 up. Cedar: success is all-or-nothing (a handful of moves, or never), and moving the leaf or its parent almost never fixes it at 24+. | Observation (2 seats, practice set 1; Birch sat out) | `python3 tools/meet/leafkit.py run rule.py` |
| 11 | Alder, Cedar | Swaps are the wrong move for absorbing a leaf: want a flip (reverse a stretch; edge numbers inside it do not change) or a block shift. | untested | |
| 12 | Organiser (testing row 11) | For absorbing a leaf, a flip is no better than a swap; a shift (lift one dot out and insert it elsewhere) is the best single move: on 7 dots plus a leaf it finishes in one move 65% of the time against 49% for a swap, worst case 3 against 4. | Observation (all trees on 4 to 7 dots, every graceful line, every leaf position) | `python3 src/leafflip.py small 7` |
| 13 | Organiser | At 24 and 40 dots no move type contains the damage: of 10 games, none can be absorbed in one or two swaps or flips, and one of 10 in two shifts. | Observation (10 games, the stored 24- and 40-dot lines) | `python3 src/leafflip.py big` |
