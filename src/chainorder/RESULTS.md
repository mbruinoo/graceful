# Fixed-order build chains: which vertex order rules always admit a chain?

Result: a build chain that follows a fixed vertex order, with the gaps searched exactly, exists for every tree on n <= 14 dots when the order is "inner vertices breadth-first from some inner root, then the leaves grouped by parent" (`leaves_last`, some root). It breaks at 15 dots: 2 of 7,741 trees have no chain for any inner root (smallest, first in networkx order: edges 0-1 0-8 1-2 1-5 2-3 2-4 5-6 5-7 8-9 8-12 9-10 9-11 12-13 12-14). Every other rule loses a tree by 7 to 14 dots. Status: **Observation**, ranges below. Nothing is proved.

Setting: tree vertices are added in a fixed order (each prefix a subtree); each step puts one new leaf (L) or two new leaves at consecutive positions of the order (D) into gaps of the current line; the line must be graceful after every step. `chain.cpp` is an exact DFS with a dead-state memo (no heuristics, node cap reported as "capped").
Checks: `check_replay.py` replays 19 found chains (random 14-dot trees, a 9-path, double star 3,3 with tail 6) through `src/peelreplay/replay.py`: all accepted. `brute.py` is an independent Python search; it agrees with `chain.cpp` on both answers for all 1,989 distinct (parent-array) problems from every rule on every tree n = 4..9, modes L-only and L+D (0 disagreements). Tie-breaks inside a rule use the networkx vertex numbering (one arbitrary choice, not varied).

## Tournament, all trees n <= 11 (counts summed over all 434 trees on n = 3..11), "some root" / "every root"
Columns: trees failing with every root tried (some-fail) and with at least one root failing (every-fail); smallest n where some-fail first happens.
| rule | roots tried | some-fail (n<=11) | first n | every-fail (n<=11) | trees needing D (some root, L-only impossible) |
|---|---|---|---|---|---|
| bfs_center | the 1-2 centres | 0 | - | 0 | 40 |
| bfs_maxdeg | all max-degree vertices | 0 | - (12: 9) | 3 | 58 |
| bfs_leaf | all leaves | 1 | 11 | 21 | 39 |
| dfs_center | centres | 51 | 7 | 76 | 43 |
| dfs_maxdeg | max-degree | 18 | 7 | 41 | 72 |
| dfs_leaf | leaves | 15 | 7 | 87 | 53 |
| longest_path_first | 2 orientations of a diameter | 10 | 7 | 25 | 43 |
| large_first (DFS, biggest branch first) centres / any root | | 56 / 1 | 7 / 11 | 81 / 125 | 39 / 41 |
| small_first (DFS, smallest branch first) centres / any root | | 53 / 38 | 7 / 7 | 73 / 109 | 31 / 29 |
| leaves_last (inner BFS from an inner root, leaves grouped by parent) | all inner vertices | 0 | - | 5 | 14 |
| peel_reverse (reverse of leaf-layer peeling; no root) | none | 0 | - | 0 | 52 |
| deg_desc_prim (frontier vertex of biggest degree next) | all vertices | 0 | - | 10 | 36 |
| deg_asc_prim (smallest degree next) | all vertices | 23 | 7 | 91 | 41 |
| deepest_prim (deepest frontier vertex next) | all vertices | 1 | 11 | 122 | 41 |
| spine_ribs (diameter, then branches depth-first) | 2 orientations | 25 | 7 | 48 | 50 |
| random connected order (one per tree, baseline) | | 22 | 7 | 22 | 55 |
The last column counts trees where D steps were needed: no tried root had an L-only chain. D is needed for a large share of trees under every rule (L-only chains alone are far too few).

## Larger n (some root; all trees)
| rule | n=12 (551) | n=13 (1301) | n=14 (3159) |
|---|---|---|---|
| bfs_center | 0 fail | 2 fail | 14 fail |
| bfs_maxdeg | 9 fail | - | - |
| leaves_last | 0 fail | 0 fail | 0 fail (15 dots: 2 fail of 7,741) |
| peel_reverse | 0 fail | 1 fail | 7 fail |
| deg_desc_prim | 0 fail | 0 fail | 1 fail (smallest 14 dots: edges 0-1 0-6 0-10 1-2 1-5 2-3 2-4 6-7 7-8 7-9 10-11 11-12 11-13) |
Every-root failures at n=12 (551 trees): bfs_center 2, leaves_last 10, deg_desc_prim 59, peel_reverse 0, bfs_maxdeg 21. At n=14: leaves_last 162 trees have some root that fails (but another works), n=13: 32.
Smallest some-root failing trees (edge lists, first in networkx order):
* longest_path_first, 7 dots: 0-1 0-3 0-5 1-2 3-4 5-6 (spider 2,2,2)
* bfs_leaf, 11 dots: 0-1 0-8 1-2 1-5 2-3 2-4 5-6 5-7 8-9 9-10; large_first_any and deepest_prim, 11 dots: 0-1 0-4 0-7 0-10 1-2 2-3 4-5 5-6 7-8 8-9 (spider 3,3,3,1)
* bfs_maxdeg, 12 dots: 0-1 0-8 1-2 2-3 2-6 3-4 3-5 6-7 8-9 9-10 10-11
* bfs_center, 13 dots: 0-1 0-6 0-10 1-2 1-5 2-3 3-4 6-7 7-8 8-9 10-11 10-12
* peel_reverse, 13 dots: 0-1 0-6 0-9 1-2 1-5 2-3 2-4 6-7 7-8 9-10 9-11 9-12
* the rest (dfs variants, small_first, deg_asc, spine_ribs, random) fail at 7 dots.

## Hard family: two stars with a, b leaves (centres joined through w) with a bare path of L edges on w; a <= b <= 4, L = 0..10 (110 trees)
some-root failures: bfs_center 3 (smallest a,b,L = 2,3,8), bfs_maxdeg 65, bfs_leaf 36, dfs variants 40-85, longest_path_first 35, large_first_any 2 (2,2,7), small_first 53-56, **leaves_last 0**, peel_reverse 8 (2,2,7), **deg_desc_prim 0**, deg_asc_prim 30, deepest_prim 9, spine_ribs 34, random 48. No search hit the cap (1,000,000 nodes). Every-root failures: leaves_last 28, deg_desc_prim 72.

## Random trees (random_labeled_tree, seeds fixed in big.py), some root, L+D, node cap 300,000 (no search capped)
| rule | n=20 (30 trees) | n=30 (30 trees) |
|---|---|---|
| leaves_last built | 30 | 12 (all roots exhausted on 18) |
| deg_desc_prim | 28 | 6 |
| peel_reverse | 28 | 9 |
| bfs_center | 21 | 3 |
leaves_last by size, 40 trees each: n=22 39 built, n=24 35, n=26 32, n=28 24. Smallest failing found at random: n=18 (edges 0-8 0-12 0-17 1-3 1-17 2-10 2-11 4-5 5-13 6-7 7-13 7-14 9-11 11-15 13-16 14-15 15-17; found by sampling 300 trees per size from n=14, so not claimed smallest); deg_desc_prim: n=16 random failure. "Exhausted" means the exact search proved no chain follows that order for that root, so these are real failures, not time-outs.

## Reading
* The fixed order costs: no rule tried survives past 14 dots; the best, leaves_last, fails at 15 dots (exhaustive) and on about 40 percent of random 28-dot trees. So "fix the order, search only gaps" is not enough as stated.
* Order rules that put structure first (inner vertices before leaves, high degree first) are clearly better than depth-first or random orders, which die at 7 dots.
* Not done: freedom of tie-breaks within a rule; mixed orders (leaves_last with D-pairs allowed only on same-parent leaves, which is what D mostly does here); orders chosen by the line (e.g. order forced by a bracket-length sort); n=16 and up exhaustive (n=15 done for leaves_last and deg_desc_prim only: deg_desc_prim 1 fail, edges 0-1 0-5 0-10 1-2 2-3 3-4 5-6 5-9 6-7 6-8 10-11 10-13 11-12 13-14).
Scripts: `chain.cpp` (g++ -O2 -o chain chain.cpp), `orders.py` (rules), `run.py` (trees / fam tournaments), `only12.py`, `exh.py`, `smallest.py`, `big.py`, `brute.py`, `check_replay.py`.
