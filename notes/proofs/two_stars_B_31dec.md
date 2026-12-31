# Trees with two big stars are graceful: the clean proof (reader B, 31 Dec 2026)

[Brief](../briefs/2026-12-31_two_stars_reader_B.md) · first version [`TWO_STARS.md`](../../src/blurred/TWO_STARS.md) · [referee A](../../tools/meet/referee/two_stars_A.md) · picture [`exact.png`](../../figures/exact.png)

## 0. The result

**Theorem.** For every γ with 0 < γ ≤ 1/10 there are c > 0 and n₀ such that every tree on n ≥ n₀ nodes with these three properties is graceful.

1. Two nodes u and v have at least n^(1−c) leaves each.
2. At least n^(1−c) other nodes have two or more leaves each.
3. Every other node has at most Δ = n^(1/2−2γ) neighbours, and u and v have at most Δ neighbours that are not leaves.

(The first version had n^(1/5) in place of Δ; that is weaker than γ = 1/10, which gives n^(3/10).) The constants are not computed.

**Corollary (hang leaves on two nodes of a tree).** Let 0 < γ ≤ 1/10. There are c′ > 0 and m₀ such that the following holds for m ≥ m₀. Take a tree on m nodes in which every node has at most m^(1/2−2γ) neighbours and at least m^(1−c′) nodes have two or more leaves. Choose any two nodes and hang on each of them between m^(1−c′) and m^(1+c′) new leaves (the two amounts may differ). The result is graceful.
*In words:* the new leaves may be 1% of the tree, or 0.001%, or any fixed share, or even a share that goes to 0 slowly as the tree grows; the tree must then be large enough for that share. The other 99% or 99.999% is an arbitrary tree, except that no node has very many neighbours and a small share of its nodes carry two leaves.

*Proof of the corollary.* Put c′ = c/3; the new tree has n ≤ 3m^(1+c/3) nodes, so n^(1−c) ≤ 3m^(1−2c/3) ≤ m^(1−c/3) − 4 for large m. That gives property 1. Hanging leaves on u and v changes "has two or more leaves" for at most four nodes (u, v, and a node of which u or v was a leaf), which gives property 2. Property 3 is clear, as m ≤ n. ∎

**Method and credit.** Placing a tree at random, node by node, while keeping what is left even: [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577). Two leaves y and a−y at a node numbered a: [Liu](https://arxiv.org/abs/2612.24069), who completes a core by leaves when the leaves far outnumber it. A leaf at 0 has length equal to its number: [Superdock](https://arxiv.org/abs/1403.1564), Lemma 5.4. Tools: McDiarmid's and Azuma's inequalities.

## 0.1 Words

| handle | plain meaning | example |
|---|---|---|
| graceful | nodes numbered 0, …, n−1 so that the n−1 edges have the lengths 1, …, n−1, once each | path 0–2–1 |
| mirror, fold pair {y, M−y} | the two *numbers* y, M−y together with the two *lengths* y, M−y (y < M/2) | M = 14: {2, 12} |
| cherry | one of q chosen nodes that keeps two of its leaves for the finish | node 9 in the picture takes leaves 2 and 7 |
| rest | the tree without the leaves of u and v and without the two kept leaves of each cherry | |
| special nodes | u, v, and (if u, v are not neighbours) two nodes x, x′ | |
| zone Z | fold pairs kept free for the finish | |
| corner | leaves of u and v placed at the start that use long lengths | leaf M−3 of u: length M−3 |
| S; piece | a small set of nodes placed first; a component of the rest without S | |
| touches | a node of a piece touches s ∈ S if they are neighbours | |
| test | a weighted sum over free numbers and lengths whose value is followed during the placing | |

## 0.2 The constants, in this order

γ is given. There are two absolute constants.

* **K₁**, the growth constant: the constant in display (G) of §6. It comes from: at most 4 factors in a core test, values of core tests at most 3, normalisers at least 1/8. It does not depend on c.
* **K₂**, the power constant. Put ε = n^(−c) and **P = n^(K₂c)**. K₂ is chosen so large that each of the finitely many products of absolute constants and powers of 1/ε called "at most P" below is at most P for large n. (All such powers are fixed numbers, because every parameter below is a fixed power of ε.) K₂ is chosen for the *final* products: where bounds "at most P" are multiplied, as in P(not G) times kP/n, the product is again written with a single P. The list of products is finite and does not depend on c, so this is not circular.

Then **c = γ / (40(K₁ + K₂ + 10))**, then n₀, large enough for every "for large n". So

> (12K₁ + K₂)c < γ/3, K₂c ≤ γ/40, 25c < γ/8.  (C)

"O(1)" and "a constant" always mean absolute. The parameters are

> w = ⌈ε²n⌉, q = ⌈ε³n⌉, β = ε¹², η = ε¹³, z₀ = ηw, L = n^(1/2−γ).

w: half the width of the strip. q: number of cherries. β: share of numbers the rest leaves over. z₀: how near to M lengths are never used by the rest. L: size of a piece.

## 1. The finish (exact, no probability)

Let M be **even**, u have number 0, v number M. Suppose everything has been numbered except some leaves of u, some leaves of v, and the two kept leaves of each cherry. All cherries have numbers between 1 and M−1. Let the free numbers be Z ∪ Y₀ and the free lengths Z ∪ D₀, where Z consists of whole fold pairs (so 0, M/2, M are not in Z), Y₀ and D₀ lie in [1, M−1] and are disjoint from Z. The number of nodes without number is the number of edges without length, so |Y₀| = |D₀| =: r.

**Untouched fold pair.** Both numbers y, M−y to u: lengths y, M−y. Both to v: lengths M−y, y. Either way the pair is done.

**Half-used fold pair.** Suppose number y and *length y* have been used ("type u"): number M−y and length M−y are left, a leaf of u. Suppose number y and *length M−y* have been used ("type v"): number M−y and length y are left, a leaf of v.

**A cherry on a.** If a ≥ M/2: leaves y and a−y, with y ≠ a−y both in Z. Lengths a−y and y: two half pairs of type u. If a < M/2: leaves y₁ ≠ y₂ in Z with y₁+y₂ = M+a. Lengths y₁−a = M−y₂ and y₂−a = M−y₁: two of type v. (The two leaves are never in the same fold pair, as a is not 0 or M.)

**A repair: use up y₀ ∈ Y₀ and d₀ ∈ D₀ with two cherries.** For t ≡ d₀ (mod 2), 1 ≤ t < M−d₀, and a sign ±, put

> a = (M−d₀+t)/2, y₁ = (M+d₀+t)/2, b = y₀ ± t.

Suppose t, y₁ ∈ Z and there are cherries on a and on b. Give a the leaves y₁ and t, and b the leaf y₀.

| edge | length | effect |
|---|---|---|
| a – y₁ | d₀ | uses the wanted length |
| a – t | (M−d₀−t)/2 = M−y₁ | half pair of y₁, type v |
| b – y₀ | t | uses the wanted number; half pair of t, type u |

*b even:* give b also the leaf b/2 ∈ Z, length b/2: a half pair of type u.
*b odd:* do this together with a second repair with an odd b′ ≠ b. Put y₃ = (b+b′)/2 and y₄ = |b′−b|/2. The smaller of b, b′ gets y₃ (length y₄), the larger gets y₄ (length y₃): two half pairs of type u.

**How many b are odd.** b ≡ y₀ + d₀ (mod 2), whatever t is. So the number of odd b is ≡ ΣY₀ + ΣD₀. The sum of all numbers equals the sum of all lengths. Hence ΣY₀ + ΣD₀ (adding ΣZ twice) is ≡ (sum of used numbers) + (sum of used lengths). A placed leaf of u contributes 2·number, a placed leaf of v contributes M: even. The lengths of the edges of the rest add up to ≡ Σ (degree in the rest)·(number), and for nodes other than u, v that degree has the parity of deg, the degree in the whole tree; u and v have even numbers. So

> **(★)** the number of odd b is even if and only if Σ (1 + deg s)·(number of s), over the nodes s of the rest, is even.

**Lemma 1.** Suppose (★) holds, the number of leaves of u already placed has the parity of the number of all leaves of u, the r repairs and then the q−2r other cherries can be carried out with distinct cherries and with leaves in distinct fold pairs, and u and v each still miss at least as many leaves as there are half pairs. Then the labelling can be completed to a graceful one.
*Proof.* Half pairs of type u: 2 for a repair with b even (t, b/2), 4 for two repairs with b, b′ odd (t, t′, y₃, y₄), and 0 or 2 for each other cherry. So their number is even. Fill all half pairs. Then u misses an even number of leaves, at least 0. Fill those with whole untouched fold pairs, and give all remaining pairs to v. The count is right because nodes and numbers are equally many. ∎

**Lemma 2 (coincidences).** *Even b:* let y₀+d₀ ≠ M. For all but O(1) values of t, the numbers t, y₁, a, b, b/2 lie in five different fold pairs. *Odd b′ with given b, y₀′, d₀′:* unless b is one of at most 8 values fixed by y₀′, d₀′, for all but O(1) values of t′ the numbers t′, y₁′, a′, b′, y₃, y₄ lie in six different fold pairs.
*Proof.* Every quantity is linear in t, with slope ±1 (t, b) or ±½ (a, y₁, b/2, y₃, y₄; for y₄ separately on the two sides of b′ = b). "Same fold pair" means equal or adding to M. Unless this holds for all t, it holds for at most one t. Quantities with slopes of different size never coincide for all t. Remaining:
* t, b: b−t = y₀ or b+t = y₀, not 0 and not M.
* a, y₁: y₁−a = d₀ ≠ 0; the sum is M+t.
* b/2 with a and y₁. For b = y₀+t: b/2 = a means y₀+d₀ = M, excluded; b/2 = y₁ means y₀ = M+d₀, impossible. For b = y₀−t: b/2 + a = M means y₀ = M+d₀, impossible; b/2 + y₁ = M means y₀+d₀ = M, excluded.
* y₃ with y₄: y₃−y₄ is the smaller and y₃+y₄ the larger of b, b′; not 0 and (b′ = M apart) not M.
* y₃, and y₄ on each side of b′ = b, with a′ and y₁′: six comparisons, and each holds for all t′ only for one value of b. ∎

(The repaired y₀ must thus be matched to d₀ with y₀+d₀ ≠ M. For r ≥ 2 such a bijection Y₀ → D₀ exists by Hall's theorem, since each y₀ excludes one d₀ and different y₀ exclude different d₀.)

## 2. The strip

For x, y ∈ [1, M−1] let k(x, y) = 1/w if x ≠ y, |x+y−M| < w and M−|x−y| > z₀; otherwise 0. Put

> h(x) = ½ Σ_y k(x, y), b(ℓ) = Σ k(x, y) over the unordered pairs with |x−y| = ℓ, c(y) = 1 − b(M−y), n′ = Σ_x h(x) = Σ_ℓ b(ℓ).

The last equality is exact: both are the sum of k over all unordered pairs.

**Lemma 3.** Up to O(1/w): b(ℓ) = min(M−ℓ, w)/w if M−ℓ > z₀; and with t = min(x, M−x), 2h(x) = 1 + min(t, w)/w − max(0, z₀−t)/w. Always b ≤ 1, and b(ℓ) = 0 if M−ℓ ≤ z₀. Moreover |h(x) − ½(1 + b(M−t))| ≤ η.
*Proof.* Fix ℓ and put j = x+y−M. Then j ≡ M−ℓ (mod 2), |j| ≤ M−ℓ−2, |j| ≤ w−1, and each such j gives one pair. That is at most w pairs, and min(M−ℓ, w)+O(1). Fix x ≤ M/2 (k is symmetric under the mirror), y = M−x+j: |j| < w and j ≤ x−1 leave w + min(x, w) + O(1) values. The condition M−|x−y| > z₀ removes those with j ≥ 2x−z₀, which are z₀−x values if x < z₀ and otherwise none. The last claim compares the two formulas: for t > z₀ they agree up to O(1/w), for t ≤ z₀ they differ by at most z₀/(2w) + O(1/w) = η/2 + O(1/w). ∎

So ¼ ≤ h ≤ 1+O(1/w), and b ≥ η/2 where b ≠ 0, and n − 2w ≤ n′ < n for large n (n−5 < M).

*Why the two stars.* An even random placing of the rest in the strip uses number x at rate h(x) and length ℓ at rate b(ℓ). The long lengths are used too little, by c(M−ℓ). A leaf of u numbered M−y and a leaf of v numbered y both have length M−y. Choosing each half the time supplies the missing c(y), and takes the numbers y and M−y at rate c(y)/2, which leaves ½(1+b(M−y)): just h.

## 3. The set-up

**Special nodes.** *u and v neighbours:* M ∈ {n−1, n−2}, even, and v = M. If M = n−2, a leaf of u gets number M+1.
*u and v not neighbours:* one of them, call it u, has a neighbour x that is not a leaf and has a neighbour x′ ∉ {u, v}. (Otherwise every non-leaf neighbour of u or v has only u and v as neighbours. There is just one such node, and the tree is that node, u, v and leaves of u and v, against property 2.) M ∈ {n−3, n−4}, even, v = M, x = M+2, x′ = 2; leaves of u get M+1 and, if M = n−4, M+3. The edges ux and xx′ have lengths M+2 and M.
So all numbers and lengths ≥ M are used once each.

**Fixed elements.** A leaf of u gets M/2 (length M/2). In the second case the fold pair {2, M−2} is also fixed:
* x′v is an edge (length M−2): a leaf of v gets M−2 (length 2). Pair done.
* xv is an edge (length 2): a leaf of u gets M−2. Pair done.
* neither is an edge (they cannot both be, as x, x′, v would form a triangle): a leaf of u gets M−2. Length 2 is left; put it into D₀.

All special numbers 0, M, M+2, 2 are even. Let X be [1, M−1] without M/2 and, in the second case, without 2 and M−2. "Element" means a number or a length in X.

**Cherries.** Any q nodes with two or more leaves, other than u, v, x. (There are at least εn−1 ≥ q.)

**The rest.** Let m be the number of its nodes that are not special. Then εn−2 ≤ m ≤ n−2εn.

**Random start.** ξ = (m+βn)/n′ and ζ = 1−ξ. For large n, ξ ≥ ε and ξ ≤ (1−2ε+ε¹²)/(1−2ε²−2/n) ≤ 1−ε, so ζ ≥ ε. Independently for each fold pair {y, M−y} in X, y < M/2:
* with probability ζ it goes into Z;
* with probability ξc(y)/2 the leaf M−y of u is placed, and with probability ξc(y)/2 the leaf y of v is placed (the corner; length M−y both times);
* otherwise nothing happens.

An element that is not in Z and not used is **available**. So a number x is available with probability a(x) := ξ(1−c(t)/2), t = min(x, M−x); a length ℓ > M/2 with probability ξb(ℓ); a length ℓ < M/2 with probability ξ, which is ξb(ℓ)(1+O(1/w)). By Lemma 3, |a − ξh| ≤ η.
If b(ℓ) = 0, then c = 1, and ℓ is never available.
If the leaves of u placed so far do not have the parity of all leaves of u, turn one corner leaf M−y of u into the leaf y of v. (With probability 1−o(1) there is one: each of about z₀ pairs with y ≤ z₀ gives one with probability ξ/2.)
With probability 1−o(1) the corner has at most 3w leaves: at most w with y ≤ w, and an expected number O(n/w) with y > w.

**S.** Root the rest at u. Repeatedly take a deepest node whose remaining subtree has more than L nodes, and cut off that node with its subtree: at most n/L cut nodes. Add the special nodes. Add all lowest common ancestors of pairs. This is S; |S| ≤ 2(n/L+4) ≤ 3n^(1/2+γ). A component C of the rest without S (a **piece**) has at most L nodes. Its top node has its parent in S. At most one node of S has its parent in C: for two of them, the lowest common ancestor would lie in C. **So a piece has one or two edges to S, going to different nodes of S.** The number of pieces is at most |S|Δ ≤ 3n^(1−γ), and at most 4Δ pieces touch a special node; call these *special pieces*.

**Placing S.** From the root down, each non-special s ∈ S gets an available number y ∈ [M/4, 3M/4] such that the edges to neighbours already placed (its parent and special nodes: at most 5, on numbers g_j) get different available lengths |y−g_j|. This is possible, with either parity of y prescribed. *Proof.* For fixed g₁, …, g₅ consider, at the start, the number N of such y of the prescribed parity. For all but O(1) values y, number y and the lengths |y−g_j| are elements in X in at most 6 fold pairs. If none of these pairs is in Z and none that contains y or a length > M/2 is in the corner, all are available. The lengths > M/2 here have M−ℓ ≥ M/4−2 > w, so each has c = O(1/w). So the probability is at least (ξ(1−O(1/w)))⁶ ≥ ε⁶/2, and the mean of N is at least ε⁶n/10. One fold pair changes N by O(1), so by McDiarmid and a union over the at most (2n)⁵ choices, N ≥ ε⁶n/20 for all of them, with probability 1−o(1). The nodes of S placed before spoil O(|S|) values. As 6c < 1/2−γ, this is less. ∎

## 4. Placing the pieces

The order of the pieces is fixed in advance, with one rule: *if a piece contains a node of the rest with even degree (in the whole tree), such a piece comes last.* After i pieces, with m_i nodes together, put

> s_i = ξ − m_i/n′, A_i(x) = a(x) − m_i h(x)/n′, B_i(ℓ) = b(ℓ)s_i.

As m_i ≤ m, s_i ≥ βn/n′ ≥ β. As A_i = h s_i + (a−ξh) and |a−ξh| ≤ η ≤ β/8 ≤ hs_i/2 for large n, we have A_i ≥ hs_i/2. For an available element e put

> ι_i(e) = 1/A_i(e) for a number, 1/B_i(e) for a length; ι_i(e) = 0 if e is not available or not in X.

So ι_i ≤ P. (The numbers used by S are not counted in m_i; they simply become unavailable.)

**The draw.** Let C be piece number i+1; write ι for ι_i. The top node p of C comes first, then each node after its parent. For a node that touches S, let g (and g′) be the numbers it touches.

* p gets y with probability proportional to h(y)·ι(y)·ι(|y−g|) (·ι(|y−g′|) if it touches a second one).
* A child of a node on x gets y with probability proportional to k(x, y)·ι(y)·ι(|x−y|) (·ι(|y−g|) if it touches g).
* A value y for which two of the lengths at this step are equal is not allowed. (That excludes at most 2 values, given x, g, g′.)

This is the **free draw**; it does not look at collisions inside C. Let G be the event that no number and no length is used twice in C (edges to S included). **C is placed by the free draw conditioned on G.**

## 5. The tests

A **test** is Φ_i = Σ_j κ_j Π_{e∈E_j} f_i(e). Here κ_j ≥ 0, κ_j ≤ P/n, Σκ_j ≤ 3, E_j has at most 6 elements, each element lies in O(1) of the E_j, and each factor is one of

* ι_i(e);
* 1[e ∈ Z];
* for a number e: V_i(e) = 1[e holds a cherry that lies in a piece] + ρ_i h(e)ι_i(e)/n′, where ρ_i is the number of cherries in pieces not yet placed.

All factors, and so all Φ_i, are at most P. Below x ∈ X and ℓ ∈ X with b(ℓ) > 0; g, g′ are different numbers of nodes of S, not equal to x. "(g)", "(g, g′)" mean: also the version with the further factor ι(|·−g|), or with both ι(|·−g|)ι(|·−g′|).

**Core tests:** g, g′ not special, so in [M/4, 3M/4].

| test | formula | ideal value Φ° | use |
|---|---|---|---|
| R, R(g), R(g,g′) | Σ_y h(y)/n′ · ι(y) … | 1 | normaliser for the top node; total number of left-overs |
| F_x, F_x(g), F_x(g,g′) | Σ_y k(x,y) ι(y) ι(\|x−y\|) …, further lengths \|y−g\|, \|y−g′\| | 2h(x) | normaliser for a child; law of a node |
| H_ℓ, H_ℓ(g), H_ℓ(g,g′) | Σ over ordered (x,y), \|x−y\| = ℓ, of k(x,y)/b(ℓ) · ι(x) ι(y) …, further lengths \|x−g\|, \|x−g′\|; **only for ℓ not in {g, M−g, g′, M−g′}** | 2 | law of a length |
| D_z | Σ over ℓ with M−ℓ ≤ z of b(ℓ)/n′ · ι(ℓ) | Σ_{M−ℓ≤z} b(ℓ)/n′ | number of left-over long lengths |

**Follower tests:** they are needed, but the laws in §6 for ordinary pieces do not use them.

| test | formula | what is used | use |
|---|---|---|---|
| special | R and F_x with one or two further lengths, at least one of g, g′ special | mean at the start ≥ 3/4 | normalisers in special pieces |
| parity | all R and F_x (with 0, 1, 2 further lengths, special or not), only over even y, or only over odd y | mean at the start ≥ 1/5 | parity (★) |
| repair, b even | for y₀, d₀ with y₀+d₀ even and ≠ M: (1/n)Σ_t 1[t∈Z] 1[y₁∈Z] 1[b/2∈Z] V(a) V(b) | see §7 | repairs |
| first of an odd pair | for y₀+d₀ odd: (1/n)Σ_t 1[t∈Z] 1[y₁∈Z] V(a) V(b) | see §7 | repairs |
| second of an odd pair | for y₀′+d₀′ odd and b not among the 8 values of Lemma 2: (1/n)Σ_{t′} 1[t′∈Z] 1[y₁′∈Z] 1[y₃∈Z] 1[y₄∈Z] V(a′) V(b′) | see §7 | repairs |

In the tests with further lengths, terms in which two of the lengths agree are left out, as in the draw (§4); these are O(1) terms of each test.
In the repair tests t runs over t ≡ d₀ (mod 2), 1 ≤ t < min(M−d₀, n/8), without the O(1) values with a coincidence (Lemma 2) or an element outside X; the sign in b is + if y₀ ≤ M/2, − otherwise. For a follower test, Φ° is defined as its **mean at the start**.

There are O(n⁵) tests. The bounds on κ_j hold because k ≤ 1/w and k/b ≤ 2/(wη).

**Lemma 4 (start).** With probability 1−o(1), after placing S: |Φ₀ − Φ°| ≤ n^(−1/5) for all tests.
*Proof. The mean, core tests.* Consider a term whose elements lie in different fold pairs in X. The availabilities are independent, so its mean is κ_j·(1+O(1/w)), because A₀ and B₀ are the probabilities (up to 1+O(1/w) for lengths < M/2). It remains to see that all but O(1) terms are of this kind.
* R, F: the elements are y, |x−y|, |y−g|, |y−g′|. Each is y or y plus or minus a constant, up to sign. y and |y−g|: equal only for 2y = g; sum M only for 2y = M+g (as 0 < g < M). Same for y and |x−y|. For the lengths |y−x|, |y−g|, |y−g′|: the constants x, g, g′ are different and in [1, M−1], so equal or sum M for at most two y each.
* H: the elements are x, y = x±ℓ, |x−g|, |x−g′|. x and y: equal never, sum M once for each sign. y and |x−g|: y = x+ℓ and g−x (for x < g) have the constant sum g+ℓ, which is M exactly for ℓ = M−g; y = x−ℓ and x−g have the constant difference, 0 exactly for ℓ = g; the other cases hold for O(1) x. *These two values of ℓ are the ones left out.*

Each term outside the rule changes the mean by at most P/n. This also covers terms with elements outside X. Σκ_j is the ideal value for R and D, for F_x (2h(x)) and for H (Σ over ordered pairs of k/b = 2).
*The mean, special and parity tests.* Such a term contains only one number, y. **Claim:** for a set E of elements of one fold pair {p, M−p}, p < M/2, with at most one number, P(all available) ≥ Π P(e available). With c = c(p): a number is available with probability ξ(1−c/2), length p with ξ, length M−p with ξ(1−c). Jointly: number and length p: ξ(1−c/2); any set containing length M−p: ξ(1−c), because the corner uses that length whenever it uses anything. In each case this is at least the product, as ξ ≤ 1. ∎(Claim) As B₀ ≤ P(available), every allowed term with all elements in X and all b > 0 has mean at least κ_j. So Φ° is at least the sum of these κ_j. Left out are O(1) values y, and for special g those with M−|y−g| ≤ z₀, at most z₀+O(1) values. For F: at least 2h(x) − 2(z₀+O(1))·2/w ≥ 1−O(η) ≥ 3/4. For R: at least 1−O(z₀/n) ≥ 3/4. With y of one parity: for F, the y allowed by k form at most two intervals with at least w−z₀−O(1) values together (Lemma 3; z₀ is lost only for x near an end), so at least 1/2−O(η) ≥ 1/5; for R, h ≥ ¼ and h = 1+O(1/w) outside 2w values, so again at least 1/5.
*Deviation.* Φ₀ before placing S is a function of independent fold pairs, and each changes it by at most P/n. By McDiarmid, a deviation above n^(−2/5) has probability at most 2exp(−2n^(1/5)/P²). There are O(n⁵) tests.
*Then* the parity switch and S change O(|S|) elements, so each test by at most P·n^(−1/2+γ) ≤ n^(−1/4)/2 (γ ≤ 1/10). ∎

## 6. The tests stay near their ideal values

**Lemma 5.** With probability 1−o(1), for all i before the last piece is placed: |Φ_i − Φ°| ≤ n^(−2γ/3) for all core tests, and |Φ_i − Φ°| ≤ n^(−γ/2)/2 for all follower tests.

*What is assumed at each step.* Call a time i **good** if both bounds hold at i. We look at one piece C placed at a good time, write |C| = k, and set e_i = max(n^(−1/2), |Φ_j−Φ°| over j ≤ i and all core tests). All probabilities in 6.1–6.4 are for the free draw, given the past, unless G is mentioned. "Up to a factor 1±O(e)" has an absolute constant.

### 6.1 Every choice is spread out (all pieces)

The normalisers of the draw are core tests with ideal value ≥ 1−η, or special tests with mean at the start ≥ 3/4, up to the terms excluded in the draw, O(P/n). At a good time they are ≥ 1/8. The weights are at most P/n. Hence **each node of C, given all nodes placed before it, is on a given number with probability at most P/n.** Consequences:

(a) A given element is used with probability at most kP/n. (A length is given by a node and its parent, or a node and a number g: at most two values for the later node.)

(b) *Two different given elements are both used with probability at most k²P/n² + τP/n, where τ ≤ 2 is the number of nodes of C that touch S.* Each element is used by an item: a node, an edge to the parent, or an edge to S. If the values of two different nodes are determined by the two elements (the later one given the earlier), the first bound holds. This is so for two numbers; for two edges to parents (two different lower nodes); for a number e at node s and an edge from parent p to child c of length ℓ (s different from both: s and c; s = p: p, then c; s = c: c = e and then p = e±ℓ, the earlier draw p has at most two values, and c one). It is so for an edge to S and an item at another node, or the edge to the parent (c has at most two values by g, then p at most two for each of them, so at most four; the constant is absorbed by P). The exception is one node c touching S whose *number* and *length to S*, or two *lengths to S*, are the two elements. One choice then uses both, which gives the second term.

(c) P(not G) ≤ P·k²/n. A collision is an equation for the value of the later node, given the earlier ones, with at most two solutions: |c−p| = |c−g| or |c−g| = |c−g′| has one, since p ≠ g ≠ g′ as numbers. There are O(k²) pairs of items. So P(not G) ≤ P·L²/n = P·n^(−2γ) < ½.

(d) *One piece changes a test by at most kP/n*, whatever the outcome (with or without G). At most 2k+1 elements are used, each in O(1) terms; and the factors that change without being used change by a relative amount O(k/(s_i n′)).

### 6.2 The law of a node (pieces that are not special)

Write W(x, y) = k(x,y)ι(x)ι(y)ι(|x−y|). It is symmetric, and Σ_y W(x,y) = ι(x)F_x. Let

> π(x) = h(x)ι(x)/n′.

By F_x = 2h(x)(1±O(e)) and R = 1±e, the law π*(x) = ι(x)F_x/ΣW is π(x)(1±O(e)), and ΣW = 2n′(1±O(e)).

**Claim.** Every node of C that does not touch S is on x with probability π(x)(1±O(e)), with one absolute constant for all depths.

*One step keeps the error.* If a parent has law f·π* and its child does not touch S, the child's law is Σ_x f(x)π*(x)W(x,y)/(ι(x)F_x) = π*(y)·Σ_x f(x)W(y,x)/(ι(y)F_y), that is f̄·π* where f̄(y) is an average of values of f. So sup|f̄−1| ≤ sup|f−1|: the error does not grow with depth.

*Where C touches S.* The top node p touches g. Its law is h(x)ι(x)ι(|x−g|)/(n′R(g)). A child of p that does not touch S has the law

> Σ_x h(x)ι(x)ι(|x−g|)/(n′R(g)) · k(x,y)ι(y)ι(|x−y|)/F_x = ι(y)F_y(g)/(2n′)·(1±O(e)) = π(y)(1±O(e)).

If p touches g and g′, use R(g,g′) and F_y(g,g′). Now let another node r of C touch g′. Its parent has a law fπ*, f = 1±O(e), or is p. Then r is on y with probability π(y)ι(|y−g′|)(1±O(e)): sum over x and use the normaliser F_x(g′), and then F_y, or F_y(g) if the parent is p. A child of r has, as above, a law given by F(g′), so again π(1±O(e)). From there on one step keeps the error. A path in C meets at most these two nodes, so the constant is absolute. (Values excluded in the draw because two lengths agree change these sums by a relative amount O(P/n) ≤ e.)

### 6.3 The law of a length (pieces that are not special)

Let ℓ ∈ X be available, and not in {g, M−g} for a g touched by C. **An edge of C whose lower node does not touch S has length ℓ with probability b(ℓ)ι(ℓ)/n′·(1±O(e)).** If the upper node does not touch S: the pair (x,y) has probability f(x)W(x,y)/ΣW, and the sum over |x−y| = ℓ is ι(ℓ)b(ℓ)H_ℓ/(2n′)·(1±O(e)). If the upper node touches g (or g and g′): the same with H_ℓ(g) (or H_ℓ(g,g′)), by the laws in 6.2.
The at most one edge down to a second touching node, the at most two edges to S, and the at most four lengths g, M−g, g′, M−g′ are not covered. For those we use only the bounds of 6.1.

### 6.4 The mean change of a test

For an available e put θ(e) = k·h(e)/(n′A_i(e)) for a number and k/(n′s_i) for a length. In both cases θ(e) ≤ 2k/(n′s_i), and it is the relative amount by which A_i or B_i drops when C is placed.

**A factor ι.** In a piece that is not special, 6.2 and 6.3 give, with at most 3 exceptional items,

> P(e is used) = θ(e)(1±O(e_i)) ± O(P/n + k²P/n²)  (e not an exceptional length g, M−g, g′, M−g′).

(The k²-term: used by two items.) If e is not used, ι(e) is multiplied by 1/(1−θ) = 1+θ+O(θ²). So the mean change of ι(e) is ι(e)·[θ − P(e is used)] up to second order, that is

> ι(e)·O(e_i)·k/(n′s_i) ± (P/n + k²P/n²).

**A factor V**, e available, so that V_i(e) = ρh/(n′A), ρ = ρ_i. Let C have κ cherries. Then e gets a cherry of C with probability κh/(n′A), gets another node with probability (k−κ)h/(n′A), and otherwise V becomes (ρ−κ)h/(n′A(1−θ)). Up to second order the mean of the new value is

> κh/(n′A) + (1−θ)(ρ−κ)h/(n′A)·(1+θ) = ρh/(n′A) = V_i(e).

So the first-order terms cancel, and what is left is at most P·e_i·k/n + P/n + k²P/n². (If e is used, V does not change any more. Indicators of Z never change.)

**A product.** Write each new factor as old + change and multiply out. Terms with one change have the means just computed, times the other old factors. Terms with two changes: each change is either "e used" or a deterministic change of size at most kP/n, so by 6.1(a),(b) their mean is at most k²P/n² + P/n.

**A whole test.** Sum over the terms. The exceptional lengths g, M−g, g′, M−g′ lie in O(1) terms of a test, each term is at most P/n, and they are used with probability at most kP/n: together kP/n². Conditioning on G changes the mean of a quantity bounded by kP/n (6.1(d)) by at most 2P(not G)/P(G) times that bound: at most k³P/n². So, for a piece that is not special, with

> ω(C) = P/n + k²P/n² + k³P/n²:

* **core tests:** |E(Φ_{i+1}−Φ_i | past)| ≤ **K₁·e_i·k/(n′s_i)** + ω(C);  (G)
* **follower tests:** |E(Φ_{i+1}−Φ_i | past)| ≤ P·e_i·k/n + ω(C).

In (G) the constant is absolute, because a core test has only factors ι, at most 4 of them, and Φ_i ≤ 3. For follower tests this argument fails (Φ_i may be a power of 1/ε, and the error left by a factor V is not a multiple of V), so we only claim the factor P. This costs nothing, because no follower test entered 6.2 or 6.3.
For a special piece use 6.1(d): any test changes by at most kP/n.

*Total of the small errors.* There are at most 3n^(1−γ) pieces, Σk ≤ n, k ≤ L; special pieces have at most 4ΔL nodes together. So over all pieces they add up to at most

> P(3n^(−γ) + 2L²/n + 4ΔL/n) ≤ P(3n^(−γ) + 2n^(−2γ) + 4n^(−3γ)) ≤ 9P·n^(−γ).

### 6.5 The stopping time

Let T be the first time that is not good (T = ∞ if there is none before the last piece). For a test Φ let

> X_i = Σ_{j<i, j<T} [Φ_{j+1}−Φ_j − E(Φ_{j+1}−Φ_j | past)].

"j < T" is known at time j, so X is a martingale. The order and sizes of the pieces are fixed in advance, and the step at a piece of size k is at most 2kP/n. The sum of the squares is at most 4P²·Σk²/n² ≤ 4P²L/n = 4P²n^(−1/2−γ). **Azuma's inequality for X**, in the form with a maximum over i:

> P(max_i |X_i| > n^(−1/5)) ≤ 2exp(−n^(−2/5+1/2+γ)/(8P²)) ≤ exp(−n^(1/20)).

So with probability 1−o(1) all O(n⁵) martingales stay below n^(−1/5), and Lemma 4 holds. We show that then T = ∞.
Suppose T < ∞. Every j < T is good, so §6.4 applies at each of them. For i ≤ T and a core test

> |Φ_i−Φ°| ≤ δ + Σ_{j<i} K₁e_j k_j/(n′s_j), δ := 2n^(−1/5) + 9Pn^(−γ) + n^(−1/2) ≤ 12P·n^(−γ).

The same holds for e_i. By induction (discrete Gronwall) e_i ≤ δ·exp(K₁Σ_j k_j/(n′s_j)). As s_{j+1} = s_j − k_j/n′, the sum is at most ∫ds/s from β to ξ ≤ 1, so at most ln(1/β). Hence

> e_T ≤ 12P·n^(−γ)·β^(−K₁) = 12·n^(K₂c + 12K₁c − γ) < n^(−2γ/3)  by (C).

For a follower test, |Φ_T−Φ°| ≤ δ + P·e_T·Σk_j/n ≤ 12Pn^(−γ) + P·n^(−2γ/3) < n^(−γ/2)/2, by K₂c ≤ γ/40. So T is good, a contradiction. ∎

### 6.6 The last piece, and (★)

**There is an outcome of the last piece in G for which (★) holds.** Special nodes have even numbers, so in (★) only the other nodes of even degree matter.
* There are none: (★) holds.
* There are some, but none in a piece: all are in S. When the last of them was placed, its parity was free to choose (§3). Choose it so that (★) holds.
* Otherwise the last piece contains one. Consider the last node s of even degree in the order of drawing. Given the nodes before it, one parity of its number makes (★) true, and later nodes do not matter. The probability of that parity is a parity test divided by a normaliser: at least (1/5−o(1))/P. This is more than P(not G) ≤ P·n^(−2γ), since 2K₂c < 2γ. So (★) and G happen together with positive probability.

By 6.1(d) that outcome changes each test by at most LP/n < n^(−γ/2)/2. **So there is a placement of the whole rest with (★) and |Φ−Φ°| ≤ n^(−γ/2) for all tests.** Fix it. From here on nothing is random.

## 7. The finish goes through

Now all pieces are placed, ρ = 0, and m_i = m−|S|+O(1), so βn ≤ s·n′ ≤ βn+3n^(1/2+γ)+O(1) for the last s. Y₀ is the set of numbers still available, D₀ the set of lengths still available, plus possibly the length 2 (§3). Lengths with M−ℓ ≤ z₀ are in Z or used (§3), so M−d > z₀ for d ∈ D₀.

**Left-overs.** As A = hs(1±O(η/β)), test R gives |Y₀| = s·n′·(1±o(1)). So βn/2 ≤ r ≤ 2βn. As B = bs, test D_z says: the number of d ∈ D₀ with M−d ≤ z is at most s·n′(Σ_{M−ℓ≤z} b(ℓ)/n′ + n^(−γ/2)) + 1 ≤ **3βz + n^(1−γ/2)**, as b ≤ 1.

**Repairs.** Match Y₀ to D₀ without y₀+d₀ = M (§1). Order the repairs by z = M−d₀, smallest first (longest length first). By (★) an even number of them have y₀+d₀ odd; pair these up in this order: first with second, third with fourth, and so on. Carry out the repairs in order. The first of an odd pair chooses t, a, y₁, b; the second chooses t′ and settles y₃, y₄. When the first one chooses, the partner's y₀′, d₀′ are known, and we avoid the 8 values of b of Lemma 2.
In every case the ranges are right: 1 ≤ t < min(z, n/8), so a = (z+t)/2 is in [1, M−1], y₁ = M−(z−t)/2 ∈ [M/2, M−1], and b is between 1 and M−1 since t moves y₀ towards or past the middle by less than n/8.
*Number of candidates.* At the start the factors of a term lie in different fold pairs, so are independent. 1[·∈Z] has mean ζ ≥ ε. V₀(a) has mean ρ₀h(a)/n′ ≥ (q/2)·¼/n ≥ ε³/8 (at most |S|+1 cherries are not in pieces). So Φ° ≥ ε⁴(ε³/8)²·(number of t)/n ≥ ε^10·z/(2000n), as there are at least min(z, n/8)/2 − O(1) ≥ z/20 values t. At the end V(a) = 1[a holds a cherry of a piece]. So

> number of good t ≥ ε^10·z/2000 − n^(1−γ/2).

*Spoiled.* Every repair before has used O(1) numbers and cherries, and each of them (and its mirror) spoils O(1) values of t. The repairs before have M−d ≤ z. So O(βz + n^(1−γ/2) + 1) are spoiled, the 8 values included.
*Compare.* β = ε¹² is much smaller than ε^10. And z > z₀ ≥ ε^15·n, so ε^10·z ≥ ε^25·n = n^(1−25c), which is much larger than n^(1−γ/2) by (C). So for large n there is always a choice.

**Other cherries.** q−2r ≥ ε³n − 4ε¹²n > 0 are left (also those in S and x′). *At the start*, with probability 1−o(1), for every a ∈ [1, M−1] there are at least ε²n/5 values y with y ≠ a−y and y, a−y ∈ Z (if a ≥ M/2), or with y ≠ M+a−y and y, M+a−y ∈ Z (if a < M/2): there are at least M/2−1 candidates, each good with probability ζ² apart from O(1), and one fold pair changes the count by O(1), so McDiarmid gives an error of at most n^(3/5). (This concerns Z only, so it holds at the end too.) Repairs and cherries use O(q) numbers in all and spoil O(q) = O(ε³n) candidates. That is less than ε²n/5.

**Leaves of u and v.** Placed at the start: at most 3w+4. Half pairs: O(q). Together at most 4ε²n+O(ε³n) < εn ≤ the number of leaves of u, and of v.

All conditions of Lemma 1 hold. The labelling is completed, and it is graceful. ∎

*Everything that must hold with probability 1−o(1)* (used together, so that one good outcome exists): the counts N in "Placing S", the corner (at most 3w leaves, one of them u's), Lemma 4, the cherry counts, and the martingales of 6.5.

---

## 8. Reader B's own check: **check passed**

No status is set here. No step rests on a program.

| section | recomputed by me | only followed |
|---|---|---|
| 1 | all identities, the parity count, all coincidences of Lemma 2 (list of comparisons) | |
| 2 | the counts for b and h including the ends; the equality of the sums | |
| 3 | case table of the special nodes and of the pair {2, M−2}; the size of S and "at most two edges to S"; placing S with special neighbours | |
| 4–5 | the probabilities at the start for all sets in one fold pair; the coincidences in every test | |
| 6 | the whole argument, rewritten: spread, laws, drift, sum of errors, stopping, Gronwall, Azuma's exponent | McDiarmid's and Azuma's inequalities are quoted |
| 7 | all comparisons of powers of ε | |

**What differs from the first version.**
1. *A's repairs R1–R5 are built in* (special g: §5 followers; missing R-tests and the count for S: §5, §3; two elements at one node: 6.1(b); V: 6.4; constants: 0.2).
2. **New repair (R6).** H_ℓ(g) does not have ideal value 2 for ℓ = g or ℓ = M−g. For ℓ = g and an edge from x to y = x−g, the length of the edge from x to g is x−g: the same as the number y, so *every* such term has two elements in one fold pair. Neither the first version nor A has this. It is harmless: those tests are dropped, and the at most four lengths are bounded crudely (6.3, 6.4).
3. *R4 sharpened.* A lets all F, R, H, D tests close on themselves with an absolute constant. Those with a special g cannot, since their values may be powers of 1/ε. They are followers here.
4. *Conditioning on G* is now one line for a whole test (6.4), in place of a bound for each element.
5. *Parity:* the first version claims probability about ¼ also in a special piece. It is only at least 1/(6P), which is enough (6.6).
6. The left-over length 2 (when x′v and xv are not edges) is put into D₀. The number and length M/2 are given to u.
7. The repairs use only "at most 3βz left-over lengths", not the finer z²/w.

**By program** ([`sanity.py`](../../tools/meet/referee/work_two_stars_B/sanity.py), [output](../../tools/meet/referee/work_two_stars_B/sanity.out); a control, not a part of the proof): strip counts within 2/w and equal sums, two sizes; the Claim in Lemma 4 for 90 pairs (c, ξ); coincidences: at most 12 terms in F and 22 in H for allowed ℓ, but at least 501 for ℓ = g or M−g (M = 2000); at most 5 in the repair tests with the allowed b.

**The fifth that is mine.** *Degrees:* raised from n^(1/5) to n^(1/2−2γ) at no cost, by taking pieces of size n^(1/2−γ) in place of n^(3/10). The conditions are Δ/L → 0 (few pieces) and L²/n → 0 (no collision inside a piece), each with a power to spare, so 1/2 is the limit of this argument: above it, a piece collides with itself, and conditioning on G is no longer cheap. *Property 2:* a power is already given away; the finish needs two cherries at prescribed numbers, so the number of choices goes with (q/n)², and a count of cherries below n^(1−c) for all c would need another finish.

**Fresh reader** ([report](two_stars_fresh_31dec.md)): stands; the four wording repairs are folded in above, no constant changed.

**For the fresh reader** (as written before that reading)**:** the places where an error would be fatal are 6.1(b), 6.2 (second touching node) and the split into core and follower tests in 6.4.
