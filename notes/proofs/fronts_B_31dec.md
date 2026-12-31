# Fronts from forks and other small pieces (reader B, 31 Dec 2026)

Clean version of sections 1 to 3 of [`FRONTS.md`](../../src/blurred/FRONTS.md), with [referee A's](../../tools/meet/referee/fronts_A.md) four repairs built in. No status is set here.

## Results

1. **Forks cannot carry the longest lengths, even helped by bare paths** (Theorem 1, by hand). Bare paths alone can: the zigzag path 0, N, 1, N−1, … gives any number of the longest lengths.
2. **Forks on a path can** (Theorem 2, by hand plus a finite table). A start of 15 edges and (3^K−1)/2 copies of one block, 8 forks on a path, take, each once, the 15·3^K longest lengths and (3^K−1)/2 further ones, every second length just below. The same is shown with 2, 3, 4 and 5 leaves at each path node.
3. **Six leaves are enough on average** (Proposition 3, by hand), and a tree with bounded degrees and a share of leaves has linearly many disjoint such pieces (Lemma 4). Going from "on average" to "each length exactly once" for every piece is open.

## 0. Words

| handle | plain meaning | example (N = 66) |
|---|---|---|
| fork | a node with exactly two leaves and exactly one further neighbour, not a leaf | |
| ℓ, k | for a node that is not a leaf: its number of leaf neighbours, of other neighbours | fork: ℓ = 2, k = 1 |
| entry | 1 − k/2 − κℓ | fork: +0.157 |
| κ | 3 − 2√2 = 0.1716 | |
| t(v) | distance of v's number from the nearer of 0 and N | number 60: t = 6 |
| low x, high y | the numbers x and N−y | high 13 is 53 |
| place | N minus the length; low x to high y has place x+y | 7 to 53: length 46, place 20 |
| start, block | the piece that takes the first places; the piece that is copied | |
| front | start and copies together, numbered | |

## 1. Forks, even with bare paths, cannot

**Theorem 1.** In every graceful labelling of a tree with N edges, and for every whole Z with 1 ≤ Z ≤ N/2, the sum of (1 − k_v/2 − κℓ_v)/(t(v)+1) over the nodes v that are not leaves and have t(v) < Z is at most 2 − 2/(Z+1).

**W form.** Let W be the set of ends of the edges of place < Z. Then the sum of entry/(t+1) over the non-leaves in W, plus the sum of 1/(t+1) over the non-leaves outside W with t < Z, is at most 2 − 2/(Z+1).

*Proof of both.* For an edge with numbers u < w: t(u) ≤ u and t(w) ≤ N−w, so t(u)+t(w) ≤ N−(w−u), its place. So both ends of an edge of place z < Z have t < Z (every node of W has t < Z), and with a = t(u)+1, b = t(w)+1 we have 2/(z+2) ≤ 2/(a+b).

* Two non-leaves: 2/(a+b) ≤ (1/a + 1/b)/2.
* A non-leaf (a) and a leaf (b): 2/(a+b) ≤ κ/a + 1/b. Put b = ya and multiply by a: this says 2/(1+y) − 1/y ≤ κ for y > 0. The derivative ((1+y)² − 2y²)/(y²(1+y)²) is positive below y = 1+√2 and negative above, and at y = 1+√2 the value is (2−√2) − (√2−1) = κ.
* Two leaves joined: impossible, as N ≥ 2.

Each place 0, …, Z−1 belongs to exactly one edge. Add the inequalities over these edges, then add the further positive terms of all other edges at the nodes of W:

> S = Σ_{z<Z} 2/(z+2) ≤ Σ_{leaves in W} 1/(t+1) + Σ_{non-leaves v in W} (k_v/2 + κℓ_v)/(t+1).

The nodes with t < Z are those numbered 0, …, Z−1 and N−Z+1, …, N, so R = Σ_{all nodes with t<Z} 1/(t+1) = 2 Σ_{s<Z} 1/(s+1). Hence R − S = 2(1 − 1/(Z+1)). Subtracting the right side of the display from R leaves the W form plus the sum of 1/(t+1) over the leaves outside W, which is not negative. Drop it. For Theorem 1: every entry is at most 1, so writing the entry in place of 1 outside W only lowers the sum. ∎

| node | k, ℓ | entry |
|---|---|---|
| fork | 1, 2 | 4√2 − 11/2 = +0.157 |
| inside a bare path | 2, 0 | 0 |
| next to the leaf at the end of a bare path | 1, 1 | +0.328 |
| on a path, with one leaf | 2, 1 | −0.172 |
| branch node without leaves, 3 neighbours | 3, 0 | −0.5 |
| end node with 3 leaves | 1, 3 | −0.015 |

**Corollary.** Suppose every non-leaf in W is a fork or has a non-negative entry. Then the sum of 1/(t+1) over **all** forks with t < Z is at most 13.

*Proof.* In the W form every term is now non-negative. A fork in W contributes c/(t+1) with c = 4√2 − 11/2, a fork outside W contributes 1/(t+1) ≥ c/(t+1), everything else at least 0. So the sum over the forks is at most 2/c < 12.76. ∎

The hypothesis covers "the edges of the Z longest lengths all belong to forks and bare paths". If forks were a fixed share of the numbers at every distance, the sum would grow like log Z; so near the ends forks are sparse, and in such a labelling the paths do nearly all the work. Forks in number need help from nodes with a negative entry. A tree has them: delete the leaves; every fork is a leaf of what remains, and a tree with f leaves has branch nodes whose degrees, minus 2, add to f − 2.

## 2. Forks on a path can

Let m ≥ 1. A **start** is a graph with m edges and a **block** a graph with 2m+1 edges. Each has its nodes split into low and high, every edge joining a low and a high node, and a whole number ≥ 0 on each node, such that

* (a) the start's edges have the places 0, …, m−1 and the block's the places m, …, 3m−1 and 3m+1, once each;
* (b) on each side the start's numbers are different, and so are the block's;
* (c) on each side, for block numbers t, t′ and j ≥ 1: ⌊t/3^j⌋ ≠ t′; for a start number x, a block number t and j ≥ 0: ⌊x/3^j⌋ ≠ t.

**Theorem 2.** (i) For every K ≥ 0 the start and (3^K−1)/2 copies of the block can be numbered so that the numbers on each side are different and the places are 0, …, m·3^K−1 and m·3^K+j for odd j < 3^K, once each. (ii) Starts and blocks exist for:

| block | start | m |
|---|---|---|
| path of 8 nodes, a fork hanging at each (8 forks) | path of 8 nodes, one leaf at each | 15 |
| path of 12 nodes, 2 leaves each | path of 6 nodes, 2 leaves each | 17 |
| path of 6 nodes, 3 leaves each | path of 3 nodes, 3 leaves each | 11 |
| path of 4 nodes, 4 leaves each | 2 neighbouring nodes, 4 leaves each | 9 |
| path of 4 nodes, 5 leaves each | 2 neighbouring nodes, 5 leaves each | 11 |

(The data file also has a block for a path of 8 nodes with 3 leaves each, m = 15.)

*Proof of (i).* Level k = 0, …, K−1 has 3^k copies; copy r (0 ≤ r < 3^k) has the number 3^k·t + r, on the same side, where the block has t. An edge of place s gets place 3^k·s + 2r.

*Places.* For a set A of whole numbers let Φ(A) = {3s+2r : s ∈ A, r ∈ {0,1,2}}. The remainder of 3s+2r mod 3 fixes r and then s, so Φ keeps disjoint sets disjoint, and applying Φ k times to s gives 3^k·s + 2r, r = 0, …, 3^k−1, each once. Φ([m,∞)) consists of the multiples of 3 from 3m, the numbers of remainder 2 from 3m+2 and those of remainder 1 from 3m+4: all of [3m,∞) except 3m+1. So with B the block's places, [m,∞) is the disjoint union of B and Φ([m,∞)). Applying this K times, [m,∞) is the disjoint union of B, Φ(B), …, Φ^{K−1}(B) (the places of levels 0 to K−1) and Φ^K([m,∞)) = {3^K·s + 2r : s ≥ m, r < 3^K}. Write a number ≥ m·3^K as m·3^K+j. It is in Φ^K([m,∞)) when j = 3^K·d + 2r with d ≥ 0, r < 3^K. Take d of the same parity as j with 0 ≤ j − 3^K·d < 2·3^K (3^K is odd, so j − 3^K·d is then even); such d ≥ 0 exists unless j is odd and below 3^K, and for odd j < 3^K there is none. So the numbers of [m,∞) used by the levels are all those below m·3^K and m·3^K+j, j odd, j < 3^K. The start adds [0,m).

*Numbers.* A side of level k uses x only if ⌊x/3^k⌋ is a block number on that side, and then r = x mod 3^k, so by (b) no number is used twice inside a level. Used on levels k < k+j: t = ⌊x/3^k⌋ and ⌊t/3^j⌋ are both block numbers, against (c). Used by the start and level k: against (c). ∎

*Proof of (ii).* The numbers are below (L low, H high). Block and start are listed path node by path node: the path node, then its leaves; in the fork block: path node, hanging node, its two leaves. (a) to (c) are finitely many comparisons (⌊t/3^j⌋ = 0 once 3^j exceeds t, and 0 is not a block number); the fork case can be checked by eye. ∎

```
d4, path of 4, m=9
  block L5 H19 H23 H21 H18 H4 L14 L8 L9 L21 L6 H10 H11 H5 H8 H9 L11 L10 L12 L13
  start L0 H3 H0 H6 H7 H1 L3 L1 L4 L7
d5, path of 4, m=11
  block L4 H15 H17 H11 H7 H19 H10 L22 L19 L15 L20 L21 L8 H9 H20 H16 H8 H18 H4 L16 L9 L30 L23 L18
  start L3 H2 H5 H1 H6 H3 H0 L2 L1 L7 L0 L10
d3, path of 6, m=11
  block L9 H11 H16 H8 H4 L14 L22 L20 L8 H22 H23 H15 H6 L13 L21 L10 L5 H27 H29 H17 H10 L18 L11 L19
  start L1 H9 H5 H3 H2 L3 L7 L6 L0 H1 H0 H7
d3, path of 8, m=15
  block L6 H38 H30 H18 H14 L14 L29 L21 L12 H13 H20 H21 H5 L16 L17 L22 L10 H19 H29 H27 H8 L34 L15 L33 L8 H23 H32 H22 H11 L35 L23 L27
  start L1 H9 H10 H12 H0 L9 L0 L7 L2 H3 H2 H6 H1 L11 L5 L13
two, path of 12, m=17
  block L12 H31 H25 H9 L13 L15 L16 H20 H30 H15 L17 L33 L14 H16 H19 H14 L25 L21 L9 H32 H17 H11 L23 L34 L6 H13 H21 H12 L35 L30 L26 H26 H23 H18 L32 L22
  start L10 H1 H6 H4 L8 L3 L5 H5 H10 H0 L0 L2 L1 H7 H3 H2 L4 L11
fork, path of 8, m=15
  block L26 H16 L14 L17 H10 L18 H26 H17 L9 H7 L32 L24 H6 L19 H15 H27 L11 H12 L15 L20 H11 L13 H24 H25 L7 H13 L30 L16 H14 L12 H28 H29
  start L3 H2 H8 L4 L5 H9 H4 L6 L2 H5 H0 L8 L0 H1 H3 L1
```
(`d3`, `d4`, `d5` mean 3, 4, 5 leaves each; `two` means 2.)

**Back to a labelling.** Let a and b be the largest low and high numbers in a front. If N > a+b, giving low x the number x and high y the number N−y uses different numbers from 0, …, N, and an edge of place p gets length N−p. So the front takes, each once, the m·3^K longest lengths and the further lengths N − m·3^K − j, j odd, j < 3^K. Completing a graceful tree with N edges around it is not part of the theorem. Only the listed edges are numbered, so a leaf of a piece may have further neighbours in the whole tree.

*Why the start is not a full zigzag* (remark): a start filling low 0, …, a−1 and high 0, …, b−1 with a+b = m+1 leaves no free pair of place m, so the block could not take place m.

## 3. Six leaves are enough on average

**The average condition.** Give a piece Q positive real positions t_v, take its two sides in turn along the edges, and give an edge the place t_u+t_v. Put copies of Q at every scale s > 0 (positions s·t_v), with ρ copies per unit of s, half of them with sides exchanged. Node v then contributes ρ/t_v numbers per unit length, at every distance, split equally between the two sides; edge e contributes ρ/z_e places per unit length, z_e its place at scale 1. Places are covered once on average when ρ·Σ_e 1/z_e = 1, and no side is overfilled when ρ·Σ_v 1/(2t_v) ≤ 1. Both can hold if

> Σ_v 1/t_v ≤ 2·Σ_e 1/z_e. (1)

This is a count of densities, not a numbering.

**Proposition 3.** Every tree with at least 6 leaves has positions satisfying (1) strictly.

*Proof.* Put the q non-leaves at 1 and the ℓ leaves at 1+√2. The left side is q + ℓ(√2−1). The q−1 edges between non-leaves have place 2 and the ℓ leaf edges 2+√2, so the right side is q−1 + ℓ(2−√2). Right minus left is ℓ(3−2√2) − 1, positive for ℓ ≥ 6. ∎

As the inequality is strict, the positions may be moved a little apart. Edges joining Q to the rest of a larger tree are not used.

**Lemma 4.** A tree with L ≥ 6 leaves and at most Δ neighbours at each node has at least L/(6Δ) − 1 disjoint subtrees, each containing at least 6 leaves of the tree. If L ≥ δn (δ > 0) and n ≥ 12Δ/δ, at least half of them have at most 24Δ/δ nodes.

*Proof.* Root at a node that is not a leaf. While the remaining tree has a node whose subtree holds at least 6 of the tree's leaves, take a lowest such node and cut its subtree off. Each of its at most Δ child subtrees holds at most 5 of them, so one piece takes at most 5Δ, and at most 5 are left at the end. So there are p ≥ (L−5)/(5Δ) ≥ L/(6Δ) − 1 pieces. For the second claim, n ≥ 12Δ/δ gives 5δn ≤ 12(δn−5), so p ≥ δn/(12Δ). Fewer than δn/(24Δ) disjoint pieces can have more than 24Δ/δ nodes. ∎

With Δ and δ fixed there are then only finitely many shapes among the small pieces, so one shape occurs linearly often.

## 4. Checks, credit, what is not covered

**Own check:** [`check_fronts_B/check.py`](check_fronts_B/check.py) ([output](check_fronts_B/check.out)), written from the statements above, sharing no code with the writer's or referee A's programs. It rebuilds all six pieces from their descriptions, checks (a) to (c), builds each front for K = 0 to 6 and compares the lengths; checks Theorem 1 and the W form on all 28,570 graceful labellings with 2 to 9 edges; and checks Proposition 3 and Lemma 4 on 3,000 random trees.

**What rests on a machine:** part (ii) of Theorem 2 is a table of numbers, found by [search](../../src/blurred/fronts_block.cpp); its conditions are finite comparisons, doable by hand but done here by program. I found no written argument that replaces the table. Theorem 1, the corollary, Theorem 2 (i), Proposition 3 and Lemma 4 need no computation.

**Credit and prior work:** the tripling is that of the project's [front page](no_stars_front_B_31dec.md). Perfect systems of difference sets (Bermond, Kotzig, Turgeon) are the nearest name; not opened.

**Not examined:** section 4 of `FRONTS.md` (the comb and the searches) and the picture's 67-node tree (referee A checked it).
