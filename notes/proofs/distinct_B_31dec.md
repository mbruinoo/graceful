# Every tree: all but C·n^(9/10)·ln n of the lengths, and all lengths different with n + C·n^(1−c) numbers (reader B, 31 Dec 2026)

**Theorem 1.** Every tree on n nodes can be numbered 0, …, n−1 so that at least n − C n^(9/10) L of its edge lengths are different (L = ln n).
With at most n^(1/9) edges at every node: at least n − C n^(8/9) L^(1/4).

**Theorem 2.** Every tree on n nodes can be given different numbers from 0, …, n + C n^(1−c) so that all its edge lengths are different, with **c = 1/130**.
The same proof with other sizes gives **c = 1/101**, and every c < 1/100 (§7).

C is an absolute constant that may change from line to line. The proof is by hand and **cites no theorem beyond Bernstein's and Freedman's inequalities**: the matching theorem of Molloy and Reed, cited in DISTINCT.md, is replaced by a lemma proved here in one page (§3), with the same exponent and one logarithm in place of five. The method is the random "nibble" of that literature (Rödl; Frankl, Rödl; Pippenger; Kahn; Molloy, Reed).

**Reader B's verdict: passed, with small repairs.** The argument of [`DISTINCT.md`](../../src/blurred/DISTINCT.md) is correct; its zone for the hubs is too short when there are very few hubs, and one added term mends it; two auxiliary bounds needed a condition in their wording (§1). Referee A, working separately, reached the same verdict; its four points are all covered here.
No status is set here.

**Read this before putting Theorem 2 at the head of a paper.** [Gnang, arXiv:2202.03178v4](https://arxiv.org/abs/2202.03178), dated 27 December 2026, claims a proof checked in Lean 4 that **every tree with n ≥ n₀ nodes is graceful**, n₀ not computed,
following [Younso's preprint](https://hexagonmath.org/2612.01789v4). If that is right it contains both theorems (take C large enough for the trees below n₀). What was and was not looked at is in §8.

![One piece of a real tree in its blocks, and the share of edges that get a length of their own](../../figures/distinct.png)

*From DISTINCT.md: a piece of seven nodes from a random tree; each child lands in its window, opposite its parent.*

## 1. The attack: where it was pressed

| point | outcome |
|---|---|
| **Zone for the hubs**, Z = Z_H + C\|S\|/ρ² | **Gap, repaired.** The text needs, with failure at most n^(−10), about ρ²(Z−Z_H)/8 good numbers in the zone. Two brooms joined by an edge have \|S\| = 2; the mean number of good places is then a constant and the claim fails with constant probability. With **Z = Z_H + C(\|S\| + L)/ρ²** it holds, and Z grows by only C n^(2c)L |
| **Wording of (F3), (F4)** (found by [referee A](../../tools/meet/referee/distinct_A.md); my first pass had asked only for "at most B lengths") | Repaired. (F4) as written, for "any interval J", is false: where both numbers lie outside the blocks every term is D(d)q². It is needed, and now stated, only where both lie in the blocks. (F3) is needed, and now stated, for the lengths ≥ Z_H only |
| (F3), (F4) for all y, y′ at once | Correct. The dealing is a fixed random object and only polynomially many sums occur, so parents' numbers may depend on it in any way. |
| (★), classes linked through π | Correct: at most one linked d for each y ≥ Z_H. Each coin enters a bounded number of terms, so the sums split into boundedly many independent ones |
| Mean of R(d) | Correct: at most K+1 blocks a for each sign, and the sign is fixed by a |
| Left-overs are chosen by the matching | Correct: their number is all that is used, and their new blocks are drawn afterwards |
| Γ = 1, overload not passed on | Correct: the load claim for round j uses left-overs of earlier rounds only |
| The reserve, supply and demand | Correct, also for the two lengths at a node with a tail and for a parent that is a high hub |
| Arithmetic of both tables | Correct; every inequality re-checked with exact fractions |
| Molloy–Reed as used | Correct as quoted: [Gould, Kelly](https://arxiv.org/abs/2511.11375) Theorem 1.9 states it in full, and the [survey of Kang and others](https://arxiv.org/abs/2106.13733) after Theorem 2.9. The original was **not opened** (paywalled). **No longer needed:** §3 proves what is used |
| Exponents | They cannot be tested by a program: the estimates begin to speak only far beyond any size that can be run |

## 2. Set-up

**Whp** means: failure probability at most n^(−10). **Bernstein:** a sum of independent terms in [−1,1] whose variances add to v is within C(√(vL)+L) of its mean whp. The same holds if every random coin enters boundedly many terms (split the sum into boundedly many
sums of independent terms).

**Pieces.** Root the tree. Go up from the leaves and cut out a node when more than h uncut nodes hang at it, itself included; add the root. This gives a set S of at most n/h + 1 **hubs**. For Theorem 2 add all lowest common ancestors of pairs; then |S| ≤ 2n/h + 2. The components left are **pieces** of at most h nodes, each rooted at its top node, whose parent is a hub.
*After the closure at most one hub hangs below a piece, by one edge (the **tail**):* two hubs with parents in one piece have their lowest common ancestor in that piece, but it is a hub.

**High hubs** H: hubs with at least k* pieces (for Theorem 2 closed under common ancestors); |H| ≤ 2n/k*. The others are **low**.

**Rounds.** H: tops at high hubs. 0: tops at low hubs. j ≥ 1: nodes j steps below their top. n_j nodes in round j.

**Numbers.** Hubs live in [0, Z), high ones in [0, Z_H). Above lie m **blocks** of B consecutive numbers, M = mB; pieces live there. Put w = 2K+1. The **window** of block a is the set of blocks m−1−a+ξ, |ξ| ≤ K. E is the set of blocks a with a < K, a > m−1−K or |m−1−2a| ≤ K; |E| ≤ 2w+1.
For a ∉ E the window has w true blocks, all on one side of a: ε = +1 if above, −1 if below. A child's number is y + εd, with y the parent's number and d the length. For tops ε = +1.

**Dealing.** Let q_H + Σq_j + 2ρ ≤ 1. Each number x ≥ Z goes independently to X_H, X_j or Res with probabilities q_H, q_j, ρ, or nowhere. All lengths dealt are ≥ Z_H.
If there are no high hubs, each length goes independently to D_j, ResD, HubD with probabilities q_j, ρ, ρ.
If there are, cut the blocks into **strips** of g numbers (g divides B) and give strip t a high hub s(t): with k_s tops to serve at s and k = Σk_s, hub s gets at least ⌊(B/g)k_s/k⌋ strips in each block (if k = 0, any assignment will do, with q_H = 0). The numbers ℓ(s) of the high hubs are fixed before the dealing.
For d in strip t let π(d) = d + ℓ(s(t)) if this lies in strip t; otherwise, and for all d < Z, π(d) is undefined. Put d ∈ D_H when π(d) ∈ X_H; if π(d) is undefined, remove d with probability q_H by its own coin. A d that is neither in D_H nor removed goes to D_j, ResD, HubD with probabilities q_j/(1−q_H), ρ/(1−q_H), ρ/(1−q_H), by its own coin.

π is one-to-one, so the classes of the lengths are independent, with probabilities q_j, ρ, ρ. The class of d and the class of x are independent unless x = π(d).

**(★)** *For y ≥ Z_H and either sign, π(d) = y + εd for at most one d.* If ε = +1 then ℓ(s) = y ≥ Z_H, impossible. If ε = −1 then d and y−d lie in one strip, so y/2 lies between two numbers of that strip; this fixes t, and then 2d = y − ℓ(s(t)).

**Round H.** A top at s with block b may take x ∈ X_H in a strip t of b with s(t) = s and x − ℓ(s) in t. Its length d = x − ℓ(s) has π(d) = x, so d ∈ D_H, and different x give different d. *Served tops of round H have different numbers and different lengths.*

## 3. The round lemma

Fix a round j ≠ H; write q, X, D for q_j, X_j, D_j, also for the indicators; 𝒟 = q²B, V = √(q³BL) + L.

**Facts,** whp for all y, y′ ≥ Z_H, blocks b, signs, and intervals J of at most B lengths:

* (F1) if y ∉ b: |{x ∈ X∩b : |x−y| ∈ D}| = 𝒟 ± C(√(𝒟L) + L + q²Z_H + 1);
* (F2) B consecutive numbers hold at most 2qB + CL elements of X, B consecutive lengths at most 2qB + CL of D;
* (F3) if y ≠ y′ are not in b: |Σ_x X(x)(D(|x−y|)−q)(D(|x−y′|)−q)| ≤ CV, over the x ∈ b with |x−y| and |x−y′| ≥ Z_H (a subinterval of b, or two);
* (F4) if (y,ε) ≠ (y′,ε′): |Σ_{d∈J} D(d)(X(y+εd)−q)(X(y′+ε′d)−q)| ≤ CV, over the d ≥ Z_H in J for which **both numbers y+εd and y′+ε′d lie in the blocks,** [Z, Z+M).

*Proof.* In (F3) |x−y| = |x−y′| for at most one x, and by (★) only boundedly many further x have two linked classes. For every other x the three classes are independent, so the term has mean 0 and variance at most q³. A coin belongs to one number or one length. As x ↦ |x−y| is one-to-one on b and π is one-to-one, each coin enters at most three terms.
Bernstein gives the bound, the exceptional x add O(1), and there are polynomially many choices. (F4) is the same with y+εd = y′+ε′d for at most one d. (F1), (F2) are the same with variances at most Bq² and Bq. ∎

**Matching lemma.** *Let F be a set of triples on a point set of size at most n^C (three points each), with at most Δ ≤ n^C triples at a point and at most P ≥ 1 at a pair of points. Put η = (P/Δ)^(1/3)·L. For any set A of points there are disjoint triples in F that cover all but at most*
Σ_{v∈A}(1 − deg(v)/Δ) + Cη|A| *points of A.*

*Proof.* We may assume η ≤ 1/C (else there is nothing to prove, as deg(v) ≤ Δ); so Δ ≥ CP is large. We may also assume that Δ is a whole number: replace it by its floor. The degrees are whole numbers, so the hypothesis stays true, the first sum does not grow, and η changes by a constant factor. In this proof whp means failure at most n^(−K), with K so large in terms of the exponent of n in the lemma that all failures together have probability at most η.

*Making it regular.* Let r be an odd number with Δ < r ≤ Δ+2. Take 3r copies of F. For each point v, the 3r copies of v, named (i, z) with i ∈ {1,2,3}, z ∈ Z_r, get the new triples {(1,z), (2,z+t), (3,z+2t)}, t = 1, …, Δ−deg(v). Two points determine t and z (r is odd), so new pairs lie in at most one triple. Now every point is in exactly Δ triples, a pair still in at most P.

*Bites.* Put ε = η, p₀ = 1. Before bite i there is a set of living points; the living triples are those with three living points. Let D_i = p_i²Δ, and suppose every living point is in D_i(1±δ_i) living triples, with fixed numbers δ_i ≤ 1/10, δ₀ = 0. **If this fails before some bite, stop there;** the matching found so far is kept. The probabilities below of living before bite i include that nothing failed until then. Select each living triple with probability ε/D_i, independently. Selected triples that meet no other selected triple join the matching.
Every point of a selected triple dies. A living point escapes this with probability (1−ε/D_i)^deg, between s_i := 1−ε(1+δ_i) and 1−ε(1−δ_i)+ε². Let it also die by a coin of its own, so that **each living point survives with probability exactly s_i**. Put p_{i+1} = s_i p_i. Stop at the first p_T ≤ A₀(P/Δ)^(1/3), A₀ a large constant. As 1−2ε ≤ s_i ≤ 1−ε, also p_T ≥ (P/Δ)^(1/3) and εT ≤ ln(1/p_T) ≤ CL.

*Degrees.* Fix a living v, and let Z be the number of living triples {v,a,b} such that a and b are not in a selected triple avoiding v and pass their coins. If v survives, no selected triple holds v, so Z is its new degree. The triples that hold both v and a, or both a and b, number at most P, so for one triple the probability is s_i²(1±CεP/D_i), and the mean of Z is s_i²D_i(1±δ_i)(1±CεP/D_i).
Z depends on independent choices: one selected triple f changes Z by at most c_f ≤ 3P, and Σc_f ≤ CD_i² (count v's triples, their points, the triples there), so Σ(ε/D_i)c_f² ≤ CPεD_i; the coins, of probability at most Cε, give at most the same. Freedman's inequality for the choices revealed one by one gives |Z − mean| ≤ C(√(PεD_iL) + PL) whp. By the stopping rule εD_i ≥ PL, so both errors, relative to D_i, are at most C√(εPL/D_i), and we may take
δ_{i+1} = δ_i + C√(εPL/Δ)/p_i. **The errors only add up; they are not multiplied from bite to bite,** because the coins make the survival exact. As the p_i fall geometrically, Σ_{l≤i} 1/p_l ≤ C/(εp_i), so

  δ_i ≤ C√(PL/(εΔ))/p_i ≤ C(P/Δ)^(1/3)/p_i ≤ C/A₀ ≤ 1/10.

*A point is seldom missed.* A point lives before bite i with probability at most p_i. In bite i it dies without being matched only by its coin, probability at most Cε(ε+δ_i), or because it is in a selected triple that meets another one, probability at most Cε². So the probability that a point is not matched is at most

  p_T + Σ_i p_i·Cε(ε+δ_i) + η ≤ p_T + Cε + C·εT·(P/Δ)^(1/3) + η ≤ Cη, the lone η being for a stop by failure.

*No triple is favoured.* Three points of a living triple all survive bite i with probability at most s_i³(1+CεP/D_i). As ΣεP/D_i ≤ CP/D_T ≤ C(P/Δ)^(1/3), a given triple lives before bite i with probability at most p_i³(1+Cη), and it is matched with probability at most Σ_i (ε/D_i)p_i³(1+Cη) = (1+Cη)/Δ · Σεp_i ≤ (1+Cη)/Δ, because εp_i ≤ p_i − p_{i+1}.

*End.* In one fixed copy of F, a point v ∈ A is matched by a triple of F with probability at least 1 − Cη − (Δ−deg(v))(1+Cη)/Δ. Add over A and take an outcome at least as good as the mean. ∎

This is weaker than Molloy and Reed's theorem (one matching, not a colouring), and enough here. [Referee A](../../tools/meet/referee/matching_A.md) read the lemma and its use: correct, with three small repairs (whole Δ, failure probability, stopping), all made above.

**Round lemma.** Assume (F1)–(F4). Let 𝒞 be a set of nodes of round j whose parents are numbered, outside E if j ≥ 1. Given all this, give each c ∈ 𝒞 independently a block b(c): uniform in the window of its parent's block (j ≥ 1), uniform in all blocks (j = 0). Let 1 ≤ Γ ≤ 2, and suppose that whp

* each block is chosen by at most ΓqB nodes c; each block holds parents of at most ΓqB/(1+1/w) nodes c (j ≥ 1), or |𝒞| ≤ ΓqM (j = 0);
* at most κ nodes c have the same parent and the same b(c).

*Then whp all but C((Γ−1)+λ)qM nodes c ∈ 𝒞 get different numbers in X∩b(c) with different lengths in D,* where λ = (κ/𝒟)^(1/3)L + (L/(q³B))^(1/4) + √(L/(qB)) + Z_H/B.

*Proof.* If λ > 1/C there is nothing to prove, as |𝒞| ≤ 2qM. So 𝒟 ≥ CκL³ and q³B ≥ CL. Take the triples (c, x, d) with x ∈ X∩b(c), d ∈ D, x = y(c)+ε(c)d.

*At a child.* By (F1), 𝒟(1±Cλ) triples; note L/𝒟 ≤ L/(q³B).

*At a number.* Let c₁, …, c_N have b(c_i) = b, N ≤ ΓqB, with parents at y_i. For x ∈ X∩b, deg(x) = Σ_i D(|x−y_i|) over the i with |x−y_i| ≥ Z_H (shorter lengths are not dealt). Let N_x ≤ N be the number of these i; qN_x ≤ Γ𝒟. Expanding the square, and using (F1), (F2) for the at most Nκ pairs with y_i = y_{i′} and (F3) for the others,

  Σ_{x∈X∩b} (deg(x) − qN_x)² ≤ C(Nκ𝒟 + N²V).

Nothing about the y_i was used. By Cauchy–Schwarz over at most CqB numbers x, and adding over the m blocks, the total of (deg(x) − Γ𝒟)₊ is at most

  C·qM·√(κ𝒟 + qBV) = C·qM𝒟·√(κ/𝒟 + V/(q³B)) ≤ Cλ·qM𝒟.

*At a length.* For a length d let R(d) be the number of c with y(c)+ε(c)d ∈ b(c). **Whp R(d) ≤ ΓqB + C(√(qBL)+L) for all d.** Given the past, R(d) is a sum of independent indicators, so only the mean matters. For j = 0 each c has probability at most 1/m. For j ≥ 1 write d = δB + r, 0 ≤ r < B.
If ε = +1 and the parent is in block a, then y+d lies in block a+δ or a+δ+1. For this to be in the window, 2a must lie in [m−2−δ−K, m−1−δ+K], which holds 2K+2 whole numbers, so K+1 values of a. The same holds for ε = −1. So at most 2K+2 = w+1 blocks a matter, and each c with its parent there has probability at most 1/w.
The mean is at most (w+1)/w · ΓqB/(1+1/w) = ΓqB.

For d ∈ D, deg(d) = Σ X(y(c)+ε(c)d) over the c counted in R(d). Then

  Σ_{d∈D} (deg(d) − qR(d))² ≤ C(|𝒞|κ𝒟 + |𝒞|·qB·V).

Indeed the d counted for one c form an interval of B lengths. Two nodes c, c′ with the same parent have the same interval (if b(c) = b(c′)) or disjoint ones; this gives the first term. Otherwise, if the intervals meet, c′ is counted at an end of c's interval, so there are at most 2 max R ≤ CqB such c′, and (F4) applies to the common part, where both numbers lie in the blocks b(c), b(c′).
As |𝒞| ≤ 2qM and |D| ≤ CqM, Cauchy–Schwarz bounds the total of (deg(d) − Γ𝒟(1+Cλ))₊ by C·qM·√(κ𝒟+qBV) ≤ Cλ·qM𝒟, as before.

*Matching.* Remove at most Cλ·qM𝒟 triples so that every point is in at most Δ = Γ𝒟(1+Cλ). Two points lie together in at most 2κ triples: (c,x) and (c,d) determine the third point; for (x,d) there are two possible y and at most κ children each. Apply the matching lemma with A = 𝒞 and P = 2κ. The degrees of the c add up to at least |𝒞|𝒟(1−Cλ) − CλqM𝒟, so at most
|𝒞| − [|𝒞|𝒟(1−Cλ) − CλqM𝒟]/Δ + Cλ|𝒞| ≤ C((Γ−1)+λ)qM nodes c are not covered. The others are the served nodes. ∎

**Left over in round H.** Let the tops choose uniform independent blocks. Hub s has k_s/m tops in block b in the mean, and at least q_H((B/g)k_s/k − 1)(g − Z_H) places. Bernstein for each s, b, then Cauchy–Schwarz over the m|H| pairs: if q_H ≥ k/M, whp at most

  u_H ≤ C(kZ_H/g + m|H|g + √(m|H|nL) + m|H|L)  (1)

tops are left over. If q_H ≥ (1+θ)k/M with 1 ≥ θ ≥ 2Z_H/g, the first term is absent, because (1+θ)(1−Z_H/g) ≥ 1.

## 4. Theorem 1

**Sizes.** h = n^(1/10), m = n^(1/5), w ≈ √m, k* = n^(7/10), g ≈ n^(2/5), rounded. No closure. The hubs get 0, …, |S|−1, high ones first; Z = |S|, Z_H = |H| ≤ n^(3/10). M is the largest multiple of mg with M ≤ n−|S|. ρ = C₁h√(L/B).
Put whole pieces aside until the others hold at most (1−2ρ)M nodes; n_j and k_s now count only pieces that are kept, and q_j = n_j/M, q_H = n_H/M.

**Blocks.** Tops get uniform blocks; a child of a node in block a gets block m−1−a+ξ mod m, ξ uniform in −K..K; all independent of each other and of the dealing. So each node's block is exactly uniform and pieces are independent of each other. By Bernstein, whp for all j, b, the number N_{j,b} of nodes of round j in block b, and the number of them with parent in b, are

  q_jB(1 ± η_j), with q_jη_jB = C(√(hq_jBL) + hL), so Σ_j q_jη_j ≤ C(h√(L/B) + h²L/B).  (2)

**Rounds.** For j ≥ 1 apply the lemma to the nodes with parents outside E, for j = 0 to all nodes, with Γ = (1+1/w)(1+Cη_j); if this exceeds 2, serve nobody. Round H as in §2. *A node that is not served takes any unused number of X_j∩b or Res∩b in its own block b.* There is one: Res∩b is asked at most Σ_j(N_{j,b} − |X_j∩b|)₊ ≤ CB(h√(L/B)+h²L/B) times,
and |Res∩b| ≥ ρB/2 is more if C₁ is large. So every node is in the block drawn for it, whatever failed before, and (2) stays valid. At the end the pieces put aside take the unused numbers.

**Count.** Served edges have different lengths. The other edges, as a share of n:

| edges | share | here |
|---|---|---|
| from a hub up to its parent | 2/h | n^(−1/10) |
| in or above pieces put aside | C((\|S\|+mg+h)/n + ρ) | n^(−1/10) |
| parent in E | Cw/m | n^(−1/10) |
| Σq_j(Γ−1) | C(1/w + Σq_jη_j) | n^(−1/10) |
| matching, j ≥ 1 (κ ≤ h) | (h/B)^(1/3) Σq_j^(1/3) L ≤ h B^(−1/3) L | n^(−1/6) L |
| matching, j = 0 (κ ≤ C(k*/m + L)) | (κ/B)^(1/3)L | **n^(−1/10) L** |
| fourth root | (L/B)^(1/4) Σq_j^(1/4) ≤ h^(3/4)(L/B)^(1/4) | n^(−1/8) L^(1/4) |
| rest of λ | h√(L/B) + \|H\|/B | smaller |
| round H, by (1) | \|H\|/g + m\|H\|g/n + √(m\|H\|L/n) + m\|H\|L/n | n^(−1/10) |

**At most Δ ≤ n^(1/9) edges at a node.** Take h = n^(1/9), m = n^(2/9), and k* > Δ, so H is empty, Z_H = 0, g = 1, κ ≤ Δ. The lines 1–4 give n^(−1/9), the matching (Δ/B)^(1/3)h^(2/3)L ≤ n^(−4/27)L, the fourth root n^(−1/9)L^(1/4). ∎

## 5. Theorem 2: sizes, hubs, one round

**Sizes.** h = n^(3.5c), m = n^(9.5c), w ≈ √m, k* = n^0.61, θ = ρ = n^(−c), c = 1/130, n large (for small n number node by node: 3n numbers always suffice). A round is **thin** if n_j < n^(1−7c). If H is not empty, Z_H = 6|H| and g = |H|n^(1.5c) rounded; else Z_H = 0, g = 1. **Z = Z_H + C(|S|+L)/ρ².**
q_j = (1+θ)n_j/M if the round is not thin (H included), 0 if thin. M is the least multiple of mg with (1+θ)n ≤ (1−2ρ)M. Numbers used: at most Z + M ≤ n + Cn^(1−c), since |S|/ρ² ≤ Cn^(1−1.5c) and mg ≤ n^0.6.

**High hubs,** from the top down, get numbers in [0, Z_H) so that edges between two of them have different lengths. Each has at most one numbered neighbour, so at most |H| used numbers and 2|H| repeated lengths are excluded. These lengths are below Z_H, and nothing else will be. *Then deal.*

**Low hubs,** from the top down, get numbers in [Z_H, Z). Each has at most two numbered neighbours among the hubs: its parent, and at most one high hub just below it (two would have it as their common ancestor, and H is closed). For all y ≠ y′ in [0, Z), whp at least ρ²(Z−Z_H)/8 numbers x in [Z_H, Z) have |x−y| and |x−y′| in HubD: here d < Z, so the coins are the lengths' own,
at most CZ_H numbers x have a length below Z_H, the mean is at least ρ²(Z−Z_H)/2 ≥ C(|S|+L), and Bernstein applies. At most 5|S|+1 of them are excluded by used numbers, used lengths, and |x−y| = |x−y′|. So **all edges between hubs get different lengths,** in HubD or below Z_H.

**A round.** *Special* nodes: all nodes of thin rounds, all nodes with a tail, all nodes with parent in E. The others choose blocks as in §3 and are served by the lemma or by round H; u_j of them are left over. Special and left-over nodes are then **placed in reserve** one by one: draw a new uniform block b′ among all m; in b′ take an unused x ∈ Res with |x−y| ∈ ResD unused, y the parent's number.
If the node has a tail to a hub numbered y′, demand also |x−y′| ∈ ResD unused and different from |x−y|; this serves the tail.

Every edge is now served, if (i) the lemma applies with Γ = 1 in each round that is not thin, and (ii) the reserve never fails. All failure events below have probability at most n^(−9) in total.

## 6. Theorem 2: loads and reserve

**(i) Claim.** *Whp, in every round j that is not thin, for every block a: at most (1+θ/3)n_j/m nodes choose b(c) = a, and at most (1+θ/3)n_j/m have their parent in a.*

This gives Γ = 1, because q_jB = (1+θ)n_j/m and (1+1/w)(1+θ/3) ≤ 1+θ. The proof is by induction on the rounds; H and 0 come first together.

Let f ≥ 0 be a function on the nodes at depth i of the pieces, f ≤ h, with sum |f|; let G(f) be the largest total of f in one block, for the final blocks. Let f_T be the part of f on nodes with tails, and f′ the function at depth i−1 that adds up f over the children without tail. Then |f| = |f′| + |f_T|. **If round i ≥ 1 is not thin, whp**

  G(f) ≤ μ + C(√(hμL) + hL), μ = (1+|E|/m)G(f′) + |f_T|/m + hu_i/m.  (3)

Proof: a block b is in the window of at most w blocks a ∉ E, each sending it at most G(f′)/w in the mean. Nodes with parents in E, nodes with tails and left-overs carry at most |E|G(f′), |f_T|, hu_i, and get fresh uniform blocks. The matching decides which nodes are left over, but only then are their new blocks drawn. Bernstein with terms at most h, once for the choices b(c) and once for the new blocks, gives (3).
In a thin round all nodes get fresh uniform blocks, and at depth 0 all blocks are uniform; there (3) holds with μ = |f|/m + hu_i/m.

To count parents take f(u) = number of children of u in round j without tail; to count choices take f = 1 on round j and make one step (3) without its reserve terms. Going up, each function counts descendants inside one piece, so f ≤ h always, and |f| ≤ n_j; the at most Ch² functions are fixed by the tree. After at most h steps, as long as the bracket is at most 2n_j/m,

  G ≤ (1+|E|/m)^h [ n_j/m + hΣ_{i<j}u_i/m + Ch(√(hn_jL/m) + hL) ].

With n_j ≥ n^(1−7c), the excess over n_j/m is, relative to n_j/m, at most C times

  hw/m + h n^(7c) Σu_i/n + h^(3/2)(mn^(7c)L/n)^(1/2) + h²mn^(7c)L/n.  (4)

By induction the lemma applied with Γ = 1 to the earlier rounds, so Σu_i ≤ Cλ*n + u_H, λ* the largest λ. In rounds that are not thin q ≥ n^(−7c)/2; κ ≤ h for j ≥ 1, and κ ≤ Ck*/m for j = 0. The powers of n (strict, so logarithms do not matter):

| quantity | exponent at c = 1/130 | must be below |
|---|---|---|
| (L/(q³B))^(1/4) | −(1−30.5c)/4 = −24.9c | −11.5c |
| (h/(q²B))^(1/3) | −(1−27c)/3 = −34.3c | −11.5c |
| (k*/(mq²B))^(1/3) | −(0.39−14c)/3 = −12.2c | −11.5c |
| √(L/(qB)), Z_H/B | −56.8c, −69.8c | −11.5c |
| u_H/n: m\|H\|g/n, √(m\|H\|/n), m\|H\|/n | −17.6c, −34.9c, −69.8c | −11.5c |
| hw/m | −1.25c | −c |
| third and fourth terms of (4) | −51.5c, −106.5c | −c |
| 1/w and Z_H/g | −4.75c, −1.5c | −c |

As h n^(7c) = n^(10.5c), all four terms of (4) are o(θ), and (1) holds without its first term. This proves the claim. ✓

**(ii) The reserve.** Let U be the number of nodes placed in it: thin rounds at most (h+2)n^(1−7c), tails at most |S|, parents in E at most Cwn/m, left-overs at most n^(1−11.5c). So **U ≤ Cn^(1−3.5c)**.

*Supply.* Whp for every block b and all y ≠ y′ in [0, Z+M) at least ρ³B/4 numbers x ∈ Res∩b have |x−y|, |x−y′| ∈ ResD. The two lengths differ for all but one x. If x = π(|x−y|), the events "x not in X_H" and "|x−y| not in D_H" are the same, which only raises the probability of what is wanted; so the mean is at least ρ³(B−CZ_H−1). Each coin enters boundedly many terms, and ρ³B ≥ n^0.8.
Here y may be the number of a high hub, where (★) is not available.

*Demand.* Each new block is uniform given everything before it. So whp each block receives at most C(U/m+L) nodes of the reserve. For an interval W of at most B lengths, a placed node uses a length of W on a given one of its at most two edges only if b′ meets y+W or y−W (or the same with y′), at most 4 blocks. So whp at most C(U/m+L) used reserve lengths lie in W.
When a node comes to b′, the lengths |x−y|, x ∈ b′, lie in at most two such intervals, and each used length excludes at most two x; the same for y′; |x−y| = |x−y′| excludes one. So at most C(U/m+L)+1 numbers x are excluded. This is less than ρ³B/4, since U/m ≤ Cn^(1−3.5c)/m while ρ³B ≥ n^(1−3c)/m. A number is left. ✓

All n−1 lengths are different, and so are all numbers. ∎

## 7. My own lead: c = 1/101

The constraints on the exponents are linear, so the best c for this scheme comes from a linear program. With w free (not √m) its supremum is **1/100**, and it is not reached. The sizes h = n^(3.025c), m = n^(5.075c), w = n^(1.025c), k* = n^(293/505), g = |H|n^(1.025c), thin below n^(1−6.05c), θ = ρ = n^(−c), with **c = 1/101**, satisfy every inequality of §§5–6 strictly
(least slack 0.025c, exact fractions; m was misprinted as n^(5.025c) until [referee C](../../tools/meet/referee/distinct_C.md) found it, the program had 5.075). Nothing else in the proof changes. At 1/100 the binding lines are round 0 at low hubs of nearly k* pieces and the term m|H|g/n of round H: the gain has to come from the hubs, not from the fourth root in (F3), (F4).
So the eigenvalue bound proposed in DISTINCT.md §6 would not improve Theorem 2 by itself.

## 8. Literature

* **[Gnang, arXiv:2202.03178v4](https://arxiv.org/abs/2202.03178), 27 Dec 2026.** Theorem 1.1: there is an n₀ such that every tree on n ≥ n₀ nodes is graceful. "We prove in Lean 4"; it follows and says it corrects [Younso's preprint](https://hexagonmath.org/2612.01789v4); no value of n₀; it reports only the three standard axioms and no placeholder.
  **Read:** abstract, §§1–2, §11. **Not checked:** the proof. The arXiv source holds the TeX file only, and the text read gives no address for the Lean files, so I could not look at them. Not peer reviewed as far as I found. No verdict here.
  What remains ours if it is right: a proof of a few pages, a randomised recipe that places the tree round by round, and constants that could be computed (n₀ there could not, by its own account).
* [Letzter, Pokrovskiy, Williams, arXiv:2511.11331v2](https://arxiv.org/abs/2511.11331): Theorem 1.3 has (1−ε)n different lengths, no rate. §1.1 calls "every tree, (1+o(1))|T| numbers, all lengths different" "a natural next step". Theorem 2 is that statement with a rate. (Read: §§1–2.)
* [Adamaszek, Allen, Grosu, Hladký, arXiv:1608.01577](https://arxiv.org/abs/1608.01577): the same with (1+γ)n numbers, for at most O(n/ln n) edges at a node. (Read: introduction.)
* [Okechukwu, arXiv:2611.01340](https://arxiv.org/abs/2611.01340): 2m − diameter, every tree. (Abstract.)
* Three web searches under these names found no rate for either theorem, and no other version of Theorem 2.

## 9. What a machine did

Nothing the proof rests on. [`distinct_B.py`](check_distinct_B/distinct_B.py) ([output](check_distinct_B/distinct_B.out)) was written from the text; `distinct.cpp` was not read. It checks:

* the hubs on 1,200 trees: never two hubs below a piece, never two high hubs just below a low one; without the closure 361 of the trees have two hubs below a piece;
* π and (★) on 200 strip patterns, and the count K+1 in 8,050 cases, attained in 3,128;
* the size of (F3) over 4.5 million pairs for one dealing (B = 6,000, q = 0.12): at most 1.76·√(q³B ln B). Parents picked *against* the dealing raise the excess at the numbers from 0.040 to 0.141 of all triples; the lemma allows 1.27 at this size, so this shows the direction of the effect and tests no constant;
* both tables of exponents, and §7, with exact fractions;
* the bites of the matching lemma, in [`nibble_B.py`](check_distinct_B/nibble_B.py) ([output](check_distinct_B/nibble_B.out)), on 4,001 points a class: 64, 50 and 36 % of the points stay unmatched for Δ = 50, 200, 800. It falls with Δ as it should; three small sizes do not test the exponent 1/3.

## Words

| word | plain meaning | example |
|---|---|---|
| hub, piece, tail | a removed node; a connected part left over; the edge from a piece down to a hub | two brooms joined by an edge: two hubs, all pieces single nodes |
| block, window | B consecutive numbers; the w blocks opposite the parent's | m = 9, K = 1: block 1 has the window 6, 7, 8 |
| dealing | every number and every length is given to a round at random before the start | |
| served, left over, special | got a number and a length of its round; tried and did not; did not try | |
| reserve | numbers and lengths kept back for left-over and special nodes | |
| strip | g consecutive numbers kept for tops of one high hub | |
| thin round | one with fewer than n^(1−7c) nodes; goes to the reserve whole | |
