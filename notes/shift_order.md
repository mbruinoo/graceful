# The path has the fewest graceful labellings (1 January 2027 UTC)

**Observation (7 to 12 nodes, all trees).** Count graceful labellings with identical copies counted separately: N(T). **Among all trees with n nodes the path has the smallest N.** Fails at 6 nodes: the path has 24, two others have 12 and 16. If it holds from 7 nodes on, the Graceful Tree Conjecture follows, since a path always has a graceful labelling (Rosa).

**Why it may be provable: a route that never changes the number of nodes.** The *tree shift* (Csikvári, *On a poset of trees*, Combinatorica 30 (2010) 125–137, and [part II](https://doi.org/10.1002/jgt.21693)): take x and y joined by a path with nothing hanging inside; move every other branch of y to x. Every tree is reached from the path by shifts, and the star is at the top. Several counts are known to go one way along every shift.

![a chain of shifts on seven nodes from the path to the star](../figures/shift_order.png)

| nodes | trees | shifts | N goes down | trees with no shift into them that keeps or raises N (path apart) | path N |
|---|---|---|---|---|---|
| 7 | 11 | 20 | 0 | 0 | 32 |
| 8 | 23 | 57 | 8 | 3 | 40 |
| 9 | 47 | 157 | 5 | 0 | 120 |
| 10 | 106 | 435 | 21 | 0 | 296 |
| 11 | 235 | 1,184 | 18 | 1 | 648 |
| 12 | 551 | 3,233 | 72 | 1 | 1,328 |

So "every shift raises N" **Fails** (8 nodes), and "some shift into each tree does" **Fails** too (8, 11, 12 nodes), each time for very few trees. The statement about the path is not touched by these.

One program, [`shift.cpp`](../src/shiftorder/shift.cpp) (`g++ -O2 -std=c++17`, `./shift 12 1`, under two minutes); it lists every graceful tree by one place for each length. Path counts agree with [the stocktake](rules_stocktake.md). Counted as drawings (copies once) the statement fails: the star has 2. No proof. Two quick web searches found nothing about the path; a proper search is in the [next unit](briefs/2027-01-01_path_fewest.md).
