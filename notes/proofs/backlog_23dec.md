# Clean proofs: the referee backlog of 23 December 2026

**Every item on the list goes through; none is left out.** Two are now simpler or wider than where they came from:

* **Branches of equal size hang on one node without any search** as soon as their roots can carry one common label t (§2). The root need not stand in the middle of its side.
* **Laying a tree with one cut** is decided by the two ends of the cut edge, with one exceptional shape, a leaf halfway (§3), at every size.

This file is Reader B's part of the rule in [`CLAUDE.md`](../../CLAUDE.md): referee A attacked ([`backlog_A.md`](../../tools/meet/referee/backlog_A.md)), and here each statement is written again with a full proof and a check by a program written from the statement in this file.

| § | statement | first written in | who has read it besides its writer |
|---|---|---|---|
| 1 | Parity rule for repairs, counting form | [`src/repair`](../../src/repair/WRITEUP.md) §2; counting form by referee A | A, B; the counting form B |
| 2 | Branches of equal size at one node | [`src/layout`](../../src/layout/WRITEUP.md) §1; wider form by referee A | narrow form A, B; wider form B |
| 3 | One-cut criterion | [`src/layout`](../../src/layout/WRITEUP.md) §2; "only if" by referee A | "if" A, B; "only if" B |
| 4 | Balance identity, short proof | [`Balance.lean`](../../lean/Graceful/Balance.lean) | A, B, and Lean |
| 5 | End lemma (Lemma 6) | [`src/deg3`](../../src/deg3/WRITEUP.md) §2, [note](../note_root_positions/note.md) §4 | A, B, and [`three_C`](../../tools/meet/referee/three_C.md) |
| 6 | The tree on 19 nodes (Proposition 5) | same two places | A, B |
| 7 | Balance against parity, at most 3 edges at a node (Proposition 7) | [`question_621.md`](../note_root_positions/question_621.md) | A, B |

**Status.** B's check passed for every row. §§4 to 7, §1 in its first form and §2 in its narrow form meet the rule for **Proved** in full. In the counting form of §1, the wider form of §2 and the "only if" of §3, A is the writer and B the only other reader; whether that is enough is for the ledger to say.

## Conventions

A tree on n nodes stands on the numbers 0, …, n − 1 of a line. A *graceful labelling* gives every length 1, …, n − 1 to exactly one edge. It is an *α-labelling with ℓ low labels* if every edge joins a label below ℓ to a label of at least ℓ: all arcs pass above the gap between ℓ − 1 and ℓ.
The two *sides* are the labels below ℓ and the others. For one node alone take ℓ = 0 or 1.

*Position.* In an α-labelling, count each side from its outer end: position p(v) is the label of v on the low side and n − 1 − (label) on the high side. An edge xy then has length n − 1 − p(x) − p(y). So on sides of a and b nodes the positions are 0, …, a − 1 and 0, …, b − 1, and the *sums* p(x) + p(y) over the edges are 0, 1, …, n − 2, once each.

*Turning over* replaces every label L by n − 1 − L. It keeps the lengths and exchanges the sides. *Turning inside out* replaces every position by its distance from the other end of its side. A sum s becomes (a − 1) + (b − 1) − s = n − 2 − s, so the sums are again 0, …, n − 2 and the result is again an α-labelling.

## 1. The parity rule for repairs

**Statement.** *Let S and T be trees on the same n nodes, L a graceful labelling of S and L′ one of T. Let E be the number of nodes with an even number of edges in T whose label changes parity from L to L′. Then E has the parity of Σ (deg_T(y) − deg_S(y))·L(y).*

*In particular, let T come from S by moving a leaf x from node q to node p. Then E has the parity of L(p) − L(q). If this is odd, some node with an even number of edges in T gets a label of the other parity. If moreover p is not a leaf of S, the labelling cannot be repaired by changing labels of leaves of S only.*

**Proof.** All congruences are modulo 2.

1. For an edge ab, |L(a) − L(b)| ≡ L(a) + L(b). Add over the edges of S: Σ deg_S·L ≡ 1 + 2 + … + (n − 1). The same holds for T and L′. So Σ deg_T·L′ ≡ Σ deg_S·L.
2. Subtract Σ deg_T·L on both sides: Σ deg_T·(L′ − L) ≡ Σ (deg_T − deg_S)·L.
3. On the left only nodes of odd degree in T count, each once: the left side is ≡ the sum of L′ − L over the odd nodes. Over *all* nodes L′ − L adds up to 0, since the same numbers are dealt out. So the left side is ≡ the sum of L′ − L over the even nodes, and that is ≡ E.
4. For a leaf move, deg_T − deg_S is 1 at p, −1 at q and 0 elsewhere (x keeps one edge).
5. If p is not a leaf of S, every leaf of S is still a leaf of T, so it has odd degree in T. If only such nodes changed labels, E would be 0, which is even. ∎

*The condition on p is needed.* Path 1 – 0 – 2 with labels 2, 0, 1. Move leaf 1 from node 0 to node 2: an odd move. Exchange the labels of nodes 1 and 2, both leaves of S: edges of length 1 and 2, graceful.

*Credit.* Step 1 is known (Younso; modulo 2 also Brinkmann et al., as cited in [`src/repair`](../../src/repair/WRITEUP.md) §2). No claim of novelty for its use here.

**Check** ([`parity_b.cpp`](check_backlog/parity_b.cpp)). Every pair (S, L), (T, L′) on 2 to 7 nodes, any two trees and not only leaf moves: at 7 nodes 135,555,840 pairs, the rule broken 0 times at every size. Among them 191,400 leaf moves at 7 nodes, 96,256 of them odd, none without a parity change at an even node.
Odd moves repaired by leaves of S alone, at 7 nodes: 3,362 with p a leaf of S, 0 with p not a leaf.

## 2. Branches of equal size at one node

**Statement.** *Let H be a tree with an α-labelling and r a node of H with exactly t nodes of its own side between it and the gap. Let G₀, …, G_{m−1} be trees on s nodes each, t < s, with roots c₀, …, c_{m−1}. Suppose that*

* *for each pair i < m − 1 − i, the trees G_i and G_{m−1−i} have α-labellings with the same number of low labels, in both of which the root has label t;*
* *if m is odd, the middle tree has a graceful labelling (α or not) in which its root has label t.*

*Join every root to r by an edge. The resulting tree is graceful.*

Different pairs may have different numbers of low labels, and the two trees of a pair need not be alike.

**The picture.** Open the gap of H to ms free numbers and cut them into m windows of s numbers. Every window gets one root, always t steps from its lower end. A pair uses two windows; each of its trees has one side in one window and the other side in the other.

```
 low side of H | window 0 | window 1 | … | window m−1 | t nodes, then r, … (high side of H)
                 . . c₀ .   . . c₁ .         . . c .      r is s, 2s, …, ms above the roots
 pair (i, j):    window i = low labels of G_i  + high labels of G_j
                 window j = low labels of G_j  + high labels of G_i
```

**Proof.** Turning over, if necessary, lets us put r on the high side. Let H have h nodes, g of them low. Keep the low labels of H and raise the high ones by ms. Now r has the number g + ms + t, and g, …, g + ms − 1 are free. Window i is W_i = {g + is, …, g + is + s − 1}.

*Placing the trees.* Let i < j = m − 1 − i be a pair, ℓ its number of low labels, λ_i and λ_j the two labellings. Since t is the label of both roots, either both roots are low (t < ℓ) or both are high (t ≥ ℓ).

* Case t < ℓ: a node z of G_i goes to g + is + λ_i(z) if it is low and to g + js + λ_i(z) if it is high. For G_j exchange i and j in the two places.
* Case t ≥ ℓ: a node z of G_i goes to g + is + λ_i(z) if it is *high* and to g + js + λ_i(z) if it is *low*. For G_j exchange i and j in the two places.

The middle tree, if there is one, goes to its window by adding the lower end of the window to its labels.

*Every number is used once.* In case t < ℓ, window i receives the low nodes of G_i at offsets 0, …, ℓ − 1 and the high nodes of G_j at offsets ℓ, …, s − 1; window j likewise with i and j exchanged. In case t ≥ ℓ, window i receives the high nodes of G_i at ℓ, …, s − 1 and the low nodes of G_j at 0, …, ℓ − 1; window j likewise. Here it matters that ℓ is the same for both trees. The middle window is filled by the middle tree.

*Every length occurs once.*
* Edges of H: each passes above the gap, so its length grows by ms. Together they have ms + 1, …, ms + h − 1.
* Edges at r: in both cases the root of G_i is in window i at offset t. So its distance to r is ms − is = (m − i)s. For i = 0, …, m − 1 these are s, 2s, …, ms.
* Edges of a pair: let D = (j − i)s = (m − 1 − 2i)s, and let an edge of length k in λ_i or λ_j join a low node to a high node. In one of the two trees the high ends are in the upper window, and the new length is D + k. In the other the low ends are in the upper window, and the new length is D − k, which is positive as k < s ≤ D. So the pair gives D ± 1, …, D ± (s − 1): all numbers strictly between D − s and D + s except D.
* As i runs over the pairs, D runs over (m − 1)s, (m − 3)s, …, down to s if m is even and 2s if m is odd. So the pairs give all numbers below ms that are not multiples of s, except 1, …, s − 1 when m is odd. These are the lengths in the middle tree.

So 1, …, ms + h − 1 occur once each, and the tree has ms + h nodes. ∎

**Corollary (equal branches).** *If a rooted tree C on s nodes has an α-labelling with its root on label t, then any number of copies of C can be hung on r.* In terms of positions: with x nodes on the root's side of C and y = s − x on the other, the condition is that the root can stand on position t or on position t − y of its side. (Label t is position t on the low side; on the high side it is position s − 1 − t, and turning inside out makes this position t − y.)

*The rule of the write-up* is the case where the root has d nodes of its side before it and d behind it, x = 2d + 1 and t = y + d. *Its "Limits" line* ("the root must stand in the middle of its side") **Fails**: take r alone with two paths of 3 nodes hung by their ends, 7 nodes, edges 6‑0, 6‑3, 0‑5, 5‑1, 3‑2, 2‑4.

*A last step.* The edges at r do not all pass above one common gap, so the result need not be an α-labelling.

*Credit.* Koh, Rogers and Tan, Products of graceful trees (Discrete Math. 31 (1980) 279–292), Theorem 3, may contain this for even m. Our [reading notes](../papers_read_5.md) of that page are partly garbled, so the comparison is open. No claim of novelty.

**Check** ([`branches_b.py`](check_backlog/branches_b.py)). The labelling is built as above and judged by the definition alone.
* Small cases, 3,248 in all, 0 wrong. Branches of 1 to 4 nodes: every host labelling to 5 nodes, every r, every single branch and every pair. Branches of 5 nodes: the same, with one host labelling for each host size, number of low labels and place of r.
  Three branches: hosts and branches to 4 nodes, every pair, the first 6 middle labellings at most.
* 20,000 random cases, up to 9 branches and 147 nodes, labellings not only zigzags, 21,850 unlike pairs, 32,055 pairs with roots off the middle: 0 wrong.
* Control: two branches with roots on the same label but different numbers of low labels, put into the same windows: 0 of 788 graceful. So "the same number of low labels" does work in the construction.
* The printed 7-node example, and referee A's 9-node one, are graceful.

## 3. Laying a tree with one cut

**Words.** A *staircase* on n numbers is a set of edges f_{n−1}, …, f_1, where f_k = (i_k, i_k + k), i_{n−1} = 0 and i_{k−1} is i_k or i_k + 1. So each edge shares one end with the next shorter one, and lies above it. The trees drawn by staircases are exactly the caterpillars (**Classical**, Rosa 1967); for one node the staircase has no edge. A staircase is an α-labelling; it stays a staircase when turned over.
The *depth* of a node in a staircase is the number of nodes of its own side between it and the gap; one node alone has depth 0. Turning over does not change depths.

*Definition.* A tree T on n nodes that is not a caterpillar has a *layout with one cut* if some graceful labelling of T has all its edges but one on a staircase Z on the same n numbers.

**Statement.** *T has a layout with one cut if and only if one of these holds.*

* **(Nested)** *T has an edge uw whose removal leaves two caterpillars, P containing u and Q containing w, and there is a t such that u has depth t in some staircase of P and w has label t in some staircase of Q.*
* **(A leaf halfway)** *T comes from a tree with a staircase Z by taking a leaf w off its neighbour z and hanging it on the node u with label(u) = 2·label(w) − label(z).*

In (Nested) "label t" can be read from either end, since a staircase can be turned over.

**Proof, "if".** *Nested.* Let P have |P| nodes and Q have k. Turn P over, if necessary, so that u is on the high side (if P is one node, call it high). Raise the high labels of P by k and put the staircase of Q on the k free numbers c, …, c + k − 1. The edges of Q have lengths 1, …, k − 1, those of P have k + 1, …, n − 1. Now u is on c + k + t and w on c + t, so uw has length k: the labelling is graceful.
All edges but uw lie on a staircase: the shortest edge of P is now (c − 1, c + k), the longest of Q is (c, c + k − 1), and (c − 1, c + k − 1) fits between them. (If P is one node, on k = n − 1, use (0, k). If Q is one node, use (c − 1, c).)

*A leaf halfway.* The edge zw is replaced by uw, and both have the length |label(w) − label(z)|. So the labelling is graceful, and only uw is off Z.

**Proof, "only if".** Let e be the edge of T that is not on Z and k its length. T has one edge of each length, and so does Z. So T = Z − f + e with f = f_k. As T is not a caterpillar, e ≠ f, and n ≥ 7.

Two facts about Z, read from the definition. *Longer edges:* f_{n−1}, …, f_{k+1} form a connected piece on the n − k numbers 0, …, i_{k+1} and i_{k+1} + k + 1, …, n − 1. *Shorter edges:* f_{k−1}, …, f_1 form a connected piece on the k consecutive numbers i_{k−1}, …, i_{k−1} + k − 1. (Both ends move by at most one number at a time, so nothing is left out. For k = 1 the shorter edges are none.)

*Case 1: f shares one end with f_{k+1} and its other end with f_{k−1}, or k = 1, or k = n − 1.*
If f shares its lower end with the longer edge, the longer edges occupy 0, …, i_k and i_k + k + 1, …, n − 1, and the shorter ones, sharing the upper end, occupy i_k + 1, …, i_k + k. If f shares its upper end with the longer edge, the same holds with the shorter edges on i_k, …, i_k + k − 1 and the longer ones on the rest.
For k = 1 the end of f not on f_2 is a single number, taken as the inner piece. For k = n − 1 the end of f not on f_{k−1} is a single number, taken as the outer piece.
So Z − f is an outer piece P and an inner piece Q, and Q stands on k consecutive numbers c, …, c + k − 1 in the gap of P. Closing that gap turns P into a staircase, and Q is one after subtracting c. Both are caterpillars.
T is connected, so e joins P to Q, say u in P to w in Q, and it has length k. If u is above Q, write u = c + k + t; then w = c + t: u has depth t in P and w has label t in Q. If u is below Q, write u = c − 1 − t; then w = c + k − 1 − t: u has depth t and w has label k − 1 − t, which becomes t when Q is turned over. This is (Nested).

*Case 2: f shares the same end z with f_{k+1} and with f_{k−1}.* Let w be the other end of f. The longer edges occupy the numbers outside f, z included but not w. The shorter edges occupy the numbers inside f, z included but not w. So no other edge of Z ends in w, and w is a leaf of Z with neighbour z.
The other edges of Z form one connected piece, joined at z, on all numbers but w. T is connected, so e joins w to some u, at distance k from w. Since e ≠ f, u is not z, so u is on the other side of w at the same distance: u = 2w − z. This is (A leaf halfway). ∎

*What the statement does not do.* It says nothing about which trees satisfy it, and nothing about two or more cuts.

**Check** ([`onecut_b.py`](check_backlog/onecut_b.py)). Two lists of trees, compared as sets. The first comes from the definition: run through the graceful labellings and find by a walk along staircases the fewest edges off a staircase; no removed edge is chosen. The second is built from the criterion.

| nodes | 5, 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| trees with a layout with one cut | 0 | 1 | 3 | 10 | 30 | 86 | 238 | 648 | 1,700 |
| of these only by a leaf halfway | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 11 |
| in one list only | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

To 10 nodes the first list runs through every graceful labelling; from 11 on the search is cut off once two edges miss every staircase. The numbers agree with those of the write-up and of referee A.

## 4. The balance identity

**Statement.** *In every α-labelling of a tree, let x(v) be the signed distance of the position of v from the middle of its side: x(v) = p(v) − (f − 1)/2, where f is the size of the side. Then Σ (deg(v) − 1)·x(v) = 0.*

**Proof.**
1. Let p′ be the positions after turning inside out: p(v) + p′(v) = f − 1. So p(v) − p′(v) = 2x(v).
2. The sums over the edges are 0, …, n − 2 for p, and 0, …, n − 2 for p′ as well.
3. Adding p(x) + p(y) over all edges counts each node once per edge. So Σ deg·p = 0 + 1 + … + (n − 2) = Σ deg·p′.
4. On each side p and p′ run through the same positions. So Σ p = Σ p′.
5. Subtract: Σ (deg − 1)(p − p′) = 0. Divide by 2. ∎

For one node both sides of step 3 are 0 and the statement reads 0 = 0. Leaves drop out of the identity.

**Check** ([`lines_b.cpp`](check_backlog/lines_b.cpp)). All 602,057 α-labellings of trees on 2 to 14 nodes (ordered pairs of sides, nodes of the tree not named): broken 0 times.

## 5. The end lemma

**Statement.** *Take an α-labelling of a tree on n ≥ 2 nodes. Let positions 0, …, k − 1 of one side hold leaves, where k is smaller than the number of nodes on that side. Then the node on position 0 of the other side is joined to the nodes on positions 0, …, k of this side.*

**Proof.** Call the side F, with f nodes. As n ≥ 2 the other side is not empty, so f ≤ n − 1 and k ≤ f − 1 ≤ n − 2. So for each s = 0, …, k there is an edge of sum s. We show, by induction on s, that it joins position s of F to position 0 of the other side.

The edge of sum s has its end in F on some position i with 0 ≤ i ≤ s. Suppose i < s. Then i ≤ k − 1, so position i holds a leaf. By induction the edge of sum i ends there. A leaf has only one edge, and i ≠ s: impossible. So i = s, and the other end is on position 0. (For s = 0 only i = 0 is possible.) ∎

**Check** ([`lines_b.cpp`](check_backlog/lines_b.cpp)). The same 602,057 labellings, both sides, every k allowed: 1,545,538 tests, 81,674 of them with k ≥ 2, broken 0 times.

## 6. The tree on 19 nodes

**The tree.** Node r has two neighbours a, a′. Each of these has one leaf and one further neighbour, d and d′. Each of d, d′ has two further neighbours (four nodes c), and each c has two leaves.

**Statement.** *Balance allows for r exactly the positions 0, 2, 4, 6, 8, 10, 12. The positions r takes in α-labellings are exactly 0, 4, 6, 8, 12.* ("Balance allows t" means: the nodes can be given positions, with no condition on the edges, such that r is on t and Σ (deg − 1)x = 0.)

**Proof.** The side of r holds r, d, d′, the leaves of a and a′, and the eight leaves of the c's: 13 nodes, positions 0 to 12, middle 6. The other side holds a, a′ and the four c's: 6 nodes with 3 edges each.

*Balance.* On the other side deg − 1 is 2 for every node, and x adds up to 0 over a side: it contributes 0. On the side of r, deg − 1 is 1 for r, 2 for d and d′, and 0 for leaves. With t = p(r) the identity reads (t − 6) + 2(p(d) − 6) + 2(p(d′) − 6) = 0, that is

  t + 2(p(d) + p(d′)) = 30.

So t is even. For t = 0, 2, 4, 6, 8, 10, 12 the pairs (3, 12), (3, 11), (1, 12), (1, 11), (0, 11), (1, 9), (0, 9) for d and d′ satisfy it and avoid t. This is the first claim, and by §4 every position r takes is among these.

*Position 2 does not occur.* Let t = 2. Then p(d) + p(d′) = 14. Both are at most 12, so both are at least 2, and position 2 is taken by r. So both are at least 3, and positions 0 and 1 hold leaves. By the end lemma with k = 2, one node w of the other side is joined to positions 0, 1 and 2: to two leaves and to r. The neighbours of r are a and a′, and each has only one leaf. Contradiction. Turning inside out, position 10 does not occur either.

*Positions 0, 4, 6 occur*, and 12, 8 by turning inside out. In these labellings r has label 0, 4, 6 and is on the low side; the edges are in the order of their lengths 1, …, 18.

* r = 0: 12‑13 12‑14 10‑13 11‑15 12‑17 8‑14 9‑16 5‑13 7‑16 4‑14 6‑17 3‑15 3‑16 1‑15 3‑18 2‑18 0‑17 0‑18
* r = 4: 12‑13 11‑13 12‑15 12‑16 10‑15 9‑15 7‑14 6‑14 8‑17 3‑13 5‑16 4‑16 1‑14 4‑18 2‑17 1‑17 1‑18 0‑18
* r = 6: 12‑13 12‑14 10‑13 11‑15 12‑17 8‑14 9‑16 5‑13 7‑16 4‑14 6‑17 6‑18 2‑15 3‑17 0‑15 0‑16 1‑18 0‑18 ∎

*The shape of the tree is used, not only its degrees.* There are 105 α-labellings with the same degrees on the same sides in which the node of degree 2 is on position 2. They belong to other trees.

**Check** ([`tree19_b.cpp`](check_backlog/tree19_b.cpp)). All 14,117 α-labellings of trees with these degrees on these sides, built edge by edge without naming nodes, then compared with the tree. For positions 0, 2, …, 12 of r: 298, 0, 672, 1,645, 672, 0, 298 labellings, and none on odd positions. The three printed labellings are right: lengths 1 to 18, the gap, and the tree.

## 7. Balance against parity, for at most 3 edges at a node

**Words.** An *arrangement* gives the nodes of each side the positions 0, 1, … of that side, with no condition on the edges. The tree has the *parity property* if all degrees on one side are odd, all on the other are even, and m(m − 1)/2 and n(n − 1)/2 have different parity, where m is the size of the odd side (Brinkmann, Crevals, Mélot, Rylands, Steffen 2012).

**Statement.** *Let T be a tree with at most 3 edges at each node. Some arrangement has Σ (deg − 1)x = 0 if and only if T does not have the parity property.*

**Proof.** For one node the sum is 0, and there is no parity property (m = 0 and n(n − 1)/2 = 0). Let n ≥ 2, with sides of a and b nodes, both at least 1. Every edge has one end on each side, so the degrees on each side add up to n − 1. All degrees are 1, 2 or 3.

*The value V.* For an arrangement put V = Σ (deg − 1)x. As x adds up to 0 on each side, V = Σ deg·x = Σ deg·p − (n − 1)·((a − 1)/2 + (b − 1)/2), so

  V = Σ deg·p − (n − 1)(n − 2)/2, an integer.

*An exchange.* Let two neighbouring positions j, j + 1 of a side hold nodes of degree d and d*. Exchanging them changes V by d − d*, so by 0, ±1 or ±2. Any arrangement can be reached from any other by such exchanges. Turning both sides inside out changes V to −V.

**(A) Each side has degrees of one parity only.** Then every exchange changes V by an even number, so V has the same parity for all arrangements.

If V is odd, it is never 0. If V is even, take an arrangement with V ≥ 0 and go by exchanges to the one turned inside out, with −V ≤ 0. The value moves through even numbers by steps of at most 2, so it is 0 at some moment.

So 0 is reached exactly when V is even. It remains to see that V is odd exactly under the parity property.
* Both sides even: impossible, as T has a leaf.
* Both sides odd (then there is no parity property): the degree sum n − 1 = a + b − 1 is ≡ a and ≡ b modulo 2, so b and a are odd. Modulo 2, Σ deg·p ≡ Σ p = a(a − 1)/2 + b(b − 1)/2. Subtracting (a + b − 1)(a + b − 2)/2 gives −(a − 1)(b − 1), which is even. So V is even.
* One side odd, with m nodes, the other even: modulo 2, Σ deg·p ≡ m(m − 1)/2. The even side has degree sum n − 1, so n − 1 is even, and n(n − 1)/2 − (n − 1)(n − 2)/2 = n − 1 is even. So V ≡ m(m − 1)/2 − n(n − 1)/2: odd exactly under the parity property.

**(B) Some side M has a node of degree 2 and a node of odd degree.** Then there is no parity property, and we must reach V = 0. Go from an arrangement with V ≥ 0 to the one turned inside out. If V = 0 on the way, we are done. Otherwise some exchange passes from V > 0 to V < 0. It changes V by at most 2, so it goes from 1 to −1: *the exchanged nodes, at neighbouring positions of one side, have degrees (1, 3) before and (3, 1) after.* Call the arrangements before and after it σ and σ′, with V(σ) = 1 and V(σ′) = −1.

(∗) *Suppose two neighbouring positions of M, neither of them one of the exchanged places, hold a node of degree 2 and a node of odd degree. Then 0 is reached.* They hold the same nodes in σ and in σ′. If the upper one has the larger degree, by 1, exchange them in σ: V goes from 1 to 0. If the lower one has the larger degree, exchange them in σ′: V goes from −1 to 0.

If the exchanged pair is on the side other than M, then (∗) applies, since M has both kinds of nodes and so somewhere two neighbours of different kind.

So let the exchanged pair be in M, on positions j, j + 1, and suppose (∗) does not apply. Then the positions of M below j hold only degree 2 or only odd degrees, or there are none; the same holds above j + 1. A node of degree 2 is among them.

*(B1) Degree 2 on one of these two parts, odd degrees on the other.* Take the node of degree 2 next to the pair and move it across the pair in σ, by two exchanges. From above: (1, 3, 2) → (1, 2, 3) → (2, 1, 3), and V goes 1 → 2 → 1. From below: (2, 1, 3) → (1, 2, 3) → (1, 3, 2), and again V goes 1 → 2 → 1. The pair (1, 3) still stands on neighbouring positions and V = 1, so we have a new σ, and exchanging the pair gives a new σ′ with V = −1. Now the moved node is next to a node of odd degree of the other part, and neither is in the pair. So (∗) applies.

*(B2) Otherwise* all nodes of M outside the pair have degree 2, and there is at least one. So a ≥ 3 for the size a of M, and its degree sum is 1 + 3 + 2(a − 2) = 2a. This equals n − 1 = a + b − 1, so b = a + 1.
* The other side has not all degrees equal: if all were δ, then δ(a + 1) = 2a. As a + 1 and a have no common factor, a + 1 would divide 2, but a ≥ 3.
* Write x₁, x₃ for the values of x at the nodes of degree 1 and 3 in M. The nodes of degree 2 contribute their x, and these add up to −x₁ − x₃. So M contributes 2x₃ − x₁ − x₃ = x₃ − x₁. In σ this is 1. As V(σ) = 1, the other side contributes 0.
* Exchange two neighbours of different degree on the other side. It now contributes some e in {1, −1, 2, −2}. As a ≥ 3, M has positions with every difference up to 2, so its nodes can be arranged with x₃ − x₁ = −e. Now V = −e + e = 0. ∎

The proof uses only the degrees on the two sides, each adding up to n − 1.

**Check** ([`prop7_b.py`](check_backlog/prop7_b.py)). All reachable values of Σ deg·p, side by side, for all 6,097 pairs of degree data with sides of at most 24 nodes: 6 have the parity property, 0 disagreements. (With sides to 13 I count 692 pairs, referee A 783: A counts a pair twice when both sides have the same size and different degrees. Counted that way my list has 783 too.)

## Not covered

* Corollary 8 of the note: not on the list, and it rests on the open Conjecture there.
* In `src/repair` and `src/layout`: everything but the statements above. In particular not the remark on how many depths a node of a caterpillar has, and not the falling share of trees with one cut.
* The paper of Koh, Rogers and Tan was not opened. Lean was not run.

## Commands

```sh
cd notes/proofs/check_backlog                     # guesses written first: expected.md
for p in parity_b lines_b tree19_b; do g++ -O3 -o /tmp/$p $p.cpp; done
/tmp/parity_b 7; /tmp/lines_b 14; /tmp/tree19_b; python3 prop7_b.py 24      # about 3 s each or less
python3 onecut_b.py 10 14                         # 4 s
python3 branches_b.py 20000                       # 36 s
```
