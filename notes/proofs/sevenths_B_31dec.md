# Every tree on n ≥ 4 nodes has at least ⌈3n/4⌉ different edge lengths (reader B, 31 Dec 2026)

**Theorem.** Every tree on n ≥ 4 nodes can be numbered 0, …, n−1, each number once, so that its edges have at least ⌈3n/4⌉ different
lengths (length = difference of the two numbers). Computer-assisted.

The gluings, the labellings of the end pieces and the induction are [Rosa and Širáň's](https://doi.org/10.1002/jgt.3190190207)
(1995; read in the author's verified transcription), who proved 5n/7. This file is the writer's argument
([`FIVE_SEVENTHS.md`](../../src/blurred/FIVE_SEVENTHS.md)) rewritten after referee A
([report](../../tools/meet/referee/sevenths_A.md)). Own program: [`check_sevenths_B/`](check_sevenths_B) (`./run.sh`, under a minute;
[output](check_sevenths_B/run.out)); written without reading the writer's or referee A's programs.

## 0. Words

| word | plain meaning | example |
|---|---|---|
| bipartite numbering | colour the nodes in two colours, every edge joining two; one colour (the **low** one) gets 0, …, a−1 | path numbered 0–3–1–2 |
| size | how many different edge lengths | that path: 3 |
| Y | the 7-node tree: a middle node with three paths of two nodes | graceful: middle 0, the paths (1,4), (5,3), (6,2) |
| copy | a piece of tree hanging at a node z that is a Y joined to z by Y's middle node | |
| end tree E(q,r,s,t) | a node z with q paths of 3 nodes hung by their middle, r paths of 3 nodes hung by an end, s paths of 2 nodes, t single nodes | Y = E(0,0,3,0) |

## 1. Two gluings (their Lemmas 1 and 2)

Two moves keep the size. *Complement*, f → n−1−f, swaps which colour is low. *Reverse*: with a low nodes and b others, the low ones
get a−1−f and the others 2a+b−1−f. Each length d becomes n−d, and a low node numbered 0 goes to a−1.

**Join.** T₁, T₂ joined by an edge u₁u₂, each with a bipartite numbering. Complement f₂ if needed so that the low colours of T₁ and T₂
are the same colour of the joined tree. Keep f₁ on T₁'s low nodes, give T₂ the numbers f₂ + a₁, and T₁'s high nodes f₁ + n₂. This is
bipartite; lengths inside T₂ are unchanged (all ≤ n₂−1) and lengths inside T₁ grow by n₂ (all ≥ n₂+1). So **sizes add**.

**Share.** T₁, T₂ share only the node z, and f₁(z) = f₂(z) = 0. Reverse f₁ (z goes to a₁−1); then add n₂−1 to T₁'s high nodes and give
T₂ the numbers f₂ + a₁ − 1 (z gets a₁−1 both ways). Lengths in T₂ are unchanged (≤ n₂−1) and lengths in T₁ are ≥ n₂. So **sizes add**.

In the result z is numbered a₁−1. So if T₁ is a star centred at z (a₁ = 1), z is still numbered 0. This is used to share more than once.

## 2. The end pieces (their Propositions 3, 4, 5)

Put T(s) = ⌊(5s+1)/3⌋. Let α(q,r) = ⌈7(q+r)/3⌉ − θ if r ≤ 2q+1, and ⌈2q + 5r/2⌉ − θ if r ≥ 2q+2, where θ = 1 if r is even and
positive, else 0.

**s paths of two nodes, z–vᵢ–wᵢ: size T(s), z numbered 0.** Let s = 3h+δ, δ ∈ {0,1,2}. Number z with s, vᵢ with 2s+1−i, and wᵢ with
i+h (i ≤ h), i−h−1 (h < i ≤ 2h+1), i−1 (i > 2h+1). The lengths at z are 1, …, s. The lengths vᵢwᵢ are: every integer of
[3h+2δ, 5h+2δ] (from the first two ranges, which interleave), and even numbers below 2h+2δ, already counted. The count is 5h, 5h+2,
5h+3, which is T(s). Now reverse.

**E(q,r,0,0): size α(q,r), z numbered 0.** Middle-hung paths: z joined to xᵢ, and xᵢ to u₂ᵢ₋₁ and u₂ᵢ. End-hung: z–yᵢ–vᵢ–y′ᵢ.
Number z = u₀ and uⱼ with 2q+r−j (0 ≤ j ≤ 2q), vᵢ with r−i, xᵢ with 2q+r+i, yᵢ (i ≤ r) with 3q+r+i. The far ends y′ᵢ get
3q+2r+i, except when r ≥ 2 is even: then y′ᵢ gets 3q+2r+i+1 for i < r and y′ᵣ gets 3q+2r+1. Lengths:
* at z: 1, …, q+r;
* inside the middle-hung paths: 3i−1 and 3i, so all numbers ≤ 3q not of the form 3i+1;
* inside the end-hung paths: 2r−θ different numbers, all above 3q. For r odd these are 3q+2i and 3q+r+2i (i ≤ r), of opposite parity.
  For r even they are 3q+2i (i ≤ r) and 3q+r+2i+1 (i ≤ r−1); the last edge repeats one of them.

If r ≤ 2q+1, the first set meets only the second, in ⌊2(q+r)/3⌋ numbers: size 3(q+r) − θ − ⌊2(q+r)/3⌋. If r ≥ 2q+2, it contains the
second set (2q numbers) and meets the third in the numbers 3q+2i ≤ q+r, of which there are ⌊r/2⌋−q: size 2q + ⌈5r/2⌉ − θ. Now reverse.

**E(q,r,s,t): size ≥ α(q,r) + T(s) + t.** Share: the star of t leaves (first, so z stays 0) with E(q,r,0,0); then the result with the
s paths.

## 3. k copies and s paths of two nodes at z, z numbered 0

Colour z and the second node v of every path (2-node paths and the three paths of each copy) one colour: a = 1+s+3k nodes. The other
colour has b = s+4k. Give the first colour a−1−x and the other a+y; an edge then has length x+y+1. So **count values of x+y**.
Take x(z) = 0, and:

| branch | node joined to z: y | its v: x | leaf beyond v: y |
|---|---|---|---|
| i-th 2-node path (i = 1..s) | i−1 | i (v is the leaf) | — |
| j-th copy (j = 1..k), its path h = 1,2,3, m = 3(j−1)+h−1 | the copy's middle: s+j−1 | s+m+1 | s+k+π(m) |

π(m) = m for k odd and (m+1) mod 3k for k even. So x runs over 0..a−1 and y over 0..b−1, each once. The values of x+y:
* edges at z: Z = {0, …, s+k−1};
* 2-node paths: the odd numbers below 2s;
* middle to v: 2s+u for all u ≤ 4k with 4 ∤ u;
* v to leaf: 2s+u for u = k+1+m+π(m), which is k+1, k+3, …, 7k−1 (k odd), or k+2, …, 7k−2 and 4k (k even).

Let U be the set of all the u. In [1,4k] it has everything except the multiples of 4 that are ≤ k: 4k−⌊k/4⌋ numbers. Above 4k it has
the even numbers from the last line: (3k−1)/2 of them (k odd), 3k/2−1 (k even). The odd numbers below 2s are below 2s+U.

**Lower bounds.** |U| ≥ 21k/4 − 1.
* k ≤ s: Z lies below 2s, and there are at least (s−k)/2 odd numbers in [s+k, 2s) outside Z. Size ≥ **23k/4 + 3s/2 − 1**.
* k > s: Z contains the odd numbers and meets 2s+U only in u ≤ k−s−1 with u ∈ U, at most 3(k−s)/4 numbers. Size ≥ **11k/2 + 7s/4 − 1**.

**Exact size S(k) at s = 0.** Here Z = {0, …, k−1}, and U ∩ [1,k−1] has (k−1) − ⌊(k−1)/4⌋ numbers. So
|Z ∪ U| = k + |U| − (k−1) + ⌊(k−1)/4⌋ = (number above 4k) + 4k + 1 − [4 divides k]. That is S(k) = (11k+1)/2 for k odd and
11k/2 − [4 divides k] for k even. Hence S(k) ≥ ⌈3(7k+1)/4⌉ **for every k except 2 and 4**, by hand: for k odd since
(11k+1)/2 ≥ (21k+3)/4; for even k ≥ 8 since 11k/2−1 ≥ (21k+3)/4; and S(6) = 33 = ⌈129/4⌉.

Finally reverse: z was numbered a−1, so it is now numbered 0.

**k = 2 and k = 4** have other numberings with z = 0 and sizes 12 and 22, which suffice. Nodes listed as z, then each copy as
middle, v, leaf, v, leaf, v, leaf (check by hand):
* k = 2: 0; 13,3,7,1,12,4,11; 8,6,9,2,14,5,10.
* k = 4: 0; 25,6,15,9,20,10,16; 24,3,27,1,21,5,18; 26,4,22,8,28,12,17; 19,11,13,2,23,7,14.

## 4. The induction

**Claim.** Every tree T ≠ Y on n ≥ 4 nodes has a bipartite numbering of size ≥ ⌈3n/4⌉.

n ≤ 14: **machine** (5,443 trees). Let n ≥ 15. Call an edge *good* if both sides have at least 4 nodes and neither side is the tree Y.

**Case 1, there is a good edge.** Join the numberings of the two sides: ⌈3a/4⌉ + ⌈3b/4⌉ ≥ ⌈3n/4⌉. ∎

**Case 2, every edge has a side of at most 3 nodes.** Point each edge to its larger side (n ≥ 15, so exactly one side is small). A
tree directed this way has a node z with every edge pointing in: all branches at z have ≤ 3 nodes. So T = E(q,r,s,t). Go to §5(a).

**Case 3, some edges have 4 or more nodes on both sides, and none is good.** Take such an edge ya, with the side X containing a
isomorphic to Y; the other side has n−7 ≥ 8 nodes.
* a is the middle c of X. If not, a lies on a path c–v–w of X with a = v or w. Cut cv: one side is X without v, w (5 nodes), the other
  has n−5 ≥ 10 nodes. That edge is good. So every such X is a **copy**.
* Two different copies X (at z, middle c) and X′ (at z′, middle c′) are disjoint: two branches of a tree are nested, disjoint or
  together everything; equal sizes rule out proper nesting, and n ≥ 15 > 14 rules out covering.
* z is not in X′: if it were, the edge cz leaves X′, so z = c′ and c = z′, and T is just X ∪ X′ (14 nodes). Likewise z′ ∉ X.
* z = z′. Otherwise take an edge on the path from z to z′: one side contains z and X, the other z′ and X′, each ≥ 8 nodes: good.

So all copies hang at one node z, and there are k ≥ 1 of them. Every other branch B at z has ≤ 3 nodes: if |B| ≥ 4, the edge zB has
B on one side and z plus a copy (≥ 8 nodes) on the other, so it is not good only if B is Y, and then B is a copy by the first point.
So T is z with k copies and q, r, s, t small branches, n = 1+7k+3q+3r+2s+t. Go to §5(b–d). ∎

With §5 this proves the claim. Y is graceful (6 lengths, and ⌈21/4⌉ = 6). **So every tree on n ≥ 4 nodes has ≥ ⌈3n/4⌉ lengths.** ∎

## 5. The centre trees

Write p = q+r. Two facts:
(i) α(q,r) − 9p/4 ≥ max(−3/4, p/12−1). For r ≤ 2q+1, α ≥ 7p/3 − θ; for r ≥ 2q+2, α − 9p/4 ≥ (r−q)/4 − θ ≥ p/12 − θ. That gives
p/12−1, which is ≥ −3/4 for p ≥ 3; for p ≤ 2 check α(0,0)=0, α(1,0)=α(0,1)=3, α(2,0)=α(1,1)=5, α(0,2)=4.
(ii) T(s) ≥ 3s/2 and T(s) − 3s/2 ≥ s/6 − 1/3.

**(a) k = 0.** n = 1+3p+2s+t. By (i), (ii): α + T(s) + t − 3n/4 ≥ (p+2s+3t−25)/12. So §2 suffices unless p+2s+3t < 25. The
exceptions with n ≥ 15: **machine** (308 trees, largest n = 59; a numbering of each is found and re-checked). Y is not among them
(n = 7).

**(b) p = 0, k ≥ 1.** Share the numbering of the k copies (§3, or the two lists) with that of E(0,0,s,t) (z = 0 by §2, star first).
The size is at least ⌈3(7k+1)/4⌉ + T(s) + t ≥ 3(7k+1)/4 + 3(2s+t)/4 = 3n/4. ∎

**(c) p ≥ 1, k ≥ 10.** Share §3 (k copies, s paths) with E(q,r,0,t) (z = 0: star first). Here 3n/4 = (21k/4 + 3s/2) + 9p/4 + 3t/4 + 3/4.
§3 exceeds 21k/4 + 3s/2 by at least k/2−1 (k ≤ s) or (k+s)/4−1 (k > s), so by at least 3/2; α falls short of 9p/4 by at most 3/4;
the t leaves give t. The total is ≥ 3n/4. ∎

**(d) p ≥ 1, k ≤ 9.** Either the share of (c) is big enough, or *join* the k copies one by one to E(q,r,s,t) (edge z–middle; Y has a
bipartite numbering of size T(3) = 5): size 5k + α + T(s) + t. By (i), (ii) the join minus 3n/4 is at least (p+2s−25−3k)/12, so it
works when p+2s ≥ 52. In the box k ≤ 9, p+2s ≤ 51, both formulas fail for t = 0 in **363** quadruples (k,q,r,s) (using the computed
size of §3; 918 with its lower bounds), at most 83 nodes. **Machine:** each has a numbering with z = 0 of size ≥ ⌈3n/4⌉. The t leaves
are then added by sharing with their star, which adds t ≥ 3t/4. And if a formula holds at t = 0 it holds for every t. ∎

## 6. What is machine-only

| list | how many | replaced by hand? |
|---|---|---|
| all trees on 4–14 nodes except Y | 5,443 | no |
| end trees (k = 0, n ≥ 15) that §2 misses | 308 | no |
| (k,q,r,s) that both formulas of §5(d) miss | 363 | no |

Each entry only needs one numbering, which the program finds by search and a separate function re-checks. The numberings for k = 2, 4
are printed above, and the exact size at s = 0 is proved in §3, so neither is machine-only. *Lead, not used:* joining only j of the
copies and keeping k−j in §3 cuts the third list from 363 to 264.

## 7. What the program also checks

The sizes of §2 (s ≤ 400; q, r ≤ 40) and of §3 (k ≤ 60, s ≤ 100) are built and measured. The whole argument is run as an algorithm
(it asserts the case analysis of §4 and re-checks every numbering) on all 75,690 trees with 15–17 nodes, 6,630 centre trees and 1,500
random trees up to 300 nodes; every branch of §5 is taken. Controls that must fail, and do: Y with 6 lengths in a bipartite numbering
(exhaustive); a share without its shift; a repeated number; §3 without π for even k; α claimed one larger; Y through the formulas.

## 8. Answers to referee A

| A's point | here |
|---|---|
| 363 or 918 | both, said in §5(d): 363 with computed sizes, 918 with the bounds (rounded up); both reproduced |
| exact size at s = 0 had no count | §3 has the count, for every k; only k = 2, 4 are short, and their numberings are printed |
| case 3: neither attaching node in another copy | §4, third point |
| "349" | 349 is all the missed end trees besides Y, at any n; only the 308 with n ≥ 15 are needed |
| Rosa–Širáň Propositions 3 and 5 not read | read; their statements match what the writer used; re-proved in §2. Their Theorem 14 rests on a 40-tree lemma left to the reader, which is not used here |
