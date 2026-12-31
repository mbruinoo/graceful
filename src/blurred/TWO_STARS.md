# From nearly graceful to graceful: an exact theorem for trees with two big stars

[Brief](../../notes/briefs/2026-12-31_from_near_to_exact.md) · program [`exact.cpp`](exact.cpp), runs [`exact.sh`](exact.sh), results [`exact.out`](exact.out) · picture [`src/figs/exact.py`](../figs/exact.py)

## What is found

**Theorem (written out below; unrefereed, 31 Dec 2026).** There are constants c > 0 and n₀ such that every tree on n ≥ n₀ nodes with the three properties below is **graceful**.

1. Two nodes u and v have at least n^(1−c) leaves each.
2. At least n^(1−c) other nodes have two or more leaves each.
3. Every other node has at most n^(1/5) neighbours, and u and v have at most n^(1/5) neighbours that are not leaves.

This is error 0, not n^ε. The rest of the tree can be anything and can be almost all of the tree. The constants are not computed.

**In one sentence each.** *Finish:* a leaf of a node numbered 0 has length equal to its number, a leaf of a node numbered M has length M minus its number, so those two stars fill any pair {y, M−y} either way; a node numbered a takes two leaves y and a−y at no cost; and a few left-over numbers and lengths are repaired one at a time, with many choices each.
*Rest:* put every other edge in the strip |x + y − M| < w. Then numbers and lengths are used evenly everywhere except in two corners, and the leaves of u and v make up exactly those corners.

**Consequence.** Take any tree on m nodes with at most m^(1/6) neighbours per node and at least δm nodes with two or more leaves. Hang between δm and m/δ further leaves on each of any two nodes. For m ≥ m₀(δ) the result is graceful.

**Next to the literature.** [Liu, arXiv:2612.24069](https://arxiv.org/abs/2612.24069) (preprint; [our notes](../../notes/papers_read_6_liu.md)) hangs leaves on two nodes of *any* tree: at least 1680n + 2549 on each (or, on any set of nodes, 10^1500 times the core); here they may be a vanishing share, with conditions 2 and 3 on the core. Dumas, *Almost all trees are graceful* (preprint, unchecked by us; [our notes](../../notes/papers_read_7.md)) asks for many pendant paths of two edges and many nodes of degree 8 or more, and needs no big stars.
The identity "leaves y and a−y at a" is Liu's direct pair, and the leaf at 0 that pays for itself is in [Superdock, arXiv:1403.1564](https://arxiv.org/abs/1403.1564), Lemma 5.4. Placing a tree at random, node by node, while keeping what is left even is the method of [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577). The claims for all large trees ([map](../../notes/large_trees_claim_map_27dec.md)) are not used; if right, they contain this theorem.

![A small tree with its line, and the strip](../../figures/exact.png)

*Left and middle: a real tree, u = 0, v = 14. Node 9 takes leaves 2 and 7. The pairs {2, 12} and {5, 9} are then half used, and the other halves go to u and v. Right: the strip.*

**Run.** The program follows the proof and checks each result from the definition; see §7.

## Words

| handle | plain meaning | example |
|---|---|---|
| rest | the tree without the leaves of u and v and without two leaves at each chosen node | dark edges in the picture |
| cherry | one of the q chosen nodes that keeps two leaves in reserve | node 9 |
| fold pair | the numbers y, M−y together with the lengths y, M−y | {2, 12} |
| zone Z | the fold pairs kept free for the finish | |
| corner | leaves of u and v placed in advance to supply the longest lengths | |
| cut node, piece | few nodes removed so that small pieces remain, each touching at most two of them | |
| slack | share of numbers (and lengths) the rest leaves unused | |

## 1. The finish (no probability)

Let u have number 0 and v number M, with M **even**. Let Z be a set of numbers closed under y → M−y, without 0, M/2, M. Everything is numbered except the leaves of u, v and the cherries; the free numbers are Z ∪ Y₀, the free lengths Z ∪ D₀, and |Y₀| = |D₀| = r (this equality is forced by counting).

**Two rules.**
* *Pair.* If a fold pair is untouched, both its numbers can go to u (lengths y, M−y) or both to v (lengths M−y, y).
* *Half pair.* Suppose the number y of a fold pair has been used, together with the length y (type u) or the length M−y (type v). Type u leaves number M−y with length M−y: a leaf of u. Type v leaves number M−y with length y: a leaf of v.

**A cherry on a.** If a ≥ M/2, use y and a−y: the lengths are a−y and y, both halves of type u. If a < M/2, use y₁ + y₂ = M + a: the lengths are y₁−a = M−y₂ and y₂−a = M−y₁, both of type v. One free number either way.

**A repair: remove y₀ ∈ Y₀ and d₀ ∈ D₀ using two cherries a, b.** Take t ≡ d₀ (mod 2) and

> a = (M − d₀ + t)/2,  y₁ = (M + d₀ + t)/2,  b = y₀ ± t.

| edge | length | why it is allowed |
|---|---|---|
| a – y₁ | d₀ | the wanted length |
| a – t | (M − d₀ − t)/2 = M − y₁ | half pair y₁, type v |
| b – y₀ | t | the wanted number; half pair t, type u |
| b – b/2, for b even | b/2 | half pair b/2, type u |

If b is odd, join two such repairs. With b < b′ both odd, give b the leaf y₃ = (b+b′)/2 and b′ the leaf y₄ = (b′−b)/2. Their lengths are y₃ − b = y₄ and b′ − y₄ = y₃: two half pairs of type u.

**The number of odd b is even exactly when** (★) Σ (1 + deg x)·(number of x), over the nodes x of the rest with deg the degree in the whole tree, is even. Indeed b ≡ y₀ + d₀ (mod 2). So Σ b ≡ Σ Y₀ + Σ D₀, which is the sum of all numbers and lengths used by the rest and the corner. A corner leaf adds number + length, which is 2·number or M, so even. The lengths of the rest add up to Σ deg·number (mod 2), and a cherry's two missing leaves do not change its degree mod 2. Here v has the even number M and u has 0, so their degrees do not matter.

**Count at the end.** All half pairs of type u come in even number (2 per repair, 2 or 0 per cherry). So if the corner gives u a number of leaves of the same parity as its total, an even number of leaves of u is still missing. Fill them with whole pairs and give the other pairs to v. The totals agree because the number of nodes is n. So the finish works if every repair and every cherry can be given its own fold pairs, the repairs their own cherries, and u, v have enough leaves. ∎

*Avoid by pairing:* y₀ + d₀ = M would make y₁ and b/2 halves of the same pair when b = y₀ − t. Choose the bijection Y₀ → D₀ without such partners. All other coincidences between a, b, t, y₁, b/2 (and between y₃, y₄ and the rest, once at most 8 values of the first b are excluded) happen for at most a constant number of t.

## 2. The strip

Fix w and z₀ < w. Let k(x, y) = 1/w if x ≠ y are in [0, M], |x + y − M| < w and M − |x−y| > z₀; otherwise 0. Put h(x) = ½ Σ_y k(x, y), and b(ℓ) = Σ k over the unordered pairs with |x−y| = ℓ. Counting, with t = min(x, M−x) and z = M − ℓ, up to O(1/w):

> b(ℓ) = min(z, w)/w for z > z₀, and 0 for z ≤ z₀.
> h(x) = 1 for t ≥ w; ½(1 + t/w) for z₀ ≤ t ≤ w; between ½(1 − z₀/w) and ½(1 + z₀/w) for t < z₀.

(For given ℓ the sum x + y runs over the numbers of one parity in [ℓ, 2M−ℓ] within w of M: min(z, w) of them.)

So an edge law k uses each node number with weight h and each length with weight b. What is missing, 1 − b(M−y) =: c(y), is given to the **corner**: for y < w, a leaf of u with number M−y or a leaf of v with number y. *Both have length M−y.* With each choice made half the time, the number y (and M−y) is left with weight 1 − c(y)/2 = ½(1 + b(M−y)), which equals h for t ≥ z₀ and differs from it by at most z₀/(2w) for t < z₀. **This match is the whole reason for the two stars.** Also n′ := Σ h = Σ b exactly, and n′ = M − O(w).

## 3. Set-up

Let ε = n^(−c), and let K stand for absolute constants that may change. "Bounded" means at most n^(Kc). Put

> w = ⌈ε²n⌉,  q = ⌈ε³n⌉ cherries,  β = ε¹²,  η = ε¹³,  z₀ = ηw.

**Special nodes.** *If u and v are neighbours:* v = M with M = n−1 or n−2 even, and if M = n−2 the number n−1 is a leaf of u.
*If not:* one of u, v, call it u, has a neighbour x ≠ v that is not a leaf and has a neighbour x′ ∉ {u, v}. (Otherwise the only non-leaf neighbour of each is one common node of degree 2, and the tree has no node for property 2.) Let M ∈ {n−3, n−4} be even; v = M, x = M+2, x′ = 2, and the other numbers above M are leaves of u. The lengths u–x and x–x′ are M+2 and M, and the leaves of u have length = number, so all lengths ≥ M are used once. Length M−2 is used by a leaf M−2 of u, or by the edge x′v if there is one. If xv is an edge, its length is 2. All special numbers except the leaves are even.
The q cherries are any nodes with two or more leaves other than u, v, x.

**The rest** has m nodes. It contains all n^(1−c) nodes of property 2, so m ≥ εn, and m ≤ n − 2εn.

**Random start.** Let ξ = (m + βn)/n′. Since n′ ≥ n − 2ε²n − 5, the number ζ := 1 − ξ is at least ε, and ξ ≥ ε. Independently for each fold pair {y, M−y}, y < M/2: with probability ζ put it in Z. Otherwise, with probability c(y), use the length M−y for the corner, by u or by v with probability ½ each. Everything not in Z and not in the corner is **available** to the rest. Change one corner leaf from u to v if needed, so that u's corner leaves have the parity of all its leaves. So a number x is available with probability a(x) = ξ(1 − c(t)/2), and a length ℓ with probability ξ·b(ℓ); different fold pairs are independent.

## 4. The order of placing the rest

**Cut nodes.** Root the rest, let L = n^(3/10), take a deepest node whose remaining subtree has more than L nodes, cut it, and go on. Add the special nodes, and all nodes where two paths between cut nodes branch. This gives a set S with |S| ≤ 3n^(7/10). The components outside S ("pieces") have at most L nodes, and each touches at most two nodes of S. There are at most n^(9/10)·3 pieces.

**S first.** Place the non-special nodes of S one by one on available numbers in [M/4, 3M/4], so that the edges to the at most 5 neighbours already placed get different available lengths. There are at least n^(1−Kc) choices each time, by §5 at the start, and only O(n^(7/10)) are spoiled.

**Then piece after piece.** After i pieces with m_i nodes in total define

> A_i(x) = a(x) − m_i h(x)/n′,  B_i(ℓ) = b(ℓ)(ξ − m_i/n′),  s_i = ξ − m_i/n′ ≥ β.

Since |a − ξh| ≤ ξη and η ≤ β/16 (for n large), A_i ≥ h·s_i/2. So 1/A and 1/B are bounded.
In a piece, start at a node touching S and go outward. The first node gets the available number y with probability proportional to h(y)/A(y). A child of a node on x gets the available number y, with |x−y| available, with probability proportional to k(x, y)/(A(y)·B(|x−y|)). For a node that touches a cut node on number g, the length |y−g| must also be available, different from the others, and the weight gets the further factor 1/B(|y−g|). (If g is a special number, y with M − |y−g| ≤ z₀ is excluded.) Condition on the event G that no number and no length is used twice inside the piece.

## 5. What is tracked

A **test** is Φ = Σ_j κ_j Π_{e ∈ E_j} f_e, with κ_j ≥ 0, Σ κ_j ≤ 4, each κ_j at most n^(−1+Kc). Here E_j is a set of at most 6 different numbers and lengths, each lies in at most 6 of the E_j, and the factor f_e is one of

* 1[e available]/A_i(e) or 1[e available]/B_i(e);
* 1[e ∈ Z], fixed from the start;
* for a number e: V(e) = 1[e holds a cherry] + 1[e available]·ρ_i h(e)/(n′ A_i(e)), where ρ_i is the number of cherries in pieces not yet placed. (Only cherries in pieces are counted.)

The **ideal value** Φ° replaces the factors by 1, ζ, ρ₀h(e)/n′. Terms j whose elements coincide or lie in the same fold pair are left out; there are O(1) of them in each case.

Tests used, for all x, ℓ, g, g′:

| test | ideal | use |
|---|---|---|
| F_x: over y, weight k(x, y), y and \|x−y\| available; also with one or two further lengths \|y−g\|, \|y−g′\| | 2h(x), or at least ¼ | normaliser of the step |
| the same with y even, or y odd | about half | parity |
| H_ℓ: over pairs with \|x−y\| = ℓ, weight k/b(ℓ), x and y available; also with further lengths \|x−g\|, \|x−g′\| | 1, or the same sum without excluded y | use of the length ℓ |
| R: over x, weight h(x)/n′, x available | 1 | total weight |
| D_z: over the lengths with M−ℓ ≤ z, weight b/n′ | at most 1 | left-over long lengths |
| the repair tests: over t, weight 1/n, for given y₀, d₀, sign (and given earlier b, second y₀, d₀, sign): t, y₁, b/2 ∈ Z (or t, y₁, y₃, y₄ ∈ Z), V(a), V(b) | §6 | repairs |

There are at most n^K tests.

**Lemma.** With probability 1 − o(1), |Φ_i − Φ°| ≤ n^(−1/20) for all tests and all i.

*Start.* The start is a function of independent fold pairs, each of which changes Φ by at most n^(−1+Kc). By McDiarmid's inequality all tests are within n^(−2/5) of the ideal value. (The factor 1/A₀ = 1/a makes the mean exact; the exceptional elements 2, M−2, M/2, which are not drawn at random, cost O(n^(−1+Kc)).) Placing S changes O(n^(7/10)) elements, so all tests by at most n^(−3/10+Kc).

*One step.* Let C be the next piece and E the largest error of a test before it.

(i) *Each number has probability at most n^(−1+Kc) for each node, given all earlier nodes.* The normalisers are F-tests, so at least ⅛ by E small. Hence given numbers for j different nodes of the piece have probability at most n^((−1+Kc)j). It follows that P(not G) ≤ L²n^(−1+Kc), that P(a given element is used, and not G) ≤ |C|·L²·n^(−2+Kc), and that P(two given elements are both used) ≤ |C|²n^(−2+Kc).

(ii) *The law of every node.* The weights W(x, y) = k(x, y)1[x]1[y]1[|x−y|]/(A(x)A(y)B(|x−y|)) are symmetric. So the law π*(x) proportional to Σ_y W(x, y) = 1[x]F_x/A(x) is kept exactly by one step. If a parent has law f·π*, its child has law f′·π*, where f′(y) is an average of f. **So an error in f does not grow with the depth.** The first node has the law h/A times a length factor, and its children have law (1 ± KE)π* by the F-tests with a further length. The same holds at the second touching node. By the test R, every node not touching S is on y with probability 1[y]·h(y)/(A(y)n′)·(1 ± KE).

(iii) *Lengths.* By (ii) and the tests H, an edge between two nodes of the piece has length ℓ with probability 1[ℓ]·b(ℓ)/(B(ℓ)n′)·(1 ± KE), including edges whose upper end touches S; the at most two edges down to a touching node, and those to S, have it with probability at most n^(−1+Kc).

(iv) *Drift.* The factor 1[y]/A(y) is multiplied on average by (1 − |C|h/(An′)(1 ± KE))·(1 + |C|h/(An′) + O(|C|²n^(−2+Kc))). As h/A ≤ 2/s_i, this is 1 ± KE|C|/(s_i n′), up to the errors of (i) and of touching nodes. The same for lengths, with b/B = 1/s_i. For V: an available number e gets a cherry with probability |C∩Q|h/(An′)(1 ± KE), is lost with probability |C|h/(An′)(1 ± KE), and ρ_i/A_i changes by −|C∩Q|/A + ρ_i|C|h/(A²n′) up to second order. The three contributions add up to zero up to the same relative error. (For relative errors, note that all tests entering (ii), (iii) have ideal value at least ¼.) So on average

> E grows by at most K·E·|C|/(s_i n′) + errors that add up, over all pieces, to at most n^(Kc)(n^(−1/10) + L²/n).

Touching nodes account for n^(9/10)/n, and pieces at special nodes for 4n^(1/5)L/n.
Since s_i goes linearly from ξ to about β, Σ |C|/(s_i n′) ≤ ln(1/β) + 1. So the factor from the first term is at most (1/β)^K = n^(Kc).

(v) *Noise.* One piece changes a test by at most |C|n^(−1+Kc), so the sum of squares is at most Ln^(−1+Kc) = n^(−7/10+Kc). By Azuma's inequality the deviation exceeds n^(−3/10) with probability at most exp(−n^(1/20)), for each test.

Together: errors at most n^(−1/10+Kc) ≤ n^(−1/20) once c is small. Stop the process at the first violation; the bound shows it never comes. ∎

**Parity (★).** The special nodes in the rest have even numbers, so only the other nodes of even degree (in the whole tree) matter. If there are none, (★) holds. If one is in a piece, place that piece last. When the last node of even degree in it is placed, both parities have probability at least ¼ by the parity tests, and nothing later matters. So (★) holds with probability at least ¼ − o(1). (P(not G) is o(1) in this one piece.) If all are in S, choose the parity of the last one when placing S.

So there is a placement of the rest with (★) and the Lemma.

## 6. The finish goes through

The rest uses m numbers. By the test R and the Lemma, the left-over sets have r between βn/2 and 2βn elements. Order D₀ by z = M − d, smallest first (longest length first); z > z₀ always, because b = 0 below. By D_z, at most

> 2β·z²/w + n^(19/20+Kc) (z ≤ w), or 2βz + n^(19/20+Kc) (z > w)

left-over lengths have M−d ≤ z.

**Repairs.** Let t run over 1 ≤ t ≤ min(z, n/8) with t ≡ d₀; take b = y₀ + t if y₀ ≤ M/2 and y₀ − t otherwise. Then a, y₁, b, b/2 (or y₃, y₄) are in range. The ideal number of good t is at least z·ζ⁴·(ρ₀/(4n))²/K ≥ z·ε¹⁰/K, since ρ₀ ≥ q/2. The Lemma changes it by at most n^(19/20), much less than z₀ε¹⁰. Each earlier repair spoils at most K values of t. For z ≤ w there are at most Kβz + n^(19/20+Kc) of these, and β = ε¹² is much smaller than ε¹⁰. For z > w the same. So a choice is always left. (Repairs with odd b are paired in this order; the partner's y₀, d₀ are known when the first b is chosen, so the 8 bad values can be avoided. Here V(a) at the end is 1 for a cherry, and at most n^(−1+Kc)·(cherries at S) otherwise, that is 0: ρ = 0 when all pieces are placed.)

**Cherries.** q − 2r ≥ 0 cherries remain. One on a has at least M/2 − 2 candidates y, of which about ζ² ≥ ε² are good at the start (this count depends only on Z). All repairs and cherries together spoil at most K(q + r) ≤ Kε³n. So a choice is left.

**Stars.** The corner uses at most 3ε²n leaves, the half pairs at most K(q + r). Both are less than the εn leaves of u and of v. By §1 the labelling is completed, and it is graceful. ∎

*The consequence* is the case n = m + (added leaves): both stars and the cherries number at least a constant share of n, and the degrees are at most m^(1/6) ≤ n^(1/5).

## 7. What the program shows

[`exact.cpp`](exact.cpp) does §§1–6 with practical constants, and then rebuilds all edges from the finished numbering and checks numbers, lengths and leaf counts. Four kinds of rest: random recursive (rec), binary (bin), degree at most 5 (deg5), long and thin (path2). Results in [`exact.out`](exact.out):

| runs | outcome |
|---|---|
| 1,000,000 to 2,000,000 nodes, a quarter of the nodes at each star, a tenth cherries | 12 of 12 graceful, over the four kinds of rest; 15,000 to 49,000 repairs each, the fewest choices for a repair between 3 and 14, the mean 200 to 1,300 |
| 2,000,000 nodes, a fifth at each star, 8% cherries | rest placed, but **stuck** early in the repairs in both runs (no choice left for a long length) |
| control: 40,000 nodes | **stuck** while placing the rest |
| control: 1,000,000 nodes with five to seven times fewer spare numbers | **stuck** while placing the rest |

While the program was being set up, the long thin rest also got stuck in three runs with 1.5% spare numbers, just before the end of placing it. One of the 12 above has 1.5% too and went through; the others of that kind have 2.5% to 3%. The case "u and v are neighbours" is in the proof and not in the program.

What the runs do not test: the exponents, and the Lemma's rates. They do test the identities, the parity rule, the strip with its corners, and that the pieces fit together.

## 8. The coarse pass, and what is still missing for every large tree

| route of the brief | first obstacle met |
|---|---|
| 1. Leave a reserve | Leaves with *different* parents, one each: a repair by k of them has k unknowns and k conditions, so about a constant number of solutions. Two leaves at the *same* node have one free number. With two stars to absorb the halves, this closes. |
| 2. How precise | Lengths need not be all different by accident: slack β may be a small power, if β is small against (cherries/n)²·(zone)⁴. The longest lengths are the real difficulty (below). |
| 3. Easiest exact class | The theorem above. |

**Why the longest lengths are hard: a small lemma.** *In a graceful labelling with largest number N, let t(x) be the distance from the number of x to the nearer end. Then Σ (deg x − 2)·t(x) ≤ −(N−1)/2.*
Proof: a length is at most the sum of its ends' distances from N/2, so N(N+1)/2 ≤ Σ deg x·(N/2 − t(x)) = N² − Σ deg x·t(x). And 2Σ t(x) ≥ (N²−1)/2. ∎
So degree and distance from the end can never be unrelated: placing nodes evenly without looking at degrees leaves an unfillable gap at the longest lengths, of the size of the squared width of the strip. Something of high degree must sit at the ends. Here that is u and v.

**What each hypothesis is for, and what would replace it.**

1. *Two stars, use one:* the corner. **Missing statement A:** a tree with many nodes of degree at least 6 (say) can supply the corner with small stars K₁,₆ in place of two big ones. A density count allows this from degree 6 on: with hubs of degree D it needs 2Dρ² − (D+1)ρ + 1 ≤ 0 for the share ρ of hubs, which has a solution exactly for D ≥ 6. Not proved.
2. *Two stars, use two:* they take the unused halves of the fold pairs. **Missing statement B:** a finish where the halves cancel among cherries only.
3. *Cherries:* any part with one free number would do. Single leaves and pendant paths have none, only a constant number of solutions; bigger groups have more solutions, and a choice by the local lemma may be enough. Not tried.
4. *Degrees at most n^(1/5):* used for the noise and for the number of pieces. The recipe for [every tree with error n^ε](SMALL_POWER.md) handles all degrees, but its choices would have to be made random inside small windows.

With A and B, almost every tree would follow from the method (random trees have a constant share of cherries and of nodes of degree 6, and small degrees).

## 9. A lead tested: finish directly from the small-error numbering

The lead (from the acting helm, by way of the deputy, 31 Dec): rerun the [reserve scan](../../notes/reserve_scan_27dec.md) from the numbering of the [√n theorem](EVERY_TREE.md) instead of a crude core. **As it stands, Fails: no reserve of leaves can finish from that numbering, whatever the finisher**, in all 126 trees tried ([`reserve_core.py`](reserve_core.py), [output](reserve_core.out)). The full rerun was therefore not made.

A finish keeps the lengths of the core, so these must all be different. In random trees the small-error numbering repeats many lengths, and often two *inner* edges share one; a leaf reserve takes away neither.

| nodes (trees) | edges that repeat a length | inner edges among the repeats, at least | leaves |
|---|---|---|---|
| 60 (20) | 0.33 n | 0.15 n | 0.38 n |
| 1,000 (20) | 0.42 n | 0.19 n | 0.37 n |
| 100,000 (3) | 0.76 n | 0.42 n | 0.37 n |

Expected beforehand: about a third repeated, most of it between inner edges. The share grows instead, because whole pieces lie on a few lengths each. Small error counts edges up to a length; it does not make lengths different.
What does carry over is the *plan* (each edge opposite its mirror place, which is the strip of §2) with the nodes drawn at random inside it: that core has different lengths, and §§3–6 finish it when there are two stars and many cherries. The 1.77√n numbering has no program and was not measured.
