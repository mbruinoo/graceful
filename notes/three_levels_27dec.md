# Three levels as an induction (27 December 2026)

**Helm note (27 Dec).** Item 2, the branches (b, 1, 1), was refereed: [stands, three wording repairs](../tools/meet/referee/three_levels_b11_A.md) (say that "only a above B" cannot happen; mention the skipped length matching, which needs a negative number; list the lengths in (iii)). The referee's case list also shows the labelling in (iii) is the only one. The rest of this note is not refereed.

Brief: [`2026-12-27_three_levels.md`](briefs/2026-12-27_three_levels.md). Programs: [`src/levels/`](../src/levels). One session, no helpers.
"Argued" = a complete argument is written below, not refereed. Two levels = *gracious* (Grannell, Griggs, Holroyd) = *near α*
(El-Zanati, Kenig, Vanden Eynden) = *locally bipartite graceful* (Van Bussel); that every tree has one is their open conjecture; see the [literature check](three_levels_literature_27dec.md).

## Result first

1. **Two levels are already enough, except for one kind of tree.** *For every tree and every leaf y there is a graceful labelling in which
   every node is above all its neighbours or below all of them, and from which y can be deleted and its gap closed, unless the tree is a
   centre with exactly three leafy branches (and at most one bare leaf).* **Observation**: all trees on n ≤ 16 nodes. This is
   the gracious conjecture with the leaf clause added and the exceptions named; the exceptions all have diameter 4.
2. **The exceptions never stop (argued, all sizes).** For a centre with branches of b, 1 and 1 leaves, a leaf on a 1-branch comes off alone from some
   two-level labelling exactly when 3 divides b. For every b one explicit three-level labelling works, with a single leaf the wrong way (picture).
3. **How far beyond two levels one must go.** One wrong leaf is enough for every tree on n ≤ 14 nodes and **Fails** at 15 (branches 7, 3, 1: two are needed).
   Two wrong nodes **Fail** at 19 (branches 9, 5, 1: three). Three wrong nodes are enough for all three-branch trees on 12 to 20 nodes. Three levels never failed.
4. **As an induction it does not carry.** No single labelling serves every node, from 6 nodes on. If a labelling may be repaired by
   moving k edges before each new leaf, the k needed grows: 3, 3, 4, 5, 5, 6 at 9 to 14 nodes for all trees, and 8 at 19 nodes already for
   trees with at most 4 inner nodes.

![one leaf the wrong way](../figures/three_levels_one_leaf.png)

So: keep statement 1 (a sharper target, with a known short list of exceptions), drop "insert a leaf, repair a bounded amount".

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| level | give the nodes heights so that every edge goes up by 1 from its smaller to its larger number; the levels are the heights used ([glossary](../GLOSSARY.md#level)) | picture: light, dark, orange |
| wrong node, wrong leaf ("odd" in the code) | with three levels, a node of the smaller of the two end levels: it is above its neighbours although the rest of its side is below, or the reverse | the orange leaf |
| serves v | a new leaf can be put on v in some gap, nothing else changing its order, and the result is graceful with at most three levels | right panel serves node 5: put the red leaf back |
| comes off alone | delete a leaf, close its gap, still graceful ([glossary](../GLOSSARY.md#comes-off-alone)) | the red leaf |
| branches (b, 1, 1) | a centre w without bare leaves, joined to three nodes carrying b, 1 and 1 leaves | picture: (2, 1, 1) |
| repair number at H | the least k such that, whoever names the nodes, we can add leaves one at a time up to H nodes when we may move at most k edges (keeping the tree and the lengths) before each new leaf | 3 at H = 9 |

## 1. Mining (all labellings with at most three levels)

Three levels are hardly a restriction at small sizes: they hold 21,486 of 23,576 labellings at 10 nodes and 917,606 of 1,112,032 at 12. What each tree offers:

| n | trees | labellings, ≤ 3 levels | built by single inserts | built by one- and two-leaf inserts | trees with a node that no single-insert labelling serves | trees where no one labelling serves every node |
|---|---|---|---|---|---|---|
| 6 | 6 | 40 | 26 | 40 | 0 | 1 |
| 7 | 11 | 164 | 76 | 162 | 0 | 1 |
| 8 | 23 | 738 | 224 | 694 | 1 | 6 |
| 9 | 47 | 3,810 | 694 | 3,244 | 4 | 14 |
| 10 | 106 | 21,486 | 2,136 | 15,624 | 11 | 37 |
| 11 | 235 | 135,270 | 6,730 | 79,718 | 33 | 105 |
| 12 | 551 | 917,606 | 21,024 | 414,364 | 81 | 284 |

* **"One labelling of each tree serves every node" Fails** at 6 nodes, on the tree with branches `((((())())))` (8 labellings).
* **"Single inserts inside three levels serve every node" Fails** at 8 nodes, `((((()())(()))))`. At 12 nodes four trees have no such labelling at all.
* **Observation (n ≤ 12).** With one- and two-leaf inserts, never leaving three levels, every node of every tree is served. Deleting leaves
  never adds a level, so this is the known build statement (README §24) with the levels kept for free.

## 2. The tournament

Condition asked of the labelling after the leaf is in. Entries: number of (tree, node) pairs it misses; the column is the number of nodes before the leaf, so 13 means 14 with it.

| Condition | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|
| three levels | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| at most one wrong node, it is a leaf, and it is not the new leaf (**Fails** with one more node, §3) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| the wrong edges have consecutive lengths | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| the new edge has length at most half | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| new leaf on an end level | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| the wrong edges are the shortest | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 2 |
| the new edge has length at least half | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 3 |
| two levels | 0 | 1 | 1 | 2 | 1 | 3 | 2 | 2 | 4 |
| new leaf on the middle level | 0 | 1 | 1 | 2 | 1 | 2 | 2 | 2 | 3 |
| one end level lies wholly beyond the middle | 0 | 0 | 0 | 2 | 1 | 2 | 2 | 5 | 5 |
| middle level is an interval of numbers | 0 | 1 | 5 | 14 | 34 | 84 | 189 | 407 | 808 |

So all the difficulty of the leaf clause above the gracious conjecture sits in a handful of trees per size.

## 3. Where two levels fail

All trees with a miss, by an exact search over diameter-4 trees (`two4.cpp`), agreeing with the search over all trees to n = 16:

| n | branches (bare leaves on the centre) : where the leaf is |
|---|---|
| 7, 8 | (1,1,1); (2,1,1) : on a 1 |
| 9 | (2,2,1) : on a 2, on the 1 |
| 10 | (4,1,1) : on a 1 |
| 11 | (2,2,2)+1 : the bare leaf; (3,3,1), (5,1,1) : on a 1 |
| 12 | (4,3,1) : on the 1; (5,2,1) : on the 2 |
| 13 | (4,3,2) : on the 2; (7,1,1) : on a 1 |
| 14 | (3,3,3)+1 : the bare leaf; (4,3,3) : on a 3; (6,3,1), (8,1,1) : on a 1 |
| 15 | (5,5,1), (7,3,1) : on the 1; (6,2,2)+1 : the bare leaf; (6,3,2) : on the 2; (8,2,1) : on the 2 |
| 16 | (7,3,2) : on the 2; (8,3,1), (10,1,1) : on a 1 |
| 17 | (7,3,3) : on a 3; (9,3,1), (11,1,1) : on a 1 |
| 18 | (8,5,1) : on the 1; (9,3,2), (11,2,1) : on the 2 |

Rows 17 and 18: three-branch trees only. With 4 or 5 branches: none at 13, 15 and 16 nodes.
With three levels all three-branch trees at 14, 16 and 18 nodes are served.

Least number of wrong nodes in the exceptions (`wrong.cpp`, `wrongscan.py`; scan with at most 2 bare leaves; exact, every labelling listed): one, except
(7,3,1): 2; (8,3,1), (9,3,1): 2, or 3 if y itself may not be wrong; (9,5,1): 3; (12,3,1): 2 or 3; (13,3,1): 2; (14,3,1): 2 or 3. Scanned: all at
12 to 20 nodes, and (b,3,1) to b = 14. Whether the number stays bounded is open. That one wrong leaf fails for (7,3,1), (8,3,1), (9,3,1) was found by the solver
(`exc.py`) and again by `wrong.cpp`, which share no code. (5,3,1), (10,3,1) need none, so the pattern in b is not simply "mod 3".

### Branches (b, 1, 1): argued, all b ≥ 1

**(i) A labelling with one wrong leaf, for every b.** n = b + 6. Put the b-branch node B on b + 5, the centre w on b − 1, A on b with its leaf a on b + 3, Y on
b + 4 with its leaf y on b + 2, and B's leaves on 0, …, b − 2 and b + 1. The lengths are A–w 1, Y–y 2, A–a 3, B–(b+1) 4, Y–w 5, B–w 6, and
7, …, b + 5 for the rest. The leaf y is under the edges of length 3 and more and not under A–w, so it comes off alone (README §24, T1). Only a is the wrong way. ∎

**(ii) Two levels: y comes off alone only if 3 divides b.** Turn the picture over if needed, so that B, A, Y are above their
neighbours. Delete y. What is left has numbers 0, …, M with M = b + 4, still graceful with two levels, and Y is now a leaf of w. Let L be the
lower neighbours of B (w and its leaves). Every number is B, A, Y, a or in L, and L lies below B. So the numbers above B are among A, Y, a, and
comparing lengths,

> {A − w, Y − w, A − a} = {lengths B+1, …, M} ∪ {B − x : x among A, Y, a, x < B}.  (1)

y goes in at a gap g (between g − 1 and g) with length d = Y − g + 1, and an edge is over g exactly when its length was at least d (T2).
Suppose first g ≤ B. For ℓ in L this says: ℓ ≤ g − 1 exactly when ℓ ≤ B − d = g − 1 + (B − Y). So

> no number of L lies in the |B − Y| places between: g − e, …, g − 1 if Y = B + e; g, …, g + δ − 1 if Y = B − δ.  (2)

*Y = B + e, so e ≤ 3 and the numbers above B other than Y are among A, a.*
* g = 0. Then no edge is over g, so d = M + 1 and Y = M. If e = 1, (1) reads {B+1−w, A−w, A−a} = {B+1, B−A, B−a}. Length B + 1 forces w = 0; as A − a ≠ B − a, we get
  A − a = B − A and A = B − a, so B = 3a, A = 2a and b = M − 4 = 3a − 3: **3 divides b**. If e = 2, then A = B + 1 (a is below A), and (1) is {B+2−w, B+1−w, B+1−a} = {B+2, B+1, B−a}: w = 0,
  then B + 1 − a = B − a, impossible. If e = 3, then a = B+1, A = B+2 and A − a = 1 is not among B+1, B+2, B+3.
* 1 ≤ g ≤ B, e = 1. By (2), g − 1 is a or A. If a = g − 1: d = B + 1 − a, the edge A–a is over g, so A ≥ B + 1, so A = B + 2 = M; (1) is
  {B+2−w, B+1−w, B+2−a} = {B+2, B+1, B−a}; w = 0 leaves B + 2 − a = B − a, impossible, so a = 0, g = 1 and {B+2−w, B+1−w} = {B+1, B}, w = 1. But then A–w has length B + 1 = d and is not over gap 1.
  If A = g − 1: A < B, M = B + 1, and as before w = 0, B = 3a, A = 2a. The edge A–w is not over g, so A < d = B + 1 − A, so 4a < 3a + 1, impossible for a ≥ 1.
* 1 ≤ g ≤ B, e = 2: B + 1 is A or a. By (2) the places g − 2, g − 1 that exist are below B and taken by the other one, so there is only one: g = 1, on 0, and it is a (a is below A). So A = B + 1, M = B + 2, a = 0. (1): {B+2−w, B+1−w, B+1} = {B+2, B+1, B}, impossible as the first
  two differ by 1. e = 3: A and a are both above B, and (2) with g ≥ 1 needs one of them below. Impossible.

*Y = B − δ, δ ≥ 1.* By (2), δ ≤ 3 and the δ places g, …, g + δ − 1 < B are taken by A, Y, a. (Here g ≤ Y < B.)
* A and a both above B: a = B+1, A = B+2, so length 1 = B − Y and {B+2−w, B−1−w} = {B+1, B+2}, impossible.
* Only A above B: A = B + 1 = M, (1): {B+1−w, B−δ−w, B+1−a} = {B+1, δ, B−a}. If w = 0, then B + 1 − a = δ and B − δ = B − a, so B = 2δ − 1; with B = b + 3 ≥ 4 this is B = 5, δ = 3, and (2) needs
  three places from only Y, a. If a = 0: {B+1−w, B−δ−w} = {δ, B}, so w = 1 and B = 2δ + 1 ≥ 4. δ = 2: Y = 3, a = 0 are not two places in a row. δ = 3: three places from two numbers. Impossible.
* None above B: B = M, (1): {A−w, Y−w, A−a} = {B−A, δ, B−a}, and A − a ≠ B − a.
  If A − a = B − A: A − w = δ, Y − w = B − a gives A = a, impossible. So A − w = B − a, Y − w = δ. With u = B − A: a = B − 2u, w = B − 3u, 2δ = 3u, so u = 2, δ = 3, and the places are a, Y, A = B−4, B−3, B−2; g = B − 4, d = 2;
  the edge A–a of length 2 is not over g. Impossible.
  If A − a = δ: A − w = B − a, Y − w = B − A gives Y = a, impossible. So A − w = B − A, Y − w = B − a, which gives u = 2δ: Y, A, a, w = B−δ, B−2δ, B−3δ, B−4δ. δ places in a row
  force δ = 1. Then A–a, A–w, Y–w have lengths 1, 2, 3 and g is B−3, B−2 or B−1 with d = 3, 2, 1. At B−3 the edge A–w (2) is over g; at B−2 the edge A–a (1) is over g; at B−1 the edge A–a (1 ≥ d) is not. Impossible.

*g > B.* Then g ≤ Y, no edge at B is over g, so all b + 1 of them are shorter than d = Y − g + 1 ≤ e ≤ 3. So b = 1, e = 3, and A − a = 1 as above. Impossible.

**(iii) If 3 divides b it works.** b = 3a − 3 with a ≥ 2 gives, after y is put back on 0: w 1, a + 1, A 2a + 1, B 3a + 1, Y 3a + 2. ∎

Separate check by brute force (`b11.cpp`, b ≤ 24): y comes off in exactly one labelling when 3 divides b (the one in (iii)), in none otherwise. The other rows of the table have no argument yet.

## 4. Larger trees

* **By rule.** Caterpillars: the classical labelling (Rosa 1967) serves every leaf at once. Sort the edges by length, longest first: the low ends only go up and the high ends only go down. A leaf's longer edges
  therefore pass over it and its shorter ones do not (argued; already noted in this notebook in other words, FINDINGS row 78). `cat_rule.py`: 400 random ones to 200 nodes. Also the family of §3.
* **By solver** (`near.py`, one wrong leaf allowed; every leaf of each tree). 18 nodes: 24 trees (random, lobsters, spiders, diameter 4, caterpillars, degree ≤ 3), 132 of 132 leaves. 26 nodes: 10 trees, 67 of 69, the other
  2 undecided (spider). 36 nodes: one random tree and one lobster, 25 of 25. 50 nodes: one random tree, 2 of 16 found in 25 s each, 14 undecided. No "no" in these samples (the "no" of §3 come from three-branch trees). With two levels only (statement 1): 22 nodes, 18 trees
  (3 each of the six kinds), 107 of 107 leaves; 26 nodes, two random trees, 17 of 17. No rule is known for lobsters or spiders.

## 5. Why it does not feed itself

The step wanted: from the labelling of T to one of T + leaf that serves the next node named. Measured exactly, by working backwards from all labellings on H nodes:

| H (nodes reached) | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| repair number, all trees, ≤ 3 levels | 3 | 3 | 4 | 5 | 5 | 6 | | | | | |
| same, at most 4 inner nodes | . | 3 | 4 | 4 | 5 | 5 | 7 | 7 | 7 | 7 | 8 |
| same, at most 5 inner nodes | . | 3 | 4 | 4 | 5 | 6 | 7 | 7 | | | |
| all trees, at most one wrong leaf | 3 | 4 | 5 | 6 | 7 | | | | | | |
| all trees, no limit on levels | . | . | . | 4 | 5 | | | | | | |
| next node must be on the path from the root to the last leaf | 3 | 3 | 4 | 4 | 5 | | | | | | |

* "Every labelling is within k edges of one that serves v" is worse: 2, 2, 3, 4, 5, 6, 7, 8 at 5 to 12 nodes, one more per node.
* The levels are not the obstacle, and not the cure: with no limit on levels the numbers are nearly the same.
* With at most 3 inner nodes the number is 0 (H ≤ 13): these are caterpillars. The opponent wins by growing a centre with three branches, the trees of §3.
* One step alone looks bounded (3 or 4 for a hub of up to 14 leaves in the families tried); it is having to keep surviving that costs. A bounded number is not excluded by this table; nothing in it suggests one.

**Exactly what is missing.** Root switching, as before: from "T has a labelling serving p" to "T + leaf on p has one serving w" for every w. No bounded change does it at the sizes measured, so a proof would have to build the labelling for
(T, v) from pieces of T, not from a labelling of T less one leaf.

## Recommendation

* Keep statement 1 as the candidate (an **Observation** to 16 nodes; whether to call it a Conjecture is the helm's call). It is more rigid than three levels, so it is
  the better one to attack by construction: joining rules can be asked to keep two levels. The three-branch trees have 4 inner nodes, so they are a separate family to be settled by
  formulas; for branches (b, 1, 1) this is done in §3, for the rest it is missing.
* Next unit, if any: the leaf clause under the joining rule: glue two-level pieces at a node and ask which leaves still come off. Start from Van Bussel's joining rule for two-level labellings
  (MSc thesis 2000, Thm 3.5: the two labellings must have the same overlap pattern; his Questions 5.6 and 5.7 ask whether bounded patterns suffice), as reported in the
  [literature check](three_levels_literature_27dec.md); the thesis was not opened in this unit. End it if lobsters already need an unbounded table.
* Close "insert and repair".

## Reproducing

```sh
cd src/levels
g++ -O2 -o mine mine.cpp && ./mine 12                      # table 1; ./mine 12 99 without the level limit; DUMP=file for the per-tree table
g++ -O2 -o tourn tourn.cpp && ./tourn 12                   # tournament; ALLBAD=17 lists the two-level failures
g++ -O3 -march=native -o two4 two4.cpp && ./two4 18 2 3    # three-branch trees on 18 nodes, two levels
g++ -O2 -o gap3 ../walls/gap3.cpp && LEVELS=2 ./gap3 15    # two levels, all trees on 15 nodes before the leaf
g++ -O3 -march=native -o b11 b11.cpp && ./b11 24           # branches (b,1,1)
g++ -O3 -march=native -fopenmp -o game game.cpp && ./game 14            # repair number; INNER=4, ODD1=1; level limit as 2nd argument
g++ -O3 -march=native -fopenmp -o game128 game128.cpp && INNER=4 ./game128 19
g++ -O3 -march=native -fopenmp -include array -o dfsgame dfsgame.cpp && ./dfsgame 13 3
g++ -O3 -march=native -o wrong wrong.cpp && ./wrong 0 7 3 1; python3 wrongscan.py 17; python3 exc.py   # number of wrong nodes
python3 near.py 22 3 7 6 spider 0; python3 near.py 26 2 2 8 lobster                           # solver (needs ortools)
python3 cat_rule.py && python3 ../figs/three_levels_fig.py
```

Read the repair number off `game` as the least k with "lost" 0 at every size (`val.py` does it). Costs: seconds, except `tourn 13` and `game 14` about 2 minutes, `gap3 15` about 4, `gap3 16` stopped unfinished after 12 minutes on 3 cores with no failure printed (so 17 nodes is not claimed), `game128 19` about 10.
Per-tree table, 7 to 12 nodes: scratch store, bulk file `levels/mine_7_12.txt.gz` (rebuild with `DUMP`).
