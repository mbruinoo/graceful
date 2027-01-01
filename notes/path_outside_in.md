# A likely reason why the path may have the fewest: its arcs are held to the middle (1 January 2027 UTC)

**Clean proof of A, B, C and the tree bound: [midpoint_B](proofs/midpoint_B.md)** (reader B, after [referee A](../tools/meet/referee/midpoint_A.md)). Where this page and that file differ, use the file.

**Result.** One exact rule, for every graceful labelling of every tree, gives a likely reason for what the counts show. Draw the linear diagram and mark the midpoint of every arc. Let c = (n−1)/2 be the centre of the line.

> **Midpoint rule.** Sum over arcs of (midpoint − c)² = n(n−1)/8 + ½ · Sum over nodes of (degree − 2)·(number − c)².

Leaves take away from the spread, branch nodes add to it. **The path has two leaves and nothing that adds, so its spread is always below n(n−1)/8**: a typical arc of length up to n has its midpoint within about ½·√(n/2) of the centre. In any other tree a branch node far out, with leaves near the middle, makes room for more spread. More spread means more places for the arcs, and the counts go the same way; that step is a forecast, not a proof.

Two things follow with an argument for all sizes ([midpoint_B](proofs/midpoint_B.md)):
* **The path has few labellings:** N(path) ≤ U(n) = 2·(√e·(1 + ½√(πn)))^(n−1), whose n-th root is about 1.46·√n. The easy bound 2(n−1)!, about (n/e)^n, is smaller than U(n) below 22 nodes. [B. Correll's repository](https://github.com/bcorrell/Graceful-Permutations) states a stronger bound, N(path) ≤ 2·Π over j < n−1 of (1+⌊√j⌋), about (0.61·√n)^n; it is proved in [midpoint_B](proofs/midpoint_B.md), so U(n) is not the best bound for the path.
* **§59 for a family.** Every graceful tree in which the product of k! over its nodes (k = number of leaves at the node) is above U(n) has more graceful labellings than the path. This holds for instance for every [caterpillar](../GLOSSARY.md#caterpillar) with at least 81 leaves at one node among 100 nodes, 697 among 1,000, 592,878 among a million; the share this argument needs tends to one half. With Correll's bound and the mirror labelling, [midpoint_B](proofs/midpoint_B.md) lowers these to 60, 559 and 526,434.

**No proof for all spiders came out of this**, and §59 stays open.

![two trees with 9 nodes, their linear diagrams with the arc midpoints, and the counts](../figures/path_outside_in.png)

| what | status |
|---|---|
| **A.** Midpoint rule, every graceful labelling of every tree (and every [tree placement](../README.md)) | argument (four lines); [referee A](../tools/meet/referee/midpoint_A.md) and [reader B](proofs/midpoint_B.md) found no gap; checked on every graceful labelling of every tree of 7 to 11 nodes |
| **B.** N(path) ≤ U(n), every n (stronger bound, stated by Correll, in [midpoint_B](proofs/midpoint_B.md)) | argument; referee A and reader B found no gap |
| **C.** §59 for graceful trees with product of k! above U(n) | argument; referee A and reader B found no gap |
| **D.** The path has the smallest *average* spread over its graceful labellings, and the smallest *largest* spread | **Observation**, all trees of 7 to 11 nodes |
| **E.** N(three-legged tree)/N(path), averaged over all leg lengths, grows: 1.4 at 10 nodes, 3.9 at 18, 7.7 at 22, 16.6 at 26 | exact counts |
| **F.** For L ≥ 3 legs of about equal length, and for a path with one leaf hung near its middle, N(tree)/N(path) grows exponentially in n | **Conjecture** (from the forecast below; averages over all three-legged trees to 26 nodes and over a leaf further in to 22 grow, more slowly than forecast; no counts for equal legs alone or for a leaf near the middle are shown) |

---

## A. The midpoint rule

Write x′ = x − c for a number x. For an edge between x and y with length ℓ and midpoint distance s = (x′ + y′)/2:

x′² + y′² = 2s² + ℓ²/2.

Add over all edges. On the left each node counts once per edge: Σ deg(v)·x′_v². The lengths are 1, …, n−1, so Σ ℓ² = (n−1)n(2n−1)/6. The numbers are 0, …, n−1, so Σ x′² = n(n²−1)/12. Hence

2 Σ s² = Σ (deg−2)x′² + n(n²−1)/6 − (n−1)n(2n−1)/12 = Σ (deg−2)x′² + n(n−1)/4. ∎

*Path:* Σ s² = n(n−1)/8 − ½(a² + b²), with a, b the distances of its two end numbers from the centre. So the mean of s² is below n/8.

It uses nothing about trees except the number of edges and the degrees. The square can be replaced by any even convex function f: the sum of f(x′) + f(y′) over the edges is fixed by which number has which degree, and is at least the sum of 2f(ℓ/2). Used with f(x) = max(|x| − t, 0) for all t, this prunes the search so well that 12,028 states are enough for the path at 26 nodes (`onebranch.cpp`).

## B. Few labellings on the path

A graceful labelling of the path is fixed by its set of arcs and the direction (2 ways). The arc of length ℓ is fixed by σ = x + y − (n−1) = 2s, a whole number with the parity of n−1−ℓ. By A, Σ σ² ≤ n(n−1)/2. So for every λ > 0 the number of sets of arcs is at most e^(λn(n−1)/2) · Π_ℓ Σ_σ e^(−λσ²). Each inner sum runs over whole numbers of one parity and is at most 1 + ½√(π/λ) (largest term plus the integral). Take λ = 1/n. ∎

**Stated by [B. Correll](https://github.com/bcorrell/Graceful-Permutations)** (AI-written code; README read only): N(path) ≤ 2·Π_{j<n−1}(1+⌊√j⌋), because the j longest arcs form at most ⌊√j⌋ paths and the next arc has at most 1+⌊√j⌋ places. A proof written here is in [midpoint_B](proofs/midpoint_B.md); it is smaller than U(n) at every n ≥ 2 (at 73 nodes 6.6·10⁵⁴).

The true value is smaller: at 73 nodes ([A006967](https://oeis.org/A006967)) it is 2.4·10³⁹, U is 1.3·10⁸³. The same argument for a tree with L leaves gives N(T)/(symmetries of T) ≤ (√e·(1 + ½√(π(L−1)n)))^(n−1), since its spread is at most (L−1)·n(n−1)/8.

That N(path) grows faster than every cⁿ is suggested by the steps (the count grows by a factor of about 0.61·√n per node near n = 73, averaged over four steps). It is not shown here; the lower bound in print is 3.461ⁿ (McGill and Ollis, [Discrete Math. 342, 2019](https://doi.org/10.1016/j.disc.2018.10.046), as reported in a comment in [A006967](https://oeis.org/A006967); paper not read).

## C. Trees with piles of leaves

Leaves at the same node can be exchanged. So one graceful labelling gives at least Π k_v!, all different. If that exceeds U(n), then N(T) > N(path). ∎

Which of these trees are graceful:
* every caterpillar (Classical, Rosa 1967), at every size;
* every tree with one pile of at least 10⁴⁰ leaves for each other node, at every size ([§57](../README.md)); there k! is far above U(n);
* every tree with n ≥ n₀ nodes ([§58](../README.md)).

With q nodes that carry λ leaves in all, Π k! ≥ (λ/(eq))^λ. So λ ≥ (½+ε)n leaves on at most n^(ε/2) nodes is enough for large n. Piles of this kind are the easy end of §59: the symmetries do the work.

## D to F. One branch node

**Exact counts** (labellings, times the path's; `onebranch.cpp`, `leafbranch.cpp`; compared with the older `pathmin.cpp` at 10, 12 and 15 nodes, equal; in the last row a tree with equal legs counts with weight one over its symmetries):

| nodes | 10 | 14 | 18 | 22 | 26 |
|---|---|---|---|---|---|
| end leaf moved one in (legs 1, 1, rest) | 1.30 | 1.39 | 1.61 | 1.79 | |
| path with a leaf further in, average over the place | 1.42 | 1.85 | 2.65 | 3.94 | |
| all three-legged trees, average | 1.42 | 2.18 | 3.88 | 7.65 | 16.6 |

The counts go up and down with n mod 4, so compare every fourth size. "No steady growth" in [shift_order](shift_order.md) is this up and down. **Observation: within one class of n mod 4 it keeps growing up to 26 nodes.**

**The branch node goes to the ends of the line, as the forecast expects.** At 16 nodes, over all three-legged trees with the branch node on 0, 1, …, 7: 803645, 340132, 151589, 82636, 48567, 29364, 19713, 16088.

**Forecast (not a proof).** Take f(x) = max(|x|−t, 0) and smooth. The average of σ² for arcs of length ℓ should be

w(ℓ) = (n−ℓ) + Σ over nodes of (degree−2)·max(|2x−(n−1)| − ℓ, 0).

At 22 nodes it is within 12 % of the exact averages up to length 11 and too high for the longest lengths (picture, lower left). An arc then has about √w(ℓ) places, so N is about the largest possible product of √w(ℓ), times factors common to all trees. For long legs the branch node can sit at an end and all leaves in the middle:
* L long legs: w = (L−1)(n−ℓ), so N(tree)/N(path) about **(L−1)^(n/2)**;
* one leaf deep inside the path: about e^(0.19 n) (grid search, `forecast.py`);
* **short legs: hardly any gain.** About e^(0.02 n) for "end leaf moved one in" (legs 1, 1, rest), e^(0.07 n) for legs 1, 2, rest. Neighbouring nodes sit at mirror places, equally far from the centre, so a branch node and its nearby leaves nearly cancel. This fits with "end leaf moved one in" being so often the lowest after the path.

At these sizes the growth per node is still smaller (1.19 from 18 to 22 nodes for three legs against √2; 1.10 for the leaf against 1.21), and why has not been worked out. Different branch nodes add inside w, so their gains do **not** multiply.

## What this says about the three points of the brief

1. **One branch node.** Answered as above. The one quantity is the *excess* ½·Σ(degree−2)(number − c)². It is negative for the path always, smallest on average for the path (D), and orders the trees well: its average and N have rank correlation 0.86 to 0.96 at 7 to 11 nodes.
2. **Outside in.** The rule gives a natural weight on states: for each t, the sum over unfinished nodes of (missing edges)·max(|2x−(n−1)|−t, 0) minus what the remaining lengths need. It measures the room left. A step-by-step comparison of T with the path in this weight was **not** done.
3. **Splitting a leg.** Exact form: take the spider without one leg piece B, and B, with all lengths but one (ℓ) present. The claim is that the pairs "end of B at distance ℓ from the centre" are at least as many as "end of B at distance ℓ from the leaf". By A the first kind has excess larger by ½(centre number − c)² − ½(leaf number − c)². That shows the direction and is not a proof: **no inequality was found that would suffice for every spider.**

**What is missing for §59.** A lower bound on N(T). B is an upper bound for the path, and, on the forecast, trees with few leaves are only ahead by a factor cⁿ, far less than the gap between U(n) and the truth. So either the path count must be known up to a factor cⁿ with the right c and N(T) bounded below by a construction with freedom √w(ℓ) per arc, or labellings of the path must be turned into labellings of T in bulk. For "end leaf moved one in" the forecast gain is only about 2 % per node, so there the estimates would have to be very sharp.

## Dead end

First guess: in the limit the two ends of an edge follow one smooth joint law, and the ratio tends to a product of two averages that is at least 1 by Cauchy–Schwarz. **Fails:** no smooth law exists. The sum of the lengths forces every arc across the middle, and the sum of their squares forces x + y close to n−1. Following that failure gave the rule.

## Words

| handle | plain meaning | example |
|---|---|---|
| spread | sum over arcs of (midpoint − centre)² | 8 and 16 in the picture |
| excess | the part of the spread that depends on the tree, ½Σ(degree−2)(number − c)² | path: never above 0 |
| N(T) | graceful labellings, copies counted separately | path, 9 nodes: 120 |

## Guess written before running, and how it went

1. Limits between 1.1 and 2, by a smooth law: **wrong**, both the law and the limit. 2. No simple weight outside in: half wrong, the rule gives one; not tested as an induction. 3. No proof for spiders: right.

## Literature (search summaries; not found is not absent)

Nothing found that uses the midpoint rule. It is an elementary identity of the kind used for parity conditions, so it may be known. Upper bounds for the path: [Correll's repository](https://github.com/bcorrell/Graceful-Permutations) states the stronger one above (README read; paper not seen). The 4^(n−3) in [A338988](https://oeis.org/A338988) is for a different count. [Li, arXiv:2610.34877](https://arxiv.org/abs/2610.34877) (abstract): all trees together have about (2n/(πe))ⁿ labellings up to symmetry.

## Programs (new, in [`src/shiftorder/outside_in`](../src/shiftorder/outside_in))

`onebranch.cpp` (path and all three-legged trees; 26 nodes takes minutes), `leafbranch.cpp`, `profile.cpp` (average σ² by length), `budget.cpp` with `budgettab.py` (A and D on all trees), `forecast.py` (best rates for short branches). Figure: `src/figs/path_outside_in.py`. Once, by mistake, a short run overlapped with the long table; the counts are exact and do not depend on timing.
