# The midpoint rule: clean proof (reader B, 1 January 2027 UTC)

**Status.** All of it is **Proved**: [referee A](../../tools/meet/referee/midpoint_A.md), this write-up, and a [fresh reader](../../tools/meet/referee/path_bound_fresh.md) for the bound 2·P(n) and what C gains from it. All readers are AI models.

Serves README §59. Reader B of [path_outside_in.md](../path_outside_in.md), after [referee A](../../tools/meet/referee/midpoint_A.md). Every step was redone. **A, B, C, the convex form and the tree bound hold.** Everything is by hand except the three thresholds in C. Reader B's own check is [check_midpoint_B](check_midpoint_B/run.sh) (`./run.sh`, about 2 seconds): it passes.

## Statements

Nodes get the numbers 0, …, n−1; an edge is an arc of the linear diagram and its length is the difference of its two numbers. A labelling is graceful when the lengths are 1, …, n−1. N(T) is the number of graceful labellings of the tree T, copies counted separately. Put c = (n−1)/2, x′ = x − c, and for an arc {x, y} let s = (x′+y′)/2, the distance of its midpoint from the centre, with sign.

* **A (midpoint rule).** In every graceful labelling of every tree, Σ over arcs of s² = n(n−1)/8 + ½·Σ over nodes of (degree−2)·x′². It holds for any graph on 0, …, n−1 with one edge of each length.
* **A′ (convex form).** For every even convex f: Σ over nodes of degree·f(x′) ≥ 2·Σ_{ℓ=1}^{n−1} f(ℓ/2).
* **B (path).** N(path) ≤ 2·P(n) ≤ U(n), where P(n) = Π_{j=0}^{n−2} (1+⌊√j⌋) and U(n) = 2·(√e·(1+½√(πn)))^(n−1). The bound 2·P(n) is **stated by [B. Correll](https://github.com/bcorrell/Graceful-Permutations)**; the proof below is written here.
* **L (trees with few leaves).** The number of graceful trees on the numbers 0, …, n−1 with at most L leaves is at most (√e·(1+½√(π(L−1)n)))^(n−1). So N(T)/|Aut T| is at most this, for a tree T with L leaves.
* **C.** Let n ≥ 3 and let T be a graceful tree in which k_v leaves hang at the node v. If Π_v k_v! > P(n), then N(T) > N(path).

## A and A′

For one arc {x, y} of length ℓ we have x′+y′ = 2s and x′−y′ = ±ℓ, so

x′² + y′² = 2s² + ℓ²/2.

Add over the n−1 arcs. On the left each node v appears degree(v) times. On the right Σℓ² = (n−1)n(2n−1)/6. The numbers are 0, …, n−1, so Σ_v x′² = n(n²−1)/12. Writing degree = (degree−2) + 2:

Σ (degree−2)·x′² + n(n²−1)/6 = 2·Σs² + (n−1)n(2n−1)/12.

Since n(n²−1)/6 − (n−1)n(2n−1)/12 = n(n−1)/4, dividing by 2 gives A. ∎

*A′.* f is even and convex, so (f(x′)+f(y′))/2 = (f(x′)+f(−y′))/2 ≥ f((x′−y′)/2) = f(ℓ/2). Add over the arcs. ∎ (The left side depends on which number has which degree.)

*Path.* All degrees are 2 except the two ends, which have degree 1. So Σs² = n(n−1)/8 − ½(a′² + b′²), where a, b are the two end numbers. The mean of s² over the arcs is therefore below n/8.

## L, and the first bound for the path

An arc of length ℓ is fixed by σ = x+y−(n−1) = 2s, a whole number of the parity of n−1−ℓ. So a graph with one arc of each length is fixed by the list of σ, one for each ℓ. Suppose every graph we want to count has Σσ² ≤ R. Then for every λ > 0 each of them contributes at least 1 to e^{λ(R−Σσ²)}. Summing instead over **all** lists of σ with the right parities only adds terms, and the sum splits into a product:

number of graphs ≤ e^{λR} · Π_ℓ Σ_{σ of one parity} e^{−λσ²}.

**Each inner sum is at most 1+½√(π/λ).** Even σ: the term at 0 is 1; for k ≥ 1 the term at 2k is at most the mean of e^{−λt²} over [2k−2, 2k]; both signs together give at most 1 + ∫_0^∞ e^{−λt²} dt = 1+½√(π/λ). Odd σ: the two terms at ±1 are 2e^{−λ}; for k ≥ 1 the term at 2k+1 is at most the mean over [2k−1, 2k+1]; both signs together give at most 2e^{−λ} + ∫_1^∞ e^{−λt²} dt. The integral over [0, 1] is at least e^{−λ}, so the total is at most e^{−λ} + ½√(π/λ). ∎

**Trees with at most L leaves (L ≥ 2).** For a tree with M ≤ L leaves, Σ(degree−2) over all nodes is −2, so Σ(degree−2) over nodes of degree at least 3 is M−2. Leaves only subtract in A, and x′² ≤ (n−1)²/4. Hence Σs² ≤ n(n−1)/8 + (L−2)(n−1)²/8 ≤ (L−1)·n(n−1)/8, that is Σσ² ≤ (L−1)·n(n−1)/2. Take R equal to this and λ = 1/((L−1)n). Then e^{λR} = e^{(n−1)/2}, and there are n−1 inner sums. This is L. The graceful labellings of T, taken |Aut T| at a time, give distinct graphs, so N(T)/|Aut T| is bounded by the same number. ∎

**Path.** L = 2, and a path with n ≥ 2 has two automorphisms, so N(path) ≤ U(n). ∎

## B. The bound 2·P(n)

**Set-up.** Build the arcs from the longest down. Suppose the j arcs of lengths n−1, …, n−j are placed and the next has length n−j−1. It must be {x, x+n−j−1} for some x in 0, …, j. Name the low end of an arc by its number x (its **row**) and the high end by its distance r = n−1−y from the top (its **column**). An arc of length n−k has **x + r = k−1**. So the next arc joins row x to column j−x.

In a path no node has three arcs. So no row and no column is used more than twice, and the new arc needs row x and column j−x used at most once each. (This forgets cycles, and that one node can be both a row and a column. Forgetting only adds choices.)

Let s = number of rows used twice, u = number of columns used twice, B = number of x in 0, …, j with row x **and** column j−x used twice, and p = j−s−u.

**Count.** The x in 0, …, j that are blocked are those with a full row or a full column: s+u−B of them. So the number of choices is j+1−s−u+B = **1+p+B**. (Correll's README states this formula, as 1+(p₁+q₁)/2+z, where p₁ and q₁ count the rows and columns used once; here p = (p₁+q₁)/2, since j = p₁+2s = q₁+2u.) In particular p ≥ 0.

**Inequality: (p+B)² + B² + 2B ≤ j.** Add x+r over the j placed arcs. By x+r = k−1 the total is j(j−1)/2. It is also the sum of x over the row ends plus the sum of r over the column ends. Bound it from below. Write τ(m) = m(m−1)/2, the least possible sum of m different whole numbers from 0 up.

* Each used row counts once. There are j−s of them (p₁+s = j−s), so they give at least τ(j−s). The used columns give at least τ(j−u).
* Each row used twice counts a second time. B of these rows are in the blocked pairs; their columns are B of the columns used twice, and in each pair x + r = j. So the pairs give Bj together.
* The other s−B rows used twice give at least τ(s−B), the other u−B columns at least τ(u−B).

So j(j−1)/2 ≥ τ(j−s) + τ(j−u) + τ(s−B) + τ(u−B) + Bj.

Now τ(a)+τ(b) ≥ 2·τ((a+b)/2), because τ is convex. We have (j−s)+(j−u) = j+p and (s−B)+(u−B) = j−p−2B. So

j(j−1)/2 ≥ (j+p)²/4 − (j+p)/2 + (j−p−2B)²/4 − (j−p−2B)/2 + Bj = j²/2 + p²/2 + pB + B² − j + B.

Rearranged: p² + 2pB + 2B² + 2B ≤ j. ∎

**Conclusion.** p+B ≤ √j, so there are at most 1+⌊√j⌋ choices for the next arc. Multiply over j = 0, …, n−2 and by 2 for the direction of the path. So N(path) ≤ 2·P(n). ∎

**The paths formed by the long arcs (also Correll's statement).** The j longest arcs of a graceful labelling of a path form at most ⌊√j⌋ paths. Proof: draw rows and columns as separate points. This graph comes from the arcs' graph by splitting each node that is used both as a row and as a column, so it has at least as many paths. It has j edges on (j−s)+(j−u) points in use, no cycle, so it has exactly p components, and p² ≤ j by the inequality. ∎ Note that this statement alone does not give the count: the number of choices is 1+p+B, and B is what the term Bj handles.

A direct proof of the paths statement alone, by distances from the centre: ℓ ≤ |x′|+|y′| on each arc, at most two nodes share a distance, and p paths have 2p ends. It is the case B = 0 of the computation above.

**P(n) ≤ U(n)/2.** Each of the n−1 factors 1+⌊√j⌋ ≤ 1+√n is below √e·(1+½√(πn)) = 1.64… + 1.46…·√n. So 2·P(n) is the stronger bound at every n ≥ 2. U stays only because its method also gives L.

## C. Piles of leaves

Leaves at one node can be exchanged, so |Aut T| ≥ Π k_v!. The labelling x → n−1−x is graceful too, and for n ≥ 3 its set of arcs differs: the arc of length n−2 is {0, n−2} or {1, n−1}, and the map swaps them. So a graceful T has at least two sets of arcs, each carrying |Aut T| labellings: **N(T) ≥ 2·Π k_v!**. If Π k_v! > P(n), then N(T) > 2·P(n) ≥ N(path). ∎

**One pile of k leaves is enough** when k! > P(n):

| nodes | smallest such k | share | with U in place of 2·P, and without the factor 2 |
|---|---|---|---|
| 100 | 60 | 0.60 | 81 |
| 1,000 | 559 | 0.56 | 697 |
| 1,000,000 | 526,434 | 0.53 | 592,878 |

(Computed, floating point; each margin in the logarithm is above 0.7.) The share that this argument needs tends to ½, since ln P(n) = ½·n·ln n + O(n).

**Several piles.** If q nodes carry λ leaves in all, then Π k_v! ≥ Π (k_v/e)^{k_v} ≥ (λ/(eq))^λ, by convexity of k·ln k. So for 0 < ε < 1, λ ≥ (½+ε)n leaves on at most n^{ε/2} nodes are enough for all large n: the left side has logarithm at least (½+ε)(1−ε/2)·n ln n − O(n), and (½+ε)(1−ε/2) > ½.

**Which such trees are graceful.** Every [caterpillar](../../GLOSSARY.md#caterpillar) (Rosa 1967). By README §57 (Lemma 1 of its proof) about 10^40 leaves at one node for each other node; by README §58 every tree with at least n₀ nodes. §57 and §58 are used as the README states them and were not re-read.

## Worked example (7 nodes)

The caterpillar with path a-b-c and four more leaves at c. Give c the number 0, b the number 2, a the number 1, the four leaves 3, 4, 5, 6. The arcs are {1,2}, {0,2}, {0,3}, {0,4}, {0,5}, {0,6}.

* **A.** The values of x+y−6 are −3, −4, −3, −2, −1, 0, with squares adding to 39, so Σs² = 39/4 = 9.75. The right side: n(n−1)/8 = 5.25; the node 0 has degree 5 and x′ = −3, giving 3·9 = 27; the leaves on 1, 3, 4, 5, 6 give −(4+0+1+4+9) = −18; the node 2 has degree 2. So 5.25 + ½·9 = 9.75.
* **B.** For the path on 7 nodes with arcs {0,6} and {0,5} placed (j = 2), the next arc, of length 4, has x in {0, 1, 2}. Row 0 is used twice, so s = 1, u = 0, p = 1, B = 0, and there are 2 = 1+p+B choices: {1,5} and {2,6}. In all P(7) = 1·2·2·2·3·3 = 72, so 2·P(7) = 144; the true count is 32.
* **C.** This caterpillar has N = 192 against the path's 32, but 4! = 24 is below P(7) = 72, so C does not show it. At 7 nodes C applies to the star only: 6! > 72.

## Prior work

* **B.** The statement 2·P(n), the paths statement and the count formula are Correll's (AI-written code; the README says so). I read that README only; I ran and copied nothing, and did not have the paper, so I do not know whether its proof is the one above. The README also states 2·P(n) ≤ e^√n·√(n!) (n ≥ 4), which is not re-proved here. The proof here was written after reading the README.
* **A, A′, L, C.** No use of the midpoint rule was found in the searches of the unit and of referee A (search summaries; Rosa 1967 not read). It is an elementary identity.
* **Lower bound in print.** 3.461ⁿ, McGill and Ollis, [Discrete Math. 342 (2019)](https://doi.org/10.1016/j.disc.2018.10.046), as reported in a comment in [A006967](https://oeis.org/A006967) (entry read; the paper not read). [Adamaszek](https://arxiv.org/abs/math/0608513) had 2.37ⁿ and asked for an exponential upper bound (search summary). Neither bound here is exponential.

## Machine only, and what the check covers

Only the table of thresholds in C rests on computation, and it is a direct evaluation of Σ ln(1+⌊√j⌋) and ln k!. The check also tests, as a guard on the written steps: A on every graph with one edge of each length, 2 to 10 nodes; A′ (f = max(|x|−t, 0)) to 8 nodes; the spread bound of L on every tree there; the count 1+p+B and the inequality on every sequence of rows and columns with j ≤ 13 (the largest number of choices is exactly 1+⌊√j⌋ there); path counts by its own search to 13 nodes against both bounds; the inner sum to n = 2000 and at 10⁴, 10⁶; the worked example.

## Words

| handle | plain meaning | example |
|---|---|---|
| s | distance of an arc's midpoint from the centre, with sign | arc {0,6} on 7 nodes: 0 |
| spread | sum over arcs of s² | 9.75 above |
| N(T) | graceful labellings, copies counted separately | path, 7 nodes: 32 |
| P(n) | product of (1+⌊√j⌋) for j = 0, …, n−2 | P(7) = 72 |
| row, column | the low end of an arc; its high end measured down from n−1 | arc {0,5} on 7 nodes: row 0, column 1 |
| blocked pair (B) | an x whose row x and column j−x are both used twice | none in the example |
| pile | the leaves at one node | four leaves at c |
