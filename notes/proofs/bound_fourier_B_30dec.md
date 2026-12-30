# Trees with 10⁷k² ln(16k) edges are k-gracious, and the same for sums (reader B, 30 Dec 2026)

**Theorem 1.** Let k ≥ 2. Every tree with **m ≥ 10⁷k² ln(16k)** edges and fewer than k leaves at every node is k-gracious.

**Theorem 2.** Let A be an abelian group with k ≥ 2 elements. Every tree with m ≥ 10⁷k² ln(16k) edges and fewer than k leaves at every node is A-cordial.

**Corollary.** A smallest tree that is not k-gracious (not A-cordial) has fewer than 10⁷k² ln(16k) edges. So for each k, and each A, "all trees" is true as soon as it is true for the finitely many trees below that size.

**Theorem 3 (own lead, section 11; first version, unrefereed).** The logarithm can be dropped: **m ≥ 10⁷k²** is enough in both theorems.

| k | Theorems 1 and 2, edges | Theorem 3, edges | before, 10²⁴k⁴ |
|---|---|---|---|
| 2 | 1.4·10⁸ | 4·10⁷ | 1.6·10²⁵ |
| 8 | 3.1·10⁹ | 6.4·10⁸ | 4.1·10²⁷ |
| 9 | 4.0·10⁹ | 8.1·10⁸ | 6.6·10²⁷ |
| 11 | 6.3·10⁹ | 1.2·10⁹ | 1.5·10²⁸ |

**Method.** A random labelling, a tilt, and a local limit theorem in which the third and fourth moments are averaged over the Gaussian instead of being bounded at the worst point.
Barvinok and Hartigan do this for integer points in polytopes and contingency tables, as an asymptotic statement ([arXiv 0910.2497](https://arxiv.org/abs/0910.2497); sections 1 and 2 read, where their E K₃² is 36 times our E T², and their K₄ is the fourth cumulant, whose fourth-moment part is our Q).
For densities in dimension d, Katsevich proves a relative error of order d²/n for the saddlepoint approximation ([arXiv 2510.21545](https://arxiv.org/abs/2510.21545); abstract and introduction read), the same square as here.
**Prior work.** Grannell, Griggs and Holroyd asked for every k and proved k ≤ 5 ([Discrete Math. 231 (2001) 199–219](https://doi.org/10.1016/S0012-365X(00)00318-6)). A theorem of this kind for k-gracious was not found in what we searched ([search record](../lit_large_trees_30dec.md)).
For A = Z_k and sums, the finite check is Hovey's own lemma, with trees and rooted forests on k nodes, as quoted by [Driscoll, Krop and Nguyen](https://arxiv.org/abs/1604.02105). Some small trees fail for other groups: the paths of 4 and 5 nodes for Z₂×Z₂ ([Pechenik and Wise 2012](https://eudml.org/doc/270879)).
**In this notebook.** The weaker bound 10²⁴k⁴: [`step_B_30dec.md`](step_B_30dec.md). First version of this one: [`BOUND.md`](../../src/gracious/BOUND.md); referee A: [`bound_A.md`](../../tools/meet/referee/bound_A.md). This file is complete in itself; the status is the helm's to set.

![left: the oscillation has one peak in the cell; right: the four regions near the middle](../../figures/bound_fourier_B.png)

*The proof in one picture, k = 2* ([script](check_bound_fourier_B/regions.py)). The chance that the free nodes hit the wanted counts is an integral of a wave f over the orange cell. Left: the wave has a single peak there. Right: near the peak it is a Gaussian up to a small error on the blue part M1,
and the other three parts are too small to cancel it.

## Words
| word | meaning | example |
|---|---|---|
| value of an edge | sums: x(a) + x(b). Differences: number of the top end minus number of the bottom end | top 1, bottom 3, k = 5: difference 3 |
| top, bottom | the two colours of the nodes; every edge joins a top to a bottom node | in a path the nodes alternate |
| counts | how often each element occurs on nodes, then on edges: 2k whole numbers | path numbered 0, 1 with k = 2, sums: (1, 1; 0, 1) |
| free nodes I | the separate nodes numbered last, q of them; R is all other nodes | half the leaves of a comb |
| pattern of a free node | the numbers on its neighbours, with a minus sign in the version for differences | a free leaf beside a node numbered 1, k = 5, differences: (4) |
| tilt λ | favour some numbers slightly on the free nodes, so that the average lands on the wanted counts | a coin with chance 0.51 |
| cell C | the points nearer to 0 than to any other point of the dual lattice | the orange square, left |
| Δ(θ) | how far θ is from giving no oscillation | Δ = 0 on H |
| \|h\|²_Γ, T, Q | second, third and fourth moments of the free nodes in the direction h | Q > 1 in the part M2 of the picture on the right |

## 1. Definitions
T is a tree with m edges and n = m + 1 nodes, coloured top/bottom; A is an abelian group with k ≥ 2 elements; x numbers the nodes by A. Two versions are treated together.
* **Sums.** The value of an edge ab is x(a) + x(b). T is **A-cordial** (Hovey 1991) if for some x the node counts of any two elements differ by at most 1, and so do the edge counts.
* **Differences.** A = Z_k, and the value of an edge is x(top) − x(bottom). T is **k-gracious** if for some x the node counts are those of 0, …, m mod k and the edge counts are those of 1, …, m mod k.

*In the version for differences either colouring will do:* if x is k-gracious for one colouring, then m − x is for the other, since v ↦ m − v permutes 0, …, m and every edge value is unchanged.

Counts are vectors in Z^{2k}: a **node block** and an **edge block** of k coordinates. V(x) is the vector of counts of x, and τ = (N, M) is the wanted vector. For a vector N of k whole numbers put σ(N) = Σ_a N_a·a ∈ A.
Let w(u) = deg u, except that w(u) = −deg u for a bottom node in the version for differences. Then **the sum of all edge values is Σ_u w(u)x(u)**. In the version for differences Σ_u w(u) = m − m = 0.
Also e(t) = e^{2πit}; ‖t‖ is the distance from t to the nearest integer; |·| is the Euclidean norm. Characters of A are written additively, χ: A → R/Z; there are k of them. [B] is 1 if B holds and 0 otherwise.

**The wanted counts.** Differences: N, M are the counts of 0..m and of 1..m, so σ(N) = σ(M) = S mod k with S = mn/2. Sums, δ = 2 (δ is defined in section 2): any N, M with entries differing by at most 1 and totals n, m.
Sums, δ = 1: write n = ak + b with 0 ≤ b < k. If b ≥ 1, N is a + 1 on a set of b elements containing 0, and a elsewhere; if b = 0, N is a everywhere. M is N with 1 taken off at the element 0. Then σ(N) = σ(M), and both have entries differing by at most 1.
In all cases **each entry of N is within 1 of n/k and each entry of M within 1 of m/k.**

**Proof of the Corollary from Theorems 1 and 2.** Let T be a smallest failing tree and suppose m is at least the bound. Then some node v has k leaf neighbours. Delete these k leaves; the smaller tree has a good labelling. Put the leaves back with each element once.
Every node count rises by 1; the new edges take each value once, so every edge count rises by 1. The wanted counts of the version for differences rise by exactly 1 each too, and balanced counts stay balanced. So T does not fail, a contradiction. ∎

From here T satisfies the hypotheses of Theorem 1 or 2.

## 2. The free nodes
**Claim.** There are δ ∈ {1, 2} and a set I of q ≥ n/18 nodes, all of one colour and of degree δ, such that for δ = 2 the closed neighbourhoods of the nodes of I are pairwise disjoint.

Let L be the number of leaves. If L ≥ n/9, take the leaves of the commoner colour (δ = 1).
If L < n/9, call a node *good* if it and both its neighbours have degree 2. In a tree Σ(deg u − 2) over the nodes of degree ≥ 3 is L − 2, and deg u ≤ 3(deg u − 2) there, so there are fewer than L such nodes, with total degree at most 3L.
The nodes that are not good are the L leaves, the fewer than L nodes of degree ≥ 3, and at most L + 3L nodes of degree 2 next to one of these: together at most 6L < 2n/3. So more than n/3 nodes are good, and more than n/6 are good and of one colour.
Nodes of one colour are at even distance, so two of them have disjoint closed neighbourhoods unless they are at distance 2. A good node has at most 2 nodes at distance 2. Choosing greedily, each choice excludes at most 3 nodes (itself included): q ≥ n/18. ∎

**In the version for differences choose the colouring so that I is top** (section 1). Then w(u) = δ on I in both versions. No edge joins two nodes of I, so all neighbours of I are in R. For δ = 1 several free leaves may share a neighbour, but at most k − 1 of them. For δ = 2 all leaves of T are in R.

For u ∈ I let z(u) ∈ A^δ list the numbers of its neighbours, each with a minus sign in the version for differences: its **pattern**. For y ∈ A let v_z(y) ∈ Z^{2k} be 1 at y in the node block plus, for each i ≤ δ, 1 at y + z_i in the edge block.
This is what a free node of pattern z contributes when it gets the number y, so V(x) = V_R + Σ_{u∈I} v_{z(u)}(x(u)), where V_R counts the nodes of R and the edges inside R. **From here on the two versions are the same**, except for two lines in section 4.
Note |v_z(y)|² ≤ 1 + 4 = 5 and |v_z(y) − v_z(y′)|² ≤ 2 + 8 = 10.

**Plan.** x is uniform on Aⁿ. We fix a good x on R (sections 4, 5) and show that some choice on I gives τ (sections 6 to 9). Given x on R, let Y = Σ_{u∈I} v_{z(u)}(x(u)), a sum of independent terms, and t = τ − V_R. We want Y = t.

## 3. The lattice
Let W ⊂ R^{2k} be the vectors whose node block adds to 0 and whose edge block adds to 0; r = dim W = 2k − 2. Let Λ ⊂ W ∩ Z^{2k} be generated by all v_z(y) − v_z(y′), over **all** z ∈ A^δ and y, y′ ∈ A. For θ = (α, β) with α, β: A → R/Z write
  F_z(y) = θ·v_z(y) = α(y) + Σ_i β(y + z_i).

**Claim.** F_z is constant for every z exactly when θ ∈ **H = { α = α₀ − δχ, β = β₀ + χ : α₀, β₀ ∈ R/Z, χ a character of A }**.

*Proof.* For θ ∈ H, F_z(y) = α₀ + δβ₀ + Σχ(z_i). Conversely let all F_z be constant. Changing z₁ alone to z₁ + h shows that β(y + z₁ + h) − β(y + z₁) does not depend on y; call it χ(h). Then χ(h + h′) = χ(h) + χ(h′), so χ is a character and β = β₀ + χ. Now α(y) + δχ(y) = F_z(y) + const is constant. ∎

An integer vector lies in the subgroup Λ of Z^{2k} exactly when every character of Z^{2k} that is trivial on Λ is trivial on it. So **an integer vector D is in Λ iff θ·D = 0 in R/Z for all θ ∈ H.** As H is a finite union of 2-dimensional tori, Λ has rank 2k − 2: it is a full lattice in W.

## 4. The wanted counts are on the lattice
**Claim.** Given x on R, t − Σ_{u∈I} v_{z(u)}(0) lies in Λ exactly when
  (C)  Σ_{u∈R} (w(u) − δ)·x(u) = σ(M) − δσ(N) in A,
and for uniform x on R this has probability at least 1/k.

*Proof.* The vector is D = τ − V(x⁰), where x⁰ is x on R and 0 on I. Both blocks of D add to 0, so for θ ∈ H the constants α₀, β₀ drop out, and
 θ·D = χ( σ(M) − Σ_u w(u)x⁰(u) − δσ(N) + δΣ_u x⁰(u) ). This is 0 for all χ exactly when (C) holds, because x⁰ = 0 on I.

Let d be the gcd of the exponent of A and all w(u) − δ with u ∈ R. The left side of (C) is a homomorphism from A^R onto dA, so it takes each value in dA with probability 1/|dA| ≥ 1/k. It remains to see that the right side is in dA.
* δ = 1: σ(M) = σ(N) in both versions, so the right side is 0.
* δ = 2, sums: a leaf lies in R and has w − 2 = −1, so d = 1.
* δ = 2, differences: the right side is −S. Leaves have w − 2 = −1 or −3, so d divides 3. If d = 3, all w(u) are ≡ 2 mod 3 (also on I) and add to 0, so 3 divides 2n, hence n, hence 2S = mn, hence S. ∎

## 5. The rest is typical
Theorems 1 and 2 give q ≥ n/18 ≥ 5.5·10⁵·k²ℓ, where **ℓ = ln(16k)** ≥ ln 32 > 3.46. Two things are asked of x on R.

**(i), δ = 2:** *every z ∈ A² is the pattern of at least q/(2k²) free nodes.* The patterns are independent and uniform, since the neighbourhoods are disjoint. By Chernoff this fails with probability at most k²e^{−q/(8k²)}.
**(i), δ = 1:** *μ := max_{χ≠0} |Σ_{u∈I} e(χ(z(u)))|/q ≤ 1/2.* (Some patterns may be missing.) The sum is Σ_p c_p e(±χ(x(p))) over the nodes p of R, with c_p ≤ k − 1 the number of free leaves at p; the terms are independent, of mean 0, and Σc_p² ≤ (k − 1)Σc_p = (k − 1)q.
If its size exceeds q/2, its real or its imaginary part exceeds q/(2√2). Hoeffding's inequality gives failure at most 4e^{−q/(16(k−1))} for each χ, so at most 4ke^{−q/(16k)} in all.

**(ii)** *|t − EY| ≤ D := √(2n)·(1 + √ℓ) + √(2k)*, where E is the average over uniform independent numbers on I. It fails with probability at most 1/(8k).
Averaging over I replaces each free node by 1/k in every node coordinate and each of its δ edges by 1/k in every edge coordinate. So U := V_R + EY has mean (n/k, …; m/k, …), and each block of U − mean is a sum of at most n terms e_X − (1/k, …, 1/k), with e_X the unit vector at a random element X.
In the node block the X are the numbers on R; in the edge block they are the values of the edges inside R, which are independent and uniform because these edges form a forest. The length of such a sum has mean at most √n (its square has mean at most n), and changing one X changes it by at most √2.
By McDiarmid's inequality it exceeds √n + √(nℓ) with probability at most e^{−ℓ} = 1/(16k). So with probability at least 1 − 1/(8k) both blocks obey this, and |U − mean| ≤ √(2n)(1 + √ℓ). Finally τ is within 1 of the mean in each coordinate, and t − EY = τ − U.

With q ≥ 5.5·10⁵k²ℓ the failures add to less than 1/k. **So some x on R satisfies (C), (i) and (ii) together. Fix it.** Everything that follows is about the independent free nodes. Note t − EY ∈ W, since both blocks of V_R + EY and of τ add to n and to m.

**(iii)** D < q/(59k). *Proof.* As n ≤ 18q, D ≤ 6√q(1 + √ℓ) + √(2k), and 59k·6(1 + √ℓ)/√q ≤ 354(1 + 1/√ℓ)/√(5.5·10⁵) ≤ 0.478·1.54 < 0.74, while 59k√(2k)/q < 0.001. ∎

## 6. What (i) gives
For θ = (α, β), with z and y uniform and independent, put **Δ(θ) = 1 − E_z |E_y e(F_z(y))|²** ∈ [0, 1].

**(iv)** For real η = (α, β) ∈ W and F_z(y) = η·v_z(y): Σ_{u∈I} Var_y F_{z(u)}(y) ≥ q|η|²/(2k).
**(v)** For all θ: Σ_{u∈I} (1 − |E_y e(F_{z(u)}(y))|²) ≥ (q/2)Δ(θ).

*Proof for δ = 2.* All terms are ≥ 0, and each z occurs at least q/(2k²) times; so (v) is clear, and the sum in (iv) is at least (q/2)·E_z Var_y F_z. Here **E_z Var_y F_z(y) = (|α|² + δ|β|²)/k**: for each z the average of F_z over y is 0, as α and β add to 0, so the left side is E F_z(y)²;
α(y) and the β(y + z_i) are, for fixed y, independent, and β(y + z_i) has mean 0, so the mixed terms vanish. (This formula holds for δ = 1 as well, and is used in section 8.)

*Proof for δ = 1.* (iv): Var_y F_z = (|α|² + |β|²)/k + (2/k)Σ_y α(y)β(y + z). Expand α = Σa_χ e(χ)/√k and β = Σb_χ e(χ)/√k; then a₀ = b₀ = 0, Σ|a_χ|² = |α|², Σ|b_χ|² = |β|², and Σ_y α(y)β(y + z) = Σ_{χ≠0} ā_χ b_χ e(χ(z)), as α is real.
Summed over u it is at most μq·Σ|a_χ||b_χ| ≤ μq|α||β| ≤ μq|η|²/2. So the sum is at least (q/k)|η|²(1 − μ).
(v): let g = e(α), h = e(β), with Fourier coefficients ĝ, ĥ (so Σ|ĝ|² = Σ|ĥ|² = 1). Then G(z) := E_y g(y)h(y + z) = Σ_χ c_χ e(χ(z)) with c_χ = ĝ(−χ)ĥ(χ). So Σ|c_χ| ≤ 1, and Σ|c_χ|² = E_z|G|² = 1 − Δ.
Expanding, Σ_u |G(z(u))|² is q(1 − Δ) plus terms with two different characters, which add to at most μq((Σ|c_χ|)² − Σ|c_χ|²) ≤ μqΔ. So the sum in (v) is at least q(1 − μ)Δ. ∎

**The tilted law.** For λ ∈ W with |λ| ≤ r₁ := 1/(4√5) give each u ∈ I, independently, the number y with probability p_u(y) proportional to exp(λ·v_{z(u)}(y)). Write E_λ, P_λ for this law and Γ_λ for the covariance matrix of Y. As |λ·v_z(y)| ≤ 1/4, **p_u(y) ≥ e^{−1/2}/k**.
A variance is min_c E(X − c)², so it is at least e^{−1/2} times the variance under the uniform law. With (iv):
  (S)  ηᵀΓ_λη ≥ γ|η|² for η ∈ W, with **γ := e^{−1/2}q/(2k)**.

**The average can be put on the target.** On W let Φ(λ) = Σ_{u∈I} log( (1/k)Σ_y exp(λ·(v_{z(u)}(y) − E v_{z(u)})) ) − λ·(t − EY). Then Φ(0) = 0, the gradient of Φ on W is E_λY − t, at λ = 0 it is −(t − EY), and the second derivative is Γ_λ.
So for |λ| = r₁, Φ(λ) ≥ −r₁D + γr₁²/2 > 0, because γr₁/2 = q/(16√(5e)·k) > q/(59k) > D by (iii). So the minimum of Φ on the ball |λ| ≤ r₁ is at an inner point, where the gradient is 0: **E_λY = t.** Fix this λ and write Γ = Γ_λ, p_u.
Every number has positive probability under P_λ, so it is enough to prove P_λ(Y = t) > 0.

## 7. One integral, and the region far from the dual lattice
Let y₀ = Σ_{u∈I} v_{z(u)}(0). Then Y − y₀ ∈ Λ always, and t − y₀ ∈ Λ by (C). Let Λ\* = {η ∈ W : η·l ∈ Z for all l ∈ Λ} be the dual lattice, and C = {η ∈ W : |η| ≤ |η − ζ| for all ζ ∈ Λ\*} its cell around 0. The translates of C by Λ\* cover W and overlap only in measure 0. Fourier inversion on Λ gives
  P_λ(Y = t) = (1/vol C)·∫_C f(η)·e(−η·t) dη,  f(η) = E_λ e(η·Y) = Π_{u∈I} E_λ e(η·v_{z(u)}(x(u))).
(The integrand is E_λ e(η·(Y − t)) with Y − t ∈ Λ, so it is Λ\*-periodic.) **We show that the real part of the integral is positive.**

**Λ\* and H.** If ζ ∈ R^{2k} represents an element of H, its orthogonal projection ζ_W on W is in Λ\*: it differs from ζ by a constant on each block, which does not change its product with elements of Λ ⊂ W.
So for η ∈ C and such ζ: |η| ≤ |η − ζ_W| ≤ |η − ζ|, the last step because η ∈ W.

**Lemma.** For η ∈ C: |η|² ≤ 4kΔ(η mod 1).

*Proof.* Taking for ζ the integer vector nearest to η (it represents 0 ∈ H) gives |η|² ≤ 2k/4 = k/2. So we may assume Δ < 1/8. Let g = e(α), h = e(β) for (α, β) = η mod 1, and a_χ = |ĝ(χ)|², b_χ = |ĥ(χ)|²: two probability vectors.
For δ = 2, E_y g(y)h(y + z₁)h(y + z₂) = Σ ĝ(−ψ₁ − ψ₂)ĥ(ψ₁)ĥ(ψ₂)e(ψ₁(z₁) + ψ₂(z₂)), summed over all pairs of characters; for δ = 1 see section 6. By Parseval in z, in both cases 1 − Δ = Σ_χ a_χ c_χ, where c_χ is the chance that δ independent characters drawn from b add to −χ. Also c is a probability vector. So
  Δ = ( (1 − |a|²) + (1 − |c|²) + |a − c|² )/2.
Let a₁ be the largest entry of a, at χ_a, and b₁ the largest of b, at χ_b. Then |a|² ≤ a₁ and |c|² ≤ |b|² ≤ b₁ (a convolution with a probability vector does not increase the length). Hence **(1 − a₁) + (1 − b₁) ≤ 2Δ** < 1/4; so a₁, b₁ > 3/4.
*The two characters match: χ_a = −δχ_b.* Otherwise, as c at −δχ_b is at least b₁^δ ≥ 9/16, c at χ_a is at most 7/16, and Σa_χc_χ ≤ (7/16)a₁ + (1 − a₁) = 1 − (9/16)a₁ < 0.58, against 1 − Δ > 7/8.
Choose α₀ with e(α₀) = ĝ(χ_a)/|ĝ(χ_a)|, and β₀ likewise. Then (α′, β′) = (α₀ + χ_a, β₀ + χ_b) ∈ H. Since |e(s) − 1| = 2sin(π‖s‖) ≥ 4‖s‖, E_y‖α − α′‖² ≤ E|g − e(α′)|²/16 = (2 − 2√a₁)/16 ≤ (1 − a₁)/8, and the same for β.
Lift (α′, β′) to the real vector ζ nearest to η coordinate by coordinate. Then |η|² ≤ |η − ζ|² = k(E‖α − α′‖² + E‖β − β′‖²) ≤ k·2Δ/8 ≤ 4kΔ. ∎

**The size of f.** For one free node, with y, y′ independent from p_u, 1 − |E_λ e(F_z(y))|² = E(1 − cos 2π(F_z(y) − F_z(y′))), and the pair (y, y′) has at least e^{−1} times its uniform probability. So this is at least e^{−1}(1 − |E_y e(F_z(y))|²) with the uniform average. Since s ≤ exp(−(1 − s²)/2) for 0 ≤ s ≤ 1, (v) and the Lemma give
  **|f(η)| ≤ exp(−qΔ/(4e)) ≤ exp(−q|η|²/(44k)) for all η ∈ C.**

## 8. Near 0
**This section uses only (S), E_λY = t, and q ≥ 5.5·10⁵k².** Let h = 2πη and Z_u = v_{z(u)}(x(u)) − E_λ v_{z(u)}(x(u)) ∈ W. Then |Z_u|² ≤ 10, since a point of a finite set is at most a diameter away from an average of the set. Under P_λ put X_u = h·Z_u (mean 0), m_j(u) = E X_u^j, and
  |h|²_Γ = hᵀΓh = Σ_u m₂(u),  g = exp(−|h|²_Γ/2),  T = −Σ_u m₃(u)/6,  Q = Σ_u m₄(u).
E_g and P_g are average and probability for the Gaussian density g/∫g on W; under it |h|²_Γ is chi-square with r degrees of freedom. Integrals are over η. Put
  **s\* := 10/γ = 20√e·k/q ≤ 33k/q ≤ 6·10⁻⁵/k**, so s\*r ≤ 66k²/q ≤ 1.2·10⁻⁴.

**Two averages.** E_g T² ≤ s\*r/2 and E_g Q ≤ 3s\*r.
*Proof.* Let Z̃_u = Γ^{−1/2}Z_u and w = Γ^{1/2}h, so that X_u = w·Z̃_u, w is a standard Gaussian vector on W under g, ΣE Z̃_uZ̃_uᵀ is the identity on W, and s_u := |Z̃_u|² ≤ 10/γ = s\*. Taking the trace, ΣE s_u = r.
*Q.* E_w(w·a)⁴ = 3|a|⁴, so E_gQ = 3ΣE s_u² ≤ 3s\*ΣE s_u = 3s\*r.
*T.* E_w[(w·a)³(w·b)³] = 6⟨a,b⟩³ + 9|a|²|b|²⟨a,b⟩. Let Z̃′ be an independent copy of the whole family. Then E_gT² = (6A₁ + 9A₂)/36 with A₁ = Σ_{u,u′}E⟨Z̃_u, Z̃′_{u′}⟩³ and A₂ = |Σ_u E s_uZ̃_u|².
Here A₁ ≤ s\*·Σ_{u,u′}E⟨Z̃_u, Z̃′_{u′}⟩² = s\*·tr(identity) = s\*r. For a unit vector a, a·ΣE s_uZ̃_u ≤ (ΣE s_u²)^{1/2}(ΣE(a·Z̃_u)²)^{1/2} ≤ (s\*r)^{1/2}·1, so A₂ ≤ s\*r. Together E_gT² ≤ (15/36)s\*r. ∎

**The ball M.** Let ρ₀ = 1/(2π√10) and M = {η ∈ W : |η| ≤ ρ₀}.
* *M lies in C.* Let 0 ≠ ζ ∈ Λ\*. The numbers ζ·(v_z(y) − v_z(y′)) are integers, and not all 0, since otherwise E_z Var_y = 0 and the formula of section 6 would give ζ = 0. So 1 ≤ √10|ζ|, |ζ| ≥ 0.316 > 2ρ₀ = 0.1007, and for η ∈ M, |η − ζ| ≥ |ζ| − ρ₀ ≥ ρ₀ ≥ |η|.
* *On M, |X_u| ≤ 2πρ₀√10 = 1.* So m₄ ≤ m₂ ≤ 1 for each u, and also m₂² ≤ m₄.

**For each u, on M:**
(a) log E e^{iX} = −m₂/2 − i·m₃/6 + R_u with |R_u| ≤ m₄/3.
 Put w₀ = E e^{iX} − 1. As E X = 0, |w₀| ≤ m₂/2 ≤ 1/2, and w₀ = −m₂/2 − i·m₃/6 + (at most m₄/24 in size). Also |log(1 + w₀) − w₀| ≤ |w₀|²/(2(1 − |w₀|)) ≤ |w₀|² ≤ m₂²/4 ≤ m₄/4. And 1/24 + 1/4 < 1/3.
(b) |E e^{iX}| ≤ exp(−m₂/2 + m₄/6) ≤ exp(−m₂/3).
 With an independent copy X′, |E e^{iX}|² = E cos(X − X′) ≤ 1 − E(X − X′)²/2 + E(X − X′)⁴/24 = 1 − m₂ + (2m₄ + 6m₂²)/24 ≤ 1 − m₂ + m₄/3. For the second step, m₄ ≤ m₂.

Since E_λY = t, f(η)e(−η·t) = Π_u E e^{iX_u}. So on M
  f(η)e(−η·t) = g·e^{iT + R} with |R| ≤ Q/3;  |f| ≤ g·e^{Q/6};  |f| ≤ g^{2/3}.
Let **T₀ = 3.3r + 30** = 6.6k + 23.4 ≤ 18.3k. Then s\*T₀ ≤ 0.0011. Cut M into three parts.

**M1: |h|²_Γ ≤ T₀ and Q ≤ 1.** |e^R − 1| ≤ e^{Q/3} − 1 ≤ 3(e^{1/3} − 1)·Q/3 ≤ 0.4Q by convexity. So Re f(η)e(−η·t) ≥ g·(cos T − 0.4Q) ≥ g·(1 − T²/2 − 0.4Q). Hence
  Re∫_{M1} f(η)e(−η·t)dη ≥ (P_g(M1) − E_gT²/2 − 0.4E_gQ)·∫g.
A point outside M1 has |η| > ρ₀, or Q > 1, or |h|²_Γ > T₀. By Markov the first has P_g at most E_g|η|²/ρ₀² ≤ (r/(4π²γ))·40π² = s\*r, and the second at most 3s\*r. For the third, E exp(|h|²_Γ/3) = 3^{r/2}, so it is at most 3^{r/2}e^{−T₀/3} ≤ e^{−10}, because (ln 3)/2 < 0.55 < 1.1.
Altogether Re∫_{M1} ≥ (1 − 4s\*r − e^{−10} − s\*r/4 − 1.2s\*r)∫g ≥ **0.999∫g**.

**M2: |h|²_Γ ≤ T₀ and Q > 1.** Here Q ≤ Σm₂ = |h|²_Γ ≤ T₀, as m₄ ≤ m₂. As a function of w, Q^{1/4} = (ΣE(w·Z̃_u)⁴)^{1/4} is a seminorm (an L⁴ norm of a linear function of w), and it is at most s\*^{1/4} for |w| = 1, because ΣE(w·Z̃_u)⁴ ≤ s\*ΣE(w·Z̃_u)² = s\*. So its Lipschitz constant is at most s\*^{1/4}.
Its mean is at most (E_gQ)^{1/4} ≤ (3.6·10⁻⁴)^{1/4} < 1/2. Gaussian concentration, P(F ≥ EF + s) ≤ exp(−s²/(2·Lip²)), gives for t ≥ 1, with s = t^{1/4} − 1/2 ≥ t^{1/4}/2,
  P_g(Q > t) ≤ exp(−√t/(8√s\*)).
For 1 ≤ t ≤ T₀, t/6 ≤ √t·√T₀/6 ≤ √t/(16√s\*), because s\*T₀ ≤ 9/64. So
  ∫_{M2}|f| ≤ ∫_{M2} g·e^{Q/6} ≤ ∫g·( e^{1/6}P_g(Q > 1) + ∫₁^{T₀} (1/6)e^{t/6}P_g(Q > t)dt ) ≤ ∫g·( e^{1/6 − 1/(8√s\*)} + (T₀/6)e^{−1/(16√s\*)} ).
As 1/√s\* ≥ 129√k, the bracket is at most e^{1/6 − 16√k} + 3.05k·e^{−8√k}. This decreases in k and is below **10⁻⁴** at k = 2.

**M3: |h|²_Γ > T₀, in M.** |f| ≤ g^{2/3} = exp(−|w|²/3) ≤ e^{−T₀/6}·exp(−|w|²/6), and the integral of exp(−|w|²/6) over W is 3^{r/2} times that of exp(−|w|²/2). So ∫_{M3}|f| ≤ 3^{r/2}e^{−T₀/6}∫g ≤ **e^{−5}∫g**, since (ln 3)/2 < 0.55 = 3.3/6.

## 9. Outside M, and the end
By section 7, ∫_{C∖M}|f| ≤ ∫_{|η|>ρ₀} exp(−q|η|²/(44k))dη ≤ e^{−qρ₀²/(88k)}·∫_W exp(−q|η|²/(88k))dη = e^{−qρ₀²/(88k)}·(88πk/q)^{r/2}.
On the other side ∫g = (2π)^{−r/2}(det Γ|_W)^{−1/2}. The trace of Γ is ΣE|Z_u|² ≤ ΣE|v_{z(u)}(x(u))|² ≤ 5q, so by the inequality of the arithmetic and geometric means det Γ|_W ≤ (5q/r)^r, and as r = 2k − 2 ≥ k, ∫g ≥ (r/(10πq))^{r/2} ≥ (k/(10πq))^{r/2}.
The ratio is at most (880π²)^{k−1}·e^{−qρ₀²/(88k)}. Here ln(880π²) < 9.1, and ρ₀² = 1/(40π²), so qρ₀²/(88k) ≥ 5.5·10⁵k/(3520π²) > 15k. So the ratio is below e^{9.1(k−1) − 15k} < **10⁻⁸**.

Adding up, Re∫_C f(η)e(−η·t)dη ≥ (0.999 − 10⁻⁴ − e^{−5} − 10⁻⁸)∫g > 0.99∫g > 0. So P_λ(Y = t) > 0, and some choice on I gives V(x) = τ. **Theorems 1 and 2 are proved.** ∎

## 10. What is by hand and what is by machine
The whole proof is by hand, for every k ≥ 2; no computation is used. In particular the bounds of sections 5, 8 and 9 are uniform in k as written, which replaces the program run to k = 3000 of the first version. The outside results used are Chernoff's, Hoeffding's and McDiarmid's inequalities and Gaussian concentration.
Machine only: the tests in section 13.

## 11. Without the logarithm (own lead)
**Status of this section: first version, unrefereed.**

**Theorem 3.** In Theorems 1 and 2, m ≥ 10⁷k² is enough.

The logarithm has one source: in section 5, (ii) had to fail with probability below 1/k to survive beside (C), and (i) for δ = 2 asked for every pattern. Instead we **average under the condition (C)**, which hardly changes the mean square, and allow a few missing patterns. Now q ≥ 5.5·10⁵k². Sections 1 to 4 and 7 to 9 stay word for word
(section 8 was written for this q); we need (iii), (iv) and (v) again.

**Mean square under (C).** *E[ |U − mean|² given (C) ] ≤ 2n + 4k.*
*Proof.* For one block with terms e_X − (1/k, …), X running over a family of random elements, |·|² = Σ_{X,X′}([X = X′] − 1/k), and [X = X′] − 1/k = (1/k)Σ_{χ≠0}e(χ(X − X′)). The terms with X, X′ the same member of the family give at most one each: at most |R| + m ≤ 2n for both blocks.
Let X, X′ be two different members. Let B = dA be the image of the left side c(x) = Σ_{u∈R}(w(u) − δ)x(u) of (C), and s ∈ B its right side. As P(C) = 1/|B|, the average of a function F given (C) is Σ_ψ E[F·e(ψ(c(x) − s))] over the characters ψ of B.
For F = e(χ(X − X′)) the average E[…] is that of a character of A^R times a constant: it is 0 unless the character x ↦ χ(X − X′) + ψ(c(x)) is trivial, and then it has size 1. For ψ = 0 it is not trivial, as χ ≠ 0. **For given χ ≠ 0 and ψ ≠ 0, at most 2 ordered pairs (X, X′) make it trivial:**
the character −ψ∘c is fixed, and it has to be x ↦ χ(X − X′).
 * Node block: X = x(v), X′ = x(v′). The character determines the set {v, v′}, so there are at most 2 orders.
 * Edge block, two edges with no common node: the character involves exactly the 4 end nodes. Two different ways of joining these 4 nodes by two disjoint edges of T would make a cycle in T. So the pair of edges is determined, up to order.
 * Edge block, two edges with a common node u: u has the same sign in both values, so it cancels, and the character involves exactly the other two ends. In a tree their common neighbour u is unique. So again at most 2 orders.
 (The number of nodes involved, 4 or 2, says which of the last two cases holds.)

So the pairs of different members add at most (1/k)·(k − 1)·(|B| − 1)·2 ≤ 2k for each block. ∎

**(ii′) and (iii).** By Markov, given (C), |U − mean|² ≤ 1.1(2n + 4k) with probability more than 0.09. Then |t − EY| ≤ D := √(1.1(2n + 4k)) + √(2k), and with n ≤ 18q, 59kD/q ≤ 59·6.3/√(5.5·10⁵) + 0.001 < 0.51. So (iii) holds.

**(i) for δ = 1, given (C).** An event of probability P has probability at most kP given (C). So μ ≤ 1/2 fails with probability at most 4k²e^{−q/(16k)}, which is far below 0.01.

**(i′) for δ = 2.** *Call z ∈ A² poor if it is the pattern of fewer than 0.6q/k² free nodes. Then in every row {z₁} × A and every column A × {z₂} at most k/90 of the k patterns are poor.*
If this fails, some set of j = ⌊k/90⌋ + 1 patterns in one row or column belongs to fewer than 0.6·jq/k² free nodes, while the expected number is jq/k². By Chernoff (e^{−ε²·mean/2} with ε = 0.4) this has probability at most e^{−0.08jq/k²} for one set. There are at most 2k·2^k such sets, and j ≥ k/90.
So, given (C), it fails with probability at most k·2k·2^k·exp(−0.08·5.5·10⁵·k/90) ≤ 2k²·2^k·e^{−480k}, far below 0.01.

So some x on R satisfies (C), (ii′) and (i) or (i′). Fix it.

**(iv) and (v) for δ = 2, from (i′).** Let D(z) be either Var_y F_z(y) for a real η ∈ W, or 1 − |E_y e(F_z(y))|² for angles θ. **For all z₁, z₂, w₁, w₂:**
  D(z₁, z₂) ≤ 3( D(z₁, w₂) + D(w₁, z₂) + D(w₁, w₂) ).
Indeed F_{z₁z₂} = F_{z₁w₂} + F_{w₁z₂} − F_{w₁w₂}, exactly. D is half the average over y, y′ of |F_z(y) − F_z(y′)|² in the first case and of |e(F_z(y) − F_z(y′)) − 1|² in the second; and |e(a + b − c) − 1| ≤ |e(a) − 1| + |e(b) − 1| + |e(c) − 1|, as |a + b − c| ≤ |a| + |b| + |c|. Now use Cauchy–Schwarz.
Average over w₁, w₂: D(z₁, z₂) ≤ 3( Row(z₁) + Col(z₂) + 𝔻 ), with the averages of D over the row, over the column and over everything. Sum over the poor z: each row average is used at most k/90 times, and the k row averages add to k𝔻; the same for columns; and there are at most k²/90 poor z. So the poor z carry at most 3·3·(k²/90)𝔻 = k²𝔻/10.
The others carry at least 0.9k²𝔻, and each occurs at least 0.6q/k² times. So Σ_{u∈I} D(z(u)) ≥ 0.54q𝔻 ≥ **q𝔻/2**. By the formula in section 6, 𝔻 = (|α|² + 2|β|²)/k ≥ |η|²/k in the first case; in the second 𝔻 = Δ. These are (iv) and (v). ∎

The rest of section 6 and sections 7 to 9 now apply. **This proves Theorem 3**, subject to a referee. ∎

*What limits it now.* The far region (section 9) asks for q of about 3·10⁵k² and the tilt for about 1.4·10⁵k². The dimension is 2k − 2 and the error is of order (dimension)²/q, so k² is where this form of the argument ends.

## 12. The attack: trying to break it
Written and committed before the clean proof. **No break found.** Section numbers are those of this file. What had to be said more carefully is marked →.

**(1) The split M1, M2, M3 and the outside.**
* *Do the four parts cover the cell once?* Yes: M is the ball |η| ≤ ρ₀, which lies in C; M3 is the part of M with |h|²_Γ > T₀; the rest of M is cut by Q ≤ 1 or Q > 1.
* *Is |f| ≤ g^{2/3} used where it is false?* It needs |X_u| ≤ 1, so it holds on M only; far out it is false (control in `averages.py`). M3 is inside M, and outside M only the bound of section 7 is used.
* *Can e^{Q/6} on M2 beat the tail of Q?* The tail is only exp(−√t/(8√s\*)), weaker than e^{t/6} for large t. It is saved by the cap Q ≤ Σm₂ ≤ T₀, which again needs |X_u| ≤ 1, together with s\*T₀ ≤ 9/64. So T₀ must be of smaller order than q/k: it is of order k, and q/k is of order k at least 5·10⁵ times larger.
* *Can the integrand be negative on M1?* T may be large at some points of M1. The bound Re ≥ 1 − T²/2 − 0.4Q is then negative but still true, and only its average is used.
* *Is the point η = 0 the only peak in C when some patterns are missing (δ = 1)?* If the free nodes missed too much, |f| could be 1 elsewhere in C. The bound μ ≤ 1/2 excludes it: it gives |f| ≤ exp(−qΔ/(4e)), and Δ is defined with *all* patterns, so Δ > 0 off H.
 With one pattern only, the inequality fails (control in `counts.py`), so μ is needed.
* *Is λ allowed to depend on x?* Yes: x on R is fixed before λ, and nothing is averaged over R afterwards.
* *Does the tilt spoil the third moments?* No symmetry of the law is used; T is bounded through s\* only, and λ enters only through the factors e^{±1/2}.
* → `BOUND.md` says that step B's sections 1, 3, 4 and frame are reused; the end of its section 2 (choice of the colouring, patterns, Y and t) is reused too, as referee A noted. Here everything is written out.
* Tested for k = 2, where the cell is flat, by direct integration at the theorem's own size, with uneven patterns and the wanted counts at the largest allowed distance (`regions.py`).

**(2) Does a constant hide a k?**
| constant | where a k could hide | outcome |
|---|---|---|
| 1/18 | none: only degrees are counted | attained by the path of 18 nodes |
| 4kΔ | sums over k characters | only Σa = Σb = 1 and the largest terms are used; the k is the passage from averages to the norm |
| r₁ = 1/(4√5) | was of order k^{3/2}/√q in step B | now fixed; it asks D < q/(59k), which is q of order k² (times the logarithm in D²) |
| s\* | largest over smallest spread of Γ | 33k/q; uses \|Z_u\|² ≤ 10 for every k |
| ET² ≤ s\*r/2, EQ ≤ 3s\*r | dimension r | r = 2k − 2 enters once, so both are at most 200k²/q |
| T₀ = 3.3r + 30 | grows with k | needed: \|h\|²_Γ has mean r. 3^{r/2} is beaten since (ln 3)/2 < 3.3/6 |
| 1/2 in EQ^{1/4} ≤ 1/2 | Q^{1/4} grows with the dimension | its mean is at most (200k²/q)^{1/4} |
| (880π²)^{k−1} | constant to the power k | beaten by e^{−15k}; this is the second place that asks for q of order k² |
| ∫g ≥ (r/(10πq))^{r/2} | determinant of a 2k − 2 by 2k − 2 matrix | arithmetic and geometric mean of the eigenvalues; then r ≥ k |

So q ≥ 5.5·10⁵k² is enough for section 8, for every k at once, and the logarithm is used in section 5 only.
→ `BOUND.md` rests "for all k" on a program up to k = 3000 and a remark. Section 8 below has the bounds by hand for every k ≥ 2.

**(3) The passage to sums.** The smaller bound carries over in full. The proof below treats both versions at once, by letting a pattern hold *minus* the neighbour's number in the version for differences. Only the condition (C) and the choice of the wanted counts differ.

## 13. Check
`sh notes/proofs/check_bound_fourier_B/run.sh` (about a minute; python3 with numpy) prints ALL PASSED. The programs are my own; I did not open those of the first writer or of referee A. I had read both of their reports, with the numbers in them.
The programs test the pieces; the theorems rest on the text above.

| program | what it tests | result | control, which must fail |
|---|---|---|---|
| [`constants.py`](check_bound_fourier_B/constants.py) | every numerical condition of Theorems 1 to 3, k ≤ 5000 and powers of ten to 10³⁰ | all hold; tilt at most 0.73 (Theorem 3: 0.50) of what is allowed | 10⁵k² ln(16k); 10⁶k²; one power of k less |
| [`lemma.py`](check_bound_fourier_B/lemma.py) | section 7: the distance to H against Δ, hill climbing, 11 groups and k up to 32 | 0.16 (allowed 4); for Δ ≤ 1/8 0.06 (allowed 0.25) | H without its slopes: 6950 |
| [`counts.py`](check_bound_fourier_B/counts.py) | (iv), (v) with uneven and missing patterns; the inequality for D of section 11 | hold, with equality approached at μ = 1/2; poor share 1.94 (allowed 9) | patterns (z, z) only; one pattern only |
| [`averages.py`](check_bound_fourier_B/averages.py) | section 8: E T², E Q (exact, and against sampling), (a), (b), M1, the tail of Q | 0.12 and 0.94 of the bounds; 0.115 (allowed 1/3); 0.01 (allowed 1/6) | \|f\| ≤ g^{2/3} far outside M |
| [`regions.py`](check_bound_fourier_B/regions.py) | k = 2 in full: one cell against the exact law; the four regions by integration at the size of Theorems 1 and 3, 40 cases each | agree to 6 decimals; M1 gives all of the Gaussian to 5 decimals, the rest at most 1.1·10⁻⁸ | 20 free nodes: the rest outweighs M1; a point off the lattice has probability 0 |
| [`conditional.py`](check_bound_fourier_B/conditional.py) | section 11: the mean square given (C), by listing all labellings of R; P(C) ≥ 1/k | 1366 averages, at most 0.39 of the bound | without the extra 4k it fails 244 times |
| [`whole.py`](check_bound_fourier_B/whole.py) | section 2 on 3001 trees; whole trees of 60 to 139 nodes, k = 2, 3, 4, differences and sums (also Z₂×Z₂), up to 60 draws of x on R each | q/n ≥ 1/18; 127 of 134 trees reach the wanted counts | (C) broken: 0 of 134; q ≥ n/17 fails for the path of 18 nodes |

In `whole.py` 7 trees did not reach the wanted counts within 60 draws; the theorems say nothing at that size. Two slips of mine on the way, both in tests: a target point off the lattice in `regions.py` (the exact law gave 0 there, as it should), and samples too large to finish in `averages.py`, now 6000 in place of 40000.
