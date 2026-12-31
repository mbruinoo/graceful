# Exactly graceful without the two big stars

[Brief](../../notes/briefs/2026-12-31_exact_without_stars.md) · base: [the proof with two stars](../../notes/proofs/two_stars_B_31dec.md) · 31 Dec 2026

## 0. What was found

1. **The longest lengths no longer need big stars (Theorem 1; proof complete, unrefereed).** Two neighbouring nodes with 6 leaves each,
   and then ordinary small stars of 12 leaves, supply **exactly** the longest lengths, as many as wanted. One block of 25 edges, tripled
   again and again, does it. This closes the exact part of statement A of [the two-stars page](TWO_STARS.md) for stars with 12 leaves.
2. **A law every graceful labelling obeys (Theorem 2; proof complete, unrefereed).** Nodes with many neighbours must sit nearer the two ends than
   leaves do, at *every* distance from the ends. Consequence for the plan: behind the small stars, the leaves of the rest of the
   tree should keep away from the ends (a reason in §2, not a proof; the linear programs of point 3 agree).
3. **With that correction an even placing exists (Observation, linear programs on grids):** feasible with 30% leaves and with the share 1/e of a random
   tree; infeasible when leaves are placed like other nodes; infeasible at 10% in the one range tried.
4. **It runs, with neither big stars nor cherries kept for the finish (Observation).** Four trees of 109,600 nodes (a random tree in which 800 nodes got 12 new leaves; largest degree 18 to 20) came out graceful. Other runs stopped at the time limit with 2, 3 and 4 edges missing (§4).
5. **Not proved: the finish.** Statement F in §5 is what is left of statement B, now for plain leaves. With F and the two other gaps of §6 closed, almost every
   tree would be graceful (§6). That is a plan, not a theorem.

![a tree of 61 nodes with the block in colour, its linear diagram, and the tripling](../../figures/no_stars.png)

*Top: a real tree of 61 nodes. Middle: its linear diagram, same colours. The coloured arcs are the 36 longest lengths, and length 23. Bottom: three tripled
copies of the block fill exactly the places the block left.* ([Script](../figs/no_stars.py); it re-checks the labelling.)

## 0.1 Words

| handle | plain meaning | example |
|---|---|---|
| N | the largest number, n−1 | 60 in the picture |
| low i, high j | the number i; the number N−j | high 7 is 53 |
| place of an edge | z = N − length. An edge from low i to high j has place i+j | 4–52 has length 48, place 12 |
| distance t(x) | min(x, N−x), how far a number is from the nearer end | t(53) = 7 |
| block | the 25 edges of Theorem 1 at the smallest size | red, blue, orange |
| level k | 3^k copies of the block, all numbers multiplied by 3^k and shifted | level 1: hubs 12, 13, 14 |
| front | everything Theorem 1 places | all coloured nodes |
| rest | the other nodes of the tree | light grey |
| waiting leaf | a leaf of the rest kept for the finish; its neighbour has a number already | |

("Tip" has another meaning in the [glossary](../../GLOSSARY.md#tip), so it is not used here. The programs print "tip" for the front.)

## 1. Theorem 1: the longest lengths from stars with 12 leaves

**Theorem 1.** Let K ≥ 0 and N ≥ 20·3^K. Suppose a tree on N+1 nodes contains, with no node in common,
* two neighbours u, v, where u has 5 and v has 6 further leaves,
* 3^K − 1 nodes with 12 leaves each, together with these leaves,
* (3^K − 1)/2 single edges,

and that there is no other edge of the tree between these parts. Then these nodes can get different numbers so that their edges have exactly the lengths **N, N−1, …, N − 12·3^K + 1** and some shorter ones, no length twice.
More exactly: with *place* = N − length, the places used are 0, …, 12·3^K − 1 and the places 12·3^K + j for odd j < 3^K.

*The construction.* u = low 0, v = high 0. Leaves of u: high 1, …, 5. Leaves of v: low 6, …, 11. For k = 0, …, K−1 and r = 0, …, 3^k − 1, with q = 3^k:

| part | centre | leaves | places |
|---|---|---|---|
| star | low 4q+r | high tq+r, t = 8, …, 19 | sq+2r, s = 12, …, 23 |
| star | high 7q+r | low tq+r, t = 17, …, 27 and 30 | sq+2r, s = 24, …, 34 and 37 |
| edge | high 20q+r | low 15q+r | 35q+2r |

*Proof, places.* u and v have the places 0, …, 11. Put φ₀(s) = {3s, 3s+2, 3s+4}. The sets φ₀(s) for s ≥ 12 are disjoint, and together they are all numbers ≥ 36 except 37: multiples of 3 from 36, numbers 3m+2
from 38, numbers 3m+1 from 40. So [12, ∞) is the disjoint union of E = {12, …, 35, 37} and φ₀([12, ∞)). Repeat: [12, ∞) is the disjoint union of E, φ₀(E), …, φ₀^(K−1)(E) and φ₀^K([12, ∞)). By induction φ₀^k(s) = {3^k s + 2r : 0 ≤ r < 3^k},
as 3(3^k s + 2r) + 2r′ = 3^(k+1)s + 2(3r + r′). The table lists exactly E, φ₀(E), …. What is left is φ₀^K([12, ∞)) = {3^K s + 2r : s ≥ 12, r < 3^K}: every place from 12·3^K on, except 12·3^K + j for odd j < 3^K (s = 13 gives the first places of the other parity, from 13·3^K).
*Proof, numbers.* On each side, x is used by level k with first digit t if and only if ⌊x/3^k⌋ = t. Low t: {4, 15, 17, …, 27, 30}. High t: {7, 8, …, 20}. If x is used by two levels, then one of these t
becomes another one of the same side after dividing by 3 (rounding down) once or more. Low: 4 → 1 → 0; 15 → 5 → 1; 17 → 5; 18, …, 26 → 6, 7, 8 → 2; 27 → 9 → 3 → 1; 30 → 10 → 3. High: 7, …, 20 → 2, …, 6 → 0, 1, 2. None is in the list. The numbers of u, v and
their leaves (low 0, 6, …, 11; high 0, …, 5) become, divided 0 or more times, low 0, 2, 3, 6, …, 11, 1 and high 0, …, 5: none is in the list. So all numbers on one side are different. Low numbers are at most 31·3^(K−1), high ones at most 21·3^(K−1), so for N ≥ 20·3^K the sides do not meet (K = 0: clear). ∎

By hand; also checked from the definition for K ≤ 9 ([program](no_stars_check.py)). The block was found by a [search](no_stars_block.cpp); 12 is not claimed to be least.

*Why two neighbours at the start.* A star alone cannot start: length N needs the edge low 0 – high 0. If low 0 has D leaves on high 0, …, D−1, then place D could only be an edge from low i to high D−i with 1 ≤ i ≤ D, and that high number is a leaf already.

## 2. Theorem 2: who must sit near the ends

**Theorem 2.** Let a tree on N+1 nodes be gracefully labelled, and let φ be concave and non-decreasing on [0, N/2], linear between whole numbers, φ(0) = 0. Then

> Σ_x (deg x − 2)·φ(t(x)) ≤ − φ(⌊N/2⌋).

In particular, for every whole X ≤ N/2: Σ_x (deg x − 2)·min(t(x), X) ≤ −X.

*Proof.* Every edge xy with length ℓ and place z = N−ℓ has t(x)+t(y) ≤ z: equality if x and y are on different sides of the middle; if both are low, x < y ≤ N/2, then z = N−y+x ≥ y+x; the same if both are high. φ is concave and
non-decreasing, so φ(t(x)) + φ(t(y)) ≤ 2φ(z/2). Add over all edges. Each place 0, …, N−1 occurs once. The left side is Σ_x deg(x)·φ(t(x)). On the right, for even z = 2j we get 2φ(j), and for odd z = 2j+1 we get φ(j)+φ(j+1). Compare with Σ_x 2φ(t(x)), where each distance
occurs twice (N/2 only once, if N is even). With m = ⌊N/2⌋ and S = φ(0)+…+φ(m): N odd: right side 4S − φ(m), and Σ_x 2φ(t(x)) = 4S. N even: right side 4S − 3φ(m), and Σ_x 2φ(t(x)) = 4S − 2φ(m). The difference is −φ(m) both times. ∎

Checked on all 974 graceful labellings of trees with 3 to 8 nodes ([program](no_stars_check.py)). The case φ(t) = t is the small lemma of [the two-stars page](TWO_STARS.md).

**What it says about stars that hang on by one far edge.** Take N_s stars near the ends, each joined to the rest by one edge that goes far away. A star with D leaves and one more edge has Σ(deg−2) = −1. All of the tree together has −2, so the rest has a surplus of about N_s. If the
rest is placed without looking at degrees, that surplus sits at distance about N/4 on average, so for X much larger than the stars' region it adds about N_s·X to the left side, while the stars give only about −(N_s · size of their region). Too much: impossible. The remedy: the surplus of the rest has to
sit near the ends too, that is, inner nodes there and leaves further in. (This paragraph is a reason, not a proof; §3 tests it.)

## 3. The law for the rest behind the front (Observation)

Unit: 3^(K−1). The rest has to use every number the front left and every length with place ≥ 12·3^K (half of the places in the short stretch of Theorem 1). Two kinds of nodes: inner nodes and leaves. Inner nodes all follow one law, and so do the pairs (inner, inner), symmetric; then in a tree placed
node by node every inner node has the same law, at whatever depth, as in [§6.2 of the base](../../notes/proofs/two_stars_B_31dec.md). Leaves follow their own law. Far from the ends everything is a plain strip. [Linear program](no_stars_law.py), masses exact on grid cells:

| share of leaves | leaves' law | grid | outcome |
|---|---|---|---|
| 0.30 | free | 1, 1/2 | feasible, with room to spare in the whole strip |
| 0.37 (random tree, 1/e) | free | 1 | feasible, with room |
| 0.20 | free | 1 | feasible, hardly any room |
| 0.10 | free | 1 (strip to 70 units, region to 150) | infeasible |
| 0.30 | same as inner nodes | 1 | infeasible |

Expected before the runs: feasible for free leaves, infeasible for the same law. Both came out. In every solution printed ([output](no_stars_law.out)) the share of leaves within 17 units of the low end is below the average share. A grid solution is not yet a law on the numbers themselves; §6 lists this as a gap.

## 4. The runs (Observation)

[`no_stars.cpp`](no_stars.cpp), [`no_stars.sh`](no_stars.sh), [output](no_stars.out). Trees: a random tree (gw: uniform labelled; rec: each new node joins a random earlier one) in which 800 (last run: 2,500) nodes get 12 new leaves. Largest degree about 20. The program places the front (5 or 6 levels), then a few cut nodes, then the rest in small pieces,
choosing among a few random numbers the one that keeps what is left even (a new draw for the same tree if in the end a long length has no place); about 40% of all nodes are waiting leaves. Then the finish: the longest lengths first, each with a free number as near an end as possible; then exchanges (give a waiting leaf a number and a length, push out whoever had them, repeat).

| tree | front | draws | outcome |
|---|---|---|---|
| gw, 109,600 nodes, seeds 1, 2, 3, 4 | 2,916 longest lengths, 242 stars of 12 leaves | 2, 2, 1, 2 | **graceful**, all four |
| gw, 109,600 nodes, seeds 5, 6 | the same | 4, 3 | 2 and 4 edges missing after 5 minutes |
| gw, 230,000 nodes | 8,748 longest lengths, 728 such stars | 2 | 3 edges missing after 5 minutes |
| rec, 109,600 nodes (degree up to 32) | 2,916 | stopped | the longest lengths did not all get a place |

The program checks each labelling from the definition. For seed 4 a labelling from an earlier run was also checked by [a second program](no_stars_verify.py) that sees only the edges and the numbers.
The settings were chosen on these same trees (seeds 1 to 5), so this shows that the method can work, not how often it does.

What had to be right, each found by a failure: the half-width of the strip about 0.9 times the length of the front (wider or narrower strips left lengths near the front over); piece starts, second contacts with cut nodes, and leaves kept away from the ends. All failures but the last few leaves were **missing long lengths**, as Theorem 2 predicts. Once every long length had a
place, the exchanges came down to at most 4 missing edges of 38,000 to 84,000 each time, and to 0 in four of seven.

## 5. What is left of B: a finish with plain leaves

*Later the same day: Statement F has a complete, unrefereed proof in [`SWITCHES.md`](SWITCHES.md), by switches prepared beforehand. The text below is as it was written before.*

**Statement F (open).** *There is c > 0 such that for large n: let m ≥ n^(1−c) waiting leaves sit at nodes with numbers a₁, …, a_m, let Y be the free numbers and D the free lengths, |Y| = |D| = m, all three evenly spread in the sense of the tests of the base proof with the leaves' law of §3, and Σa + ΣY + ΣD even. Then each leaf can get a number of Y so that the
lengths |a_j − y_j| are exactly D.*

* **The parity condition is needed**, and it can be arranged as in the base (display (★) there).
* **Repair after the fact does not work for plain leaves.** Take a leftover (a, y, d) and k finished leaves, and look for a new assignment of all k+1. That is k+1 equations. A finished leaf is one of m, one parameter; so k parameters. Expected number of solutions about n^(−1). With cherries there was one more parameter each, which is why the base could repair.
* **Switches chosen beforehand do work, by count.** k leaves with free numbers and lengths not yet fixed have 2k parameters, against k+1 equations: about n^(k−1) switches for each leftover. So the route is a prepared absorber: set aside, before the random matching, small groups that can be completed in two ways. This is the method of
  absorption with a fixed pattern of few connections (Montgomery's; used for matchings in random-like triple systems by [Kwan](https://arxiv.org/abs/1611.02246), and for groups by [Müyesser and Pokrovskiy](https://arxiv.org/abs/2204.09666)). Not carried out here; those papers were not reopened for this page.
* The set must be random-like: for arbitrary sets such matching questions are NP-complete ([search](../../notes/lit_two_stars_31dec.md)).

## 6. What would follow, and the gaps

**Target (not proved).** *There is c > 0 such that every large tree with (1) two neighbouring nodes with 6 leaves each, (2) at least n^(1−c) nodes with 12 leaves each, no two adjacent, (3) at least 0.3·n leaves, (4) all degrees below n^(1/2−2γ), is graceful.* A random labelled tree has all four with probability tending to 1 (its share of nodes with 12 leaves tends to
about 10^(−14), tiny but fixed), so this would give: **almost every tree is graceful**. [Dumas](../../notes/papers_read_7.md) claims that by another route; not used here.

Gaps, in the order in which I would close them:
1. **F** (§5). The harder one.
2. **From the grid to the numbers** (§3): a law on whole numbers with every value at most P/n, exact up to a power of n. Two points need care: the numbers that lower levels leave free very near the ends (their total can be made as small as wished by taking the unit smaller), and the stretch of length 3^K behind the front where only every other place is free.
3. **The random placing with two laws.** The base proof uses symmetry of the pair law for inner nodes only, so I expect its §6 to go through with F_x, H replaced by one version for inner pairs and one for leaf edges. Not written.

## 7. Dead ends and side results

* *Hubs with consecutive numbers and consecutive leaves* (tried first, program not kept): stopped after 2D² − D − 1 lengths, for every D from 3 to 8. The gaps between leaf intervals are then one too short.
* *Without tripling*, a [search](no_stars_start.cpp) reached 400 lengths from two neighbouring nodes for D = 6, 7, 8, 9, 10, 12 with stars of exactly D leaves. So 12 is a convenience of the repeating block; the count in [TWO_STARS §8](TWO_STARS.md) (D ≥ 6) is not contradicted. The block search found nothing for D = 8 and 10 in 25 seconds each.
* *Trees without degree 6:* not touched. Theorem 2 is the constraint such a law must meet.
