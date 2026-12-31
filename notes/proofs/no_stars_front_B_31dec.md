# The longest lengths without big stars, and a law of graceful labellings (reader B, 31 Dec 2026)

First version [`NO_STARS.md`](../../src/blurred/NO_STARS.md), §§1–2 · [referee A](../../tools/meet/referee/no_stars_A.md) · own check [`no_stars_front_B_31dec_check.py`](no_stars_front_B_31dec_check.py) · pictures [script](../../src/figs/no_stars_front.py) · status: not set here.

## 0. The result

1. **Small parts supply exactly the longest lengths, as many as wanted.** Two neighbouring [nodes](../../GLOSSARY.md#node) with 5 and 6 further neighbours, some [stars](../../GLOSSARY.md#star) of 12 [leaves](../../GLOSSARY.md#leaf), and half as many single edges can be numbered so that their edges take the longest lengths with none missing, and a few shorter ones (Theorem 1). One block of 25 edges, tripled again and again, does it.
2. **Every graceful labelling obeys an inequality that pulls nodes of high degree towards the ends, on balance** (Theorem 2). It holds at every cut-off distance from the ends. It does not say that each such node, or even their average, is nearer the ends than the leaves (§2.2).

![the block of 25 edges, its tripling, a gracefully labelled tree of 61 nodes and its linear diagram](../../figures/no_stars_front.png)

*From the top: the block as arcs; the places it and its copies take; a tree of 61 nodes with a [graceful labelling](../../GLOSSARY.md#graceful-labelling) that contains all the parts at the smallest tripling (K = 1); its [linear diagram](../../GLOSSARY.md#linear-diagram). Same colour, same part. The script re-checks the labelling. The light grey part was completed by a random search and is not part of the theorem.*

**Method and credit.** Both proofs are elementary and written out in full; no step rests on a computation. The block of Theorem 1 was found by a [search](../../src/blurred/no_stars_block.cpp) and is verified here by hand. The case φ(t) = t of Theorem 2 is the usual bound of an edge's length by the two distances of its ends from the middle. No tripling construction of this kind, and no general form of Theorem 2, was found in a short search of summaries; perfect systems of difference sets have not been opened.

## 0.1 Words

| handle | plain meaning | example |
|---|---|---|
| graceful labelling | nodes numbered 0, …, N so that the N edges have the lengths 1, …, N, once each | path 0–2–1 |
| low i, high j | the number i; the number N − j | N = 60: high 7 is 53 |
| place of an edge | N minus its length. An edge from low i to high j has place i + j | N = 60: edge 4–52 has length 48, place 12 |
| start | the two neighbouring nodes u, v and their 11 further neighbours | grey in the picture |
| block | the 25 edges added at the smallest tripling | red, blue, orange |
| level k | 3^k copies of the block, numbers multiplied by 3^k and shifted by r < 3^k | level 1: star centres at low 12, 13, 14 |
| front | the start and all levels below K | all coloured nodes |
| distance t(x) | min(x, N − x): how far the number x is from the nearer end | N = 60: t(53) = 7 |

## 1. Theorem 1

**Theorem 1.** Let K ≥ 0 and N ≥ 20·3^K. Let a tree on N + 1 nodes contain, with no node in common,

* two neighbours u, v, together with 5 further neighbours of u and 6 further neighbours of v;
* 3^K − 1 nodes, each with 12 of its neighbours;
* (3^K − 1)/2 single edges;

and suppose the tree has no other edge among all these nodes. Then these 14·3^K − 1 nodes can be given different numbers from 0, …, N so that their 12.5·3^K − ½ edges have, each once, the lengths

> N − z for z = 0, 1, …, 12·3^K − 1, and N − 12·3^K − j for odd j < 3^K.

So the longest 12·3^K lengths are all used.

The "12 neighbours" need not be leaves of the tree; they may have further edges that lead out of the listed set. The last condition is needed for the statement as given: the length of an extra edge inside the set is not controlled.

### 1.1 The numbering

u gets low 0 and v gets high 0. The further neighbours of u get high 1, …, 5; those of v get low 6, …, 11. For each level k = 0, …, K − 1, with q = 3^k, and each r = 0, …, q − 1, take two of the stars and one of the single edges:

| part | centre | the 12 neighbours, or the other end | places |
|---|---|---|---|
| first star | low 4q + r | high tq + r, t = 8, …, 19 | sq + 2r, s = 12, …, 23 |
| second star | high 7q + r | low tq + r, t = 17, …, 27 and 30 | sq + 2r, s = 24, …, 34 and 37 |
| single edge | high 20q + r | low 15q + r | 35q + 2r |

The levels use (1 + 3 + … + 3^(K−1)) = (3^K − 1)/2 of each part, so 3^K − 1 stars and (3^K − 1)/2 single edges. The places column is i + j read off the two columns before it.

### 1.2 The places

The start has place 0 (edge uv), places 1, …, 5 (at u) and 6, …, 11 (at v).

The levels have the places {sq + 2r : s ∈ E, r < q}, where E = {12, …, 35, 37} has 25 members.

For a set A of whole numbers put Φ(A) = {3s + 2r : s ∈ A, r ∈ {0, 1, 2}}.

* Different s give disjoint triples {3s, 3s + 2, 3s + 4}: two such numbers that agree would need 3(s − s′) to be even and at most 4 in size, so s = s′. Hence Φ keeps disjoint sets disjoint.
* Φ([12, ∞)) = [36, ∞) without 37. The numbers 3s are the multiples of 3 from 36 on, 3s + 2 are the numbers of remainder 2 from 38 on, and 3s + 4 are the numbers of remainder 1 from 40 on. Only 37 is missed.
* So [12, ∞) is the disjoint union of E and Φ([12, ∞)). Applying this to itself K times, [12, ∞) is the disjoint union of E, Φ(E), …, Φ^(K−1)(E) and Φ^K([12, ∞)).
* By induction, Φ^k applied to {s} is {3^k s + 2r : r < 3^k}, each r once, since 3(3^k s + 2r) + 2r′ = 3^(k+1) s + 2(3r + r′) and 3r + r′ runs once through 0, …, 3^(k+1) − 1.

Hence Φ^k(E) is exactly the list of places of level k, each place once, and no two levels share a place.

What the levels do not take from [12, ∞) is Φ^K([12, ∞)) = {Qs + 2r : s ≥ 12, r < Q}, where Q = 3^K. In the stretch [Qs, Qs + Q), the member s supplies the even offsets 0, 2, …, Q − 1. Because Q is odd, the member s − 1 runs over into this stretch with the odd offsets 1, 3, …, Q − 2. So for s ≥ 13 the whole stretch is in the set, and in [12Q, 13Q) only the even offsets are. The set is therefore all numbers from 12Q on except 12Q + j with j odd, j < Q. The places taken by the front are its complement: everything below 12Q, and the places 12Q + j, j odd, j < Q. ∎ (places)

### 1.3 The numbers are all different

**Low numbers.** The start uses low 0 and 6, …, 11. Level k uses the low intervals [tq, tq + q) for t in

> A = {4, 15, 17, …, 27, 30},

each of them in full (t = 4: the centres; t = 15: the single edges; the others: the second stars). So level k uses x exactly when ⌊x/3^k⌋ lies in A.

**High numbers.** The start uses high 0, …, 5. Level k uses high x exactly when ⌊x/3^k⌋ lies in B = {7, 8, …, 20} (7: centres; 8, …, 19: the first stars; 20: the single edges).

*Inside one level* the intervals belong to different t, so they are disjoint.

*Two levels k < k + m.* Suppose both use x, and put t = ⌊x/3^k⌋. Then ⌊x/3^(k+m)⌋ = ⌊t/3^m⌋, so t and ⌊t/3^m⌋ lie in the same list.
* High: ⌊t/3^m⌋ ≤ ⌊20/3⌋ = 6, below every member of B.
* Low: ⌊t/3^m⌋ ≤ ⌊30/3⌋ = 10, and the only member of A up to 10 is 4. But ⌊t/3^m⌋ = 4 needs t in [12, 15) (m = 1) or t ≥ 36 (m ≥ 2), and A has no such member.

*The start against level k.* A clash means ⌊x/3^k⌋ lies in the list, for a start number x.
* High: x ≤ 5, so the quotient is below 7.
* Low: x ∈ {0, 6, …, 11}. The quotient is at most 11, so it would have to be 4, that is, x in [4·3^k, 5·3^k). For k = 0 this is x = 4, not a start number; for k = 1 it is [12, 15), and for k ≥ 2 it starts at 36 or later: no start number.

The start numbers on one side are different from each other. So all low numbers in use are different, and all high numbers are.

**Low against high.** A clash is i = N − j, that is, i + j = N. For K = 0 the largest i is 11 and the largest j is 5. For K ≥ 1, with q = 3^(K−1), the largest i is below 31q (t = 30) and the largest j below 21q (t = 20). So i + j ≤ 52q − 2 < 60q ≤ N.

So every place i + j is below N, every edge from low i to high j has length N − i − j > 0, and the numbers lie in 0, …, N. ∎

*Remark.* The same line shows that N ≥ 52·3^(K−1) − 1 is enough for K ≥ 1, and N ≥ 17 for K = 0. The check program finds that one less fails for K = 0, …, 9.

### 1.4 Why two neighbouring nodes at the start (a remark, not used)

A single star standing on its own cannot start the run. Let its centre be 0 with D leaves on the D highest numbers and no other edge. These take the places 0, …, D − 1. An edge of place D goes from low i to high D − i. It is not at the centre (i = 0 is excluded), and for 1 ≤ i ≤ D the number high D − i is one of the leaves, which has no other edge. So length N − D cannot occur. If the centre has further edges the argument does not apply.

## 2. Theorem 2

Write t(x) = min(x, N − x), and m = ⌊N/2⌋ for the largest possible distance. A function φ on {0, 1, …, m} is *concave and non-decreasing* if its steps φ(j + 1) − φ(j) are all ≥ 0 and never grow as j grows.

**Theorem 2.** Let G be any graph on the N + 1 nodes 0, …, N with N edges whose lengths are 1, …, N, each once (for instance a gracefully labelled tree), and let φ be concave and non-decreasing on {0, …, m}. Then

> Σ_x (deg x − 2)·φ(t(x)) ≤ −φ(m) − φ(0).

In particular, for every whole X with 0 ≤ X ≤ m: **Σ_x (deg x − 2)·min(t(x), X) ≤ −X**.

### 2.1 Proof

**One edge.** An edge xy of place z = N − |x − y| has t(x) + t(y) ≤ z. Take x < y.
* One end at most N/2 and the other at least N/2: t(x) + t(y) = x + N − y = z. Equality.
* Both ends at most N/2: z = N − y + x ≥ y + x, since N − y ≥ y.
* Both ends at least N/2: z = N − y + x ≥ (N − y) + (N − x), since x ≥ N − x.

**Two values of φ.** For whole a, b with a + b ≤ z ≤ N − 1,

> φ(a) + φ(b) ≤ φ(⌊z/2⌋) + φ(⌈z/2⌉).

If a and b differ by 2 or more, moving the smaller up by one and the larger down by one does not lower φ(a) + φ(b), because the step gained is at least the step lost. Repeat until they differ by at most 1: they are then the two halves of a + b. Since φ does not decrease, the halves of z give at least as much. Here ⌈z/2⌉ ≤ ⌈(N − 1)/2⌉ = m, so φ is defined.

**Add over the edges.** Each place 0, …, N − 1 occurs once. So

> Σ_x deg x · φ(t(x)) ≤ Σ_{z=0}^{N−1} [φ(⌊z/2⌋) + φ(⌈z/2⌉)] = R.

The even z = 2j give 2φ(j), the odd z = 2j + 1 give φ(j) + φ(j + 1).

**Compare with 2 Σ_x φ(t(x)).** Put S = φ(0) + … + φ(m).
* N odd, N = 2m + 1. Each distance 0, …, m belongs to two numbers, so 2 Σ_x φ(t(x)) = 4S. The places are 0, …, 2m: the even ones give 2S, the odd ones 2S − φ(0) − φ(m). So R = 4S − φ(0) − φ(m).
* N even, N = 2m. The distance m belongs to one number only, so 2 Σ_x φ(t(x)) = 4S − 2φ(m). The places are 0, …, 2m − 1: the even ones give 2(S − φ(m)), the odd ones 2S − φ(0) − φ(m). So R = 4S − φ(0) − 3φ(m).

In both cases R − 2 Σ_x φ(t(x)) = −φ(m) − φ(0). ∎

For the last line of the theorem take φ(j) = min(j, X): then φ(0) = 0 and φ(m) = X.

**Equality for φ(t) = t.** Then the step for two values of φ loses nothing exactly when t(x) + t(y) = z. By the three cases, equality holds exactly when every edge has one end at most N/2 and the other at least N/2.

**Both conditions on φ are used.** With φ(t) = t², which is not concave, or φ(t) = −t, which decreases, the inequality fails on small examples (check program).

### 2.2 What it does not say

![a tree of 7 nodes and its linear diagram, with each node's distance from the nearer end](../../figures/no_stars_balance.png)

N = 6, edges 0–6, 0–5, 1–5, 1–4, 2–4, 3–4: a graceful tree. Its only node with three neighbours is 4, at distance 2. Its leaves 6, 2, 3 are at distances 0, 2, 3, on average 5/3. So the high-degree node sits farther from the ends than the leaves do on average. What is true is the weighted sum: with X = 3 it is 2 − 0 − 2 − 3 = −3 ≤ −3.

## 3. What was checked by program

[`no_stars_front_B_31dec_check.py`](no_stars_front_B_31dec_check.py), standard library only, a few seconds. Nothing in §§1–2 depends on it.

* **Theorem 1,** K = 0, …, 9 (up to 275,561 nodes in the front), written from the statement and not from the first version's program: different numbers in 0, …, N and exactly the stated places, at N = 52·3^(K−1) − 1 (17 for K = 0), 20·3^K and larger; one below the first fails. At K = 2, changing any one number by 1 is rejected.
* **Theorem 2,** every graph with one edge of each length for N = 1, …, 9 (362,880 graphs at N = 9, of them 23,576 trees): no violation for any min(t, X) and for random concave non-decreasing φ with any φ(0); equality for φ(t) = t exactly as stated. The two controls are caught.
* The labellings in both pictures are re-checked by the [picture script](../../src/figs/no_stars_front.py).

## 4. Changes from the first version

* The hypothesis of Theorem 1 is stated as neighbours, not leaves, and the whole supply is named (both stars' kind *and* the single edges).
* Theorem 2 is stated for any graph with one edge of each length, without "linear between whole numbers" and without φ(0) = 0.
* The sentence "nodes with many neighbours must sit nearer the two ends than leaves do, at every distance" (§0 of the first version) is replaced: it is false as read (§2.2).
* §§3–7 of the first version (the linear programs, the runs, the finish) were not read by the referee or here, and nothing above uses them.
