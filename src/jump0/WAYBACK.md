# The way back: exchanges without a common node nearly always work, and trees are few cuts away from a zigzag

Second part of [`src/jump0`](WRITEUP.md), after the helm's steer. Same target: what would let one labelled tree lead to another?

**What was found.**

1. **If the old and the new edge share no node, the [way back](../../GLOSSARY.md#way-back-condition) always exists from 11 nodes on, as far as checked.** Take any tree S, any edge of it, and any new edge that makes a tree T again.
   Is there a graceful labelling of S in which the two edges have the same length? Then the edge can be exchanged and T is labelled too. If the two edges share no node, the answer is yes for all 178,722 exchanges
   at 11 to 14 nodes. Below that exactly four fail, one at 6 nodes, two at 9 and one at 10 ([picture](../../figures/wayback_never.png)). If they do share a node, failures go on: 347, 550, 850, 1,306 at 11 to 14 nodes.
2. **Every tree to 14 nodes is a caterpillar's zigzag with few edges out of place.** Cut T into caterpillars, lay them from the outside in as zigzags; the cut edges must have the lengths left free at the joints, in any order
   ([piece layout](../../GLOSSARY.md#piece-layout)). The least number of cuts that leaves caterpillars is enough for 3,111 of 3,159 trees at 14 nodes, one more for 47, two more for one.
3. **The same rule builds trees.** Laying pieces by trial and error built every tree tried to 50 nodes, spiders with 20 legs among them, and 42 trees of equal stars to 105 nodes.
   Random trees: 6 of 6 at 70 nodes, 1 of 4 at 100 (50 seconds each).
4. **The number of moves to a caterpillar is not bounded.** It is at least the least number of cuts, which is (n − 5)/2 for the spider with legs of 2 nodes (argued, two lines, §3).
   But to 12 nodes it is never more than that least number plus one, starting from zigzag labellings, which are given by a formula.

**Status.** Item 1 is a **Conjecture**; items 2 and 3 are **Observations** (exhaustive to 14 nodes; samples). It implies the Graceful Tree Conjecture for n ≥ 11, so it is at least as hard. The sharper form of item 2, "one cut more is always
enough", **Fails** at 14 nodes. Nothing here is refereed.

![pieces of a tree laid from the outside in](../../figures/gloss_piece_layout.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| exchange (S, e, f) | take edge e out of the tree S and put a new edge f in, so that a tree T results. No lengths yet | a leaf moves to another node |
| way back | a graceful labelling of S in which e and f have the same length; it is then one of T as well | [picture](../../figures/gloss_exchange_way_back.png) |
| disjoint exchange | e and f share no node | the picture |
| c(T) | the least number of edges to cut so that only caterpillars are left | 0 for a caterpillar, 1 for a spider with 3 legs of 2 or more nodes |
| off(L) | the least number of edges of the labelling L that do not lie on one common [staircase](../../GLOSSARY.md#staircase) | 0 for a zigzag, 2 in the picture above |
| piece layout | pieces in an order, each taking the lowest and the highest unused numbers as a zigzag | picture above |
| joint | the place between two pieces in the layout. Joint j leaves free the length n − (nodes in the first j pieces) | 6 and 3 above |

## 1. Which exchanges always have a way back?

S and T together form a graph with one cycle, and e and f are two edges of that cycle. So the question is symmetric in S and T, and it is one labelling question about that graph. [`pairs.cpp`](pairs.cpp) runs through all labellings and all moves,
and compares with the list of all exchanges up to likeness ([table](tables/wayback.txt)):

| nodes | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| disjoint exchanges | 10 | 30 | 111 | 357 | 1,199 | 3,846 | 12,389 | 39,162 | 123,325 |
| never a way back | **1** | 0 | 0 | **2** | **1** | 0 | 0 | 0 | 0 |
| fewest labellings / median | 2 / 4 | 2 / 8 | 2 / 12 | 2 / 24 | 2 / 52 | 4 / 128 | 2 / 322 | 6 / 898 | 2 / 2,666 |
| common node: exchanges | 29 | 87 | 251 | 733 | 2,117 | 6,140 | 17,757 | 51,446 | 148,974 |
| never a way back | 14 | 35 | 74 | 133 | 229 | 347 | 550 | 850 | 1,306 |

I expected the opposite: failures only near the star, and only small.

![the four failures](../../figures/wayback_never.png)

> **Disjoint exchange (Conjecture).** *Let S be a tree on n ≥ 11 nodes, e an edge of S and f a new edge with no node in common with e, such that S − e + f is a tree. Then S has a graceful labelling in which e and f have the same length.*

* **It implies the Graceful Tree Conjecture for n ≥ 11.** Every tree that is not a star has a path a, b, c, d; take e = bc and f = ad.
* **Why a common node is harder.** If e = zy and f = zy′, the number of z must be exactly halfway between those of y and y′. A disjoint pair has no such tie. A node with many leaves is a bad halfway point; I have not turned that into a rule.
* **Attacks beyond the exhaustive range.** [`swap.cpp`](swap.cpp) takes one exchange and finds a way back or shows that there is none. The thinnest cases are near-stars, so: every disjoint exchange on 6 to 10 nodes with all further leaves on one or two of
  its nodes, 11 to 20 nodes in all: 39,884 cases (all for small cores, every 4th to 60th for larger), none without. Random labelled trees with a random disjoint exchange: 960 of 960 at 14 to 60 nodes, 60 of 60 at 100 and 150, 5 of 10 at 200, 1 of 5 at 300
  (the rest not within the step limit).
* **With v held on 0** it is much weaker: at 12 nodes 11,646 of 130,137 disjoint exchanges have no way back although both trees can be labelled with v on 0 (24, 19, 15, 11, 9% at 8 to 12 nodes).

**Does the share stay?** Not for one chosen exchange. In random labellings ([`share.cpp`](share.cpp)) the two edges of a disjoint exchange have equal length with share 0.115, 0.069, 0.042, 0.017, 0.007 at 10, 14, 20, 40, 80 nodes: slightly faster than 1/n. The 48% of
[`src/rehang` §8](../rehang/WRITEUP.md#8-the-same-census-without-the-gap) counts any exchange that leads to T, for the best S. The way back exists because a tree has more and more labellings (the median exchange gains a factor of about 2.5 to 3 per node), not because the share is large.

## 2. Pieces on one staircase

**The rule.** This is the [shell lemma](../two/WRITEUP.md#1-the-shell-lemma-argued) of `src/two` with whole trees cut into caterpillars. Pieces P₁, P₂, … with s₁, s₂, … nodes each take the lowest and highest unused numbers. The edges inside P₁ have
the lengths n − 1 down to n − s₁ + 1, those inside P₂ start at n − s₁ − 1, and so on. Left free: n − s₁, n − s₁ − s₂, …. So the labelling is graceful exactly when the cut edges have those lengths, each once.

* One cut is the Classical joining at equal depth (Kotzig 1973; ledger row 206). With more cuts a cut edge may take the length of *another* joint, as in the picture.
* With every edge cut the rule says nothing: every graceful labelling is of that kind. The content is in the *number* of cuts.
* off(L) of a labelling is the number of cuts of its best layout, if a cut-off single node may also lie in the middle of another piece's zigzag (corrected 23 Dec 2026; [`src/layout` §2](../layout/WRITEUP.md#2-one-cut)). The table below uses this slightly wider sense.
* Credit (added 23 Dec 2026): the rule is Classical, Koh, Rogers and Tan 1980, Theorem 5 with Corollary 7a; see [`src/layout`](../layout/WRITEUP.md).

**How many cuts?** All labellings of all trees ([`stair.cpp`](stair.cpp), [table](tables/wayback.txt)). off(L) can never be below c(T):

| nodes | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|
| trees | 47 | 106 | 235 | 551 | 1,301 | 3,159 |
| c(T) cuts are enough | 47 | 105 | 233 | 545 | 1,288 | 3,111 |
| one more | 0 | 1 | 2 | 6 | 13 | 47 |
| two more | 0 | 0 | 0 | 0 | 0 | **1** |

* The complete binary tree on 15 nodes behaves the same way: c = 1, but the search finds nothing with 1 or 2 cuts and finds 3 at once. (A search, so not shown to be impossible.)
* The exceptions lean to trees with few nodes of even degree (at most 3 for 20 of the 22 at 10 to 13 nodes). With one cut the exceptions are now explained exactly ([`src/layout` §2](../layout/WRITEUP.md#2-one-cut)).

**As a builder** ([`pieces.cpp`](pieces.cpp): change order, side, direction or a cut, keep if better, now and then if worse). Wrong labellings: 0; samples re-checked by [`pieces_check.py`](pieces_check.py).

| trees | nodes | built | cuts, least found / used |
|---|---|---|---|
| random | 20 / 30 / 50 | 20 of 20 / 12 of 12 / 10 of 10 | 1.4 / 2.7, 2.2 / 4.3, 4.8 / 7.4 |
| random | 70 / 100 | 6 of 6 / 1 of 4 | 7.8 / 10.3; 12 / 17 |
| spiders with legs of 2 nodes | 41 / 81 | 5 of 5 / 2 of 3 | 18 / 20.2; 38 / 40.5 |
| spiders with 3 legs | 100 | 6 of 6 | 1 / 2.7 |
| lobsters / complete binary | 40 / 63 | 10 of 10 / 2 of 3 | 4.5 / 6.6; 8 / 11.5 |
| 3 to 8 stars of 2 to 12 leaves at one node | 10 to 105 | 42 of 42 | up to 4 more than the least |

With at most one cut more than the least found: 532 of 532 at 16 to 40 nodes (random, spiders, lobsters). With none more: 508 of 532, the rest not found in 3 to 15 seconds.

*Why it gets easier with more pieces (a count, not an argument).* m + 1 pieces have (m + 1)! orders and about 4 ways to lie each, and m lengths must fit, in any of m! ways, each with chance about 1/n. Choosing the cuts gives back a power of n. So the
number of layouts should grow like a factorial of m. Trees with one or two cuts have few layouts, and that is where the exceptions are.

## 3. Moves by rule from a zigzag

Cattell (Discrete Math. 307 (2007), p. 3169; ledger row 206) exchanges one edge of a path in its zigzag labelling, by formula. [`rule.cpp`](rule.cpp) does this for all caterpillars and repeats it.

| nodes | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|
| trees reached after 1 move | 23 of 23 | 46 of 47 | 102 of 106 | 222 of 235 | 510 of 551 |
| after 2 | 23 | 47 | 106 | 234 | 548 |
| after 3 | | | | 235 | 551 |
| rooted trees (v on 0) after 3 | 112 of 112 | 283 of 283 | 715 of 715 | 1,833 of 1,837 | 4,744 of 4,757 |

The number of moves equals c(T) for all trees except the 1, 2 and 6 at 10, 11, 12 nodes in the table of §2, which need one more. c(T) was computed in two ways (cuts; exchanges between trees).

**No bound for all sizes (argued).** A move changes one edge, and a caterpillar's edges cannot contain more of T than some set of caterpillars does. So a labelling of T is at least c(T) moves from every labelling of a caterpillar. The spider with k legs of 2 nodes,
n = 2k + 1, has c = k − 2: a caterpillar holds at most two whole legs at the centre, and each cut spoils one leg. That is (n − 5)/2. ∎ The 0, 1, 2, 2, 2, 3, 3 of [the first part](WRITEUP.md#2-distance-to-the-easy-trees-exhaustive) are the start of this line.

So "at most 3 moves" is not the statement to aim at. "c(T) plus a little" is.

## 4. What this gives for an induction, and what is missing

* The disjoint exchange property is stronger than graceful, holds for all trees checked above 10 nodes, and says exactly that one step from S to T works. It does **not** chain: the labelling that serves S → T need not serve T → U. A proof would have to treat the
  graph with one cycle directly. When a leaf is added at a node that happens to carry 0, the labelling goes on; the missing step is the usual one, every other node.
* The piece layout does chain, since all exchanges are made at once. Its missing step is arithmetic: **choose cuts, order and sides so that the cut edges take exactly the free lengths.** With more cuts there is more room, so the hopeful form is
  "enough pieces always fit", with the number of pieces chosen freely. A first test case for an argument by hand: k equal stars at one node, where all pieces are alike.

## 5. Checks

* `swap.cpp` (search, one exchange at a time) and `pairs.cpp` (listing) agree on the number of disjoint exchanges and on the failures at 6, 7, 9 and 10 nodes. [`swap_check.py`](swap_check.py): 150 of 150 found labellings at 14, 30, 60 nodes good from the definition.
* `pieces_check.py`: 86 of 86 layouts good: labels, lengths, pieces are caterpillars, cut edges have the free lengths.
* `stair.cpp` and `rule.cpp` give the same tables at 8 to 12 nodes by different routes.
* Guesses before each run: [`expected.md`](expected.md). Two were wrong.

## 6. Not checked

* Failures with a common node: no rule found. Whether they end.
* Whether two more cuts are always enough beyond 14 nodes; whether the 15-node binary tree really has no layout with 1 or 2 cuts.
* Pieces that are not caterpillars but have an α-labelling (allowed by the rule, not used here). They would need fewer cuts.
* Exchanges are compared through 64-bit keys; a clash is possible in principle.
* Literature: two web searches found neither statement ([Truszczyński's conjecture](https://www.degruyterbrill.com/document/doi/10.1515/dema-1984-0211/pdf) on graphs with one cycle is related but asks for n different lengths). No novelty is claimed.

## 7. Commands

```sh
cd src/jump0; mkdir -p out; for p in pairs swap share stair rule pieces; do g++ -O3 -march=native -std=c++17 -fopenmp -o out/$p $p.cpp; done
out/pairs 12 1; out/pairs 13 1 0; out/pairs 14 1 0      # nodes, list failures, 0 = skip v on 0; 13 nodes: 30 s, 14 nodes: 5 min or more
out/swap hubs 8 14 1 2000000 1; out/swap random 40 200 2 300000 45; DUMP=1 out/swap random 30 50 9 300000 45 | python3 swap_check.py
out/share 20 5000 1; out/stair 13; out/rule 12 4        # 14 nodes for stair: about a minute and a half
out/pieces random 50 10 1 5 3; out/pieces st5x4 0 1 1 5 3; DUMP=1 out/pieces lobster 30 10 7 5 3 | python3 pieces_check.py
cd ../.. && python3 src/figs/wayback_figs.py
```
