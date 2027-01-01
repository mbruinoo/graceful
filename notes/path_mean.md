# On average the path gives the fewest different lengths (1 January 2027 UTC)

*Clean version, **Proved**: [reader B](proofs/path_mean_B.md). This is the first version, kept for its evidence and dead ends; its credit line is too narrow ([referee A](../tools/meet/referee/path_mean_A.md)).*

**Result (complete argument below, for every n ≥ 4; not refereed).** Put the numbers 0, …, n−1 on the nodes of a tree at random, each once, and count the different edge lengths. **The average is smallest on the path and on no other tree, and largest on the star and on no other tree.** More: every [tree shift](../GLOSSARY.md#tree-shift) (every step away from the path) strictly raises it.

This is the average of the stronger statement in [README §59](../README.md). It does not say that any tree has a graceful labelling; what is still missing is stated in "All lengths together".

![one step of the argument on a real pair of trees with 9 nodes, and the chance of missing each length on 12 nodes](../figures/path_mean.png)

| what | status |
|---|---|
| **A.** Every shift strictly raises the average number of different lengths, n ≥ 4 | argument for all n, unrefereed; agrees with the exact count for all trees of 4 to 13 nodes |
| **B.** One length d at a time: no shift raises the chance that d is missed, for d = 1 and for every d ≥ n/3 | argument for all n, unrefereed; d ≥ n/2 is close to **Classical** (below) |
| **B for every d** | **Observation**, all shifts on 4 to 13 nodes; open for 2 ≤ d < n/3 |
| **C.** Both of the two longest lengths occur: fewest numberings on the path, and only there, n ≥ 4 | argument for all n, unrefereed; formula checked by brute force to 7 |
| **D.** All of the j longest lengths occur: fewest numberings on the path, for every j | **Observation**, all trees of 7 to 11 nodes; **Fails** at 6 (j = 4). j = n−1 is §59 |
| "At least k different lengths" at 20, 30, 50 nodes, seven trees near the path and far from it | the path is lowest at every k reached (sampling) |

**Method and credit.** The shift and the order of trees it gives are Csikvári's. For d ≥ n/2 the pairs of numbers at distance d form a matching, and the identity used is the one of [Wu, Yan and Zhang 2014](https://arxiv.org/abs/1411.7458) (read: introduction and the first part of section 3), who proved for a bare leg that bending it lowers the number of k-edge matchings in the complement, and that the path is highest. New here as far as this search went: all shifts, the lengths d = 1 and n/3 ≤ d < n/2, the loss estimate for the rest, and the average itself.

---

## The argument

### Setting

T has nodes x, y joined by a path Q whose inner nodes carry nothing else. Besides Q, x carries a bundle of branches with first nodes U, and y a bundle with first nodes V, both non-empty. The shift moves the V-bundle to x and gives T′. There are four trees on the same nodes: the two with one bundle on each of x and y are copies of T; the two with both bundles on one node are copies of T′. All four share the edges inside the bundles and on Q.

Fix d. Call the n places 0, …, n−1, and join two places when they differ by d. This gives d *strands* (paths of places; lengths as equal as possible: every strand has ⌊n/d⌋ or ⌈n/d⌉ places). A tree *misses* d when no edge has its ends side by side on a strand.

For a numbering let a_x = 1 if some node of U is beside x on its strand, else 0; likewise a_y; and b_x, b_y for V. Count a numbering only if all shared edges miss d ("the rest is fine"). Adding the two copies of T and subtracting the two copies of T′, each numbering contributes

(1−a_x)(1−b_y) + (1−a_y)(1−b_x) − (1−a_x)(1−b_x) − (1−a_y)(1−b_y) = **f = −(a_x − a_y)(b_x − b_y)**.

So **2·(number of numberings where T misses d − number where T′ does) = sum of f.** f is +1, 0 or −1. It is −1 ("minus") only if one of x, y has a U-node on one side and a V-node on the other, and the other has neither. Call the first one the *full* node. A numbering is "plus" if f = +1, for example one of x, y has a U-node beside it and no V-node, the other a V-node and no U-node.

**d ≥ n/2.** Strands have at most 2 places, so nobody has two neighbours and there is no minus. Exact value of the difference in chance, with m = n−d strands of 2 places:

> (1) Δ_d = [4m(m−1) / (n(n−1)(n−2)(n−3))] · Σ over u in U, v in V of A(F_uv, m−2),

where F_uv is T without x, y, u, v, and A(F, k) is the chance that a random placement of F on its n−4 places misses a fixed matching of k edges. Every term is ≥ 0.

### Reversing a stretch

**x and y on the same strand.** Reverse what stands strictly between them. Only two side-by-side pairs change, one at x and one at y, so the rest stays fine. If x is full and y has neither, x hands one of its two to y: minus becomes plus.

**x and y on different strands.** Let x be full. Take a side X of x (the places from x outwards to the end of its strand) and a non-empty side Y of y. Write the nodes of X outwards and then those of Y inwards, in one row, and put them back in reversed order. All new side-by-side pairs are old ones except one: the two end nodes of X and Y, now together. Call (X, Y) *blocked* if these two end nodes are joined by an edge of T. If not blocked, the rest stays fine, x has received y's neighbour from Y and y has received a U- or V-node from x: minus becomes plus. Doing it twice gives back the start.

**Edges of Q.** They touch x and y too. If the new numbering puts the Q-neighbour of x beside x (or the same for y), exchange the nodes x and y as well. In detail, look at the two places of x and y without saying which is which. Before the step the full place has no Q-neighbour beside it, and the other place has a set S of non-bundle nodes beside it. Let x′, y′ be the Q-neighbours of x, y. The ways of naming the two places so that Q misses d number 2 if S contains neither, 1 if it contains exactly one of two different nodes x′, y′, and 0 if it contains both or x′ = y′. After the step S is spread over the two places (a node of S each, or S keeps its one node); the number of good namings is again 2, then 1, then at least 0. So it never drops, and it is enough to count un-named numberings with these weights. (If x and y are joined by an edge, x′ = y and y′ = x; they are never side by side in a minus, since the full place has a bundle node on both sides, and no step puts them side by side.)

**Counting, different strands.** Let v be the number of unblocked pairs (X, Y).
* *y inside its strand:* 4 pairs. The plus numberings reached have x and y both inside, one node from S beside each, and each is reached from at most 2 minus ones (give the V-node back, or the U-node back). So these plus numberings number at least half the sum of v, and plus − minus ≥ sum of (v/2 − 1).
* *y at an end of its strand:* 2 pairs. Each plus is reached at most once. So plus − minus ≥ sum of (v − 1).

The blocked pairs are edges of a forest between {e₁, e₂} (the two ends of the strand of x) and {f₁, f₂} or {f} (ends of the strand of y). Four would close a cycle, so v ≥ 1 in the first case. **A loss is possible only if three of the four pairs, or in the second case both pairs, are edges of T.** On the same strand there is no loss (each plus is reached once).

**Strands of at most 3 places: no loss.** A full node is then the middle of 3, and e₁, e₂ are its U-node u and V-node v. Three blocked pairs, or two in the second case, would join u to v by edges of T without x and y. But u and v lie in different bundles. So Δ_d ≥ 0 for d ≥ n/3, and for d = 1 (one strand). This completes the argument for B.

### The losses are small: the argument for A

Let N = n−4, and 2 ≤ d < n/3 (so n ≥ 7, N ≥ 3). Strands have at least 3 places. Fix u and v. Count numberings by where x, y, u, v stand; each such quadruple of places has chance 1/(n(n−1)(n−2)(n−3)), and the other N nodes are then in random order.

*Chance of three edges (y inside), at most 1/N.*
* Neither u nor v is at an end: e₁, e₂, f₁, f₂ are four random nodes of the remaining forest on N nodes. The strand of x has at least 5 places, that of y at least 4, so n ≥ 9 and N ≥ 5. Three of the four pairs being edges means a path of 4 nodes in one of 4 patterns. A tree on N nodes has at most (N−2)²/4 paths of 4 nodes (their end nodes have different colours in the two-colouring and are not joined: at most N²/4 − (N−1)), and a forest no more. So the chance is at most 8·(N−2)²/4 ÷ (N(N−1)(N−2)(N−3)) = 2(N−2)/(N(N−1)(N−3)) ≤ 1/N, as N² − 6N + 7 ≥ 0 for N ≥ 5.
* One of them, say u, is at an end: e₁ = u. Let n_i be the number of remaining nodes at distance i from u. The good triples (e₂, f₁, f₂) number 2(n₃ + n₂(n₁−1)) if n₁ ≥ 1, else 0. With n₁ = 1 this is at most 2(N−2); with n₁ ≥ 2 at most 2(n₂+n₃)(n₁−1) ≤ (N−1)²/2. Both are at most (N−1)(N−2) for N ≥ 3, so the chance is at most 1/N.
* Both at ends: impossible, as above.

*Chance of two edges (y at an end), at most 1/N.* Random e₁, e₂: the pairs of nodes with a common neighbour number at most (N−1)(N−2)/2, so the chance is at most (N−1)(N−2)/(N(N−1)(N−2)) = 1/N. If e₁ = u: f beside u in the tree and e₂ beside f; e₂ determines f, so at most (N−1)/(N(N−1)) = 1/N.

*Places.* The full node has n−2d places (all but the two ends of each strand). The other has at most n−2d inner places, where the loss is at most 1/2, and at most 2d end places, where it is at most 1. There are 2 choices of which of x, y is full, 2 of the order of u, v, and a factor ½ from "2·(…) = sum of f". So for each pair (u, v)

> (2) n(n−1)(n−2)(n−3) · (loss at d) ≤ 2(n−2d)·(½(n−2d) + 2d)/N = **(n² − 4d²)/N**.

There are at most (n−1)/3 − 1 = N/3 lengths d with 2 ≤ d < n/3, so all losses together are **below n²/3**.

*Gain.* In (1), the expected number of edges of F_uv that fall on a fixed matching of k edges is at most (N−1)·2k/(N(N−1)) = 2k/N, so A(F_uv, k) ≥ 1 − 2k/N ≥ 0 for k ≤ N/2. With M = ⌊n/2⌋ and the sums of m(m−1) and m(m−1)(m−2), all gains together are, for n ≥ 5, at least

> (3) Σ_{m=2..M} 4m(m−1)(1 − 2(m−2)/N) = (M+1)M(M−1)·(4/3 − 2(M−2)/N) ≥ **M(M²−1)/3**.

*Comparison.* M(M²−1) > n² for n = 10 (120 > 100) and for all n ≥ 12 (210 > 169 at M = 6, and M³ − M > (2M+1)² for M ≥ 6). For 7, 8, 9, 11 use (2) and (3) before rounding:

| n | losses at most | gains at least |
|---|---|---|
| 7 | 11 | 16 |
| 8 | 12 | 20 |
| 9 | 13 | 32 |
| 11 | 27.2 | 57.1 |

For n = 4, 5, 6 there is no d with 2 ≤ d < n/3, and the term m = 2 of (1) is positive. So for every n ≥ 4 the sum over d of the chance of missing d strictly falls along the shift. The average number of different lengths is n−1 minus this sum, so it strictly rises. This completes the argument for A.

### From shifts to all trees

If a tree is not the path, it has a leaf whose bare leg ends at a node x with at least three neighbours. Split the other branches at x into two non-empty bundles and move one to the leaf: this undoes a shift and there is one leaf less. Repeat until the path. If a tree is not the star, it has two joined nodes that are not leaves, and shifting along that edge adds a leaf. So path and star are the only lowest and highest trees. ∎ (That path and star are the ends of this order is Csikvári's.)

**No computation is used in A or B.** The programs below only check them.

---

## All lengths together: what is missing

Write L_j(T) for the number of numberings in which **all of the j longest lengths** n−1, …, n−j occur.

> **Missing inequality (Conjecture).** L_j(T) ≥ L_j(path) for every j and every tree with n ≥ 7 nodes.

j = n−1 is §59. It holds for all trees of 7 to 11 nodes. It fits the way graceful labellings are built here, longest first.

**j = 2 (argument, all n ≥ 4, unrefereed).** Length n−1 needs 0 and n−1 joined; length n−2 then needs 0 joined to n−2, or 1 to n−1. Hence L₂ = 2(n−3)!·Σ deg(deg−1) − 2(n−4)!·p, with p the number of paths of 4 nodes. Put S = Σ(deg−1)(deg−2); then Σ deg(deg−1) = S + 2(n−2). The path has S = 0, p = n−3, so the claim is p < (n−3)(1+S) for every other tree. Let k+1 ≥ 3 be the largest degree; S ≥ k(k−1). Hang the tree from a node that is not a leaf: p is the sum over edges of (degree of the upper end − 1)(number of children of the lower end) ≤ k(n−1−degree of the top) ≤ k(n−3), and k < 1 + k(k−1). ∎

**What does not work (all trees, 7 to 11 nodes).**
* *Every set of lengths.* "All lengths of S occur" is **not** lowest on the path for every S. At 10 nodes it **Fails** for 22 of 512 sets; the smallest kind is {1, n−1} (47 of 105 trees are below the path). At 11 nodes only 4 of 1024 sets fail: {1, 10}, {2, 10}, {1, 2, 10}, {1, 2, 4, 10}. So no argument that treats all sets of lengths alike can give §59.
* *Misses every length of S.* Not highest on the path for 91 of 512 sets at 10 nodes, so B does not extend from one length to all sets either.
* *Shortest first.* "All of 1, …, j occur" **Fails** at 8, 9, 10 (at most 4 trees, j at least n−3) and holds at 7 and 11.
* *One length at a time, longest first.* The ratio L_(j+1)/L_j is below the path's for most trees when j is near n−1. An induction on j must carry the lead built up early.
* *Along shifts.* L_(n−1) is known to fall along some shifts from 8 nodes on ([note](shift_order.md)), while the average never does. So a proof of D must use the path itself, not only the shift.

**Why B may hold for every d.** The step above loses only on numberings in which four strand ends form a path in T. Summed over all d this is a 1/n effect; for one d and a tree with nodes of very high degree, both sides are tiny and the estimate does not decide. Strands of 4 places (n/4 ≤ d < n/3) are the first open case.

**Spiders (point 4 of the brief): not attempted**, since point 2 was reached.

---

## Aim high first

Flat-histogram sampling (`high.cpp`), compared with the path: end leaf moved one in; a leaf at the middle; two leaves at each end; legs 1, 1, 2, rest; three equal legs; a third of the nodes as leaves at each end; three forks round one node.

| nodes | reached k = | log₁₀ of the chance, path, at that k | closest tree there, times the path | third of the nodes as leaves at each end, times the path |
|---|---|---|---|---|
| 20 | 18 of 19 | −7.6 | 1.27 (end leaf moved one in) | 75 |
| 30 | 27 of 29 | −11.0 | 1.16 (same, ± 10 %) | 5,800 |
| 50 | 43 of 49 | −13.0 | 1.09 (same, ± 4 %) | 109,000 |

No tree fell below the path by more than three errors at any k. At 20 and 30 nodes the lead grows with k for every tree; at 50 nodes the leads of the nearest trees are only a few errors. The top one, two and six values of k were not reached, and for small k the differences are smaller than the errors; A covers the average there.

Checked against the exact counts at 11 nodes (path: 648 graceful labellings in 11!, log₁₀ = −4.79, as sampled).

## Words

| handle | plain meaning | example |
|---|---|---|
| strand | the places s, s+d, s+2d, … | n = 9, d = 2: 0 2 4 6 8 and 1 3 5 7 |
| bundle | the branches moved by the shift, or those already at the other end | blue and orange in the picture |
| full | has a blue first node on one side and an orange one on the other, on its strand | x in the left picture |
| blocked | the two strand ends that would come together are joined in the tree | |

## Guess written before running, and how it went

1. The order does not break near the top at 20, 30, 50: right as far as reached.
2. B for d ≥ n/3 and d = 1: right. Other d "perhaps not at tiny n": it holds at every n from 4 (**better than guessed**).
3. A from about 10 to 20 nodes on: it holds from 4, and the argument covers all of it (**better than guessed**).
4. Not every set S, perhaps the j longest: right.

## Literature (search summaries unless marked; not found is not absent)

* [Wu, Yan, Zhang, arXiv:1411.7458](https://arxiv.org/abs/1411.7458): **read in part** (see above).
* [Reid 1976](https://doi.org/10.1016/0012-365X(76)90082-0) asked which tree has the most cycles in its complement and conjectured the path for large n; said to be proved in 1988 ("The maximum number of cycles in the complement of a tree", Discrete Math. 69). **Not read.** Case d = 1 of B is the same question for Hamiltonian paths, so it may be in or near these papers; to be looked up before any claim about d = 1.
* [Ding, arXiv:2405.09027](https://arxiv.org/abs/2405.09027): the same order of trees for a Tutte polynomial. **Abstract.** Csikvári I and II: **not read**.
* [Letzter, Pokrovskiy, Williams, arXiv:2511.11331](https://arxiv.org/abs/2511.11331): the largest number of different lengths, not the average. Search summary.
* Nothing found on the average number of different lengths of a given tree, or on random placements of a tree missing a fixed set of pairs.

## Programs (new, in [`src/shiftorder/path_mean`](../src/shiftorder/path_mean))

`onelength.py avoid 13` (A and B for every shift; `avoid.cpp`, exact) · `gainloss.py 200` (the two sides (2) and (3) before rounding) · `bijection.py n` (every step of the reversal on real trees: n = 5, 6, 7 all shifts and lengths, n = 8 every sixth shift) · `../spread.py sets n` (sets of lengths and L_j; `sets.cpp`) · `top2.py 14` (L₂) · `hightrees.py n | high 60 7 c` (sampling). Figure: `src/figs/path_mean.py`.
