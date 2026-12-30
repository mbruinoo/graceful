# A learned player for the longest-first game (30 Dec 2026; brief `notes/briefs/2026-12-31_learned_player.md`)

**Found.** A model that reads only the game's note judges a position rightly about as often on trees larger than any it saw
(91.6% at 17 and 91.7% at 18, trained on 10 to 16), and more weights keep helping, slowly. **It still cannot play large trees**:
it finishes 90% of 10-node random trees without taking a move back, 40% at 14, 8% at 18 and none at 40. No finite list of moves
was got out of it. All numbers are **Observations**, one run each, unrefereed.

![accuracy, play, and a tree the setter grows](../../figures/learned_player.png)

Phone-sized: [accuracy against model size](../../figures/learned_accuracy.png) (`src/figs/learned_accuracy.py`) and
[one game on 25 nodes, lost](../../figures/learned_game.png) (`src/figs/learned_game.py`).

## Words

| word | meaning | example |
|---|---|---|
| position | numbers used, lengths left, waiting nodes, the note on each | 13 nodes, 0 and 12 used, two waiting |
| judged rightly | the model says won / lost and the exact solver agrees | |
| without taking a move back | at every step the model's top choice is played and kept | |
| setter | a second model that grows the tree, and scores when the player fails | the right-hand tree above |

## Data (`gen.cpp`, `prep.py`)

2.8 million positions from 10 to 16 nodes, met in part-random play on real trees, each labelled by the exact solver (depth 2, stems,
names; three runs; also the choice of which node to open). About 65% are won. The labelling mode agrees with the independent
`disc_check.py` on 9,001 positions at 9, 11 and 12 nodes (`check_eval.py`). Test sets: 17 (150,000), 18 (50,000), 19 (27,000).

## Size of model (`model.py`, `train.py`, `rescore.py`)

| weights | 10-16 | 17 | 18 | 19 |
|---|---|---|---|---|
| *always say "can be finished"* | *67.3* | *64.9* | *64.8* | *64.3* |
| 209 (straight line) | 83.6 | 84.3 | 84.7 | |
| 989 | 86.4 | 87.1 | 87.2 | 87.2 |
| 2,225 | 86.8 | 87.4 | 87.5 | 87.5 |
| 6,145 | 88.1 | 88.5 | 88.6 | 88.6 |
| 19,073 | 90.8 | 89.7 | 89.9 | 89.6 |
| 65,281 | 92.4 | 90.4 | 90.6 | 90.6 |
| 239,105 | 92.9 | 90.7 | 90.9 | 91.0 |
| 912,385 | 94.1 | 91.3 | 91.3 | 91.4 |
| 4,873,729 | 94.6 | 91.6 | 91.7 | 91.4 |

The dead test of `src/compress/MICRO.md` alone scores 65 to 66%, no better than always answering "won". At each model size the score does
not fall from 17 to 19. The largest models pull ahead on the sizes they saw (94.6 against 91.7): past about a million weights the
extra is partly memory. Four passes over the data each; longer training was not tried.

## Play (`play.py`; 239,105 weights, then one round on its own mistakes, `dagger.py`)

Finished out of 40, random trees / awkward trees (`awkward.py`). "Take-backs" allows 100 placements.

| nodes | model | model, take-backs | random moves | random, take-backs |
|---|---|---|---|---|
| 10 | 36 / 35 (of 39) | 40 / 39 | 4 / 8 | 40 / 39 |
| 14 | 16 / 20 | 38 / 37 | 1 / 2 | 34 / 32 |
| 18 | 3 / 14 | 19 / 33 | 0 / 0 | 31 / 23 |
| 25 | 4 / 1 | 12 / 12 | 0 / 0 | 7 / 8 |
| 30 | 1 / 1 | 10 / 4 | 0 / 0 | 9 / 5 |
| 40 | 0 / 0 | 5 / 3 | 0 / 0 | 2 / 1 |

With take-backs the model is not clearly better than random moves that avoid the dead test. A tree of n nodes asks for n right choices
in a row, so 91% per position is far too little. These losses are the model's: every tree to 19 nodes is winnable.

## Where it first goes wrong (`losses.py`)

A game of 18 nodes places 17 edges, each time choosing a waiting node and then what to hang where. If each were one independent
judgment at 91%, 0.91^17 = 1 game in 5 would survive; the model finishes 14 of 200 (1 in 14). The exact solver labels every choice made:

| | 14 nodes (300 games) | 18 nodes (200 games) |
|---|---|---|
| finished | 89 | 14 |
| first losing move, median (middle half) | 7 of 13 (7 to 8) | 10 of 17 (9 to 11) |
| it was: which waiting node to work on | 78% | 85% |
| it was: which branch to attach | 22% | 15% |
| it was: the right branch at the wrong end | 0 | 0 |

"Losing" means a win is no longer guaranteed from what the note shows. So the losses are mostly **one kind of move: which waiting
node gets the next edge**, a little past the middle of the game. That choice is scored by the same model on a flagged node, and was
not trained by ranking the nodes against each other; that is the obvious thing to try.

In the pictured 25-node game, judged with the whole tree known, the move after which it cannot be finished is the 12th (length 13,
from 23 down to 10, which cuts the large block of unused numbers in two). The model still gave it 91%.

## How narrow the choice is (`choices.py`, no model used except to list the legal moves)

Play only winning moves, picked at random, and ask the exact solver about every alternative: 600 games on 14 nodes, 100 on 18.

![share of choices that keep the win](../../figures/learned_choices.png)

At 18 nodes nearly every placement wins in the first six moves (92 to 99%); about half do from move 12 of 17 on. Which waiting node
to work on narrows sooner, to under 40% around moves 10 to 14. So the middle is where the choice closes, and it stays closed to the end.

**Cutting a block.** Placements from won positions, by where the new number falls (compared at equal move numbers):

| | at an end of a block of unused numbers | inside a block, cutting it |
|---|---|---|
| keeps the win, 14 nodes | 82% | 73% (604 cases) |
| keeps the win, 18 nodes | 85% | 76% (148 cases) |

Cutting is riskier by about 9 points, and still wins three times in four: not a rule for avoiding it.

One won game on 25 nodes, with its tree: [`learned_game_won.png`](../../figures/learned_game_won.png).

## What it leans on (`ablate.py`, shuffle one group of facts, 18 nodes, from 89.9%)

| facts shuffled | falls by |
|---|---|
| what lies one edge-length away from a waiting number (free? how deep in its run) | 28 points |
| which node is shown or chosen | 19 |
| the runs of free numbers | 12 |
| where the waiting numbers sit | 3 |
| any one fact about the branches (size, stem, name, children, grandchildren) | 1 to 3 |
| number of lengths left, the dead test | 0 |

## The setter (`setter.py`, `read.py`)

**Not the brief's setter:** it grows the whole tree node by node (a choice of where to hang the next node from eight facts), where
the brief's reveals branches during play. The brief's first test (finding the known losses with plain notes) does not apply to it
and was not run.

* Trained at 14 nodes against the player above it reaches trees the player fails 100 times in 100 (random trees: 62).
* What it grows: bushy balanced trees, degree at most 4 or 5, many branch nodes, few long paths, short. At 14: 3.4 branch nodes and
  diameter 6.5, against 2.8 and 8.2 for random trees; the same leaning at 18 and 25.
* Every tree of 14 and 18 is winnable, so these are failures of the player. Against the exact solver the setter scores nothing:
  200 of 200 of its trees at 14 and 200 of 200 at 18 and 30 of 30 at 19 can be finished (`versus_exact.py`). 40 of its 25-node trees were handed to the exact solver
  (opponent limited to splits seen in those 40, a weaker test): all 40 win.
* One round of co-training (player learns from the setter's trees, then a new setter): the old setter's trees fall from 100 to 81
  failures at 14; the new setter finds the same kind of tree. Random trees got worse (62 to 72), so nothing was gained overall.

## Where this leaves the brief

Its first end condition (accuracy falling with each size) is **not** met. Its second is not measured: wins at 40 are near zero
whatever the look-ahead tried. Not done: a finite table of moves; longer training; a ranking loss between sibling moves (the likely
next step for play); the branch-revealing setter.

`player128.pt` and `setter14.pt` are the models used; the larger ones were not kept. Data is rebuilt by `gen.cpp` in minutes.
