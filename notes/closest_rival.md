# The closest rival of the path: what survives (1 January 2027 UTC)

**Result.** D is the path with its end leaf moved one in (legs 1, 1, rest). No proof that D has at least as many graceful labellings as the path P. Of the comparisons tried, **one survives**:

> **Fixed-w comparison.** Cut off the last three nodes. In P the rest hangs at an *end* of that 3-node piece, in D at its *middle*. Let w be the number on the node of the rest that is joined to the piece. **For every single w, D has at least as many labellings as P.** **Observation**, 12 to 17 nodes (also 7 and 8); **Fails** at 9, 10 and 11 nodes.

Its lead grows: at 17 nodes D has 1.4 to 4.0 times as many, depending on w. Summed over w it is the claim N(D) ≥ N(P), so it is stronger than what we want.

![path and rival with the same w, their linear diagrams, counts for every w, and slides](../figures/closest_rival.png)

| what | status |
|---|---|
| **1.** Fixed-w comparison | **Observation**, n = 7, 8, 12 to 17; **Fails**, n = 9 (w = 1), 10 (w = 2, 3), 11 (w = 3) |
| **2.** D leads for every fixed set of the j longest arcs | **Fails**, smallest n = 7, j = 3. First failure at 12 to 17 nodes: j = 5, 6, 5, 7, 8, 9 |
| **3.** D leads for every number of pieces formed by the j longest arcs | **Fails**, smallest n = 7, j = 4; again at 14 (j = 7) and 15 (j = 9), by 1 %; holds at 16 and 17 |
| **4.** Law of states with a node of degree 3 (below) | argument, unrefereed; machine check for 12 nodes, j ≤ 10 |
| **5.** One slide from the path reaches enough three-legged labellings for the *average* three-legged tree to match the path | **Fails** for every n ≥ 52 by a counting argument (unrefereed), and at every n from 7 to 14 by count |
| **6.** Two slides reach enough | holds at 7 to 13 nodes, **Fails** at 14 (21.3 per path labelling, 22 needed) |
| **7.** Three slides reach enough | **Observation**, 7 to 13 nodes, by a factor 1.2 to 2.3 |

---

## Lead 1: outside in

**Table of states.** P and D, sets of arcs (labellings = 2 × sets for both trees):

| n | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P | 16 | 20 | 60 | 148 | 324 | 664 | 1600 | 4956 | 12796 | 27960 | 71596 |
| D | 22 | 46 | 76 | 192 | 496 | 1020 | 2712 | 6882 | 18720 | 50352 | 143436 |

Classes tried: the j longest arcs; the numbers they use, with or without how often; the number of pieces; the same for the j shortest arcs. Each has a failure for some j up to 14 nodes. From the inside (shortest arcs first) it fails at once: at 9 nodes for j = 1.

*What is left:* the first j at which a fixed set of longest arcs puts D behind moves out, and the share of P lost there is small (0.3 % at 16 and 17 nodes). So "the first half of the arcs never hurts D" may hold; the trouble is in the short arcs.

**Law of states with one node of degree 3.** Rows, columns, s, u, B as in [section B of the clean proof](proofs/midpoint_B.md) (method there; the count 1+p+B is also stated by [Correll](https://github.com/bcorrell/Graceful-Permutations), README read). Suppose one row is used three times. Then after the j longest arcs:
* there are at most 1 + q places for the next arc, where q(q−1) ≤ 2j − 2;
* the arcs form at most k pieces, where k(k+1) ≤ 2j − 2.

So both are about √(2j) instead of √j.

*Proof.* Now s rows are used twice and one three times, u columns twice. Put p = j − s − u − 1. The free places number j + 1 − (s+1+u) + B = 1 + p + B. The sum of all row and column numbers is j(j−1)/2. Used rows: j − s − 2; used columns: j − u; rows used at least twice: s + 1; the third use adds at least 0. With τ(m) = m(m−1)/2,

j(j−1)/2 ≥ τ(j−s−2) + τ(j−u) + τ(s+1−B) + τ(u−B) + Bj.

The first two arguments add to j − 1 + p, the next two to j − p − 2B. Convexity gives (p−1)² + (p+2B)² ≤ 4j − 2 − 4B. With q = p + B the left side is 2q² − 2q + 1 + 2B² + 2B, so q(q−1) ≤ 2j − 3/2, hence ≤ 2j − 2. Pieces: rows and columns in use, minus arcs, is p − 1 = k, and B = 0 in the same inequality (dropping B only weakens it) gives (k+1)k ≤ 2j − 2. ∎

If the node of degree 3 has its arcs on both sides, no row or column is used three times and the path's bounds hold. While it has fewer than three arcs, the path's count holds for the other nodes, plus at most 2 places at that node.

*Use.* These are upper bounds. They say D *may* have more room, not that it does, so they do not give N(D) ≥ N(P).

## Lead 2: slides

A *slide* moves one arc and keeps its length. Three-legged labellings reached from all path labellings together, per path labelling (sets of arcs). For the average three-legged tree to match the path, (n−2)(n−3)/6 are needed (a tree with equal legs weighted by one over its symmetries).

| n | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|
| needed | 3.3 | 5.0 | 7.0 | 9.3 | 12.0 | 15.0 | 18.3 | 22.0 |
| one slide | 3.0 | 4.9 | 5.0 | 5.8 | 6.8 | 8.8 | 9.7 | 10.3 |
| two slides | 4.3 | 9.0 | 8.5 | 9.4 | 12.4 | 18.2 | 20.8 | 21.3 |
| three slides | 4.3 | 11.4 | 10.5 | 11.6 | 16.3 | 25.4 | 31.1 | |
| all there are | 4.3 | 11.8 | 11.2 | 13.3 | 19.6 | 32.9 | 44.9 | 47.9 |

* **The helm's estimate is right.** One slide gives about 0.9·n ways out per path labelling, and the ways back average 1.3 (at most 5 seen, 12 allowed).
* **One slide cannot do it for n ≥ 52.** Take out an arc (n−1 ways). To make just one node of degree 3, the new arc must start at an end of one of the two pieces (at most 4) and go left or right by its length. So at most 8(n−1) ways out, and 8(n−1) < (n−2)(n−3)/6 from n = 52 on. Counting only labellings that have a way back does not help: these *are* the reached ones, and their share of all falls, from 0.71 at 7 nodes to 0.21 at 14.
* **Two slides have the right order but not a safe constant:** about 0.3·n² pairs per path labelling, ways back 2.7 on average (at most 13 seen), so about 0.11·n² reached against n²/6.
* **Three slides** have room to spare to 13 nodes. To make it a proof one needs (a) a lower bound of order n on the *average* number of slides out of a path labelling, and (b) control of the average number of ways back. Neither is shown. For (a) a bound for each labelling is not enough: the fewest slides out is only 4 to 8 at 7 to 13 nodes and does not clearly grow.
* **For D alone slides fail:** at 14 nodes 2630 of the 4956 path sets have no slide to D at all. This agrees with "no local matching" in [shift_order](shift_order.md).

## Own lead: cut off three nodes

Call the last three nodes the *end piece*. N(D) is twice the number of ways to join the rest to its middle, N(P) the number of ways to join it to one of the two ends. So the claim reads: **the middle is used at least as often as the average end.** Fixing more than w breaks it:

| fixed | n = 14 | n = 15 |
|---|---|---|
| the three numbers on the end piece | P ahead in 43 of 129 classes | 59 of 167 |
| its two lengths | 20 of 67 | 28 of 80 |
| largest minus smallest number on it | 4 of 12 | 4 of 13 |
| **w** | **0 of 7** | **0 of 8** |
| w and the next number of the rest | 44 of 140 | 56 of 162 |

For the last row the failures fade: 10 of 184 classes at 16 nodes, 2 of 210 at 17.

*Why w may be right:* by the midpoint rule the middle of the end piece likes to be far out. Fixing w leaves it free to do so; fixing the three numbers does not.

## What is missing

A lower bound for D that does not go through single labellings of P. The fixed-w comparison says where to look: w fixed, everything else free. An induction on w (from w to w + 1, or along the rest) is the natural next try. The same comparison for a leaf anywhere and for splitting a spider's leg was **not** tested.

## Guess and result

1. The law about √(2j), provable: right. Set-by-set comparison breaks at j about 4 to 6: right at small n, but the break moves out. 2. One slide short for a structural reason, two enough on average: first right, second wrong at 14 nodes. 3. No proof for D: right.

## Words

| handle | plain meaning | example |
|---|---|---|
| D | path with its end leaf moved one in | picture, right |
| end piece | the last three nodes | 6, 1, 5 in the picture |
| w | number on the node joined to the end piece | 3 in the picture |
| slide | one arc moved, same length | the arc of length 2 in the picture moves from 3–5 to 1–3 |
| row, column | low end of an arc; distance of its high end from the top | [midpoint_B](proofs/midpoint_B.md) |

## Literature (one search, summaries)

No switching method for graceful labellings found. [Adamaszek](https://arxiv.org/abs/math/0608513) enumerates longest arc first, as here. McGill and Ollis, [Discrete Math. 342 (2019)](https://doi.org/10.1016/j.disc.2018.10.046): growth of bipartite graceful permutations, about 3.461ⁿ (summary only). Correll's upper bound: see [midpoint_B](proofs/midpoint_B.md).

## Programs ([`src/shiftorder/rival`](../src/shiftorder/rival))

`list3.cpp` lists all graceful labellings of the path and all three-legged trees (one search; its path counts agree with A006967). `classes.py`, `late.py` (lead 1), `law.py`, `law3.py` (laws of states), `slides.py`, `reach.py` (lead 2), `cherry.py`, `fourth.py` with `cherry_keys.py` (own lead). The lists take seconds to 17 nodes and are not kept: `./list3 n > DIR/ln` for n ≤ 15, and for 16 and 17 `./list3 n | grep -E "^(0 0|1 1) " > DIR/dn`. Figure: `src/figs/closest_rival.py`. Second program for the Observations: none yet.
