# The arithmetic of the piece layout: equal branches go in by rule, one cut is solved exactly, but the rule does not scale by itself

Brief: [`notes/briefs/2026-12-23_piece_layout.md`](../../notes/briefs/2026-12-23_piece_layout.md). It follows [`src/jump0/WAYBACK.md`](../jump0/WAYBACK.md).

**What was found.**

1. **The [piece layout](../../GLOSSARY.md#piece-layout) rule is known.** Koh, Rogers and Tan ("Products of graceful trees", Discrete Math. 31 (1980) 279–292) have both halves: any m trees with an [α-labelling](../../GLOSSARY.md#alpha-labelling) can be laid so that
   only m − 1 lengths are missing (Corollary 7a), and any tree whose edges take the missing lengths joins them (Theorem 5). **Classical.** What I did not find elsewhere is cutting a *given* tree and counting the cuts.
2. **Equal branches go in by rule, any number of them.** For k stars of a leaves at one node r: put star, r, star outermost, then the other stars with their centres alternately high and low. The cut edges take exactly the free lengths (picture).
   The same rule takes any branches with equal profile (§1), also different ones, at any size.
3. **One cut is solved exactly.** Whether a tree has a layout with one cut can be read off from where the two ends of the cut edge can stand in their pieces. This agrees with the exhaustive table tree for tree: 2,781 trees at 7 to 14 nodes, the same 65 exceptions.
4. **Stars of different sizes never fit whole.** With one equation per cut, at most 2, 2, 3, 3, 3 of the k sizes can be chosen freely for k = 3 to 7. Two extra cuts, both leaves, were enough for k = 3 to 9 stars with 2, 3, …, k + 1 leaves, but I see no rule in the order.
5. **The least number of cuts serves a shrinking share.** For two random caterpillars joined by an edge, one cut is enough for 95, 93, 80, 52, 42% at 20, 30, 50, 100, 200 nodes. So the rule needs extra cuts at large sizes, and which ones is found by search only.
   This meets the brief's second condition for ending the attempt.

**Status.** Item 2 is argued by hand here (§1), not refereed, so not marked Proved. Items 3 to 5 are **Observations** (3 exhaustive to 14 nodes; 4 and 5 computed or sampled at the sizes given). The trees of item 2 with equal stars were known to be graceful
(Stanton and Zarnke 1973, as cited in README §39 and [`papers_read_5`](../../notes/papers_read_5.md)). The Graceful Tree Conjecture stays open.

![five equal stars laid by rule](../../figures/layout_equal_stars.png)

From [`INTUITION.md`](../../INTUITION.md) this uses the line, the brackets and piece 4 (start from the trivial shapes).

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| piece, cut edge, free length | the tree is cut into pieces, laid from the outside in; each place between two pieces leaves one length free, the number of nodes not yet laid | 12, 8, 4 in the picture |
| zigzag | a caterpillar on the lowest and highest free slots, so that all its edges pass over the inside | the two outer stars |
| high, low | a piece's nodes stand at the two ends of the free stretch: the upper end is high | centres 13 and 9 high, 5 low |
| depth of a node | nodes of its piece on its own side, further out (or, read from the other end, further in) | centre of a star: 0 |
| profile (x, y, d) | a branch with x nodes on its root's side, y on the other, d nodes of the root's side outside the root | star with a leaves: (1, a, 0) |
| c(T) | least number of cuts that leaves only caterpillars | 3 in the picture |
| extra cuts | cuts beyond c(T) | — |

## 1. Equal branches

**Statement.** Take a tree laid with a gap under all arcs, r one of its nodes, on the high side, with exactly y + d nodes between r and the gap. Hang on r any m branches, each with its own α-labelling, all of profile (x, y, d) with x = 2d + 1. Put them into the gap one inside the other, the
root's side alternately high, low, high, …. The result is a graceful labelling.

**Argument.** Let s = x + y. The free lengths are ms, (m − 1)s, …, s. Before the first branch the highest free slot is y + d + 1 below r and the lowest is y + d + ms below r. Two neighbouring branches together use s slots at each end.
* The (i + 1)-st *high* branch comes after i such pairs, so its root is (y + d + 1) + is + d below r. As y + 2d + 1 = s, that is (i + 1)s.
* The (i + 1)-st *low* branch comes after i pairs and one high branch, which used y low slots. Its root is (y + d + ms) − is − y − d below r, that is (m − i)s.

There are ⌈m/2⌉ high and ⌊m/2⌋ low branches, so the lengths are s, …, ⌈m/2⌉s and ms, …, (⌈m/2⌉ + 1)s: each free length once. ∎

* Equal stars: x = 1, d = 0, and r between two stars has the y = a leaves of the second star between itself and the gap. That uses k − 2 = c(T) cuts.
* [`stars.py`](stars.py) checks from the definition: 1,599 cases with equal stars (k = 2 to 40, a = 0 to 40), 20,000 random cases with unlike branches of equal profile, and one with 60 branches on 619 nodes ([output](tables/stars.txt)).
* *Limits.* The root must stand in the middle of its side. The edges at r do not all pass over the last gap, so this is a last step: nothing further can be put inside.
* *Nearest known results.* Koh–Rogers–Tan 1980, Theorems 2 and 4 (trees of equal size with roots at equal labels, in pairs). I have not compared the statements line by line and claim no novelty.

## 2. One cut

Cut edge uw, n nodes. With one cut there is one equation. A layout exists in exactly these cases (argued from the rule for nested pieces; checked as below):

* *Nested.* u is in the outer piece with t nodes of its side between it and the gap; w is in the inner piece, which needs no gap, with t nodes before it in the piece's line, *on either side*. In a zigzag a spine node has at most 2 depths (one per direction) and a leaf has a run of them, so both sets are quick to list.
* *A leaf halfway.* The cut-off piece is a leaf w. In the zigzag it lies as a leaf of another node z, and stands exactly halfway between z and its true neighbour u (Cattell's exchange, Discrete Math. 307 (2007), p. 3169).

The second kind is not nested: w lies in the middle of the other piece's zigzag. My table in WAYBACK §2 counts "edges off one staircase", which allows this; its wording is corrected.

[`onecut.py`](onecut.py) against the exhaustive [`stair.cpp`](../jump0/stair.cpp) ([table](tables/onecut.txt)):

| nodes | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|
| trees with c(T) = 1 | 10 | 31 | 88 | 244 | 659 | 1,745 |
| nested | 10 | 30 | 86 | 238 | 646 | 1,689 |
| only by a leaf halfway | 0 | 0 | 0 | 0 | 2 | 11 |
| neither | 0 | 1 | 2 | 6 | 11 | 45 |
| in the exhaustive list | 0 | 1 | 2 | 6 | 11 | 45, the same trees each time |

**What the exceptions share.** Of the 48 trees at 14 nodes that need extra cuts, 45 have c(T) = 1 and 3 have c(T) = 2. For c(T) = 1 the reason is always the one above: no edge that can be cut has fitting ends. Of the 78 trees at 10 to 14 nodes with no nested layout, 30 have only one edge that can be cut
(297 of all 2,767 such trees). The other 48 have 3 to 5, all missing. The smallest has 10 nodes: 4 edges to choose from, for example ends with slots {0} and {1, 2, 3, 4}. So the trees are tight in the sense of the brief, but "tight" means "these few sets miss each other"; I found no shape that says it more simply.
I did not analyse the 5 trees with c(T) = 2 (2 at 13 nodes, 3 at 14).

**At larger sizes the share falls** ([`onebig.py`](onebig.py), [table](tables/onebig.txt)):

| nodes | 20 | 30 | 50 | 100 | 200 |
|---|---|---|---|---|---|
| two random caterpillars joined, one cut enough | 190 of 200 | 186 of 200 | 159 of 200 | 104 of 200 | 25 of 60 |
| edges that can be cut, on average | 4.5 | 3.8 | 3.5 | 2.9 | 2.5 |
| spiders with 3 legs | 60 of 60 | 51 of 60 | 42 of 60 | 26 of 60 | 20 of 60 |

I expected the opposite. The sets hold a few slots out of many, and there are fewer cuts to choose from. This counts nested layouts only.

## 3. Counting unknowns and equations

k stars at r, two of them beside r in one piece, the other m = k − 2 whole. For a fixed order, fixed sides and a fixed matching of cut edges to free lengths, the conditions are m linear equations in the k sizes. [`cone2.py`](cone2.py) runs through all orders, sides and matchings ([table](tables/cone2.txt)):

| k | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|
| patterns with a solution | 3 | 7 | 15 | 31 | 63 |
| most sizes that can be chosen freely | 2 | 2 | 3 | 3 | 3 |

* The number of patterns is 2^(k−1) − 1 in this range. I have no reason for it.
* A direct test on the line, without equations ([`stars_exact.py`](stars_exact.py), [table](tables/stars_exact.txt)): 64 of 120, 49 of 210 and 75 of 126 choices of sizes work for k = 3 (sizes 2 to 9), 4 (2 to 8), 5 (2 to 6). None has all sizes different.
* Example with free sizes, by hand: stars of sizes a, b, a, c, b, a inside, high and low alternating, with a star of size a next to r. a, b and c are free.

So for stars of different sizes extra cuts are forced. How many, for stars with 2, 3, …, k + 1 leaves (search, [table](tables/different.txt))?

| k (nodes) | 3 (13) | 4 (19) | 5 (26) | 6 (34) | 7 (43) | 8 (53) | 9 (64) | 10 (76) | 12 (103) |
|---|---|---|---|---|---|---|---|---|---|
| extra cuts, least found | 2 | 1 | 2 | 2 | 2 | 2 | 2 | 5 | none found |

At 10 to 14 stars the search ran out of time (75 seconds per try), so 5 says little. In all layouts looked at (k = 5 to 8, [`read_layouts.py`](read_layouts.py)) the two extra cuts are two leaves. They take up two lengths that the stars cannot. The order of the stars looks like the solution of a
number puzzle and changes completely from k to k + 1. (All trees of diameter 4 are known to be graceful, so these trees are a test of the rule only.)

## 4. What this means for the target

* The rule is right for every size where the branches are *alike*, and there it needs no search.
* For unlike branches the least number of cuts is not enough, and a bounded number of extra cuts seems to be. But "seems to be, by search" is where the target stood before. The missing step is unchanged: **a rule for the order.** I would not spend another unit on the plain piece layout.
* What could be used: §1 as a *last step* in the slot-set builder of [`src/e2e`](../e2e/WRITEUP.md), for a root with many equal branches. Not tried.
* A layout where every cut edge takes its *own* free length has a gap under all arcs, so it is the joining rule, one piece at a time. All that is gained beyond that builder comes from edges that take each other's lengths, as in §1 and in the swap of [`src/two`](../two/WRITEUP.md).

## 5. Not checked

* The brief's step 4 on lobsters, binary trees and random trees at 100 to 500 nodes by rule: there is no rule for them to throw.
* Whether the share of trees served by one *extra* cut also falls with n.
* k ≥ 10 different stars; whether 1 extra cut is impossible at k = 5 to 9 (searched 12 seconds, not excluded).
* Literature: Koh–Rogers–Tan from [our reading notes](../../notes/papers_read_5.md), not from the scan again. Bell and Cummins, "Graceful pairings" (Australas. J. Combin. 75 (2019) 343–356) and Suparta and Ariawan, "Expanding graceful trees" (Electron. J. Graph Theory Appl. 8 (2020) 217–232) use the same notion according to search summaries;
  not opened (the first is on a host blocked here). Mavronicolas and Michael: not found. Hrnčiar and Haviar's transfers move leaves between two nodes of a labelled star; a different tool.
* No Lean, no referee. Guesses before each run, several wrong: [`expected.md`](expected.md).

## 6. Commands

```sh
python3 src/layout/stars.py                                  # section 1
g++ -O3 -march=native -std=c++17 -fopenmp -o src/layout/out/stair src/jump0/stair.cpp; src/layout/out/stair 13 > src/layout/tables/stair13.txt
python3 -W ignore src/layout/onecut.py 14                    # section 2, compares with tables/stair*.txt (stair 14: 100 s)
python3 -W ignore src/layout/onebig.py                       # a few minutes
python3 src/layout/cone2.py 5; python3 src/layout/cone.py 6; python3 src/layout/stars_exact.py     # section 3; needs numpy, scipy, sympy
g++ -O3 -march=native -std=c++17 -o src/layout/out/pieces2 src/layout/pieces2.cpp; src/layout/out/pieces2 df8 0 2 1 12 2     # k, -, trees, seed, seconds, extra cuts
python3 src/figs/layout_figs.py
```
