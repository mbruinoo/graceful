# The k-th shortest edge has length k + O(log n), and exact blocks (reader B, 31 Dec 2026)

**What is shown.** Number a tree by walking through it, one colour counted up from 0, the other down from n−1. Then the k-th shortest edge has
length between k and k + w − 1, where w is the largest number of edges between "already met" and "not yet met" (Theorem A). Graceful is the case
where the k-th length is exactly k. With at most Δ edges at a node, w ≤ (Δ−2)·log_{Δ−1} n + 1; for Δ = 3 that is log₂ n + 1. A few exchanges
of numbers then make **every block of C lengths hold exactly C edges**, for every C ≥ 56Δ²w (Theorem B).

**Reader B's check:** passed. [`EXACT.md`](../../src/blurred/EXACT.md) is right as it stands, up to its literature section; no gap found
(verdict formed before reading referee A, [`exact_A.md`](../../tools/meet/referee/exact_A.md), who agrees).
Theorems A and B, the layout, the drop and the unit move are its writer's. New here (§7): the error is never negative, C falls from 10⁶Δ⁶w to
56Δ²w, the proviso on the last block is gone, and any growing order is allowed. No status is set here.

![A tree of 20 nodes, its linear diagram, and its edge lengths in order](../../figures/exact_B_lengths.png)

*A tree of 20 nodes with w = 3: the k-th length is k, k+1 or k+2 ([script](../../src/figs/exact_B.py), which recounts it).*

## Words

| word | plain meaning | example |
|---|---|---|
| colour | low or high; every edge joins the two | blue, orange in the figure |
| growing order v₀, v₁, … | each new node hangs on an earlier one, its **parent** (its only earlier neighbour) | along a path; depth-first |
| cut at K, c(K) | number of edges between the first K nodes and the rest, 1 ≤ K ≤ n−1 | path from an end: 1 |
| w | a number ≥ every cut | |
| N(t) | number of edges longer than t | graceful: n−1−t |
| error e(t) | N(t) − (n−1−t) | graceful: 0 |

## 1. Theorem A

Take any growing order of a tree on n nodes. P(i), Q(i) = number of low, high nodes among v₀, …, v_{i−1}; so P(i) + Q(i) = i.
**Number** v_i by P(i) if it is low and by n−1−Q(i) if it is high. This is one-to-one onto 0..n−1, every low number is below every high one, and

  the edge between a low v_i and a high v_k has length **n−1−P(i)−Q(k)**.  (1)

**Theorem A.** For 1 ≤ K ≤ n−1 and t = n−1−K: e(t) is the number of edges v_iv_k of the cut at K, **other than the one at v_K**, with
P(i) + Q(k) < K. So

  **0 ≤ e(t) ≤ c(K) − 1.**

*Proof.* By (1), an edge is longer than t exactly when P(i) + Q(k) < K.
* Both ends among the first K nodes: P(i) ≤ P(K)−1 and Q(k) ≤ Q(K)−1, sum ≤ K−2: longer. There are K−1 such edges.
* Both ends outside: P(i) ≥ P(K), Q(k) ≥ Q(K), sum ≥ K: not longer.
* The edge from v_K to its parent. If v_K is high, Q(K) + P(i) ≤ Q(K) + P(K) − 1 = K−1: longer. If v_K is low, the same.

So N(t) = K + (the other cut edges that are longer than t), and K = n−1−t. ∎

**Corollary 1 (plain form).** Let L₁ ≤ L₂ ≤ … ≤ L_{n−1} be the edge lengths. Then **k ≤ L_k ≤ min(k + w − 1, n−1)**.
*Proof.* Exactly t − e(t) edges have length ≤ t, for 0 ≤ t ≤ n−1 (at t = n−1 the error is 0). With t = k−1 this is at most k−1 edges, so L_k ≥ k.
With t = k+w−1 ≤ n−1 it is at least k edges, so L_k ≤ t. ∎

**Corollary 2.** Every interval (a, b] of lengths holds (b−a) + e(a) − e(b) edges: its own size up to ±(w−1).

**Paths and caterpillars.** For a path from an end w = 1, so the error is 0: this is the usual zigzag 0, n−1, 1, n−2, …. For a caterpillar walked
along its spine, leaves before the next spine node, the error is also 0 (§2 with k = 1). Both are Rosa's α-labellings of 1967 (**Classical**);
Theorem A says how far the same recipe goes on any tree.

## 2. How small w is

**Every tree.** Let Δ ≥ 3 be the largest degree. Root the tree at a leaf and walk depth-first, visiting the children of each node in increasing
order of the size of their branches. Then **w ≤ (Δ−2)·log_{Δ−1} n + 1.**

*Proof.* The edges of the cut at K go to unvisited children of nodes on the path from the root to v_{K−1}. Let u be on this path with m unvisited
children. If the path goes on from u to a child z, those m branches are at least as big as z's, so size(u) > (m+1)·size(z), and m ≤ Δ−2 (for the
root m = 0). If u = v_{K−1}, size(u) ≥ m+1 and m ≤ Δ−1. Multiplying, Π(m_u+1) ≤ n. Now m/log(m+1) increases with m, so
m ≤ (Δ−2)·log_{Δ−1}(m+1) for m ≤ Δ−2, and for m = Δ−1 the same holds with 1 added. Sum over u. ∎

Largest branch last, the rest in any order, already gives w ≤ (Δ−2)log₂ n + Δ − 1.

**Trees near a path.** Let every node be within k ≥ 1 steps of a spine that starts at a leaf; walk along the spine, side branches before the next spine
node, depth-first. Then **w ≤ k(Δ−2) + 1, and e(t) ≤ (k−1)(Δ−2)**: no n in it. Caterpillars: error 0. Lobsters: the i-th shortest edge has length
between i and i + Δ − 2.
*Proof.* The path from the current spine node to v_{K−1} has nodes at depths 0..j, j ≤ k. Those before the last have at most Δ−2 unvisited children
each; the last has at most Δ−1, and none if j = k. So c(K) ≤ max(k(Δ−2), (k−1)(Δ−2)+Δ−1) = k(Δ−2)+1.
For the error, let u be on that path, low say, such that no low node was met after u. Then P(K) − P(u) = 1, so an unvisited child z of u counts
in Theorem A only if Q(z) = Q(K), that is, if z is the next high node. If u = v_{K−1}, or u is at depth k−1 (its children are leaves), that node is
v_K itself when u has unvisited children, and v_K is not counted. So only the nodes before the last at depths 0..k−2 contribute. ∎

## 3. Theorem B

**Theorem B.** Let a tree on n nodes have at most Δ ≥ 2 edges at a node and a growing order with all cuts ≤ w, where w ≥ 2. For **every** integer
C ≥ 56Δ²w there is a one-to-one numbering by 0..n−1 in which each of the blocks (0,C], (C,2C], … of lengths holds exactly C edges, and the last block,
if shorter, exactly as many edges as it has lengths.

So C = 56Δ²((Δ−2)log_{Δ−1} n + 1) does for every tree (Δ ≥ 3), e.g. 504(log₂ n + 1) for Δ = 3; and the **constant** C = 56Δ²(k(Δ−2)+1) for all
trees within k steps of a spine: 56Δ²(2Δ−3) for lobsters. The blocks are these fixed ones; an arbitrary interval of lengths keeps an error.
The numbering depends on C.

**Set-up.** Put R = 28Δw, b = ΔR + w, S = b + 4Δw, M = (2Δ−1)R + 1. Then R + S ≤ C and M + R ≤ C + 1. If n−1 ≤ C there is one block and nothing to do.
All blocks are right exactly when e(t) = 0 at every **boundary** t = C, 2C, … < n−1. For a boundary t put K = n−1−t. The position of a node is
its place in the order. At K we use three stretches of positions:

  A = [K−R, K),  Z = [K, K+b),  P⁺ = [K+b, K+S);  the **window** is A ∪ Z ∪ P⁺.

As t ≥ C ≥ S, the window ends by position n−1. In §4 we assume K > R, so it starts at 1 or later; K ≤ R is §5.
Write p(v) = P(position) − P(K) for a low node and q(v) = Q(position) − Q(K) for a high one: numbers counted from the cut. By (1), an edge is longer
than t exactly when **p + q < 0** (as P(K)+Q(K) = K). In A both are negative, from K on they are ≥ 0.

**Two counts.** A stretch J of m positions (not containing v₀) has at least m−w nodes whose parent is in J (the others give edges of one cut). As each
of these m−w edges has an end of each colour, J has at least (m−w)/Δ nodes of each colour. (2)

**Changes stay in the window.** We only exchange numbers among nodes of the window whose neighbours are all in the window. Then the lengths that change
lie, before and after, between t−S+2 and t+R by (1). So N does not change at any other boundary (they are C ≥ S, R away), and windows of different
boundaries are disjoint (C ≥ R+S).

## 4. Making e(t) zero

Let 1 ≤ e = e(t) ≤ w−1. We must lower N(t) by e.

**Partners.** A partner is a node of P⁺ with its parent in P⁺ and all children in the window. By (2) with m = 4Δw, P⁺ has at least 4w − w/Δ nodes of
each colour; at most w have the parent outside and at most w have a child beyond. So there are at least w partners of each colour. By (2)
Z has at least R nodes of each colour, so **a partner and its parent have p or q at least R**.

**Drop.** Let v ∈ A have all its neighbours in A, and let r be a partner of the same colour. *Exchanging the numbers of v and r lowers N(t) by deg v.*
Say both are high. Before, all edges of v have p+q < 0 and none of r. After: v has q(r) ≥ R and its neighbours p ≥ −R; r has q(v) ≥ −R and its neighbours,
none earlier than its parent, p ≥ R. All sums are ≥ 0. ∎

**Unit move.** Let z ∈ Z have a child u ∈ Z with all children in the window. Say z is low, u high. Let w′ be the high node with
q(w′) = −1−p(z), and suppose w′ is **plain**: in A, with exactly two neighbours, both in A. Let r be a high partner.
*If u takes the number of w′, w′ that of r, and r that of u, then N(t) falls by exactly 1.*
Before, the two edges of w′ are longer than t, those of u and r are not. After:
* u: the edge to z has sum p(z) − 1 − p(z) = −1, longer. The other neighbours are children of u, later than z, so p ≥ p(z)+1 and the sum is ≥ 0. **+1**
* w′: neighbours p ≥ −R, new q ≥ R: none longer. **−2**
* r: its neighbours p ≥ R, new q = q(u) ≥ 0: none longer. **0** ∎

![Edges as dots: the unit move on a spider of 61 nodes](../../figures/exact_B_move.png)

*A real case: each dot is an edge, an exchange of numbers is an exchange of rows, and the edges on or below the slanted line are those longer than 30
([script](../../src/figs/exact_B.py), which recounts).*

All moves at one boundary will use different nodes of **one colour**, so no edge is touched twice and their effects add.

**Case 1: some colour has at least w−1 leaves in A with parent in A.** Drop e of them, with e different partners.

**Case 2: neither colour has.** *At most 7w−8 nodes of A are not plain.* Let c′ ≤ w be the number of edges from before A into A, and c″ ≤ w that of
edges from A to positions ≥ K. Every node of A has a parent, so A has R − c′ inside edges and Σ_A(deg−2) = 2(R−c′)+c′+c″−2R = c″−c′. The number of leaves in A
is ℓ ≤ 2(w−2) + c′. So Σ_{deg≥3}(deg−2) = c″−c′+ℓ ≤ c″ + 2w − 4 ≤ 3w − 4. A node that is not plain is a leaf with parent in A (≤ 2w−4), or has
its parent outside A (c′ ≤ w), or a child outside A (≤ c″ ≤ w), or degree ≥ 3 (≤ 3w−4): together at most 7w − 8.

*Each colour has at least R/2 − 2w + 2 nodes in A*: the inside edges give Σ deg ≥ R−w over one colour, and Σ(deg−2) ≤ 3w−4 over it.

*If e is odd, a unit move exists.* Let m = 14Δw − 12w = R/2 − 12w and Z₁ = [K, K+m), inside Z. At least m − 2w nodes of Z₁ have the parent in Z₁ and no child beyond
the window. They have at least (m−2w)/(Δ−1) = 14w different parents, so at least 7w of one colour; call these z. As p(z) (or q(z), if z is high) is less than m ≤ R/2−2w+2,
the node w′ is in A. Different z give different w′, and at most 7w−8 nodes of A are not plain. So some w′ is plain.

Do this unit move if e is odd, and then ⌊e/2⌋ drops of plain nodes of the same colour (if e is even, of either colour). There are at least
R/2 − 2w + 2 − (7w−8) − 1 > w plain nodes to choose from, and at most 1 + ⌊e/2⌋ ≤ w partners are used. N(t) falls by e. ∎

## 5. The boundary near the long end

Let t₀ be the largest boundary, K₀ = n−1−t₀ (the size of the last, shorter block), and suppose K₀ ≤ R. Do the following **before** §4.

*The first M nodes contain R edges no two of which share a node or are joined by an edge.* They form a tree with M nodes. Take a deepest node, its
parent y and y's parent g. For every child y_i of g that has children, take one edge from y_i to a child; then remove g and everything below it. With s ≥ 1 such y_i
at most 1 + sΔ + (Δ−s) ≤ s(2Δ−1) + 1 nodes go if g is the root, and at most 1 + sΔ + (Δ−1−s) ≤ s(2Δ−1) otherwise. The y_i are not joined to
each other, and g, the only link to what is left, is not used. Go on until g does not exist: what is left is a star (one more edge, at most Δ+1 ≤ 2Δ−1 nodes) or one node. So there are at least (M−1)/(2Δ−1) = R edges.

Take K₀ of these edges, i = 0, …, K₀−1. Permute the numbers **within each colour among the first M nodes** so that the i-th edge gets the numbers i and
n−1−(K₀−1−i). An edge is longer than t₀ exactly when its ends are i and n−1−j with i + j < K₀. The numbers with i, j < K₀ all sit on the chosen edges, no other edge
joins two of these nodes, and each chosen edge has i + j = K₀ − 1. So N(t₀) = K₀, as wanted.

*Nothing else is disturbed.* The other boundaries have K ≥ K₀ + C ≥ M + R, so their windows start at M or later. For such K the first K nodes still
hold the same numbers and the nodes outside are unchanged, so the proof of Theorem A gives 0 ≤ e(t) ≤ c(K)−1 as before; and §4 uses numbers of window nodes
only. Changes made there leave N(t₀) alone. ∎

This proves Theorem B. It is an algorithm, about linear time. **No step rests on a computation.**

## 6. Checks

`sh notes/proofs/check_exact_B/run.sh` (python3, under a minute) prints ALL PASSED.

| program | what it does | result |
|---|---|---|
| [`thm_a.py`](check_exact_B/thm_a.py) | Theorem A and Corollary 1 at every K and k: all trees to 14 nodes (5,446 trees; each node as root, depth-first and 3 random growing orders), **all** growing orders to 9 nodes; random trees to 100,000 nodes, Δ to 10; trees within 1 to 4 steps of a spine; both bounds on w and the error bound of §2 | all hold |
| [`thm_b.py`](check_exact_B/thm_b.py) | the construction of §§3–5 **with the theorem's own constants**, every count of the proof asserted, every block recounted | 52 of 52 numberings exact, to 400,000 nodes, Δ = 3, 4, 5, C from 1,512 to 22,400 |
| [`controls.py`](check_exact_B/controls.py) | dropping a hypothesis: a path in an order that is not growing (off by 2,518), largest branch first (w = 24 against the bound 18.6) | fail as they must |

The 52 runs use Case 1, Case 2 with and without the unit move, and §5 with K₀ = 1, 2, R/2 and R.
What the runs suggest beyond the proof: the largest error found in depth-first order at 100,000 nodes is 8, for Δ up to 10.

## 7. What changed against EXACT.md

* Theorem A: the edge at v_K is always longer than t, so e ≥ 0. This removes the lift and the case e = −1. "Within w of k" becomes "from k to k+w−1".
* Fact 1 there is right as printed (p pieces, at most 2w nodes each, p ≤ |J|/λ + 1); it is no longer needed. Asking only that
  **parent and children** stay in a stretch costs w nodes per stretch end and replaces "all neighbours within λ".
* The unit move is turned round (−1 in place of +1), so only A has to be poor in leaves, not the other side.
* 10⁶Δ⁶w → 56Δ²w, so the theorem now speaks about trees that fit in a computer. The last block is exact too (§5).
* Its §5 identity was checked; that a layout "cannot be repaired by moving few numbers" is a remark there, not a theorem, and nothing here uses it.

**What it does not say.** Nothing about repeated lengths inside a block: on distinct lengths Theorem A gives only about n/w. The aim C = 1 needs
the error itself to vanish, and by §1 that is an α-labelling, which some trees do not have; for such trees the two colours must mix.

## 8. Prior work

Theorems A and B were not found in what was read or searched.

| source | what it has | how read |
|---|---|---|
| Rosa 1967 | the zigzag for paths and caterpillars, error 0 | notebook's record |
| [Rosa, Širáň 1995](https://doi.org/10.1002/jgt.3190190207) | two-coloured numberings as here ("bipartite labelings"); at least 5(m+1)/7 **distinct** lengths for m edges, and some trees at most (5m+9)/6 | the notebook's record of a full reading; not reread |
| Bonnington, Širáň 1999; Brankovic, Rosa, Širáň | the same count for degree 3: 5/6, then 6/7 of the edges | quoted in Barrientos–Krop; papers unread |
| [Van Bussel 2002](https://doi.org/10.37236/1621) | numbers **level by level**, one colour up and the other down, with gaps: all lengths distinct, numbers up to 2m − diameter | introduction and Theorem 1 with proof |
| [Barrientos, Krop](https://arxiv.org/abs/1402.0196) | the same, gaps measured by an "excess" of the levels: numbers up to m + excess. The nearest relative of Theorem A | introduction, set-up, Theorem 2.2 |
| [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577) | distinct lengths with numbers up to (1+γ)n, degree up to order n/log n; random; a two-coloured version is sketched | statements and §5; the rest by word search |
| [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331) | (1−ε)n distinct lengths for every large tree | statements; the rest by word search |
| Brinkmann and others 2012 | trees with no α-labelling, counts of the shortfall | the notebook's record; host not reachable today |
| Erdős, Hell, Winkler 1989 (bandwidth, bandsize) | the **fewest** distinct lengths | search summary only |

They all count distinct lengths; none in what was read counts edges per interval of lengths or uses the cut of a growing order. Web searches with "cutwidth",
"bandwidth", "depth-first" and "k-th shortest" found nothing nearer. Theorem A is short, so someone may well have noted it in passing.
The method in one line: Rosa's zigzag along any growing order, with the cut as the error; then local exchanges.
