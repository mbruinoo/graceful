# Exactly C edges in every block, C of order ln n (31 Dec 2026)

**Theorem B.** Every tree on n nodes with at most Δ edges at a node has a one-to-one numbering by 0..n−1 with **exactly** C edges in every block
of C lengths, for every C ≥ 10⁶Δ⁶·w, where w ≤ (Δ−1)log₂n + Δ. One proviso: if the leftover at the long end is shorter than C/2 it is counted
together with the block below it (that one block then has between C and 3C/2 lengths, and exactly as many edges).

**Theorem A (the start of the proof, of use by itself).** There is an explicit numbering in which **every** interval of lengths, long or short,
holds its own length in edges up to ±w. No randomness, no conditions, three lines of proof.

**Status:** arguments written here, **unrefereed**. Constant C for all bounded-degree trees is **not** reached here (it is for trees where w is bounded,
§4). The route differs from the brief's: a reserve of leaves cannot act as a counterweight to a random layout (§5), so the layout is depth-first.

![14 nodes: the depth-first numbering, then one trade of two numbers](../../figures/blurred_exact.png)

*Top: the depth-first numbering of a tree of 14 nodes, blocks of 3 hold 3, 2, 4, 3, 1. Bottom: two nodes of one colour trade the numbers 2 and 3
and every block is exact ([script](../figs/blurred_exact.py)).*

## Words

| word | plain meaning | example |
|---|---|---|
| colour | 0 or 1, every edge joins different colours | |
| depth-first order, position | the order in which a walk from the root first meets the nodes; visit the biggest branch last | root at position 0 |
| cut at K, c(K) | number of edges from the first K nodes to the rest | a path: 1 |
| w | the largest c(K) in the order used | path 1; in general ≤ (Δ−1)log₂n + Δ |
| N(t), e(t) | number of edges longer than t; its error N(t) − (n−1−t) | graceful: e = 0 |
| boundary | a length t = jC where blocks meet | C = 3: t = 3, 6, 9 |
| local node | all its neighbours are within λ positions of it | |

## 1. The layout and Theorem A

Root the tree; take a depth-first order v₀, v₁, … that visits at each node the child with the largest subtree last. Let P(i), Q(i) be the numbers
of nodes of colour 0 and of colour 1 among v₀..v_{i−1}, so P(i)+Q(i) = i. **Number** a node v_i of colour 0 by P(i), one of colour 1 by n−1−Q(i).
So colour 0 is counted up from 0 and colour 1 down from n−1; this is one-to-one onto 0..n−1, and every edge joins a low node to a high one.

The edge between a low node at position i and a high node at k has length **n−1−P(i)−Q(k)**. As P, Q only grow: if i, k lie in [α, β] then
α ≤ P(i)+Q(k) ≤ β. (F)

**The cut is small.** An edge leaving the first K nodes goes from a node u on the path from the root to v_{K−1} to a child not yet visited.
If the path goes from u into a child that is not the last (largest) one, that child's subtree is at most half of u's: this happens at most log₂n
times, with at most Δ−1 unvisited siblings. If it goes into the last child, none is unvisited. The end node adds at most Δ (at most Δ−1 unless it is
the root). So c(K) ≤ (Δ−1)log₂n + Δ.

**Counting.** Take 1 ≤ K ≤ n−1 and t = n−1−K. The first K nodes form a subtree with K−1 edges; for each, P(i)+Q(k) ≤ (P(K)−1)+(Q(K)−1) = K−2, so it is
longer than t. An edge with both ends outside has P(i)+Q(k) ≥ P(K)+Q(K) = K, so length ≤ t. Only the c(K) edges of the cut are undecided:

  K−1 ≤ N(t) ≤ K−1+c(K),  that is  **e(t) ∈ [−1, w−1]**.

With e(n−1) = 0, the number of edges with length in (a, b] is N(a)−N(b) = (b−a) + e(a) − e(b), and |e(a)−e(b)| ≤ w. ∎

## 2. Theorem B: setting

Let C ≥ 10⁶Δ⁶w, boundaries t = jC with t ≤ n−1−C/2 (j ≥ 1). All blocks are exact iff e(t) = 0 at every boundary. (If n−1 < 3C/2 there is nothing
to do.) From here let w be at least Δ (raise it if need be) and at least every cut, and let Δ ≥ 2. Put λ = 1000Δ³w, R = 25Δ²λ, b = 2Δ(R+λ)+λ, W = 60Δ³λ; then b+λ ≤ W ≤ C/8. Fix a boundary t and let K = n−1−t; then C/2 ≤ K ≤ n−1−C.
We change numbers only by permuting them **within one colour** among local nodes at positions K−W..K+W.

**Fact 1.** An interval J of positions has at most 2w(|J|/λ+1) non-local nodes (cut J into pieces of length ≤ λ; a non-local node has an edge that
leaves its piece, so crosses an end of the piece).
**Fact 2.** If |J| ≥ 4w then J has at least |J|/(2Δ) nodes of each colour: at least |J|−w−1 edges lie inside J, and a node has at most Δ of them.
**Fact 3 (boundaries do not disturb each other).** Such a change alters only edges whose ends are at positions within [K−2W, K+2W], and the new
numbers are old numbers of window positions; so by (F) each altered length is within t ± 2W ⊂ t ± C/4, before and after. So N(t′) is unchanged at
every other boundary. Changes made for different boundaries use different nodes, never adjacent.

So it is enough to change N(t) by −e(t), where e(t) ∈ [−1, w−1].

## 3. Three moves

Let A = [K−R, K−2λ], B = [K+2λ, K+R] and the partner regions P⁺ = [K+b, K+b+λ], P⁻ = [K−b−λ, K−b] (positions). All nodes named below are local.
"High" means colour 1; each statement also holds for colour 0 with the two colours exchanged.

**Drop.** v ∈ A, u ∈ P⁺ of one colour. Swapping their numbers changes N(t) by **−deg v**.
*Proof* (high). Put a = K − position of v. Before: v's neighbours are within the first K nodes, so all v's edges are longer than t; u's edges have both
ends outside, so are not. After: v has u's number; an edge to a neighbour at i has length ≤ t iff P(i)+Q(k_u) ≥ K, i.e. Q(k_u)−Q(K) ≥ P(K)−P(i):
the left side is ≥ b/(2Δ) > R+λ, the right ≤ a+λ. u has v's number; it stays ≤ t iff P(i)−P(K) ≥ Q(K)−Q(k_v) for its neighbours i: left ≥ (b−λ)/(2Δ) ≥ R,
right ≤ a. ∎

**Lift.** u ∈ B, v ∈ P⁻ of one colour. Swapping changes N(t) by **+deg u**.
*Proof* (high). Put a′ = position of u − K. Before: u's edges are ≤ t, v's are > t. After: u has v's number; longer than t iff P(i)−P(K) < Q(K)−Q(k_v):
left ≤ a′+λ ≤ R+λ, right ≥ b/(2Δ) > R+λ. v has u's number; it stays > t iff Q(k_u)−Q(K) < P(K)−P(i): left ≤ a′ ≤ R, right ≥ (b−λ)/(2Δ) > R. ∎

**Unit move.** v high with two neighbours, numbered x₁ < x₂, at position K−a with 6Δλ ≤ a ≤ 10Δλ. Let y′ = x₁+t+1 and w′ the node numbered y′;
let r be a high node in P⁻. If w′ is high and local, the cycle *v takes y′, w′ takes r's number, r takes v's number* changes N(t) by **deg w′ − 1**.
*Proof.* y′ = n−1−Q(k′) means Q(k′) = K−1−x₁, and x₁ = P(i₁) with i₁ within λ of v. So Q(k′)−Q(K) = P(K)−P(i₁)−1 lies between (a−λ)/(2Δ)−1 and a+λ.
Hence such a high node exists (Fact 2) and by Fact 2 again its position k′ has 2λ ≤ k′−K ≤ 2Δ(a+λ) ≤ R: w′ ∈ B.
v: before, both edges > t; after, the edge to x₁ has length t+1 and the edge to x₂ is shorter: change −1.
w′: before, all edges ≤ t; it takes r's number, and by the computation for the lift (u = w′, v = r) all become > t: change +deg w′.
r: before, all edges > t; it takes v's number; a neighbour at i has P(i) ≤ P(k_v), so P(i)+Q(k_v) ≤ k_v < K: still > t: change 0. ∎

The moves used for one boundary are on disjoint nodes of **one colour**, so no edge is touched twice and their changes add.

**Proof of Theorem B.** Let e = e(t). P⁺ and P⁻ each hold at least λ/(2Δ) − 4w ≥ 400Δ²w local nodes of each colour.

* **Case 1a: A has ≥ 2w local leaves of one colour.** If e ≥ 0, drop e of them. If e = −1, lift one node of that colour in B (degree d ≤ Δ) and
  drop d−1 leaves (w ≥ Δ).
* **Case 1b: B has ≥ 2w local leaves of one colour.** If e = −1, lift one. If e ≥ 0, drop nodes of that colour in A until their degrees add to
  D ≥ e (so D ≤ e+Δ−1), and lift D−e of the leaves.
* **Case 2: neither.** Then A and B each have < 4w local leaves. By Fact 1 each has ≤ 52Δ²w non-local nodes, so ≤ 53Δ²w leaves in all. Since
  Σ_J(deg−2) = 2·(edges inside J) + (edges leaving J) − 2|J| ≤ 2w, there are at most (leaves + 2w) nodes of degree ≥ 3. So all but at most
  **160Δ²w** nodes of A, and of B, are local with degree 2.
  *A unit move exists:* among positions K−10Δλ..K−6Δλ (inside A) there are at least 2λ high nodes, at least λ of them local of degree 2. A low node is
  the lower neighbour x₁ of at most Δ of them, so they give at least λ/Δ = 1000Δ²w different x₁, hence different y′ and different w′ in B. So one w′
  is local of degree 2: the move changes N(t) by **+1**.
  Now: e = −1: the unit move. e ≥ 0 even: e/2 drops of degree-2 nodes. e odd: the unit move and (e+1)/2 such drops.

There is always room for disjoint choices (at most w moves, hundreds of w candidates). So e(t) becomes 0 at every boundary. ∎

The proof is an algorithm, linear time plus sorting. **Nothing in it rests on a computation.**

## 4. What else it gives

The proof used of the order only that it is depth-first and that every cut is ≤ w. So **C = 10⁶Δ⁶w is a constant for any family with bounded cut**:
paths, caterpillars, spiders with a bounded number of legs, and, rooting at an end of the spine and visiting the spine child last, all trees with at most Δ edges per node and every node
within k steps of a spine (w ≤ (Δ−1)(k+1)+1): lobsters and k-distant trees of bounded degree have exact blocks of a constant length.
Theorem A also replaces [`WRITEUP.md`](WRITEUP.md): C = O(Δ ln n/ε) gives (1±ε)C edges per block, explicitly. It does **not** replace
[`CONSTANT.md`](CONSTANT.md), whose C does not depend on n at all (but is not exact).

## 5. Why the brief's sketch does not go through: exact blocks force mirrored edges

Put m = (n−1)/2. For every edge (x_u+x_v−2m)² + (x_u−x_v)² = 2(x_u−m)² + 2(x_v−m)², so

  Σ_edges (x_u+x_v−(n−1))² = 2 Σ_nodes deg(v)(x_v−m)² − Σ_edges length².

For a **path** with exact blocks of C the last sum is Σk² up to 2Cn², and the first term on the right is at most n(n²−1)/3. Hence

  Σ_edges (x_u+x_v−(n−1))² ≤ (2C+1)·n².

So almost every edge joins x to nearly n−1−x (within order √(Cn)). A layout that puts a fixed share of edges between random places, as the random
chunk orders of CONSTANT do (share about q/s), has this sum of order n³: it cannot be repaired into exactness by moving few numbers. A reserve of leaves
with prescribed long-range lengths cannot help for a path (there is none), and in general it needs nodes of high degree far from the middle, since the
identity leaves no other slack. The depth-first layout is mirrored by construction. (For graceful paths, C = 1, the same identity gives
Σ(x_u+x_v−n+1)² = n(n−1)/2 − 2(x_a−m)² − 2(x_b−m)², a and b the ends.)

## 6. Checks

* [`exact.py`](exact.py): the layout of §1, then at each boundary a greedy search for same-colour swaps and 3-cycles that reduce |e(t)| without
  touching other boundaries (**not** the choices of §3, and C far below the theorem's). Recounted from the definition. Every boundary exact:

| n | trees | C | largest error before repair |
|---|---|---|---|
| 20,000 | random (≤3, ≤4 edges per node), complete binary, path, comb, paths joined as a binary tree | 200 | 0 to 5 |
| 20,000 | ≤4 random, binary, comb, joined paths | 60 | 1 to 6 |
| 200,000 | ≤4 random, binary, joined paths | 200 | 4 to 8 |

  At C = 20 the greedy search fails on several shapes (hundreds of boundaries for random and binary).
* [`moves.py`](moves.py): the drop, lift and unit move exactly as in §3 but with λ = 30 or 60, each recounted from the edges: n = 100,000–200,000,
  random, binary, comb, joined paths, path: **0 wrong** among more than 30,000 moves (the unit move never applies in the binary tree, which is Case 1).
* The constants of §2 are far beyond any tree that fits in a computer; the theorem itself rests on reading.

```sh
cd src/blurred && python3 exact.py 20000 random4 200 && python3 moves.py 200000 random3 60 3000
```

## 7. Where to attack (for the referee)

Fact 3 (the new numbers); the strictness of the inequalities in the three moves; existence of w′ with the right colour; Case 2's count; whether
moves of one boundary can share an edge (one colour only); the last block proviso (the boundary nearest the long end is dropped if within C/2).

## 8. Prior work

The bipartite ("α-like") idea is old; [Rosa and Širáň's α-size](https://dmtcs.episciences.org/569/pdf) (search snippet only, not read) asks how many
**distinct** lengths such a numbering can have, a different measure (Theorem A gives only n/w). One web search for a depth-first numbering with
interval counts found nothing; our notes have nothing. So Theorems A and B are "not found", after a thin search: Theorem A is simple enough that it
may well be folklore. See also [`WRITEUP.md`](WRITEUP.md) §9.
