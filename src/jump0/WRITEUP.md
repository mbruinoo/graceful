# One edge at a time among all graceful labellings: no small order leads home, but labellings can be repaired

**Second part: [`WAYBACK.md`](WAYBACK.md)** (which single exchanges always work; trees as caterpillar pieces on one zigzag; a builder from that). Sections 1 to 3 below overlap with
[`src/rehang` §8](../rehang/WRITEUP.md#8-the-same-census-without-the-gap), made at the same time without knowledge of each other; where both measured, the numbers agree (connected at 7 to 12 nodes, 2,156 + 1 + 1 at 9 nodes,
diameters 9, 12, 14, 17).

**Corrected on 23 Dec 2026 by [`src/repair`](../repair/WRITEUP.md):** the sizes in item 1 are what a search finds, not the least. The least repair grows slowly with n; no fixed number of edges is enough for typical labellings.

**What was found.**

1. **A random graceful labelling can nearly always be repaired by moving about 10 edges, at 50 to 1,000 nodes.** **[Corrected 23 Dec 2026:** the size of the repairs this search finds, not a bound; no fixed number is enough (ledger row 213).**]** Take a random graceful labelling, take
   one leaf off and hang it on another random node. Two edges now have the same length. A [repair](../../GLOSSARY.md#repair) puts a few edges elsewhere so that all
   lengths are different again. Repairs were found in 60 of 60 samples at 14, 20, 30, 50 and 100 nodes, 196 of 200 at 200, 24 of 25 at 500 and 8 of 10
   at 1,000. They change 9.0, 9.7, 9.8, 10.1 and 10.4 edges on average at 50, 100, 200, 500 and 1,000 nodes, never more than 14. Only the work to find them grows.
2. **This gives a builder that never changes the number of nodes, and the route decides whether it works.** Going from the star at v to a wanted random tree of 50
   nodes, one leaf and one repair at a time, arrives 3 times in 12. [Starting from a random labelling](../../GLOSSARY.md#walk-at-fixed-size) arrives 12 times in 12,
   in about 2 seconds. Searching for the wanted tree directly arrives 0 times in 12. At 60 nodes 8 of 8 arrive, at 80 nodes 2 of 5, at 100 nodes 1 of 4.
3. **As an induction it would need a bound that holds for every labelling, and that bound grows.** For each tree T choose the best neighbour tree S, so that
   *every* labelling of S is at most c changed edges from one of T. The c needed to reach all trees this way is 3, 4, 5, 5, 5, 6, 7 at 7 to 13 nodes (at most 3
   edges per node) and 3, 4, 4, 5, 6, 8 at 7 to 12 nodes (no limit). Only a few very symmetric or nearly star-like trees need the top value.
4. **Holding v on 0 costs nothing.** The longest edge has only one position, from 0 to n − 1, so node 0 always keeps an edge. The graph asked for is
   [Kotzig's graph](../../GLOSSARY.md#kotzigs-graph) with mirror images kept apart. It is connected at 4 to 12 nodes, also when no node may have more than 4 edges
   (5 to 12 nodes). With at most 3 edges per node it breaks at 9 nodes.
5. **All 22 orders tried Fail.** The best one, "nearer to a caterpillar, and if equal, larger sum of distances", has no exception to 10 nodes and fails at 11,
   on 38 of 77,252 labellings. Yet every labelling to 12 nodes is at most 3 moves from one of a caterpillar.

**Status.** Items 3 to 5 are exhaustive **Observations** at the sizes given (and **Fails** where a counterexample is named). Items 1 and 2 are **Observations** on samples. No
statement here proves anything about all trees: the Graceful Tree Conjecture and Kotzig's conjecture stay open. The argument in item 4 is two lines, not refereed.

![a leaf is moved and the labelling repaired](../../figures/gloss_repair.png)

From the author's original idea ([`INTUITION.md`](../../INTUITION.md)) this uses the line, the brackets, piece 3 (sliding: a move is a bracket jumping along its rail) and piece 4 (start
from the trivial shapes). On piece 4 the data say something new to this notebook: for this way of building, the star is a poor place to start.

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| labelling | a graceful labelling of a tree: nodes on 0 to n − 1, edges with the lengths 1 to n − 1, each once | [picture](../../GLOSSARY.md#graceful-labelling) |
| v, rooted tree | v is the node on 0. Two labellings have the same rooted tree if one tree can be laid on the other with v on v | the path of 3 nodes gives two: v an end, v the middle |
| move, jump | one edge goes to another position of the same length and the result is again a tree. What is kept: all nodes keep their numbers, v stays on 0. v may gain or lose edges | [picture](../../GLOSSARY.md#jump) |
| re-hang (here) | an edge of the *tree* is replaced by another one, no matter which length it would get. One re-hang makes S into T | a leaf moves from one node to another |
| repair, h(L, T) | L is a labelling of S. h is the least number of edges of L that must be put elsewhere to get a labelling of T with v on 0. No tree is asked for in between | 3 in the [picture](../../figures/gloss_repair.png) |
| c-safe step S → T | *every* labelling of S has h at most c | — |
| B(n) | least c for which c-safe steps lead from the star (or from the caterpillars) to every rooted tree on n nodes | 3 at 7 nodes |
| staircase | the zigzag labelling of a caterpillar, longest edges first | [picture](../../GLOSSARY.md#staircase) |
| evict, loose | a node put on a taken number evicts the node there, which is then loose and must be placed again | — |
| walk from the star / spread-out walk | two routes at fixed size, §4 | [picture](../../figures/gloss_walk_fixed_size.png) |

## 1. The graph (exhaustive)

[`census.cpp`](census.cpp), [table](tables/census.txt). Labelling counts agree with README §4. "Largest" is the share of labellings in the largest group.

| nodes | labellings | groups | diameter | at most 4 edges: groups | at most 3 edges: groups, largest | v keeps 3 or more edges: groups, largest |
|---|---|---|---|---|---|---|
| 8 | 752 | 1 | 12 | 1 | 1 | 5, 92.7% |
| 9 | 4,020 | 1 | 14 | 1 | **3**, 99.9% | 4, 99.1% |
| 10 | 23,576 | 1 | 17 | 1 | 1 | 4, 99.6% |
| 11 | 155,632 | 1 | 17 to 20 | 1 | 5, 99.98% | 7, 99.95% |
| 12 | 1,112,032 | 1 | 20 to 30 | 1 | 5, 99.999% | 9, 99.98% |
| 13 | not run here | | | | 21, 99.999% | |

* **Two variants.** v may lose edges freely, or v must keep 3 or more. The second splits from 6 nodes on; the small groups never hold a rooted tree that the largest lacks (7 to 12 nodes).
  With *both* limits (v exactly 3, others at most 3) it falls apart: 344 groups at 13 nodes, the largest 19%.
* **Against [`src/rehang`](../rehang/WRITEUP.md).** With a gap under all arcs the graph splits at 8 nodes and the longest and shortest edges are frozen. Here a labelling has 12.6 moves on average
  at 12 nodes, at least 2.
* **What it does not say.** Connected means that all labelled trees hang together. It does not say that every tree is among them.

## 2. Distance to the easy trees (exhaustive)

[`orders.cpp`](orders.cpp), [table](tables/orders.txt). Moves needed at 12 nodes:

| to the nearest | 0 | 1 | 2 | 3 | most |
|---|---|---|---|---|---|
| labelling of a caterpillar | 39.6% | 51.3% | 8.9% | 0.3% | 3 |
| spider with centre v | 3.2% | 15.4% | 28.7% | 28.8% | 10 |
| staircase | 0.1% | 0.7% | 2.8% | 9.0% | 10 |
| star at v | | | | | 19 |

The most moves to a caterpillar are 0, 1, 2, 2, 2, 3, 3 at 6 to 12 nodes. I expected 5 or 6. For a spider the worst case is often v a leaf on a star.

## 3. Orders (exhaustive)

For each quantity: is there a labelling, not of a caterpillar, from which no single move improves it? The 22 quantities and all counts are in the [table](tables/orders.txt). At 11 nodes, out of 77,252:

| improves when | first exception | exceptions |
|---|---|---|
| fewer nodes off the best spine; if equal, larger sum of all distances | 11 nodes | 0.05% |
| fewer nodes off the best spine; if equal, fewer arcs crossing | 10 | 0.23% |
| the sum of all distances is larger (more like a path) | 9 | 0.37% |
| fewer nodes off the best spine; if equal, a longer spine | 9 | 0.39% |
| the left ends of the edges sum to less | 8 | 0.93% |
| the longest path is longer | 9 | 2.1% |
| fewer arcs cross | 7 | 7.0% |
| v has more edges | 7 | 21% |
| more of the longest edges form a staircase / a connected tree (growth) | 7 | 59% / 55% |

Orders of the *tree* beat orders of the *labelling*. The best order fails on 0.06% at 12 nodes, so its share is not falling to nothing.

![where the ideas break](../../figures/jump0_fails.png)

## 4. Building a wanted tree

**Small sizes, exact.** [`repair.cpp`](repair.cpp) ([table](tables/repair.txt)): for all pairs S, T one re-hang apart and all labellings L of S, the mean of h is 2.17, 2.41, 2.58, 2.74, 2.88, 3.01, 3.14 at 7 to
13 nodes (at most 3 edges per node). On sampled trees with one leaf moved to v ([`exact.cpp`](exact.cpp), [table](tables/exact.txt), 300 trees per size) it is 2.26, 2.36, 2.58, 2.75, 2.89 at 10 to 14 nodes. So the
least repair still grows at the sizes where it can be measured exactly.

**Large sizes.** [`scale.cpp`](scale.cpp), [table](tables/scale.txt). A random labelling of any size is easy to draw: place the edges longest first, each joining two pieces, at a random possible position (Kotzig 1984, Theorem 5: this never gets
stuck). The search takes up to 3 further nodes off and lets loose nodes evict others, at most 8 evicted edges. So the found sizes have a ceiling built in; what the data show is that a repair *below* that ceiling exists at every
size tried. The work grows roughly like n³. The misses are "not in the time given".

*A count that was wrong.* This section first said: if a share s of the nodes are leaves, k of them can be exchanged in k! ways, and k lengths must fit: about sᵏ·k! chances, with no n in it.
That forgets that the moved leaf is given, which costs a factor n: about C/n repairs of size k, and measurement
agrees ([`src/repair` §1](../repair/WRITEUP.md#1-the-1n-law)).

**Two routes to a wanted tree T**, both at n nodes throughout, every labelling checked from the definition, the last one against T:

* *From the star* ([`hop.cpp`](hop.cpp)): all nodes hang on v; one leaf of v at a time goes to its true place, then a repair.
* *Spread out* ([`spread.cpp`](spread.cpp)): from a random labelling, keep the part of T that is already there around v, take leaves off the rest and hang them where T still needs a node, then a repair. After 0.5 to 4 seconds
  without success it starts again from a new random labelling.
* *Control* ([`chain.cpp`](chain.cpp) `direct`): place T itself by the same kind of evictions, without trees in between.

![the two routes](../../figures/gloss_walk_fixed_size.png)

Built within the time ([settings and times](tables/build.txt)):

| trees | nodes | spread out | from the star | direct |
|---|---|---|---|---|
| random | 30 | 20 of 20 | 20 of 20 | 19 of 20 |
| random | 50 | **12 of 12** | 3 of 12 | 0 of 12 |
| random | 60 / 80 / 100 | 8 of 8 / 2 of 5 / 1 of 4 | — | — |
| at most 3 edges per node | 50 / 100 | 10 of 12 / 0 of 4 | 0 of 12 / — | — |
| lobsters | 60 | 5 of 6 | — | — |
| spiders, 3 to 6 legs | 50 | 1 of 5 | — | — |
| paths, v inside | 30 | 4 of 6 | — | — |

* **Why the star route is worse.** From finished labellings of wanted trees a random re-hang is again repaired easily (510 of 528 within a second at 20 to 40 nodes), so neither the trees nor their labellings are special. On the star route most leaves
  hang on v, and exchanging leaves of one node changes nothing. That is my reading; it was not tested on its own.
* **Where the spread-out walk stops.** The first 80% of the steps cost almost nothing. The last tenth costs about 100 times more per step, because the easy places are filled first. Letting another leaf fill the hard place, so that the hole
  moves, did not help. Fresh starts did, probably because nodes with many neighbours hardly ever move.
* **Few leaves, few repairs.** Paths and spiders are worst, as the count predicts.
* **Not a record.** [`src/bigbuild`](../bigbuild/WRITEUP.md) builds more trees at 100 nodes. The point here is the method: size fixed, no foresight, short repairs.

## 5. Moving only the shortest edges (exhaustive)

Rooted trees reached when only the k shortest edges may move:

| 12 nodes, k = | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| from the star | 2 | 4 | 10 | 27 | 71 | 192 | 511 | 1,308 | 2,919 | 4,757 |
| from any staircase | 1,024 | 1,405 | 2,327 | 3,854 | 4,640 | 4,753 | 4,754 | 4,756 | 4,757 | |

All 4,757 is every rooted tree with a labelling. Kotzig's Theorem 7 (the edge of length 1 can always be exchanged; k = 1)
is no handle by itself: from the staircases, of which there are 2¹⁰, it reaches 1,024 rooted trees. But from the staircases the 5 shortest edges of
11 reach 97.5%. A tree whose caterpillars are all small needs nearly all edges to move, so this cannot stay a small share for all trees.

## 6. The strongest statement, and what is missing

> **Local repair (withdrawn: the measurements in [`src/repair`](../repair/WRITEUP.md) speak against a constant c).** *There is a constant c such that, for a random labelling drawn longest edge first and a random re-hang of one leaf, a repair of at most c edges exists with probability tending to 1.*
> Evidence: §4, 10 to 200 samples per size to 1,000 nodes, c about 14.

**The missing step.** From *most labellings* to *one labelling that can be followed all the way to T*. Two obstacles, each with its smallest example:

1. *Not every labelling can be followed.* "c = 3 is enough for every labelling" **Fails** at 8 nodes, for v with branches of 3, 2 and 2 nodes, `((()())(())(()))`: from every neighbour tree some labelling needs 4. At 13 nodes `(((()()))((()()))((()())))` needs 7.
   Such trees have many symmetries, hence few labellings.
2. *Some trees have exactly one labelling* (v with a leaves, a bare node, a node with b > a leaves; [`src/exhaust`](../exhaust/WRITEUP.md)). A walk has to hit it exactly. At 12 nodes they are among the trees with the largest repairs, 10. An induction would treat
   them as a separate, known family.

A usable induction hypothesis would therefore be "T has *many* labellings, spread out enough that a constant share can be repaired", outside a list of scarce trees. I did not find a form of "spread out" that is checkable and passes to the next tree.

**A lead.** Adamaszek, Allen, Grosu and Hladký ([Almost all trees are almost graceful](https://arxiv.org/abs/1608.01577)) prove that, for large n, trees without very busy nodes have such a labelling if a few extra numbers are allowed (γn of them).
Turning "almost" into "exactly" needs a last step that repairs a random-looking labelling locally. Item 1 suggests that such repairs exist and are small. I read only the abstract, and have not worked out whether the two fit together.

## 7. Follow numbers in single moves (exhaustive)

[`follow.cpp`](follow.cpp), [table](tables/follow.txt). The same question with S one branch closer to the star (one more edge at v) and distance counted in moves. For the best S the worst labelling is 4, 5, 8, 9, 10, 12 moves away at 6 to 11 nodes: this **Fails** to stay bounded even more
clearly. "Some labelling of S is one move from one of T" fails only for v with bare leaves and one or two busy branches: 3 of 500 trees at 11 nodes.

## 8. Checks

* [`check.py`](check.py), separate code without pruning: the same counts, groups and mean repairs at 7 and 8 nodes, with and without the 3-edge limit.
* [`lister_check.cpp`](lister_check.cpp): the lister behind `exact.cpp` finds the same number of labellings as the census for every rooted tree at 7 to 10 nodes.
* Guesses written before each run, several of them wrong: [`expected.md`](expected.md).

## 9. Not checked

* The least repair at large sizes; `scale.cpp` gives only an upper bound. Which re-hangs are the ones not repaired in time.
* Whether random labellings drawn longest first are typical of all labellings (they are not drawn uniformly).
* More than 12 nodes for §1 without limits, §2, §3, §5 (README §3 has connectedness to 14). The exact runs at 15 and 16 nodes with a leaf moved to v did not finish.
* Orders with a look-ahead of two moves. Larger samples at 80 to 200 nodes; longer times there.
* Literature: two web searches found nothing on local repairs of graceful labellings or walks in Kotzig's graph. No novelty is claimed. No Lean, no referee.

## 10. Commands

```sh
cd src/jump0; mkdir -p out; for p in census follow repair exact lister_check walk chain hop scale spread orders; do g++ -O3 -march=native -std=c++17 -pthread -o out/$p $p.cpp; done
out/census 12 99 1; out/census 13 3 1       # nodes, most edges per node, fewest at v
out/orders 11                               # sections 2, 3, 5 (12 nodes: 2 min)
out/repair 12 3; out/repair 13 3            # section 4 exact, B(n); 13 nodes: 70 s
out/follow 11 3; out/exact leaf 14 300 1 40
out/scale 200 200 5 10                      # nodes, labellings, seed, seconds each
out/spread rand 50 12 77 9 8 3 3000 0 0 0.5; out/hop rand 50 12 77 9 10 3 3000 1; out/chain direct rand 50 12 77 9 20 4
python3 check.py 8 3
cd ../.. && python3 src/figs/jump0_figs.py  # figures (needs matplotlib)
```

`walk.cpp` is the first, slow version of `hop.cpp`, kept for the record in `expected.md`. The first exceptions of all 22 orders and the counts above are in the scratch store: `kind = 'kill'` and `'stat'`, run `jump0`.
Nothing here takes more than about two minutes to rebuild, so no bulk file was stored.
