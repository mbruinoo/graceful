# The longest lengths from forks and other small pieces (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_fronts_from_any_piece.md) · programs [`fronts_block.cpp`](fronts_block.cpp) (search), [`fronts_blocks.txt`](fronts_blocks.txt) (the blocks), [`fronts_check.py`](fronts_check.py) ([output](fronts_check.out)), [`fronts.py`](../figs/fronts.py) (picture)

## 0. What was found

A **fork** is a node with exactly two leaves and one further edge.

1. **Forks and bare paths alone cannot supply many longest lengths** (Theorem 1; unrefereed, by hand). In a graceful labelling whose longest lengths all come from forks and bare paths, the forks near the ends are very sparse.
2. **Eight forks on a path of eight nodes can** (Theorem 2; unrefereed, a finite table plus a proof by hand). Linearly many copies of this piece of 32 nodes supply *exactly* the longest lengths. The same holds for paths whose nodes carry two, three, four or five leaves each. **No star with 12 leaves is needed.**
3. **The rule of thumb behind it: six leaves** (Proposition 3; unrefereed, by hand). *Any* tree with at least 6 leaves, whatever its shape, has enough room to supply the longest lengths on average. With bounded degrees every tree with a share of leaves has linearly many disjoint pieces of this kind (Lemma 4). What is missing is the step from "on average" to "exactly" for every piece (§4).

![a graceful tree of 67 nodes with 8 forks on a path, and its linear diagram](../../figures/fronts.png)

*A real tree. Blue: the start. Red: one block, 8 forks on a path. Together they have the 45 longest lengths and one more. The grey part was completed by a random search. The script re-checks the labelling.*

### 0.1 Words

| handle | plain meaning | example |
|---|---|---|
| low x, high y; place | the number x; the number N−y; place = N − length. Low x to high y has place x+y | N = 66: 7–53 is low 7, high 13, place 20 |
| t(v) | distance of v's number from the nearer end | |
| block | a piece that is copied and tripled | red |
| start | a small tree that takes the first m places | blue |
| κ | 3 − 2√2 = 0.1716 | |

## 1. Forks and bare paths alone cannot

For a node v that is not a leaf let ℓ_v be the number of its leaves and k_v the number of its other neighbours.

**Theorem 1.** *In every graceful labelling of a tree with N edges, and for every whole Z with 1 ≤ Z ≤ N/2,*

> Σ over nodes v, not leaves, with t(v) < Z, of (1 − k_v/2 − κℓ_v)/(t(v)+1) ≤ 2.

*Proof.* An edge xy of place z has t(x)+t(y) ≤ z ([front page](../../notes/proofs/no_stars_front_B_31dec.md), 2.1). Put a = t(x)+1, b = t(y)+1. Then 2/(z+2) ≤ 2/(a+b).
* *Edge between two nodes that are not leaves:* 2/(a+b) ≤ ½/a+½/b.
* *Edge from v (a) to a leaf (b):* 2/(a+b) ≤ κ/a+1/b. With b = ya this says 2/(1+y)−1/y ≤ κ; the left side is largest at y = 1+√2, where it is 3−2√2.

Add over all edges with place z < Z; each z occurs once, and both ends have t ≤ z < Z. All terms on the right are positive, so we may add over all nodes with t < Z:

> Σ_{z<Z} 2/(z+2) ≤ Σ_{leaves, t<Z} 1/(t+1) + Σ_{others, t<Z} (k_v/2+κℓ_v)/(t+1).

At most two numbers have a given distance t, so Σ_{t(v)<Z} 1/(t(v)+1) ≤ 2Σ_{t<Z} 1/(t+1). Subtract: the sum in the theorem is at most 2Σ_{t<Z}1/(t+1) − 2Σ_{z<Z}1/(z+2) = 2−2/(Z+1). ∎

(Checked on 3,000 random graceful trees with up to 60 nodes and all Z.)

| node | k, ℓ | 1−k/2−κℓ |
|---|---|---|
| fork | 1, 2 | **+0.157** |
| node on a bare path | 2, 0 | 0 |
| node with one leaf, on a path | 2, 1 | −0.172 |
| branch node without leaves, 3 neighbours | 3, 0 | −0.5 |
| end node with 3 leaves | 1, 3 | −0.015 |

**Corollary.** *If every node with t < Z that is not a leaf is a fork or has two neighbours and no leaf, then Σ 1/(t+1) over the forks with t < Z is at most 13.* A front in which a fixed share of the numbers at every distance are fork centres would make this sum grow like log Z. So forks need help from nodes with a negative entry. A tree always has them: deleting the leaves gives a tree whose own leaves include all forks, and it has nearly as many branchings as leaves.

## 2. Eight forks on a path can

**Tripling.** Let m ≥ 1. Let a *start* be a graph with m edges and a *block* a graph with 2m+1 edges, each with its nodes split into low and high, every edge joining low and high, and with whole numbers on the nodes such that

* (a) the start's edges have the places 0, …, m−1, the block's edges the places m, …, 3m−1 and 3m+1;
* (b) on each side the start's numbers are different, and the block's are;
* (c) on each side, for block numbers t, t′ and j ≥ 1: ⌊t/3^j⌋ ≠ t′; for a start number x and j ≥ 0: ⌊x/3^j⌋ ≠ t.

**Theorem 2.** *(i) Then for every K the start and (3^K−1)/2 copies of the block can be numbered so that all numbers on a side are different and the places are 0, …, m·3^K−1, and m·3^K+j for odd j < 3^K, once each. (ii) There are such starts and blocks for the following pieces:*

| block | leaves in it | m | start |
|---|---|---|---|
| **path of 8 nodes, a fork at each** | 16 | 15 | path of 8 nodes, one further node at each |
| path of 12 nodes, 2 leaves each | 24 | 17 | path of 6 nodes, 2 leaves each |
| path of 6 nodes, 3 leaves each | 18 | 11 | path of 3 nodes, 3 leaves each |
| path of 4 nodes, 4 leaves each | 16 | 9 | two neighbours, 4 leaves each |
| path of 4 nodes, 5 leaves each | 20 | 11 | two neighbours, 5 leaves each |

*Proof.* (i) Level k = 0, …, K−1 has 3^k copies: copy r, 0 ≤ r < 3^k, has the number 3^k·t+r where the block has t, on both sides. A place s becomes 3^k·s+2r. *Places:* put Φ(A) = {3s+2r : s ∈ A, r = 0, 1, 2}. As on the front page (1.2), Φ keeps disjoint sets disjoint, and Φ([m, ∞)) is [3m, ∞) without 3m+1: from 3s, 3s+2, 3s+4 with s ≥ m one gets all multiples of 3 from 3m on, all numbers of remainder 2 from 3m+2 on, and all of remainder 1 from 3m+4 on. So [m, ∞) is the disjoint union of the block's places and Φ([m, ∞)). Repeat K times. What is left is Φ^K([m, ∞)) = {3^K·s+2r : s ≥ m, r < 3^K}, that is all numbers from m·3^K on except m·3^K+j, j odd, j < 3^K. *Numbers:* level k uses x exactly if ⌊x/3^k⌋ is a block number. If x is used on levels k < k+j, then t = ⌊x/3^k⌋ and t′ = ⌊t/3^j⌋ are both block numbers, against (c). Inside a level by (b). Start against level k: (c).
(ii) The numbers are in [`fronts_blocks.txt`](fronts_blocks.txt). (a)–(c) are finitely many comparisons. The check program builds the fronts for K = 0, …, 5 edge by edge from the definition; for j with 3^j above the largest number (at most 38), ⌊t/3^j⌋ = 0, and 0 is not a block number, so K = 5 already contains every comparison in (c). ∎

The numbers low and high do not meet if N is at least the sum of the two largest numbers on the two sides.

**For the fork block** (L low, H high; spine node: its hanging node: the two leaves):
L26: H16: L14, L17 · H10: L18: H26, H17 · L9: H7: L32, L24 · H6: L19: H15, H27 · L11: H12: L15, L20 · H11: L13: H24, H25 · L7: H13: L30, L16 · H14: L12: H28, H29.
Start: L3: H2 · H8: L4 · L5: H9 · H4: L6 · L2: H5 · H0: L8 · L0: H1 · H3: L1.

**What a tree must have.** Only the listed edges are used, so the leaves of a block may have further neighbours, as on the front page. For example: enough disjoint paths of 6 nodes, each node with 3 further neighbours, and no other edges among the listed nodes.

**Why the start must not be a full zigzag.** This was the first obstacle. If the start fills low 0, …, a−1 and high 0, …, b−1 with a+b = m+1, no two free numbers have place m; so each new piece loses a length. The search was stuck at exactly this place. In the starts above some small numbers are left out (for forks low 7 and high 6, 7), and the block uses them.

## 3. Six leaves are enough on average

**Density version.** Let a piece have positive real positions t_v and alternate sides along its edges; an edge has place t_v+t_w. Put copies at all scales s > 0 (positions s·t_v) with constant density ρ in s, half of them mirrored. Then each side gets numbers at density ½ρ·Σ_v1/t_v and places are covered at density ρ·Σ_e1/z_e, at every distance. So the longest lengths can be covered *on average* if

> Σ_v 1/t_v ≤ 2·Σ_e 1/z_e.  (1)

**Proposition 3.** *Every tree with at least 6 leaves has positions with (1), with strict inequality.*

*Proof.* Put the q nodes that are not leaves at distance 1 and the ℓ leaves at 1+√2. The left side is q+ℓ(√2−1). There are q−1 edges of place 2 and ℓ of place 2+√2: the right side is q−1+ℓ(2−√2). The difference is ℓ(3−2√2)−1 = 0.1716ℓ−1 > 0 for ℓ ≥ 6. ∎

The edges that join the piece to the rest are not used at all. (All positions may be spread a little, as the inequality is strict; so many nodes at one distance do no harm.)

**Lemma 4.** *A tree with L leaves and at most Δ neighbours at each node has at least L/(6Δ)−1 disjoint connected pieces with at least 6 leaves of the tree each. If L ≥ δn, at least half of them have at most 24Δ/δ nodes, for large n.*

*Proof.* Root the tree at a node that is not a leaf. Repeatedly take a lowest node whose remaining subtree has at least 6 leaves of the tree, and cut this subtree off. It has at most 5Δ leaves, and fewer than 6 are left over at the end. The last statement is counting. ∎

## 4. What this means for the target, and what is missing

* **The front does not stop the method.** Theorem 1 of [`LEAFY.md`](LEAFY.md) can now be asked with other pieces in place of the stars of 12. *This is not proved here:* the law behind the front was computed for the star front. Each new front leaves other holes and needs its own table (or Lemma M in a form that takes any front).
* **Missing: from average to exact, for every piece.** *Statement wanted:* for every tree Q with at least 6 leaves (or at least C leaves) there are a start and a block made of copies of Q. The table shows it for five shapes. A proof could go by a random near-perfect packing at each scale, repaired with pieces that have one edge at the missing place and all others far away; the start is the crux, as it must take the first m places exactly. I have not written this.
* **Smallest open case: the comb,** a path whose nodes carry one leaf each. By Proposition 3 six nodes have room. The search did not find a block (paths of 13, 17, 19, 21, 25 and 31 nodes, 2 to 13 minutes each; for 13, 17, 21 and 25 one place was missing at best). Not known: whether none exists or the search is too weak. That it came close (one place missing) says little: forks also looked like this for a while.
* **Busy nodes** ((A) in LEAFY, Lemma 2) with single leaves: a node with many leaves contains the stars of the old front. With longer legs: open.

**Prior work.** Perfect systems of difference sets (Bermond, Kotzig, Turgeon) are the nearest name; our [front page](../../notes/proofs/no_stars_front_B_31dec.md) records them as not opened. The tripling is that of our own front page.

## 5. For the referee

1. Theorem 1 is short: the leaf inequality, and that every edge of place < Z has both ends at t < Z.
2. Theorem 2: condition (c), and that a start and a block each cover *their own* places. In my first search they could swap one; the check program caught this, and those blocks were thrown away.
3. The checker reads the blocks with its own code, but the same writer wrote it.
