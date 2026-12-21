# The block alphabet of the decision tree

**What was found.**

1. **The state is the partition, and nothing smaller.** Below a green node, the whole coloured subtree
   depends only on how the slots `0..m-1` are split into components of the forest drawn so far. Distinct
   partitions in a row always give distinct coloured subtrees: the partition is the minimal
   (Myhill–Nerode) state. **Observation** (every row, `m ≤ 13`).
2. **A walk on few states counts tree placements fast.** The `k!` nodes of row `k` collapse to at most
   2,120 states at `m = 12` and 411,141 at `m = 16`. A dynamic program over partitions gives the number of
   tree placements up to `m = 17` (67,540,932,632) in 80 s. It agrees with OEIS A033472 as recorded in this
   repository through `m = 14`.
3. **The top rows have an exact `m`-free model.** For `m ≥ 2k−1`, row `k` is a choice of one cell on each
   antidiagonal `0..k−1` of a `k × k` grid. A node is red when its cell closes a cycle in the row/column
   graph. So row `k` is the same for every `m ≥ 2k−1`, and the first red is in row 4 for every `m ≥ 6`
   (argument written, not refereed, §2). The stable counts of greens per row are
   1, 2, 6, 22, 100, 536, 3352, 23828, 190492, 1689100.
4. **Where a tree's leaves sit: a staircase prefix.** The strongest positional statement that survived
   the tournament: *every tree has a growth placement whose four longest brackets form a staircase*. In
   the bottom row, such a leaf lies under 8 of the 24 nodes of row 4. Equivalently, the first three
   growth steps keep the free labels in one run. **Observation** for all trees on `5 ≤ n ≤ 16`, plus 360
   random trees on 30, 50 and 100 vertices. The three-bracket version also survives 20 random trees on
   200 vertices. The longest staircase prefix every tree can keep grows with `n`: it is 4, 6 and 7 at
   `n = 10, 12, 15`, and about `n/2` on the equal-leg spiders. All the positional rules about blocks and
   bottom positions (2-green blocks, first green of a block) turned out to be trivial consequences of
   Conjecture B plus reflection (§4).

Everything here is computed by the scripts in this folder. Nothing in this folder is claimed as new.

---

## 0. Setting and scripts

Dots on slots `0..m−1`. Brackets are placed longest first, and the bracket of length `d` starts at
`0..m−1−d`. Row `k` (bracket `d = m−k`) has `k!` nodes, and the children of node `i` of row `k` are nodes
`i(k+1) .. i(k+1)+k` of row `k+1`. Colours are as in [`../rows.py`](../rows.py): green = forest so far,
red = this bracket closes a loop, black = a loop was closed above. A *block* is the `k+1` children of one
node, and its *word* is their colours (G/R; a green parent has no black children).

| script | what it does |
|---|---|
| [`states.py`](states.py) `MMIN MMAX [--nerode]` | DP over partitions: greens, states, reds and distinct words per row; Nerode classes |
| [`words.py`](words.py) `M [ROW]` | distinct child words per row with a histogram of greens per word |
| [`stable.py`](stable.py) `KMAX` / `--check MMAX` | stable top-row counts; brute-force check that row `k` is `m`-free for `m ≥ 2k−1` |
| [`leaves.py`](leaves.py) `MMIN MMAX` | every green leaf with its tree shape; tournament of positional statements |
| [`prefsolve.cpp`](prefsolve.cpp) `MODE` | growth-placement search with constraints on the longest brackets (big trees) |
| [`randtrees.py`](randtrees.py) `N COUNT SEED` | random trees (Prüfer) |
| [`blockrows.py`](blockrows.py) `M OUT.svg [--dividers] [--tree EDGES]` | pictures (§5) |

All trees on `n` vertices come from `../../gentrees.py n` (needs networkx).

```sh
python3 states.py 4 13 --nerode; python3 states.py 14 17     # §1-3
python3 stable.py 10; python3 stable.py --check 10              # §2
python3 words.py 12                                             # §1
python3 leaves.py 5 12                                          # §4 rows 1-11
g++ -O2 -o prefsolve prefsolve.cpp
python3 ../../gentrees.py 16 | ./prefsolve 1                    # §4 row 12 (MODE 2, 3: rows 15, 16)
python3 ../../gentrees.py 16 | ./prefsolve 14                   # §4 row 13 (10+j: j-bracket staircase)
python3 randtrees.py 100 40 3 | ./prefsolve 14                  # samples: (30,200,1) (50,100,2) (100,40,3) (200,20,4)
python3 ../../gentrees.py 14 | ./prefsolve 99                   # §4 longest staircase prefix per tree
```

## 1. The block alphabet

**State.** A green node in row `k` carries the partition `P` of the slots into components. Its word is
`w[a] = R` if `a` and `a+d−1` lie in one block of `P`, and `G` otherwise, for `a = 0..m−d`. The whole
subtree below the node is a function of `P`, because each later colour depends only on which slots
are joined. The child word alone is not enough to predict the subtree: rows have many more states than
words (table).

**Minimality.** `states.py --nerode` computes, bottom up, the coloured subtree of every state as a
signature and counts the distinct signatures per row. In every row, for every `m ≤ 13`, the number of
signatures equals the number of partitions. So no coarsening of the partition predicts the subtree
(**Observation**, `m ≤ 13`). One coarsening does predict the next word alone: the set of pairs at
distance `d−1` that share a component. It is not a state, because it does not determine the words
further down.

Expected before the run: the windowed or difference-restricted states suggested in the brief would cut
the state count by a large factor. Actual: no reduction at all. Every partition is distinguishable.

**Counts** (`python3 states.py 4 16`; row `k` lists greens / states / distinct words of the row's
blocks, i.e. the words of row-`k` children of row-`k−1` greens):

| m | row 4 | row 5 | row 6 | row 7 | row 8 | row 9 | row 10 | row m−2 | bottom words |
|---|---|---|---|---|---|---|---|---|---|
| 8 | 22/16/3 | 88/28/6 | 316/25/18 | | | | | 25 states | 25 |
| 9 | 22/16/3 | 100/42/4 | 428/77/21 | 1656/54/33 | | | | 54 | 54 |
| 10 | 22/16/3 | 100/58/4 | 492/140/15 | 2332/235/39 | 9468/120/98 | | | 120 | 120 |
| 11 | 22/16/3 | 100/58/4 | 536/188/9 | 2856/467/32 | 14484/697/86 | 61412/246/212 | | 246 | 246 |
| 12 | 22/16/3 | 100/58/4 | 536/246/9 | 3152/737/23 | 18204/1736/89 | 98408/2120/199 | 431588/511/553 | 511 | 511 |
| 13 | | | | 3352/927/15 | 21108/2980/69 | 130604/6543/168 | 740396/6617/448 | 1053 | 1053 |

Largest state count in any row: 2,120 (`m = 12`), 6,617 (13), 25,296 (14), 99,230 (15), 411,141 (16), 1,699,523 (17),
against `k!` nodes per row. The state count per row rises and then falls. The peak sits two to four
rows above the bottom and grows by a factor of roughly 2.5–4 per unit of `m`.

*Bottom blocks.* Row `m−2` has exactly two components (one contains slots 0 and `m−1`), so a bottom
state is a 2-colouring of the slots. The number of greens in its word is the number of colour changes
along the line, which is even. The number of bottom states is 25, 54, 120, 246, 511, 1053, 2142, 4309,
8697 for `m = 8..16`, roughly doubling (out of `2^{m−2} − 1` possible 2-colourings with 0 and `m−1` together).

*Words in general rows* (`python3 words.py 12`). Every green node has at least 2 green children in
every row (**Observation**, `m ≤ 12`, `python3 words.py m` for each `m`). In the stable rows every word starts and ends with G (§2
explains why). Every word set is closed under reversal, because of the mirror symmetry. Words per row
at `m = 12`, rows 2..11: 1, 1, 3, 4, 9, 23, 89, 199, 553, 511. The greens per word run from 2 up to the
word length, and only the bottom row is restricted to even counts.

## 2. Transfer structure and the stable top rows

**Stable model (argument written, not refereed).** Number the brackets `j = 1, 2, …` from the longest,
so bracket `j` has length `m−j` and starts at `a ∈ {0..j−1}`. Its left foot is `a ≤ j−1` and its right
foot is `m−j+a ≥ m−j`. Write the right foot as `m−1−b` with `b = j−1−a`. In rows `1..k`, left feet lie
in `{0..k−1}` and right feet in `{m−k..m−1}`. These sets are disjoint when `m ≥ 2k`. When `m = 2k−1`
they share the slot `k−1`, and only bracket `k` can touch it (once), so it has degree at most 1 and lies
on no cycle. Hence for `m ≥ 2k−1` the forest in rows `1..k` is a bipartite graph between rows `a` and
columns `b` of a `k × k` grid. Bracket `j` is one cell on the antidiagonal `a + b = j−1`, and `m`
appears nowhere. A node is red exactly when its cell closes a cycle. So the colour string of row `k`,
in the order of the decision tree, is the same for all `m ≥ 2k−1`. `python3 stable.py --check 10`
confirms that consecutive `m` agree in exactly rows `1..⌊m/2⌋` for `m ≤ 10`.

**Signed sums.** On the line, a cycle of brackets with lengths `ℓ_i` closes when `Σ ε_i ℓ_i = 0`,
where the signs record the direction of travel. In the stable range every cycle alternates left and
right feet, so the signs alternate. With `ℓ_j = m − j` the condition becomes an alternating sum of
bracket indices equal to 0, which is the same as the cells closing up in the grid.

**First red (argument written, not refereed).** A cycle in a bipartite graph has length at least 4. A
4-cycle on rows `a1 < a2` and columns `b1 ≠ b2` uses the four distinct antidiagonals
`a1+b1, a1+b2, a2+b1, a2+b2`, whose sums pair up: `(a1+b1)+(a2+b2) = (a1+b2)+(a2+b1)`. Four distinct
values in `{0..k−1}` need `k ≥ 4`, and `0+3 = 1+2` attains it. Longer cycles need at least 6
antidiagonals. So in the stable range the first red is in row 4. There the cycle must use the sums
`{0,1,2,3}`, which forces the cell `(0,0)` and `(a2,b2) ∈ {(1,2),(2,1)}`: exactly 2 red nodes, as
computed. Outside the stable range the data (`states.py`) give: first red in row `m−1` for `m = 4, 5`,
and row 4 for `m = 6` (6 reds, including the triangle `5 = 3 + 2`). So the first red is in row 4 for
every `m ≥ 6`.

**Stable counts** (`python3 stable.py 10`, runs `m = 2k−1` and `m = 2k` to row `k`, both agree):

| row k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| greens | 1 | 2 | 6 | 22 | 100 | 536 | 3352 | 23828 | 190492 | 1689100 |
| reds | 0 | 0 | 0 | 2 | 10 | 64 | 400 | 2988 | 23960 | 215820 |
| states at m = 2k−1 | 1 | 1 | 3 | 11 | 42 | 188 | 927 | 5169 | 31665 | 213805 |

The check `green(k) + red(k) = k · green(k−1)` holds in every column. The stable greens count the
ways to choose one cell on each antidiagonal of the `k × k` staircase so that the rook graph stays a
forest. Whether this sequence is in the OEIS was not checked (oeis.org is not reachable from this
session).

## 3. Counting tree placements and first loops

Green leaves (`python3 states.py 4 16`): 4, 12, 40, 164, 752, 4020, 23576, 155632, 1112032, 8733628,
73547332, 670789524, 6502948232, 67540932632 for `m = 4..17` (`m = 17`: `python3 states.py 17 17`, 80 s). These are the gracefully labelled trees, OEIS A033472
(known to 31 vertices, Knuth and Elkies 2021). This repository's referee record
([`../../attack2/REFEREE_VERDICTS.json`](../../attack2/REFEREE_VERDICTS.json)) matched the b-file through
14 vertices. The values for 15 to 17 were not compared here (OEIS unreachable). The DP is not a
competitive way to compute A033472, since others reached 31 vertices; it is a check of the state picture.

A red node in row `k` is a first loop in row `k`. Reds by row (row 1 first):

| m | reds per row |
|---|---|
| 8 | 0, 0, 0, 2, 22, 212, 1460 |
| 10 | 0, 0, 0, 2, 10, 108, 1112, 9188, 61636 |
| 12 | 0, 0, 0, 2, 10, 64, 600, 7012, 65428, 552492, 3635436 |
| 14 | 0, 0, 0, 2, 10, 64, 400, 4060, 50148, 531000, 5164976, 44265944, 287960100 |
| 16 | 0, 0, 0, 2, 10, 64, 400, 2988, 30664, 408524, 4774332, 52263848, 528560068, 4590073364, 29643643828 |

Each red in row `k` cuts off `(m−1)!/k!` bottom pixels. Reds per row equal the stable values for
`k ≤ (m+1)/2`. In the next rows they exceed them (for example row 9: 30,664 at `m = 16` against the
stable 23,960), because once the two feet regions overlap, cycles that are not bipartite can close.

## 4. Which leaves are a given tree: tournament

`python3 leaves.py 5 12` lists every green leaf with its tree shape and tests statements of the form
"every tree has a leaf with property X". Statements about the *leftmost* leaf of each tree are marked
"leftmost". `prefsolve.cpp` tests the survivors on big trees (growth placements only, which makes the
statement stronger). The smallest counterexample is given as an edge list in a drawing that realises it.

| # | statement (one sentence) | result |
|---|---|---|
| 1 | Every tree has a leaf whose last bracket sits at slot 0 or `m−2`. | **Fails**, `m = 5`: `(0,4)(0,3)(1,3)(1,2)` shape (path P5) |
| 2 | Every tree has a leaf under the prefix `p_{m−2} = 0, p_{m−3} = c`, for `c = 0`, `1` or `2` alone. | **Fails** for each `c` at `m = 5` (path for `c = 0`, star for `c = 1, 2`) |
| 3 | Every tree has a leaf with every start slot at most 1. | **Fails**, `m = 6` (3 shapes, e.g. `(0,5)(0,4)(0,3)(1,3)(2,3)` shape) |
| 4 | Every tree has a growth leaf whose every choice is the first or last green among its siblings. | **Fails**, `m = 6`, the shape of `(0,5)(0,4)(1,4)(1,3)(2,3)` |
| 5 | Every tree has a leaf whose every choice is the first or last green among its siblings. | **Fails**, `m = 7` (3 shapes, e.g. the shape of `(0,6)(0,5)(0,4)(1,4)(1,3)(1,2)`) |
| 6 | The leftmost leaf of every tree is a growth placement. | **Fails**, `m = 8` (2 shapes) |
| 7 | The leftmost leaf of every tree has at most one floating bracket. | **Fails**, `m = 12` (1 shape) |
| 8 | Every tree has a leaf in a bottom block with exactly 2 greens. | survives `m ≤ 12`; **implied by Conjecture B** (below) |
| 9 | Every tree has a leaf that is the first green of its bottom block. | survives `m ≤ 12`; implied by B plus reflection (below) |
| 10 | Every tree has a leaf in the left quarter of the bottom row. | **Observation**, `m ≤ 12` |
| 11 | The leftmost leaf of every tree has `p_{m−3} ≤ 1`. | **Observation**, `m ≤ 12` |
| 12 | Every tree has a growth leaf whose three longest brackets form a staircase. | **Observation**, all trees `4 ≤ n ≤ 16`; 200 random on 30, 100 on 50, 40 on 100, 20 on 200 vertices |
| 13 | The same with four longest brackets. | **Observation**, all trees `5 ≤ n ≤ 16`; the same random samples on 30, 50, 100 |
| 14 | The same with five longest brackets. | **Fails**, `n = 7`, spider `S(2,2,2)`; also `S(3,3,3)` at `n = 10`; none fails at `n = 8, 9, 11..16` |
| 15 | The three longest brackets of some growth placement form a star (labels 0; `m−1, m−2, m−3`). | **Fails**, `n = 4` (path); 1–3 trees per size up to 16, not only paths |
| 16 | The three longest brackets of some growth placement form a path with lengths in order `m−1, m−2, m−3`. | **Fails**, `n = 4` (star); 1–6 trees per size up to 15 (2 more undecided at 15; at 16, 1 fails and 6 undecided) |

**Why 8 and 9 are empty.** In a growth placement the last bracket hangs a fresh vertex `v` with
`0 < v < m−1` on the rest. The bottom block's two components are then `{v}` and the rest, so its
greens are the two brackets `(v−1,v)` and `(v,v+1)`: exactly 2. Reflection swaps "first" and "last".
So 8 and 9 follow from Conjecture B. Conversely, a 2-green bottom block means the component without
slot 0 is an interval of labels, which is weaker than growth.

**What 12–14 say.** In a staircase prefix each bracket shares a foot with the next longer one and
steps one slot inward (README Theorem 2). For a growth placement, "the `j` longest brackets form a
staircase" is the same as "the free labels stay one run for the first `j−1` steps". By the balance rule
(README Lemma 10), the new label at an end of the single run must attach to the innermost used label
on the other side, which is the staircase step. So 12–14 are a prefix version of the README §11 rule
`R = 1`. The full `R = 1` fails from `n = 9`, but its first steps appear always available. Statement
12 is also the same as "some growth placement avoids the start `(0,m−1),(0,m−2),(2,m−1)` and its
mirror": the three longest brackets never need to form a path with the longest bracket in the middle.

**How long a staircase prefix can every tree keep?** `prefsolve 99` finds, for each tree, the largest
`j` with a growth placement whose `j` longest brackets form a staircase. Minimum over all trees:

| n | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| min over trees of the longest staircase prefix | 4 | 5 | 4 | 5 | 5 | 4 | 6 | 6 | 6 | 7 | 7 |

The value `n−1` means the whole placement is a staircase, i.e. a caterpillar. The minimisers are small
symmetric spiders (`S(2,2,2)` at 7, `S(3,3,3)` at 10). On the spiders `S(L,L,L)` the longest prefix
for `L = 2..15` is 4, 4, 9, 11, 10, 13, 12, 13, 15, 16, 18, 18, 20, 21, close to `n/2`. On `S(2^k)` it
is 4, 5, 6, 7, 7 (`k = 3..7`), and on `S(3^k)` it is 4, 7, 8, 9 (`k = 3..6`). **Observation:** the
minimum is not monotone but rises from 4 to 7 over `n ≤ 15` (at 14 and 15 a few trees hit the search
cap at values above the minimum, so those entries are lower bounds on their own trees only).

**Use for the induction hunt.** Statement 13 is a strengthening of Conjecture B that fixes the first
three growth steps up to 8 choices. In the decision tree, every tree has a growth leaf under one of the
8 row-4 nodes `(0,0,0) (0,0,1) (0,1,1) (0,1,2) (1,1,1) (1,1,2) (1,2,2) (1,2,3)` (start slots of
brackets `m−2, m−3, m−4`). That is one third of the bottom row. The README's existing data on
growth placements (Conjecture B, Horton `n ≤ 29`; this repository's runs to `n = 25/26`) are consistent
with it but do not imply it. Whether the prefix bound grows like `cn` for every tree is open here.

## 5. Pictures

`python3 blockrows.py M OUT.svg --dividers [--tree "u v u v …"]` draws the rows for one `m`. Blocks
are separated by thin white gaps, and grandparent blocks by a grey tick. With `--tree`, the leaves of
that tree shape are blue (growth) or light blue (not growth), marked by a triangle, and a blue bar
under each row marks the ancestors of those leaves.

* [`blocks6.svg`](blocks6.svg), [`blocks7.svg`](blocks7.svg): `m = 6, 7` with dividers.
* [`path6.svg`](path6.svg): the path on 6 dots, 12 leaves, 6 growth.
* [`path7.svg`](path7.svg): the path on 7 dots, 16 leaves, 2 growth.
* [`spider7.svg`](spider7.svg): the spider `S(2,2,2)`, 10 leaves, 6 growth. This is the smallest tree
  with no growth leaf under a 5-bracket staircase prefix (statement 14).

## Dead ends

* Windowed or difference-restricted states: every partition is distinguishable (§1), so no coarsening
  predicts the subtree.
* Positions inside the bottom block carry no information beyond Conjecture B (§4, 8–9).
* Leftmost-leaf rules die by `m = 12`.
