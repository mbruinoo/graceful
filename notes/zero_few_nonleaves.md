# One huge pile, 0 on a node at distance 2 or more: an opening that works at every distance (2 January 2027 UTC)

Brief: [nearly all leaves](briefs/2027-01-02_zero_few_nonleaves.md). **Item 1 is done in part; items 2 and 3 were not started.**

## Answer first

> **Theorem D** (complete argument in §1 and §2; no referee yet, so no status word). *Let T be a tree, p a node, v a node at distance L ≥ 2 from p, with path p = q₀, q₁, …, q_L = v. Hang b more leaves at p. If every node other than p, q₂, q₄, … has an even number of branches (branches: what hangs there away from p, not counting the branch along the path), then v can carry 0 for all large b.*

There is no condition on p, on every second node of the path, or on L. It follows from a more general statement: **one way to place the path and its neighbours on the ends, at every distance, so that all that is left is what Theorem Z already handles: branches hanging at nodes with large numbers ("heads").** This is Theorem D′ in §2.

* **Why it works.** In the zigzag p = 0, q₁ = M+1, q₂ = −1, q₃, … the nodes near 0 are the trouble: a child x of a node on −i has length x+i, not x. So **give all other children of q₂, q₄, … top numbers too.** Then no node near 0 has anything left to hang.
* **New against distance 1:** there are now several heads, on *consecutive* numbers, so some are even. With one head (distance 1) everything depended on N.
* **Not done:** trees where a head keeps one leaf, one leg or two legs that its number does not allow. This is a longer list than in Theorem Z, because the numbers of several heads are tied together. For trees with few nodes it is small (§3).

**No counterexample.** The [exact search](zero_anywhere.md) and the [scan](zero_anywhere_scan.md) cover v at every distance, and find only the known exceptions.

![A tree with 15 nodes, v at distance 2 from the pile, and its linear diagram](../figures/zero_few_nonleaves.png)

*A real tree* ([script](../src/figs/zero_few_nonleaves.py)), N = 14. Blue is the opening: p on 1, v on 0, and q₁ and the two other neighbours of v on the three top numbers 12, 13, 14; lengths 11, 12, 13, 14. The head on 14 has two leaves, which form a pair: as seen from p their numbers are 4 and 9, their lengths 9 and 4. The pile takes the rest.

**Credit.** Placing a path and the leaves beside it in turn from the two ends is the classical labelling of caterpillars (Rosa 1967). "The pile takes what is left", pairs and halves: Superdock, Folz (see [Theorem Z](proofs/theoremZ_B.md)). Ours: putting whole branches of every second path node on the top numbers, and the holes of §2.

## Words

| word | meaning | example |
|---|---|---|
| pile, unit, leg, self-paid | as in [Theorem Z](proofs/theoremZ_B.md) | |
| branches at qᵢ | what hangs at qᵢ away from p, without the branch along the path | v in the figure has two |
| low, top | placed near p's number; near the other end | in the figure 0, 1; and 12, 13, 14 |
| head | a top node; its own branches are still to be placed | 12, 13, 14 |
| hole | a top number left to the pile | |

## 1. The opening

p is on 0 for now, and 1, …, M are the middle numbers. Go along the path from p and give out numbers in this order; each new edge is one longer than the last, starting with M+1:

1. q₁ gets M+1. Then q₂ gets the next low number, −1.
2. At a low node q₂, q₄, …: each of its branches is tied on by its first node, which gets the next top number. Then the next path node gets the next top number.
3. At a top node q₁, q₃, …: the next path node gets the next low number. (If wanted, some of its *leaves*, not for v itself, get low numbers first.)

*Lengths.* Each step raises the top number by one, or lowers the low number by one, and the new edge joins the current last low and last top node. So the lengths are M+1, M+2, …, each once. If there are o low nodes besides p and m top nodes, the numbers are −o, …, 0 and M+1, …, M+m, and the last length is M+m+o = N.

*v is at an end.* L odd: v is the last top node. (Take its leaves away before; they come back at the end with the next numbers up.) L even: v is the last low node, and its branches follow on top. Either way v has the lowest or the highest number. Shift, and turn over if needed: v is on 0.

*What is left:* the numbers 1, …, M, the lengths 1, …, M, the branches at the heads and the branches at p. A leaf of the pile with number x has length x. So:

> **(∗)** *If the remaining branches can be given numbers in 1..M that are, as a set, their lengths, v can carry 0.*

Every low node is finished. That is the point.

*Proof of Theorem D.* By the condition each q₁, q₃, … has an even number of branches, each head that is the first node of a branch has an even number of children, and so has every node below, also below p. Give the children of a node on h in pairs y, h−y; give the children of p any free numbers. Every number used as h is at least a fixed share of N, and for large N there is always a free y. If v is on top, it has an even number of branches and its leaves need not be taken away. ∎

## 2. More: units, holes

**Theorem D′.** *Take units (Theorem Z, §2) away from the heads and from p for as long as possible. If each head is then empty, or has: one leaf and an even number; one leg and a multiple of 4; two legs and an even number; then v can carry 0, b large.* The proof is (∗), halves, and the units put back: they only need a large number on the node they hang at. The heads have N−o−m+1, …, N−o; which branch of q₂ᵢ gets which of its numbers is free, and so is the number of leaves of q₁, q₃, … (not v) that are put low. Each such leaf lowers the numbers of all heads by one.

*Example.* q₁ has one leaf and nothing else hangs at a head: put that leaf low; done for every N.

**Holes.** *Let c be the first node of a branch at q₂, and g of its children leaves. These can be put low, next to p, so c is left with g fewer leaves, for any g.* Order: q₁ on M+1; the numbers M+2, …, M+g+1 are left to the pile (holes); c on M+g+2; its g leaves on −1, …, −g; q₂ on −g−1; then go on as in §1. Lengths: p–q₁ has M+1; the holes give M+2, …, M+g+1; q₁–q₂ has M+g+2; c to its leaves M+g+3, …, M+2g+2; c–q₂ has M+2g+3; the next top number M+g+3 at q₂ gives M+2g+4. No gap. (No leaf of q₁ may be low in this case.) ∎ *Example:* p – q₁ – v – c – leaf, N even: c on N, its leaf on 1, v on 0, q₁ on N−2, p on 2, and N−1 is the hole; lengths N, N−1, N−2, N−4, and N−3 from the hole.

## 3. How much is left

Programs in [`src/glue/zero_distance/`](../src/glue/zero_distance/) (`run.sh`). [`opening.py`](../src/glue/zero_distance/opening.py) does §1 and §2; [`linear.py`](../src/glue/zero_distance/linear.py) also lets branches of q₂, q₄, … stay in the middle (length x+i) and solves small leftovers as linear systems with large numbers. Both choose at random, so "left" means *not found by this method*, not impossible. One N near 4,000 (opening) or 20,000 (linear) per class mod 4; every labelling was checked number by number. The cases include v as a leaf, so also the true exceptions.

| nodes off the pile (p counted) | cases (tree, v, N mod 4), L ≥ 2 | settled by the opening | more by linear.py | left |
|---|---|---|---|---|
| 3, 4 | 16 | 16 | 0 | 0 |
| 5 | 40 | 37 | 1 | 2 |
| 6 | 124 | 108 | 5 | 11 |
| 7 | 380 | 315 | 37 | 28 |
| 8 | 1,136 | 913 | 158 | 65 |
| 9 | 3,380 | 2,634 | not run | |

The 2 left at 5 nodes are the far end of a bare path at the middle of D(a,b), a true exception. Typical of the rest:

* *q₁ has one leg and nothing else is at a head* (N makes q₁'s number odd): next to an exception, as taking v away leaves D(1,b).
* *v has a child c with one leg or a path of 3 below it,* and q₁ nothing.
* *Two heads of equal parity, each with one leaf.* Crossing does not help here: both numbers are fixed.

**What should settle them** (worked out, not tested as a proof):

1. *One branch x of a node on −i stays in the middle.* Then x has length x+i, and a head on h with one leaf takes it back: h = 2x+i, leaf on x+i. So a head of the same parity as i is helped. Two heads h > h′ with one leaf each are helped if i = h−h′, with x free.
2. *Crossing with a free node,* as in Theorem Z.
3. For what is left after that, other ends, as the holes.

Parity says when this must fail: the sum over all nodes outside p of (number of children placed in the middle)·(number) is even. If the only nodes with an odd number of such children are heads, this is a condition on N alone, and another opening is needed. That is the analogue of class B1.

## 4. For whoever goes on

* By the leaf rule and the leaves of v one may assume that v has a branch which is not a leaf, apart from one family: the far end of a path at the middle of D(a,b), with a leaf or more added there.
* Do L = 2 first: two parameters only (the branches at q₁ and at v). For L ≥ 3 the same heads occur, with more choice of numbers.
* *Linear size:* in (∗) the heads are nodes on fixed large numbers, and Folz's paths ([Theorem F](proofs/few_nonleaves_number_B.md), §2) start at any marked node with a large number. His debts need one free first cut. That looks possible; I have not tried.
* *Two or more piles:* not looked at.

## Guess against result

| guess (written before any program; the opening had been found by hand before the guess) | result |
|---|---|
| the opening settles most trees | 913 of 1,136 cases at 8 nodes |
| what is left is a parity class, larger than B1; not finished here | so it is |
| no counterexample | none |
