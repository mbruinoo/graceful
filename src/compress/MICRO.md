# Micro models as a measuring stick for the shortest note

**Found.** A half-built tree is dead whenever **some unused length can no longer be drawn**: there is no free number at that distance from a free or waiting number.
That one sentence never rejects a position that can be finished (it is a necessary condition) and rejects 86–89% of the dead positions met in random play, at sizes 11, 12 and 14.
No short note decides the rest: on every position of every tree to 10 nodes, each note short of the whole position still has look-alike positions of which one can be finished and one cannot.
All numbers are **Observations**, one program each. The micro models are the author's idea (30 Dec 2026). The test itself is the elementary "forward check" of constraint solving.

![two positions the note cannot tell apart](../../figures/micro_stick.png)

## Words
| handle | plain meaning | in the picture |
|---|---|---|
| position | the built part with its numbers, and the branches still to hang | black arcs; the path or fork to come |
| waiting number | a number on a built node that still has a branch to hang | 0 |
| can be finished / dead | some / no way of numbering the rest | top / bottom |
| note | what is remembered about a position | lengths, numbers, waiting numbers, branch sizes |
| clash | two positions with the same note, one finishable, one dead | the two drawings |
| one try | one start node, always the best-scoring move, ties settled at random, never undone | |

## 1. Why did seeing the unbuilt part hurt? (`micro.cpp`, `micro_ablate.py`, `micro_ties.cpp`)
14 weights (those not given are zero), trained on sizes 8 to 12 mixed, 5 seeds (mean ± spread), 30 tries a tree; 13: all trees, 16 and 20: 400 random trees each.
All 32 combinations of the five facts were run; seven are shown.

| facts given | finishable move picked | one try, 13 nodes | 16 | 20 |
|---|---|---|---|---|
| none of the five (the "blind" model) | 0.886 ± 0.010 | 0.191 ± 0.006 | 0.107 ± 0.003 | 0.069 ± 0.005 |
| only "children still open at the parent" | 0.890 ± 0.010 | 0.206 ± 0.004 | 0.126 ± 0.005 | 0.077 ± 0.002 |
| only "neighbours of the new node" | 0.889 ± 0.010 | 0.095 ± 0.007 | 0.044 ± 0.006 | 0.021 ± 0.005 |
| only "new node is a leaf" | 0.886 ± 0.011 | 0.116 ± 0.001 | 0.064 ± 0.008 | 0.035 ± 0.007 |
| only "share of the tree below" | 0.886 ± 0.010 | 0.101 ± 0.004 | 0.059 ± 0.008 | 0.033 ± 0.006 |
| only "how central" | 0.886 ± 0.010 | 0.106 ± 0.003 | 0.064 ± 0.005 | 0.036 ± 0.005 |
| all five (the "seeing" model) | 0.901 ± 0.008 | 0.137 ± 0.010 | 0.057 ± 0.004 | 0.025 ± 0.002 |

**The suspect is cleared.** "Children still open at the parent" is the one fact of the five that helps (alone it beats the blind model at every size).
Each of the other four, given alone, roughly halves the chance of one try. The share of good moves picked on training positions hardly moves and, with all five, goes **up** while play gets worse.
Why those four mislead in play is **not explained**.

## 2. The measuring stick
### Counting clashes, no model (`./stick count N`; every position of every tree of N nodes)
Share of positions in a clash, among positions that share their note with another:

| note (each adds to the one above) | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|
| lengths left | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| + numbers left | 73.9% | 69.3% | 64.5% | 63.2% | 59.6% |
| + waiting numbers | 33.1% | 29.1% | 26.0% | 23.9% | 22.6% |
| + sizes of open branches | 28.5% | 20.3% | 17.0% | 15.3% | 14.2% |
| + which number has which size | 21.3% | 15.9% | 12.9% | 10.6% | 8.8% |
| + branch: size and children | 20.7% | 16.7% | 12.5% | 9.3% | 7.7% |
| + branch: size, children, leaves | 0.0% | 22.7% | 14.2% | 9.7% | 7.0% |
| + branch: size and even/odd depth | 6.9% | 12.7% | 11.4% | 9.1% | 7.8% |
| + branch: size, children, leaves, height, even/odd | 0.0% | 0.0% | 8.2% | 10.1% | 7.4% |
| the whole position | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

Positions finishable: 19%, 12%, 9%, 7%, 5% at 6 to 10 nodes. As a share of **all** positions the clashes under the richer notes are small (size and children: 0.61, 0.68, 0.76% at 8, 9, 10) but not shrinking.
Smallest clashes: the program prints one pair per note; most are already there at 6 nodes (smaller sizes not run) ("size, children, leaves" at 7, all five shape counts at 8). The picture is the 6-node pair for "which number has which size".
The whole position has none (a check on the program). **The brief's stopping condition is met for these notes.**

### Tiny models (`./stick data`, `stick_train.py`)
One hidden layer of 48, with a shared 12-unit layer per branch or waiting number; trained on 60,000 positions of 8 to 10 nodes, 3 seeds. Score: chance that a finishable position is ranked above a dead one (0.5 = no idea).

| note | 8-10, fresh trees | 11 nodes | 12 nodes | 14 nodes |
|---|---|---|---|---|
| lengths left | 0.896 ± 0.000 | 0.879 ± 0.000 | 0.880 ± 0.000 | 0.873 ± 0.003 |
| + numbers left | 0.904 ± 0.000 | 0.890 ± 0.000 | 0.881 ± 0.001 | 0.824 ± 0.007 |
| + waiting numbers | 0.961 ± 0.001 | 0.953 ± 0.001 | 0.955 ± 0.000 | 0.922 ± 0.006 |
| + sizes of open branches | 0.962 ± 0.001 | 0.954 ± 0.001 | 0.959 ± 0.001 | 0.922 ± 0.005 |
| + which number has which size | 0.963 ± 0.000 | 0.960 ± 0.000 | 0.962 ± 0.002 | 0.933 ± 0.008 |
| + branch: size and children | 0.963 ± 0.001 | 0.959 ± 0.000 | 0.961 ± 0.002 | 0.923 ± 0.004 |
| + branch: size, children, leaves | 0.963 ± 0.000 | 0.959 ± 0.000 | 0.962 ± 0.000 | 0.924 ± 0.001 |
| + branch: size and even/odd depth | 0.963 ± 0.000 | 0.959 ± 0.000 | 0.963 ± 0.001 | 0.924 ± 0.003 |
| + branch: all five shape counts | 0.963 ± 0.001 | 0.960 ± 0.001 | 0.963 ± 0.001 | 0.929 ± 0.006 |
| control: richest note, answers shuffled | 0.409 ± 0.038 | 0.397 ± 0.027 | 0.420 ± 0.025 | 0.371 ± 0.018 |

The gain stops at **waiting numbers**: 0.95 to 0.96 (0.92 at 14 nodes, on only 272 positions), and nothing about the unbuilt branches adds more than about 0.01.
A model's plateau is not sufficiency: the counts above show the clashes that remain.

## 3. The sentence, in place of reading weights (`stick_rule.py`)
The network's weights were not read; a hand-made test was tried against it instead.

| positions | finishable passing | dead caught | score |
|---|---|---|---|
| 8–10 nodes, fresh | 100% | 85.9% | 0.929 |
| 11 | 100% | 86.0% | 0.930 |
| 12 | 100% | 88.7% | 0.943 |
| 14 | 100% | 87.9% | 0.940 |

Why it is necessary: each unused length becomes an edge still to be drawn; its new end takes a free number, and its other end is a waiting number or a number still free today.
"Every waiting number still has a move" catches only 44% and adds under 1% on top. "The fewest places any unused length has" scores 0.93 to 0.945.

## Limits
* Positions for the models come from random play (mostly kept to finishable ones) on random recursive trees; the percentages depend on that.
* "Fresh" at 8 to 10 nodes means new random draws, not held-out shapes; 11 nodes and up are unseen shapes.
* Notes were added one on top of another, not tried one by one. The richest note for the models is shape counts, not the whole position.
* Prior work: two quick web searches found no learned "can this be finished" model for graceful labellings; no further reading was done.

## Rebuild
Trees: `python3 ../gentrees.py N | awk '{print N" "$0}'`. `./micro data train.txt N 4000 SEED d_SEED_N.txt` (seeds 1–5, sizes 8–12), then `micro_ablate.py DIR` (all 32 combinations; about 25 minutes on 3 cores).
`./stick data N 20000 N > p_trainN.txt` (8, 9, 10), `./stick data N 2000 N+100 > p_holdN.txt`, `p_testN.txt` for 11, 12, 14 (14 is slow and was stopped by a time limit); then `stick_train.py DIR`.
