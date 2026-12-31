# Offsets: an identity for graceful trees, what it rules out, and the cone law (reader B, 31 Dec 2026)

Clean version of [`BEYOND.md`](../../src/blurred/BEYOND.md) sections 1 and 2, with the repairs R1–R4 of
[referee A](../../tools/meet/referee/offsets_A.md) built in. [Brief](../briefs/2026-12-31_offsets_check.md).
Check program: [`offsets_B_check.py`](offsets_B_check.py). This file sets no status.

## 0. Results

Let T be a tree with N ≥ 1 edges, n = N+1 nodes and L leaves. The **offset** of an edge x–y in a numbering of the
nodes by 0, …, N is |x+y−N|. Let S be the sum of the squared offsets.

1. **Identity.** In every graceful labelling, Σ_v (2 − deg v)·v(N−v) = N(N−1)/4 + S/2 (a node is named by its number).
2. **Bound.** S ≤ L·N²/2 − N(N−1)/2. So a tree with o(n) leaves has all but o(n) of its edges at offset o(n), in every graceful labelling.
3. **No spread-out plan for few leaves.** A random method that gives each pair of numbers a chance at most C/n of
   being an edge (apart from up to N/4 exceptional edges), and succeeds with probability at least 7/8, needs L ≥ c·n.
4. **The cone law.** For every λ in (0, ½] there is an explicit continuum plan with the right average number of
   edges, leaves and inner nodes at every number that lies after the front and below the middle window (and, by
   mirroring, above it). It is a statement about densities, not a labelling.

![a tree with three legs of 3 nodes, and its linear diagram with the offset of each edge](../../figures/offsets_real.png)

*A real example ([script](../../src/figs/offsets_real.py)): N = 9, three leaves, S = 80; the bound is 85.5.*

## 1. The identity

**Theorem 1.** For every graceful labelling of T, Σ_v (2 − deg v)·v(N−v) = N(N−1)/4 + S/2.

*Proof.* Put a_v = v − N/2, so v(N−v) = N²/4 − a_v². In a tree Σ_v (2 − deg v) = 2n − 2N = 2. Hence the left side is

> N²/2 − 2·Σ_v a_v² + Σ_v deg v·a_v².

The last sum is Σ over edges xy of (a_x² + a_y²), and a_x² + a_y² = ½(a_x − a_y)² + ½(a_x + a_y)², which is half the
squared length plus half the squared offset. The lengths are 1, …, N, so the last sum is N(N+1)(2N+1)/12 + S/2.
The numbers are 0, …, N, so Σ_v a_v² = N(N+1)(N+2)/12. Adding,

> N²/2 − N(N+1)(N+2)/6 + N(N+1)(2N+1)/12 + S/2 = N²/2 − N(N+1)/4 + S/2 = N(N−1)/4 + S/2. ∎

## 2. The bound

**Theorem 2.** S ≤ L·N²/2 − N(N−1)/2.

*Proof.* In the left side of Theorem 1 a leaf has factor 1, a node with 2 neighbours factor 0, and a node with more
neighbours a negative factor; v(N−v) ≥ 0. So the left side is at most the sum of v(N−v) over the leaves, which is at
most L·N²/4. ∎

**Consequences.**

* For every t > 0, at most L·N²/(2t²) edges have offset more than t.
* If L = o(n), take t = N·(L/N)^(1/3). Then t = o(n), and at most (N/2)·(L/N)^(1/3) = o(n) edges have offset more than t.
* A path has L = 2, so S ≤ N(N+1)/2: the mean squared offset is at most (N+1)/2. The root-mean-square offset is
  therefore at most √((N+1)/2). (This bounds that average, not each edge.)

## 3. No spread-out plan for few leaves

**Corollary.** Fix C > 0. Let a labelling of the nodes of T by numbers from 0, …, N be chosen at random, by any
method. In each outcome let some set of at most N/4 edges be declared *exceptional* (chosen in any way). Suppose

* for every pair of numbers {u, w}, the probability that u–w is a non-exceptional edge is at most C/n;
* the labelling is graceful with probability at least 7/8.

Then L ≥ c·n, where c > 0 depends only on C.

*Proof.* Take t = 2√(LN). In a graceful outcome at most L·N²/(2t²) = N/8 edges have offset more than t. So at least
7N/8 have offset at most t, and at least 7N/8 − N/4 = 5N/8 of these are non-exceptional. Hence the expected number of
non-exceptional edges with offset at most t is at least (7/8)·(5N/8) = 35N/64 > N/2.

On the other hand, for each u there are at most 2t+1 numbers w with |u+w−N| ≤ t, so there are at most (2t+1)(N+1)
such pairs. The same expectation is therefore at most (2t+1)(N+1)·C/n = (2t+1)·C.

So (2t+1)·C > N/2, that is, 4√(LN) + 1 > N/(2C).

* If N ≥ 4C, then N/(2C) − 1 ≥ N/(4C), so 4√(LN) > N/(4C), so L > N/(256·C²) ≥ n/(512·C²).
* If N < 4C, then L ≥ 2 and n < 4C+1, so L > (2/(4C+1))·n.

Take c = min(1/(512·C²), 2/(4C+1)). ∎

**What "spread-out" covers.** It is a condition on each pair separately: chance at most C/n. A plan that uses a
constant share of all pairs but puts most of its weight in a narrow strip around offset 0 does not satisfy it and is
**not** excluded. The exceptional edges allow for fixed front edges, or places where a pair is very likely, as long as
there are at most N/4 of them. Which existing methods meet the condition was not checked here.

## 4. The cone law

Fix λ in (0, ½] (the intended share of waiting leaves). Put k = 2λ/5, let θ be uniform on I = [½−k, ½+k], let E be
the mean over θ, and set

> D = E(1/θ) = (1/2k)·ln((½+k)/(½−k)), a = (1 + (2λ−1)(D−1)) / (2D), p(θ) = a + ½ − θ, c = (1−λ)(D−1).

**The plan.** *Low* x means the number x; *high* y means the number N−y. At each *place* z (the edge of length N−z)
there is one edge, from low θz to high (1−θ)z. So each end sits at a fraction φ of z (φ = θ at the low end, 1−θ at
the high end; both are uniform on I). The edge is of one of three kinds:

| share | kind |
|---|---|
| p(θ) | leaf edge with its inner end at the low end |
| p(1−θ) | leaf edge with its inner end at the high end |
| 1−2a | edge between two inner nodes, either end the parent, equally often |

The shares add to 1 because p(θ) + p(1−θ) = 2a. In both ends alike: an end at fraction φ is the inner end of a leaf
edge with share p(φ) and the leaf end with share p(1−φ).

**Domain.** Take a number x below the middle window, x ≤ (½−k)N, and above the front: if the law starts at place z₀,
x ≥ (½+k)z₀. Then x is reached exactly by the low ends at places z = x/θ, θ in I. If a kind has share q(θ) at that
end, the change of variable z = x/θ shows that x receives it with density E(q(θ)/θ). The numbers above (½+k)N are
the mirror image. The window between (½−k)N and (½+k)N is **not** covered.

**Proposition 3.** All shares are positive, and on this domain:

* each number receives D edges, D ≥ 2;
* a share 1−c of the numbers carry leaves and a share c carry inner nodes, with 0 < c < 1;
* per inner node there are on average one parent edge, one edge to an inner child and λ/(1−λ) leaf edges.

*Proof.* Densities at a number. All edges: E(1/θ) = D.
Leaf edges whose inner end is here: E(p(θ)/θ) = (a+½)D − 1, which equals λ(D−1) by the choice of a.
Leaf ends here: E(p(1−θ)/θ) = E(p(θ)/(1−θ)) (θ and 1−θ have the same distribution). Since
p(θ)/(1−θ) = 1 + (a−½)/(1−θ), this is 1 + (a−½)D = aD + 1 − D/2 = 1 − (1−λ)(D−1) = 1−c.
Inner-edge ends here: what is left, D − λ(D−1) − (1−c) = 2c; half are parent ends and half child ends.
So inner nodes, density c, have c parent edges, c inner-child edges and λ(D−1) = c·λ/(1−λ) leaf edges.

*Signs.* D = artanh(2k)/k, so D − 2 = 2·Σ_{j≥1} (2k)^(2j)/(2j+1). Hence D ≥ 2 and (D−2)/k² increases with k. At
k = 1/5 it is 2.956 < 3, so D − 2 ≤ 3k² = 0.48·λ², and D ≤ 2.12. From the definition,
a·D = λ − (D−2)(½−λ). So a·D ≤ λ, which gives a ≤ λ/2; and a ≥ (λ − 0.24·λ²)/2.12 ≥ 0.415·λ > k. Therefore
p(θ) ≥ a − k > 0 and 1 − 2a ≥ 1 − λ ≥ ½. Finally 0 < c ≤ (1−λ)(1 + 0.48·λ²) ≤ 1 − λ + 0.48·λ² < 1. ∎

**Two limits of the law.**

* **The window is large.** It holds a share 2k = 4λ/5 of all numbers, 40% at λ = ½, and there the law is well off:
  at λ = ½ the number N/2 gets 1.68 edges instead of 2.12, and 0.24 leaf edges leave it instead of 0.56.
* **Leaf edges are short overall.** Counted over places, leaf edges are a share 2a of all edges, and
  λ − 2a = (D−2)(1−λ)/D > 0 (2a is 0.472 against λ = ½, and 0.098 against λ = 0.1). A tree with share λ of
  waiting leaves needs λ. So a repair at the middle cannot only move edges around: it must also change the mix of the
  three kinds somewhere. The gap is of order λ²; it is not an obstruction.

**How wide a cone can be.** An edge at place z has offset |2θ−1|·z, so a labelling that followed this law over
essentially all places would have S ≈ (4k²/9)·N³. With about λn leaves, Theorem 2 then gives k ≤ (√(9/8) + o(1))·√λ,
about 1.07·√λ. The cone law has k of order λ. Which order is the truth is not known here.

**Not shown:** the law on whole numbers, the middle window, the passage from a given front to the law, and any
labelling of any tree.

## 5. What was checked by program

[`offsets_B_check.py`](offsets_B_check.py) (standard library, one thread, seconds):

* **Theorems 1 and 2 and the tail count**, on every graceful edge set on 0, …, N for N ≤ 10 (every graceful labelling
  of every tree with up to 11 nodes; 184,203 edge sets), built directly by choosing one edge of each length and
  discarding cycles: no failure. Largest S on a path of 10 nodes: 44, bound 45.
* **Control:** the identity fails on 19,992 of 20,000 non-graceful numberings of random 9-node trees.
* **Corollary:** the pair count (N ≤ 200) and the final constant c (a grid).
* **Proposition 3:** signs and the three densities by numerical integration at 500 values of λ; a count over whole
  places at N = 4000 for λ = 0.5 and 0.1 matches D and λ(D−1) below the middle; the figures 1.68, 0.24 and 0.472.

The proofs above do not rest on any of these computations. The one number used in a proof, (D−2)/k² < 3 at k = 1/5,
is a single evaluation: D = 5·artanh(0.4) = 2.1182.

## Credit and prior work

The identity is the parallelogram law plus a degree count, and may well be folklore. It was not found in a quick
search by the authors or referee A (result titles and summaries only). The nearest result in our notes is the balance
inequality of [`no_stars_front_B_31dec.md`](no_stars_front_B_31dec.md), the same idea with a cut-off.

## Words

| handle | plain meaning | example |
|---|---|---|
| offset of x–y | \|x+y−N\|: twice the distance of the edge's midpoint from the middle of the line | N = 9: edge 0–1 has offset 8 |
| place z | N − length | N = 9: edge 0–1 has place 8 |
| low x, high y | the number x; the number N−y | N = 9: high 2 is the number 7 |
| waiting leaf | a leaf kept for the finish | |
| front | the first part of the tree, which uses the longest lengths | |
| cone law | the plan of §4: at place z the low end is at θz, θ near ½ | θ = ½, z = 4: edge from 2 to N−2 |
| exceptional edge | an edge of a random method that is allowed to sit at any pair with any chance | a fixed first edge 0–N |
