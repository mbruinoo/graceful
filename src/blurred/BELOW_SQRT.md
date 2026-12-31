# Below √n (brief notes/briefs/2026-12-31_below_sqrt.md)

**Result, stated plainly.** The exponent for **every** tree is **not** improved: it stays ½. One family where the
general method is stuck at √n now has **error independent of n**, and the reason is a new trick that may carry further.

**Theorem (unrefereed; 31 Dec 2026).** Take a root, any number of *hubs* joined to it, and at each hub any number
(at least one) of *pieces*, each a tree of exactly g ≥ 2 nodes, of any shape, joined to the hub by one edge. The tree
can be numbered 0..n−1 with **|e(t)| ≤ g + 8** for all t: the k-th shortest edge has length within g + 8 of k.
No condition on the degrees or on the number of hubs. With g = 2 (hubs with legs of 2 nodes) the error is at most 10
at every size.

**Expected, written before any program was run:** that naive recursion on the cut nodes fails, and that this family
has error about 2g. The second held (the bound came out g + 8). The reason given for the first was **wrong**: see
"Where recursion stands".

![](../../figures/below_sqrt.png)

## The numbering

n = 1 + σ + kg (σ hubs, k pieces). Order the hubs 0..σ−1 and list the pieces hub by hub, i = 0..k−1; j(i) is the hub
of piece i. **Hub j gets number σ−1−j** (backwards), the root gets n−1. The pieces use σ..n−2, filled from both ends:
each piece puts one of its two colours on the next free numbers from the bottom and the other on the next free numbers
from the top. Before piece i, let P be the count of numbers used at the bottom and Q at the top (P + Q = ig), and let
ℓ be the number of earlier pieces whose joining node (*root* of the piece) went to the bottom.

**Rule:** piece i's root goes to the bottom if ℓ < T = (P + j(i))/g, else to the top.

## Proof

Put N = n−1−σ = kg and L(t) = number of edges of length at most t; e(t) = t − L(t).

**Root–hub edges** have lengths (n−1) − (σ−1−j) = N+1+j: exactly N+1, …, N+σ.

**Inside piece i** the two colours are at the bottom (from σ+P) and top (down from n−2−Q), so every length lies in
[N+1−(i+1)g, N−1−ig]. Each block of g lengths holds the g−1 edges of one piece. So for t ≤ N these edges number
t(g−1)/g ± g.

**The balance.** D = ℓ − T stays in [−1, 1]. Between pieces, P grows by the size of the colour put at the bottom,
between 1 and g−1, and j by 0 or 1 (every hub has a piece), so T grows by at most 1 and never falls. If D < 0 the
root goes to the bottom and D changes by 1 − ΔT ∈ [0, 1); if D ≥ 0 it goes to the top and D changes by −ΔT ∈ [−1, 0].
Put U = i − T = (Q − j)/g. The number of earlier pieces with root at the top is i − ℓ = U ± 1, and U never falls
(Q grows by at least 1, j by at most 1).

**Hub–piece edges.** A bottom root has number in σ+P+[0, g) and its hub σ−1−j: **length in gT + [1, g]**. A top root
has number in n−2−Q−[0, g): **length in N − gU + [1−g, 0]**. The shift j of the hub goes into T and U, which is what
the rule balances. Let T*, U* be the values after the last piece and Λ = gT* = N − gU* (= P_end + σ − 1).
Bottom edges of length ≤ t: those with T up to about t/g, so min(t, Λ)/g ± 3. Top edges of length ≤ t: those with U
from about (N−t)/g on, so (U* − (N−t)/g)⁺ ± 4 = (t−Λ)⁺/g ± 4. **Together: t/g ± 7.**

**Total.** For 0 ≤ t ≤ N: |L(t) − t| ≤ g + 7. For t > N all pieces' internal edges count (N − k), the root–hub edges
add t − N, and the hub–piece edges are at most k and at least k − 8. So |e(t)| ≤ g + 8 everywhere. ∎

**Why this beats the general method.** There the hubs' numbers shift the lengths of their edges, and the shift is
simply paid: error up to the number of hubs, which forces √n. Here the hubs are numbered against the order of filling,
so the shift of a bottom edge and of a top edge can both be absorbed by choosing which end each root goes to.

**Checks** (`python3 below.py`, output in `below.out`): about 2,000 random trees (equal, random, very unequal and
two-kind hub degrees; pieces of 2, 3, 5, 12, 50 nodes): one-to-one, root–hub lengths exact, |e| ≤ g + 8. Largest seen:
1, 1, 1, 5, 18. On 1000 hubs with 1000 legs of 2 (n = 2,001,001) the error is 1; √n = 1414.

## Where recursion stands (no theorem, and one wrong idea corrected)

- I expected hubs with many pieces to have to sit at the two ends of the line, which would force the tree of hubs to be
  numbered with one colour low and one high, and so cost linear error ([BOUNDED_ERROR.md](BOUNDED_ERROR.md)).
  **A search refutes this.** On a tree whose hubs form a spider with 10 legs of 2 hubs, each hub with legs of 2
  (`ANY=1 HUBS=1 ./flat 4021 hubspider 100 1`), a numbering with error 2 has the hubs spread over the whole line, in
  pairs at ½ ± a/20, each hub's two kinds of leg nodes in two tight stretches of numbers. So there is no proven
  obstruction, and that pattern (each hub with its pieces as one two-stretch unit) is the lead for n^(1/3).
- What is proven about the general method: with pieces of at most h nodes, the piece edges cost about h and the
  n/h cut nodes and their edges cost about n/h (EVERY_TREE.md). This note removes the second cost only when the cut
  nodes hang from one root and the pieces all have the same size.
- Not done: pieces of unequal sizes (the rule needs the number of pieces started to grow evenly along the filling,
  which fails when one hub's pieces are all small and another's all large); hub trees other than a star.

**Coarse exponents** of the general numbering (`every.out`, n = 10³..10⁶): largest error about 3√n on paths, 2–2.6√n on
random trees, 1·√n on a path of spiders, 0.5√n on a star of stars. The new numbering on the family above: ≤ 1.

Next to the literature: trees with all nodes of a level of equal degree are graceful (symmetrical trees, Bermond and
Sotteau 1976), and many families of small diameter are settled; here the hub degrees are arbitrary and the statement
is approximate. No search for this exact family was made.

## Words

| word | plain meaning | example in the figure |
|---|---|---|
| hub | a node under the root that carries pieces | the three coloured squares |
| piece | one branch at a hub | a leg of 2 nodes |
| error e(t) | edges longer than t, minus how many there should be | 1 in the figure |
| filling | giving numbers from both ends inwards, piece by piece | 3, 4 and 26, 25 first |
