# Slides without walls, and labels in more dimensions (26 December 2026)

Brief: [`2026-12-26_walls_and_dimensions.md`](briefs/2026-12-26_walls_and_dimensions.md). Programs: `src/walls/`. One session, no helpers.
"Argued" = a complete argument is written below, not refereed.

## Result first

1. **A slide that never lets two edge lengths become equal goes nowhere.** For every tree on at least 3 nodes, no two
   graceful labellings lie in the same region (argued, all sizes). Every move between labellings lets one edge pass another.
2. **The complete invariant of a region** is the order of the edge lengths *and* the direction of every edge except the
   shortest. The order alone is not enough (argued, all sizes).
3. **"Every order of lengths has a graceful labelling" Fails at 4 nodes**: the path with its two end edges longest. It
   holds for a tree on at least 4 nodes only if the tree is a star (argued, all sizes).
4. **What survives: three levels.** *Every tree with a chosen leaf has a graceful labelling with at most three levels from
   which that leaf can be deleted, and its gap closed, leaving a graceful labelling.* **Observation**, all trees on n ≤ 16
   nodes. With two levels it **Fails** at 7 nodes. This is the candidate worth a longer unit.
5. **More dimensions make room and give nothing back to the line.** Every graceful labelling folds into every box
   (argued), so box labellings are the weaker thing. In a proper box every node can be put in the corner
   (**Observation**: boxes of 6, 8, 9, 10 and 12 nodes, all trees); on the line this fails from 6 nodes.

![three levels, and a leaf that comes off](../figures/walls_levels.png)

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| wall | a position of the nodes where two edges have the same length | path A-B-C at 0, 1, 2: both edges have length 1 |
| region | all positions reachable from each other without touching a wall | path A-B-C with A-B longer than B-C and B above A |
| turn over | an edge going up becomes an edge going down | the green edge in the second picture |
| level | give a node a height so that every edge goes up exactly 1 from its smaller number to its larger one; the levels are the heights used | the picture above: 0, 2, 3 bottom; 1, 5, 6 middle; 4 top |
| comes off alone | delete a leaf, close its gap, still graceful ([glossary](../GLOSSARY.md#comes-off-alone)) | the red leaf above |
| box labelling | nodes on the points of an a × b box, all edge vectors different up to sign | §Part 2 |
| y_e, m | y_e = the number of the far node of e minus that of the near node (tree rooted); m = n − 1 edges | |

## Part 1: walls

### (a), (b) The regions

A tree has no loop, so the signed lengths y_e can be chosen freely and fix the positions up to a shift. The space is R^m
and the walls are the planes y_e = y_f and y_e = −y_f. This is the classical reflection arrangement D_m, with
2^(m−1) · m! regions. A length may pass through 0, because no other edge is that short: **the shortest edge turns over
freely**. A region is therefore the order of the |y_e| and the signs of all but the smallest.

**No region holds two graceful labellings (n ≥ 3).** Two in one region have the same lengths 1 … m on the same edges
and the same directions, except perhaps for the length-1 edge. Say turning it over moves the part B by 2 against the
rest A. With I(x) = 1 + x + … + x^(n−1) and A(x), B(x) listing the numbers used, A + B = I and A + x²B = x^c I.
Setting x = 1 after differentiating gives 2|B| = cn, and 0 < |B| < n, so c = 1. Subtracting,
(x² − 1)B = (x − 1)I, so (1 + x)B = I: B is the even numbers, A the odd ones. Every edge inside A or B then has even
length, so the only odd length is 1, and n is even. For n ≥ 4 length 3 has no edge; n = 2 is excluded. ∎
(A shift by −2 is the mirror image.) Checked: 0 cases for all trees on n ≤ 10.

So of the 2^(m−1) · m! regions of a tree, exactly as many hold a graceful labelling as the tree has labellings.

**If positions must differ too**, more walls are added and the regions only get smaller, so (1) stays true. Counts by
the finite field method (`regions2.cpp`; polynomial fitted, two spare primes agree):

| n | trees (parents of nodes 1, 2, …) and regions |
|---|---|
| 4 | path 60, star 48 |
| 5 | path 672, `0 1 0 0` 576, star 384 |
| 6 | path 10,560; `0 1 0 3 0` 9,280; `0 1 1 0 4` 8,960; `0 1 1 0 0` 8,000; `0 1 0 0 0` 6,720; star 3,840 |

Star: 2^(n−1) (n−1)!, the regions of the arrangement B_(n−1).

**What slides freely.** Adding the same amount t to every length crosses no wall. The nodes move by t times their
level. With two levels one side slides, as the upper side of an α-labelling does; with more levels each level
slides at its own speed.

### One wall at a time

Crossing one wall exchanges two neighbouring lengths k and k + 1; the length-1 edge may turn over as well.

![one wall crossed](../figures/walls_one_wall.png)

* **Observation (all trees, n ≤ 9).** A single-wall step that changes the drawing always turns the length-1 edge over
  (4, 8, 20, 68, 268 such steps at n = 5 … 9, counted over all drawings). All others only rename two leaves of one node.
  This is the author's picture: the short edge is the one that gets past.
* **Argued, for k ≥ 2 with the length-1 edge not turned.** Let A and C be the outer pieces cut off by the two edges;
  each moves by 1 against the middle. The sum of the moves is a multiple of n and is smaller than n in size, so it is
  0: the pieces move in opposite directions, |A| = |C| = s. Then A(x)(x − 1) + C(x)(1/x − 1) = 0, so C = A + 1 (the pieces trade places).
  The edges inside A and C need 2(s − 1) different lengths among the at most s(s − 1)/2 differences of one set, so
  s = 1 or s ≥ 4. For s = 1 the leaves are on p and p + 1 with edges of length k and k + 1 going the same way, so both hang on p − k. For s ≥ 4 all differences are at least 2 (A and
  A + 1 are disjoint), and s = 4 needs six different ones, so n ≥ 9. No example with s ≥ 4 is known here.
* **How many walls to join all labellings of a tree** (least w so that steps of at most w walls connect them; the same
  drawing or its mirror image counts as one). Largest over trees at n = 5 … 10: 3, 8, 8, 14, 15, 21. **Observation.** It
  grows; no fixed w is suggested. Compare Rhys ([deposit](https://zenodo.org/records/25661114), 26 Dec 2026, abstract and
  pp. 1–3 read): on a fixed tree no fixed number of changed numbers per move connects all labellings (their diameter-4
  family). Their count is of nodes changed, ours of walls. Younso's length-1 edge
  ([2612.01471](https://hexagonmath.org/2612.01471v1)) is a different statement: there the tree changes and the
  numbers stay.

### (c) Which orders occur

**Only stars have every order.** In a graceful labelling length m joins 0 and m, and length m − 1 joins 0 and m − 1 or 1
and m. So the two longest edges share a node. A tree on at least 4 nodes that is not a star has two edges with no common
node, and no graceful labelling makes these the two longest. A star with its centre on 0 has every order. ∎
Smallest: the path of 4 nodes.

The same obstruction does not explain everything: asking only for **connected orders** (longest first, each new edge
touching the earlier ones, the growth placements of README §8) also **Fails** at 4 nodes (path, middle edge longest).

| n | mean share of orders that occur | connected orders that occur |
|---|---|---|
| 4 | 0.667 | 8 of 10 |
| 5 | 0.472 | 34 of 46 |
| 6 | 0.258 | 180 of 324 |
| 7 | 0.137 | 1,040 of 2,326 |
| 8 | 0.065 | 7,095 of 21,624 |
| 9 | 0.031 | 54,785 of 209,814 |
| 10 | 0.013 | 478,918 of 2,454,916 |

**The tournament** (all trees; first failure):

| Candidate | First failure |
|---|---|
| every edge can be the longest | 4 nodes (path) |
| every edge can be the shortest | 4 nodes (path) |
| every leaf edge can be the longest | 7 nodes, `0 1 1 0 4 0` |
| every leaf edge can be the shortest | 6 nodes, `0 1 0 3 0` |
| every leaf edge longest in a growth placement | 7 nodes, `0 1 1 0 4 0` |
| two levels, every leaf edge longest / shortest | 6 nodes, `0 1 0 3 0` |
| three levels, every leaf edge longest | 7 nodes, `0 1 1 0 4 0` |
| three levels, every leaf edge shortest | 6 nodes, `0 1 0 3 0` |
| two levels, every leaf comes off alone | 7 nodes, the spider with three legs of 2 nodes |
| there is a labelling with two levels | none, n ≤ 12 |
| **three levels, every leaf comes off alone** | **none, n ≤ 16** |

### (d) Adding a leaf

Forgetting the leaf edge sends a region of T + leaf to a region of T; 2(m + 1) regions of T + leaf lie over each region of T
(m = edges of T, m ≥ 2). Every region is hit, so this map alone carries no information. What matters is the point:
deleting the leaf and shortening all longer edges by 1 keeps the order and every direction, but two nodes can land on
one number. They do not exactly when the leaf comes off alone, which is Khalladi's Theorem 3 and README §24. The share of
(labelling, leaf) pairs for which it works falls: 0.76, 0.66, 0.51, 0.41, 0.32 for n = 5 … 9.

As directions are kept, **deleting a leaf that comes off alone never adds a level**. So "at most three levels" is a class closed under
deletion, and the candidate is:

> **Three-level candidate.** For every tree T and every node v there is a graceful labelling of T with at most three
> levels and a gap that takes a new leaf on v, still with at most three levels.

* **Observation**: all T on up to 15 nodes (so up to 16 with the leaf), by `gap3.cpp`; to 13 with the leaf also by
  `walls.cpp`, and to 9 by `check.py`, which shares no code with them.
* Beyond that, random trees, all nodes v: 30 of 30 at 16 nodes and 10 of 10 at 18; 5 of 6 at 20; at 24, none of the 3
  that reported finished. The unfinished ones are **undecided** (time ran out), not failures. Of 23 chosen trees of
  diameter at most 4 on 5 to 21 nodes, 21 finished with yes and 2 are undecided.
* Without the levels this is the MathWorld observation (E. Weisstein; E. Pegg's leaf extension), reported there through
  22 nodes. The three levels are what is added.
* **Where two levels fail** (every n ≤ 11, by `walls.cpp`): one tree each at n = 7 to 10 and three at n = 11, all of diameter 4: branches with (1,1,1), (2,1,1),
  (2,2,1), (4,1,1) leaves, then (5,1,1), (3,3,1) and (2,2,2) with a bare leaf.
* **Not an induction yet.** The labelling of T depends on v, and nothing says how to get from the one for v to the one for
  another node. This is "root switching", the obstruction Khalladi names.

**A use of three levels (argued).** If a tree with m edges has a graceful labelling f with at most three levels, it divides the
complete graph on 2mx + 1 nodes cyclically, for every x ≥ 1. *Proof.* Let h be the level (0, 1, 2). For j = 0 … x − 1 put
f_j = f + jm·h. Its lengths are jm + 1 … jm + m, so together the x copies use each of 1 … xm once. If f_j(u) = f_j(v)
with u ≠ v, then f(u) − f(v) = jm(h(v) − h(u)) is a nonzero multiple of m, so u, v carry m and 0 and
h(node on 0) = h(node on m) + 1; but these two are joined and the node on m is one level higher. And two values differ by at
most m + 2(x − 1)m < 2mx + 1, so nothing wraps round. Turn the x copies round the 2mx + 1 points. ∎ The method is Rosa's (1967) for
α-labellings; for two levels the result is, from memory, that of El-Zanati, Kenig and Vanden Eynden on *near
α-labelings* (2000, not opened). For three levels: not found in what we have read, after a short search.

## Part 2: more dimensions (coarse scan)

**Definition that has the line inside it.** Nodes on the points of an a × b box with ab = n, one per point; the n − 1 edge
vectors all different up to sign. With b = 1 this is graceful.

**Folding (argued).** Send the number p to the point (p mod a, ⌊p/a⌋). As p = x + a·y, equal vectors up to sign give
equal lengths. So a graceful labelling folds to a box labelling for every a × b = n. The converse is false: a box has
2ab − a − b vectors up to sign, (a − 1)(b − 1) more than are needed, and two different vectors can fold back to one length.
So a box labelling of every tree would *not* give the conjecture.

| Box | labellings, all trees, nodes named | trees with a node that never gets the corner | trees whose labellings are all joined by exchanging two nodes |
|---|---|---|---|
| 4 × 1 (line) | 16 | 0 of 2 | 1 |
| 2 × 2 | 32 | 0 of 2 | 1 |
| 6 × 1 (line) | 376 | 1 of 6 | 1 |
| 3 × 2 | 1,244 | 0 of 6 | 4 |
| 8 × 1 (line) | 15,096 | 3 of 23 | 1 |
| 4 × 2 | 86,592 | 0 of 23 | 7 |
| 9 × 1 (line) | 117,048 | 3 of 47 | 1 |
| 3 × 3 | 1,126,640 | 0 of 47 | 14 |

Also no missing (tree, node) pair in 5 × 2 (106 trees), 6 × 2 and 4 × 3 (551 trees each), nor in thin samples at 7 × 2 (16 trees)
and 4 × 4 (13 trees).

**The four wishes of [OPERATIONS.md](../OPERATIONS.md).**

| Wish | In a box |
|---|---|
| a chosen node on 0 | granted, as "in the corner", in every box tried with both sides at least 2 |
| add a leaf on a chosen node, nothing else moves | granted at once by adding a row: the new vector (·, 1) is new. The price is an unfilled box |
| delete some leaf and close its gap | no meaning yet: a box minus one point is not a box |
| make every tree α | not tested: there is no agreed 2-dimensional α |

**Groups.** Labels in Z_a × Z_b with ab = 2n − 1, each difference class {d, −d} used once (Rosa's ρ-labelling in another
group; it divides the complete graph on 2n − 1 nodes): every tree has one for Z_3 × Z_3 (3 trees), Z_5 × Z_5 (1,301) and Z_9 × Z_3 (3,159). **Observation.** With
Z_2^k and n = 2^k nodes, every nonzero element used once, it **Fails** at 4 nodes (path); at 8 nodes 18 of 23 trees have none. For
paths a reason is known (the two ends would have to be equal): stated in [arXiv:2509.05280](https://arxiv.org/abs/2509.05280) (search summary).

**Neighbouring problems, by their literature names.** Golomb rectangles and Sidon sets in Z² ask for all pairs of
points to have different vectors; here only the pairs joined by the tree. Costas arrays add one node per row and column.
The set-graceful labellings of Acharya are, from memory, the Z_2^k case. Counting integer points off a set of planes is the
*inside-out polytope* method of Beck and Zaslavsky ([arXiv:math/0309330](https://arxiv.org/abs/math/0309330), search summary); it is
the natural frame for Part 1. Complex numbers add nothing to the box as long as only differences are used.

**Search done.** Five web searches on graceful labellings with hyperplane arrangements, lattice labels, groups, and gracious labellings.
No paper on regions, on levels, or on trees in boxes turned up. A short search; not a claim of novelty. A labelling with two levels is,
from memory, a *gracious* labelling (Grannell, Griggs and Holroyd, *Modular gracious labellings of trees*), and that every tree
has one is their conjecture; the paper was not reached and should be read before levels are presented as ours.
Follow-up, 27 December: [`three_levels_literature_27dec.md`](three_levels_literature_27dec.md) (two levels is indeed their
open conjecture; the leaf clause was not found).

## Recommendation

* **Give the longer unit to the three-level candidate**, not to walls or boxes. First steps: read the gracious-labelling
  paper; look for a rule for the diameter-4 trees where two levels fail; then ask for moves that keep three levels and change v.
  End it if a tree fails, or if the switch from v to a neighbouring node needs more changes as n grows.
* **Close walls as an induction.** Regions separate all labellings, and the walls needed between them grow.
* **Park dimensions.** One question is worth keeping: can every node of every tree be put in the corner of every box with
  both sides at least 2? It is weaker than anything about the line, but it may have a proof, and the line version is false.

## Reproducing

```sh
cd src/walls
g++ -O2 -o walls walls.cpp       && ./walls 9 dist && ./walls 9 cand && ./walls 13 lead
g++ -O2 -o gap3 gap3.cpp         && ./gap3 13              # three-level candidate; LEVELS=2 for two; ./gap3 18 rand 10 1 5
python3 family.py ./gap3                                   # chosen trees of diameter at most 4
g++ -O2 -o regions2 regions2.cpp && ./regions2 6
g++ -O2 -o grid grid.cpp         && ./grid box 3 3 && ./grid corner 4 3 && ./grid group 5 5 && ./grid xor 4 2
python3 check.py 8                                         # separate check of regions, single-wall steps, levels, leaves
python3 ../figs/walls_figs.py
```

Costs: `walls 13 lead` 19 s; `gap3 14` under a minute on 4 cores, `gap3 15` a few minutes on 3; the rest seconds, up to 100 s for 9-node boxes. `walls … cand`
stops a tree early from n = 10 on, so the rows on "every edge" are reported only to n = 9. No table was large enough to store.
