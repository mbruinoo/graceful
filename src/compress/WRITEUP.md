# Compressing the graceful labellings (30 Dec 2026; the author's idea)

**Found.** Choose one [graceful labelling](../../GLOSSARY.md#graceful-labelling) for each tree and write it as the list of how far the left end of the edge moves, longest edge first. The right choice can be written down with about **2 bits per tree more than the least possible**, and that
excess does not grow from 7 to 14 nodes (Observation). A random labelling of each tree costs three times the least possible. No repeated phrase was found that is clearly beyond known constructions. Along the way: **no graceful labelling has exactly one break** (argument below, not yet refereed).

![a tree with two breaks, and the excess by size](../../figures/compress_jumps.png)

## Words
| word | meaning | example |
|---|---|---|
| step | left end of the edge of length l minus left end of the edge of length l+1 | edges (0,6), (0,5), (1,5): steps 0, +1 |
| break (the brief's "jump"; renamed because [jump](../../GLOSSARY.md#jump) already means something else) | a step that is not 0 or +1 (the new edge is not nested one shorter inside the last one) | (1,4) then (3,5): step +2 |
| least possible (floor) | log2 of the number of trees of that size: the bits needed just to say which tree | 14 nodes: 3,159 trees, 11.63 bits |
| excess (gap) | bits per tree of the chosen labellings minus the floor | 14 nodes: 13.61 - 11.63 = 1.98 |
| chosen labelling | for each tree, the labelling the model writes most cheaply | |

## Measurement (`compress.cpp`; `./compress 14`)
All labellings of all trees (73,547,332 at 14 nodes). A model with a short memory is learned on the smaller sizes (5 to n-1: pick each tree's cheapest labelling, refit, repeat) and tested on size n.

| nodes | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|
| floor, bits | 3.46 | 4.52 | 5.55 | 6.73 | 7.88 | 9.11 | 10.35 | 11.63 |
| excess, best of the shift codes | 2.11 | 1.98 | 1.96 | 1.87 | 1.75 | 1.95 | 1.87 | 1.98 |
| excess, control: steps shuffled within each labelling (1 step of memory) | 1.93 | 3.24 | 3.36 | 3.68 | 4.55 | 4.73 | 5.30 | 5.76 |

Codes at 14 nodes, excess in bits per tree: shift with 1, 2, 3 steps of memory 2.14, 2.10, 2.24; with length mod 2 1.98 (best), mod 3 or 4 about 2.4; with left end mod 2, 3, 4 about 2.4; no memory 7.33;
midpoints 3.75; a walk of the tree 58; larger neighbours node by node 46 (both of these also spell out the tree's shape, badly). Right ends are the same code as left ends (each step shifted by one).

**Off-the-shelf** (`piles.py`; 13 nodes, floor 10.35, bits per tree, the 2-step pile sorted because a set has no order): zstd 11.83, lzma 13.18, ppmd 14.06, bz2 16.05, zlib 16.50; a random pile: zstd 27.87, lzma 29.42. Re-Pair (grammar) 17.85 against 39.66.
paq and cmix were not installed; ppmd stands in. A growth-order code was not tried.

**What the gap does and does not say.** The labelling is picked by looking at all of them; the model does not build a given tree. A flat excess says that the trees have labellings that are, between them, about as orderly as a list of the trees itself can be, *up to 14 nodes*.

## Phrases
The repeated phrases are runs of 0 and +1 (pieces of a [caterpillar](../../GLOSSARY.md#caterpillar), the classical zigzag) and, among the breaks, **+2 then -1**: in the 1-step pile at 13 nodes, all 513 trees with exactly two breaks have them next to each other in this order.
As a piece of the tree: hang a new edge at a node one step back from the end of the caterpillar, then continue from that edge's far end (a new [leg](../../GLOSSARY.md#leg) of 2 nodes). This reads as a joining step (hang a branch, start a new run); it is not claimed to be new, and has not been compared with Bell and Cummins' bundle beyond the description.

## Breaks
**No labelling has exactly one break.** Suppose lengths N..m have steps 0, +1. These edges are nested, each one shorter than the last, so they use exactly the labels outside the inside of the last edge (a, a+m): N-m+2 labels, and they are connected. Suppose lengths m-1..1 are also nested: they use exactly the m labels of [b, b+m-1], connected.
The two pieces make a tree on N+1 labels, so they share exactly one label and cover everything. Then [b, b+m-1] contains the m-1 labels a+1..a+m-1, so b = a or a+1: the step is 0 or +1, not a break. QED. (Also checked: no labelling with exactly one break among all of them to 13 nodes.)

**Lower bound.** A run without breaks is a caterpillar, so a labelling with j breaks cuts the tree into j+1 caterpillars: least breaks >= (least number of edge-disjoint caterpillars covering the tree) - 1. `cat_cover.py` computes that number; the bound held for every tree at 7, 10, 12 and 13 nodes.

**Least breaks, all trees** (`compress.cpp`):

| nodes | 0 breaks (the caterpillars) | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 10 | 72 | 30 | 4 | | |
| 12 | 272 | 239 | 35 | 5 | |
| 14 | 1,056 | 1,703 | 299 | 96 | 5 |

**Larger trees** (`minjumps.cpp`, exact backtracking, agrees with the enumeration on all trees at 10 and 13 nodes; `python3 families.py ./minjumps` prints the figures; "upper" = budget ran out, so only an upper bound). Spiders with k legs of 2 nodes, k = 3..8: least breaks 2, 3, 4, 5, 6, 8, while the caterpillar bound is only 2, 2, 3, 3, 4, 4:
**the bound is far from sharp, and breaks grow with the number of legs** (Observation, k <= 8). Three legs of 5 or 10 nodes: 2. Complete binary tree on 15 nodes: 3. Random trees on 20 nodes: mostly 2 to 4; on 30, mostly only upper bounds (2 to 12).

## For the induction
Nothing yet that survives adding a leaf. The measurement does not end the line of attack by the brief's rule (the excess does not grow), but the phrases did not give a new rule by 13 nodes. Open: what a model that must *build* a given tree costs, and why the spiders of legs of 2 need about one break per leg.

## Files
`compress.cpp` (enumeration, learning, jumps), `piles.py`, `cat_cover.py`, `minjumps.cpp`, `families.py`, `pilot.py` (helm's pilot). Counts are saved in the scratch store (kind `stat`, run `compress`); everything rebuilds in under 15 minutes on 4 threads.
