# Playing by the number of ways to finish (30 Dec 2026; brief `notes/briefs/2026-12-30_count_player.md`)

**Found.** Guessing **F**, the number of ways to finish, works far better as a measurement than as a player. A model of
log F is off by 0.60 (root mean square, natural log: a factor of about 1.8) on 16-node positions, where log F itself spreads by 2.55.
Playing by it still **finishes no tree of 40 nodes without taking a move back**, and at 18 nodes it is level with yesterday's
[learned player](../learned/WRITEUP.md) at best (13 of 80 against 17 of 80). Both of the brief's end conditions are met in substance.
And **"always hang a largest waiting branch next" loses trees**: the smallest is the 6-node spider with legs of 2, 2 and 1 nodes.
All numbers are **Observations**, one run each, unrefereed.

![share finished against size, and one lost game](../../figures/countplay.png)

## Looked up first
| what | where | bearing |
|---|---|---|
| playing the move that keeps most solutions: "counting-based search" | Pesant, Quimper, Zanarini, [JAIR 43 (2012)](https://doi.org/10.1613/JAIR.3463) (search summary only, not opened) | the idea under its literature name |
| estimating the size of a search tree by random descents | Knuth, *Math. Comp.* 29 (1975) (Classical; not opened) | the other way to estimate F; not tried |
| method of conditional expectations; potential functions | Erdős and Selfridge 1973 (Classical; not opened) | the shape of the hoped-for argument |
| counting graceful labellings of trees | Anick 2016, [doi](https://doi.org/10.1016/j.dam.2015.05.031) (read before, `notes/papers_read_2.md`) | counts per tree, not per half-built tree |
| a random greedy labelling with room to spare | Adamaszek, Allen, Grosu, Hladký, [arXiv:1608.01577](https://arxiv.org/abs/1608.01577) (abstract) | almost-graceful, not exact |

No sampling or counting heuristic for graceful labellings was found in two web searches and our notes.

## Words
| word | meaning | example |
|---|---|---|
| position | the built part with its numbers, and the whole of each branch still to hang | 0 and 13 used, two waiting nodes |
| F | number of ways to finish it: longest length first, never more than three blocks of unused numbers; symmetric copies counted separately | 4,092 at the start of the pictured game |
| G | a computable stand-in for log F; the player takes the move with the largest G | |
| orders | number of orders the unbuilt nodes can be added in, parents first (its logarithm) | two waiting legs of 1: 2 orders |
| crude count | orders × for each length left, (places at that distance) ÷ (places a parent can sit) | |

F is the sum of F over the moves, so an exact F never loses. The moves here are every (waiting node, branch, new number);
the learned player picks the node first and merges branches its note cannot tell apart. No move into a position where
some length can no longer be drawn (the dead test).

## Exact F (`count.cpp`, `sample.py`)
Positions from random play that never enters a dead position, 10 to 16 nodes; about one third have F = 0. `check.py`, a second
program that tries every labelling, agrees on all 480 starting positions tried at 8 nodes and 90 at 9.

## The crude count, before any fitting (`quality.py`; 14 and 16 nodes, 22,502 positions)
| score | correlation with log F (F > 0) | error left after a line fit (spread 2.24) | F > 0 ranked above F = 0 |
|---|---|---|---|
| orders × 2(n−d)/n per length (ignores the numbers) | 0.67 | 1.66 | 0.68 |
| crude count | 0.83 | 1.25 | 0.78 |
| today's (waiting node, free end) pairs only | 0.62 | 1.75 | 0.76 |

Multiplying by k!/k^k for "each number used once" spoils it (0.35).

## Formulas and models
* **Short formulas** (`sib.py`, `fit.py`): fitted so that the share of each move matches its share of F. From a won position of
  16 nodes, a random living move keeps the win 81% of the time; **orders alone 94%** (it says: hang the biggest branch);
  with "few blocks" 95%; all 17 facts together 96%. In play these are no better than random.
* **Model** (`net.py`): the learned player's network with 160 wide layers (372,000 weights) plus the 17 facts, trained on
  140,000 sets of moves from 10 to 16 nodes, a few minutes. Ranking version: a winning move 97% of the time on those test
  positions, but only about 70 to 75% in the middle of its own games (`where.py`): the easy positions carry the average.
* **One round of repair** (`repair.py`: 31,000 sets from its own games on 12 to 18 nodes): a little better, not at 40.
* **Model of log F** (same network, fitted to log(F + ½)): the best player here, with or without one step of look-ahead
  (G of a move = log of the sum over the next moves, as F is).

## Play (`play_count.py`, `runplay.sh`, `results.jsonl`)
The same 40 random and 40 awkward trees as the learned player. Finished without take-backs, random / awkward (in brackets with 100 placements).

| nodes | 14 | 18 | 25 | 40 | 60 | 100 |
|---|---|---|---|---|---|---|
| random, never dead | 3/3 (38/35) | 1/2 (30/26) | 0/0 (19/8) | 0/0 (3/0) | 0/0 | 0/0 |
| crude count | 2/2 (34/21) | 0/0 (20/7) | 0/0 (3/1) | 0/0 (2/0) | 0/0 | 0/0 |
| biggest branch first | 3/1 (38/25) | 2/0 (17/9) | 0/0 (7/3) | 0/0 (1/0) | 0/0 | 0/0 |
| two-number formula | 3/1 (35/23) | 3/0 (27/11) | 1/0 (8/1) | 0/0 (1/0) | 0/0 | 0/0 |
| 17 facts, linear | 3/6 (36/27) | 2/1 (29/16) | 1/0 (17/5) | 0/0 (2/0) | 0/0 | 0/0 |
| model, ranking | 8/11 (39/35) | 3/5 (27/21) | 3/2 (17/9) | 0/0 (1/4) | 0/0 | 0/0 |
| model, repaired | 8/14 (39/36) | 6/5 (33/23) | 3/0 (14/9) | 0/0 (1/2) | 0/0 (0/2) | 0/0 |
| model of log F | 10/11 (37/37) | 8/5 (33/32) | 2/2 (14/17) | 0/0 (3/2) | not run | not run |
| the same, one step ahead | 14/8 (38/33) | 7/5 (30/29) | 4/3 (21/14) | 0/0 (5/7) | not run | not run |
| *learned player (yesterday)* | *16/20 (38/37)* | *3/14 (19/33)* | *4/1 (12/12)* | *0/0 (5/3)* | | |

With take-backs the model of log F is ahead of yesterday's at 18 random and at 25; without them it is behind at 14 and on
awkward trees of 18.

## The brief's expectations
* "The crude count beats the learned player at 18 and fails at 40": **wrong** on the first (0 of 80).
* "A short formula gets half the trees at 25": **wrong** (at most 1 of 80).
* "Where does log G fall fastest, does its least value stay away from zero": not measured, since nothing plays at 40. In the
  pictured game the guess follows F closely while F > 0 and then says "about 1" at a position with F = 0: an error that is small
  in log F is exactly the one that loses.

## A rule that fails (own lead; `bigrule.cpp`, `bigrule.py`, `checkrule.py`)
**Fails: every tree can be numbered longest first, always hanging a largest waiting branch next** (ties free, any root).
Smallest: the spider with legs of 2, 2 and 1 nodes (6 nodes; a second program tries every labelling). Trees lost:
1, 2, 6, 9, 26, 37, 122, 187 at 6 to 13 nodes, with or without the three-block limit (up to 12; 121 lost at 12 without it).

![the smallest tree lost](../../figures/countplay_bigbranch.png)

So a rule that keeps the win 94% of the time, position by position, is false as a rule already at 6 nodes.

## Rebuild
`g++ -O2 -o count count.cpp`; `sample.py`, `sib.py`, `fit.py` (seconds); `sh gendata.sh DIR` (about 8 minutes),
`S=DIR python3 net.py train out.pt 25 - DIR/d1[0-6].pt` with `W=160` (3 minutes; `REG=1` for log F). The test set is
`sib.py DIR DIR/sib_test.pkl 16 1000` then `net.py data DIR/d_test.pt`. `model_repair.pt` and `model_log.pt` are the models used.
The data is rebuilt, so none of it is kept in the scratch store.
