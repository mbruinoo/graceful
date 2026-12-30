# Open by the model, finish by exact search (30 Dec 2026, the deputy's follow-up)

## Expected, written before running
* Helm's: the r at which half the trees finish grows roughly like the leaves of
  [`notes/reserve_scan_27dec.md`](../../notes/reserve_scan_27dec.md) (about 0.9·n^(2/3): 6, 9, 11, 14, 19 at 18, 25, 40, 60, 100),
  and the model's opening saves a constant share over a random one.
* Worker's: faster than that, close to a fixed share of n (about half at 18 to 40, more at 100), because the players of
  [`WRITEUP.md`](WRITEUP.md) lose the win by the middle of the game; at 60 and 100 the search runs out of time first.

## Result
**The exact search has to take over more of the tree as trees grow: faster than n^(2/3), and faster than a fixed share.**
The model's opening helps a lot (4 to 16 lengths) and does not change that. **Observation**, one run, one opening per tree, unrefereed.

![least r at which half the trees finish](../../figures/countplay_opening.png)

Least r tried at which 40 of 80 trees (40 random, 40 awkward) finish. Each cell: r (share of n), then at that r
finished / **no finish exists** / **search ran out of time**.

| nodes | model's opening | random never-dead opening | saved | helm's 0.9·n^(2/3) |
|---|---|---|---|---|
| 18 | **8** (0.44): 50 / 30 / 0 | **12** (0.67): 50 / 30 / 0 | 4 | 6 |
| 25 | **10** (0.40): 41 / 39 / 0 | **18** (0.72): 52 / 28 / 0 | 8 | 8 |
| 40 | **22** (0.55): 45 / 35 / 0 | **32** (0.80): 59 / 20 / 1 | 10 | 11 |
| 60 † | **40** (0.67): 54 / 26 / 0 | **56** (0.93): 58 / 12 / 10 | 16 | 14 |
| 100 † | **84** (0.84): 40 / 5 / 35 | **not reached at 92**: 24 / 29 / 27 | at least 8 | 19 |

† 10 seconds a position; the others 1 second.

1. **r grows:** 8, 10, 22, 40, 84 with the model's opening. Both guesses above are wrong: the helm's n^(2/3), and the worker's fixed share up to 40.
2. **The good opening saves** about a quarter of n in lengths up to 60 (4, 8, 10, 16), as the helm expected; at 100 it cannot be measured.
3. **At 100 the number is the search's, not the trees':** 35 of 80 are still out of time at r = 84, mostly awkward trees (finished: 33 random, 7 awkward).

## What counts as what
* The game throughout, so also in the end search: longest length first, at most three blocks of unused numbers. "No finish
  exists" means none *in the game* from that position (or the opening reached a dead position before r lengths were left).
* "Out of time": the search (`finish.cpp`: depth first, dead test, failed positions remembered, moves in random order) stopped.
* r was read on a grid (steps of 2 up to 24, then 4, then 8), so each r is the first grid value that passes, not the exact least;
  at 100 with 10 seconds only 68 and 84 were run for the model (17 and 40 finished), 84 and 92 for the random opening.
* A second move order (biggest branch first, then fewest blocks) gives the same r at 18, 25 and 40 and is worse at 60 and 100.

`opening.py n model|random seconds out.jsonl`; all rows in `results_opening.jsonl`.
