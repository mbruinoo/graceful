# Large trees are k-gracious, so "every tree is k-gracious" is a finite check for each k (reader B, 30 Dec 2026)

**Theorem 1.** Let k ≥ 1. Every tree with m ≥ 10²⁴k⁴ edges and fewer than k leaves at every node is k-gracious.

**Corollary.** A smallest tree that is not k-gracious has fewer than 10²⁴k⁴ edges. So for each k, "all trees are k-gracious" is true as soon as it is true for the finitely many trees below that size.

Grannell, Griggs and Holroyd asked for every k and proved k ≤ 5 (*Modular gracious labellings of trees*, [Discrete Math. 231 (2001) 199–219](https://doi.org/10.1016/S0012-365X(00)00318-6)). The method here is a random labelling followed by a
local limit theorem, a standard tool of probability. First writer: [`STEP.md`](../../src/gracious/STEP.md); referee A: [`step_A.md`](../../tools/meet/referee/step_A.md). This file is reader B's own complete proof; the status is the helm's to set.
Prior work: a theorem of this kind for k-gracious was not found in what we searched ([search record](../lit_large_trees_30dec.md)); the same kind of statement for sums mod k is Hovey's (section 9).

**What this file changes.** The colour sign is removed at the start (section 1); the spread of the free nodes has an exact formula (section 7), which replaces an estimate; the Fourier step is done on one lattice in one space (section 8);
and the version for sums, a remark in STEP, is proved (section 9).

![a 28-node tree with 7 free leaves, and all the counts they can reach](../../figures/step_B.png)

*The proof in one picture, k = 2* ([script](../../src/figs/step_B.py)). Number most of the tree at random and keep some separate nodes free. The counts reachable from there lie on some of the grid points only (dots, never crosses). The proof shows that the
wanted counts are on a dot (section 4), not far from the middle of the cloud (section 5), and that the cloud has no holes there (sections 6 to 8).

## Words
| word | meaning | example |
|---|---|---|
| top, bottom | the two colours of the nodes; every edge joins a top to a bottom node | in a path the nodes alternate |
| length | number of the top end minus number of the bottom end, mod k | top 1, bottom 3, k = 5: length 3 |
| counts | how often each remainder occurs on nodes, then on edges: 2k whole numbers | path numbered 0, 1 with k = 2: (1, 1; 0, 1) |
| free nodes I | the separate nodes numbered last; R is all other nodes | the orange leaves above |
| pattern of a free node | the numbers on its neighbours | a free leaf next to a node numbered 0 has pattern (0) |
| tilt | favour some numbers slightly on the free nodes, so that the average lands on the wanted counts | a coin with chance 0.51 |

## 1. Definitions
Let T be a tree with m edges and n = m + 1 nodes, coloured top/bottom. A labelling x of the nodes by Z_k is **k-gracious** if the node numbers contain each remainder as often as 0, …, m do, and the lengths contain each remainder as often as 1, …, m do.

**Either colouring will do.** If x is k-gracious for one colouring, then m − x is for the other: v ↦ m − v permutes 0, …, m, and every length is unchanged.

For k = 1 there is nothing to prove; let k ≥ 2. Counts are vectors in Z^{2k}: a **node block** and a **length block** of k coordinates each. V(x) is the vector of counts of x, and τ is the wanted vector, the counts of 0..m and of 1..m.
We must find x with V(x) = τ. Also: e(t) = e^{2πit}; ‖t‖ is the distance from t to the nearest integer; |·| is the Euclidean norm; S = 0 + 1 + … + m = mn/2.
Let w(u) = deg u for a top node and −deg u for a bottom node. Summing over edges, **the sum of all lengths is Σ_u w(u)x(u)**; and Σ_u w(u) = m − m = 0.

**Proof of the Corollary from Theorem 1.** Let T be a smallest tree that is not k-gracious, with m ≥ 10²⁴k⁴ edges. By Theorem 1 some node v has k leaf neighbours. Delete these k leaves; the smaller tree has a k-gracious labelling.
Put the leaves back with each remainder once. Then every node count rises by 1, and the new lengths ±(a − x(v)) take each remainder once. The wanted counts also rise by exactly 1 each, from 0..m−k to 0..m and from 1..m−k to 1..m. So T is k-gracious, a contradiction. ∎

From here T satisfies the hypotheses of Theorem 1.

## 2. The free nodes
**Claim.** There are δ ∈ {1, 2} and a set I of q ≥ n/40 nodes, all of one colour and of degree δ, such that for δ = 2 the closed neighbourhoods of the nodes of I are pairwise disjoint.

Let L be the number of leaves. If L ≥ n/8, take the leaves of the commoner colour: q ≥ n/16.
If L < n/8: in a tree Σ(deg u − 2) over the nodes of degree ≥ 3 is L − 2, and deg u ≤ 3(deg u − 2) there, so these nodes have total degree at most 3L and there are fewer than L of them. So more than n − 2L > 3n/4 nodes have degree 2,
and at most L + 3L < n/2 nodes are next to a node of degree other than 2. Hence more than n/4 nodes have degree 2 and both neighbours of degree 2.
Choose such nodes greedily at mutual distance at least 3: each choice excludes at most 5 (itself, 2 at distance 1, 2 at distance 2). That gives n/20; keep the commoner colour. ∎

**By section 1 we may choose the colouring so that I is top.** Then w(u) = δ on I. No edge joins two nodes of I (they have one colour), so all neighbours of I are in R. For δ = 1 many free leaves may share a neighbour, but at most k − 1 of them.

For u ∈ I let z(u) ∈ Z_k^δ list the numbers of its neighbours: its **pattern**. For y ∈ Z_k let v_z(y) ∈ Z^{2k} be 1 at y in the node block plus, for each i ≤ δ, 1 at y − z_i in the length block. This is what a free node of pattern z contributes when it gets the number y, so
  V(x) = V_R + Σ_{u∈I} v_{z(u)}(x(u)),
where V_R counts the nodes of R and the edges inside R. Note |v_z(y)| ≤ √5 (the worst case is z₁ = z₂).

**Plan.** x is uniform on Z_k^n. We fix a good x on R (sections 4, 5) and show that some choice on I gives τ (sections 6 to 8). Given x on R, let Y = Σ_{u∈I} v_{z(u)}(x(u)), a sum of independent terms, and t = τ − V_R. We want Y = t.

## 3. The lattice
Let W ⊂ R^{2k} be the vectors whose node block adds to 0 and whose length block adds to 0; r = dim W = 2k − 2. Let Λ ⊂ W ∩ Z^{2k} be the lattice generated by all v_z(y) − v_z(y′), over all z ∈ Z_k^δ and y, y′ ∈ Z_k.
For θ = (α, β) with α, β: Z_k → R/Z write
  F_z(y) = θ·v_z(y) = α(y) + Σ_i β(y − z_i).

**Claim.** θ is an integer on Λ (that is, F_z is constant for every z) exactly when θ ∈ H, where
  H = { α(y) = α₀ − δμy/k, β(e) = β₀ + μe/k : α₀, β₀ ∈ R/Z, μ ∈ Z_k }.

*Proof.* For θ ∈ H, F_z(y) = α₀ + δβ₀ − μΣz_i/k. Conversely let all F_z be constant. Changing z₁ alone to z₁ − h shows that β(y − z₁ + h) − β(y − z₁) does not depend on y; call it c(h). Then c is a homomorphism Z_k → R/Z, so c(h) = μh/k and β(e) = β₀ + μe/k.
Now α(y) + δμy/k = F_z(y) + const is constant. ∎

An integer vector lies in the subgroup Λ of Z^{2k} exactly when every character of Z^{2k} that is trivial on Λ is trivial on it. So **an integer vector D is in Λ iff θ·D = 0 in R/Z for all θ ∈ H.** Since H is a finite union of 2-dimensional tori, Λ has rank 2k − 2 = r: it is a full lattice in W.

## 4. The wanted counts are on a dot
**Claim.** Given x on R, the vector t − Σ_{u∈I} v_{z(u)}(0) lies in Λ exactly when
  (C)  Σ_{u∈R} (w(u) − δ)·x(u) ≡ (1 − δ)·S (mod k),
and for uniform x on R this has probability at least 1/k.

*Proof.* The vector is τ − V(x⁰), where x⁰ is x on R and 0 on I. Take θ ∈ H. By section 1,
  θ·V(x⁰) = nα₀ + mβ₀ + (μ/k)(Σ_u w(u)x⁰(u) − δΣ_u x⁰(u)),  θ·τ = nα₀ + mβ₀ + (μ/k)(S − δS).
These agree for all μ exactly when (C) holds, because x⁰ = 0 on I.

Let d = gcd(k, all w(u) − δ with u ∈ R). The left side of (C) is a homomorphism from Z_k^R onto dZ_k, so it takes each value in dZ_k with probability d/k ≥ 1/k. It remains to see that d divides (1 − δ)S.
For δ = 1 that is 0. For δ = 2 the leaves of T are in R and have weight ±1, so d divides 1 or 3. If d = 3, all weights (also on I) are ≡ 2 mod 3 and add to 0, so 3 | 2n, 3 | n, and 3 divides mn/2 = S. ∎

## 5. The rest is typical
**(i)** *Every z ∈ Z_k^δ is the pattern of between q/(2k^δ) and 2q/k^δ free nodes.* It fails with probability at most 2k²·exp(−q/(8k³)).
For δ = 2 the patterns are independent and uniform, since the neighbourhoods are disjoint; the count of z is binomial with mean q/k², and Chernoff's bounds exp(−q/(8k²)) below and exp(−q/(3k²)) above apply.
For δ = 1 the count of z is Σ_p c_p·[x(p) = z] over the nodes p of R, with c_p the number of free leaves at p. The terms are independent, c_p ≤ k − 1 and Σc_p = q, so Σc_p² ≤ (k − 1)q, and Hoeffding's inequality for a deviation of q/(2k) gives 2exp(−q/(2k²(k − 1))).

**(ii)** *|t − EY|² ≤ 24kn ≤ 960kq*, where E is the average over the free nodes. It fails with probability at most 1/(8k).
Averaging over I replaces each free node by 1/k in every node coordinate and each of its δ edges by 1/k in every length coordinate. So U = V_R + EY has constant part plus the counts on R. The numbers on R are independent and uniform, and so are the lengths of the edges inside R,
because these edges form a forest. So U has mean (n/k, …; m/k, …), and E|U − mean|² ≤ |R| + m ≤ 2n. Each coordinate of τ is within 1 of the same mean, so E|t − EY|² = E|U − τ|² ≤ 2n + 2k ≤ 3n. Markov's inequality gives the claim.

Now q ≥ n/40 ≥ 2.5·10²²k⁴, so 2k²exp(−q/(8k³)) + 1/(8k) < 1/k. **So some x on R satisfies (C), (i) and (ii) together. Fix it.** Everything that follows is about the independent free nodes. Note t − EY ∈ W, since both blocks of V_R + EY and of τ add to n and to m.

## 6. Nearly constant means near H
**Lemma.** For θ = (α, β) let ε² = E‖F_z(y) − F_z(y′)‖², with z ∈ Z_k^δ and y, y′ ∈ Z_k independent and uniform. Then some (α′, β′) ∈ H has E_y‖α(y) − α′(y)‖² + E_e‖β(e) − β′(e)‖² ≤ 220ε².

*Proof.* Replace z₁ by an independent z₁′ and subtract the two values of F_z(y) − F_z(y′); the rest cancels. With a = y − z₁, a′ = y′ − z₁, h = z₁ − z₁′, which are independent and uniform, the difference is −D, where
  D = [β(a + h) − β(a)] − [β(a′ + h) − β(a′)], and E‖D‖² ≤ 2ε² + 2ε² = 4ε².

*β is close to a character.* Let g = e(β) and G_h(a) = g(a + h)·ḡ(a). Then |G_h(a) − G_h(a′)| = |e(D) − 1| ≤ 2π‖D‖, so 16π²ε² ≥ E|G_h(a) − G_h(a′)|² = 2 − 2E_h|E_a G_h(a)|².
In Fourier coefficients, E_a G_h(a) = Σ_χ |ĝ(χ)|²χ(h), so E_h|E_a G_h(a)|² = Σ_χ|ĝ(χ)|⁴ ≤ max_χ|ĝ(χ)|², because Σ|ĝ(χ)|² = 1. So some character χ(a) = e(μa/k) has |ĝ(χ)|² ≥ 1 − 8π²ε², hence |ĝ(χ)| ≥ 1 − 8π²ε².
(If the right side is negative this is trivially true.) Choose β₀ with e(β₀) = ĝ(χ)/|ĝ(χ)| (any β₀ if ĝ(χ) = 0). Then E|g − e(β₀)χ|² = 2 − 2|ĝ(χ)| ≤ 16π²ε². Since |e(b) − 1| = 2sin(π‖b‖) ≥ 4‖b‖, the function f(e) = β(e) − β₀ − μe/k has E‖f‖² ≤ π²ε².

*α follows.* Put b(y) = α(y) + δμy/k. Then F_z(y) = b(y) + Σ_i f(y − z_i) + (a term depending on z only), so b(y) − b(y′) is F_z(y) − F_z(y′) minus Σ_i(f(y − z_i) − f(y′ − z_i)): 1 + 2δ terms.
By Cauchy–Schwarz E‖b(y) − b(y′)‖² ≤ (1 + 2δ)(1 + 2δπ²)ε² ≤ 5(1 + 4π²)ε² < 203ε². Some value α₀ = b(y′) does at least as well as the average: E_y‖b(y) − α₀‖² ≤ 203ε².
Together with β: 203 + π² < 220. ∎

## 7. Spread, and the tilt
**An exact formula.** Let η = (α, β) ∈ W be a *real* vector, F_z(y) = η·v_z(y), and z, y uniform. Then
  E_z Var_y F_z(y) = (|α|² + δ|β|²)/k.
Indeed for each fixed z the average of F_z over y is 0, as α and β add to 0. So the left side is E F_z(y)². The mixed terms vanish: α(y) and the β(y − z_i) are, for fixed y, independent, and each β(y − z_i) has mean 0. The squares give |α|²/k and |β|²/k (δ times).

**The tilted law.** For λ ∈ W give each u ∈ I, independently, the number y with probability p_u(y) proportional to exp(λ·v_{z(u)}(y)). Write E_λ, P_λ for this law and Γ_λ for the covariance matrix of Y. Always |λ·v_z(y)| ≤ √5|λ|. **As long as √5|λ| ≤ 0.1**, all p_u(y) lie between e^{−0.2}/k and e^{0.2}/k, and
  (S)  0.4·q|η|²/k ≤ ηᵀΓ_λη ≤ 4.9·q|η|²/k for all η ∈ W.
*Proof.* ηᵀΓ_λη = Σ_u Var_{p_u}(η·v). A variance is min_c E(X − c)², so changing the law by factors between e^{∓0.2} changes it by factors between e^{∓0.2}. With (i) and the exact formula the sum is at least e^{−0.2}·(q/2)·|η|²/k and at most e^{0.2}·2q·2|η|²/k. ∎

**The average can be put on the target.** On W let Φ(λ) = Σ_{u∈I} log( (1/k)Σ_y exp(λ·(v_{z(u)}(y) − E v_{z(u)})) ) − λ·(t − EY). Then Φ(0) = 0, the gradient of Φ on W is E_λY − t (a vector in W), and at λ = 0 it is −(t − EY); the second derivative is Γ_λ.
Let r₁ = 160k^{3/2}q^{−1/2}; then √5·r₁ ≤ 0.1, as q ≥ 1.3·10⁷k³. By (S), for |λ| = r₁,
  Φ(λ) ≥ −|λ||t − EY| + 0.2·q|λ|²/k > 0, because r₁ > 5k√(960kq)/q ≥ 5k|t − EY|/q.
So the minimum of Φ on the ball |λ| ≤ r₁ is at an inner point. There the gradient is 0: **E_λY = t.** Fix this λ and write Γ = Γ_λ. Every number has positive probability under P_λ, so it is enough to prove P_λ(Y = t) > 0.

## 8. The local limit step
**An integral on W.** Let y₀ = Σ_{u∈I} v_{z(u)}(0). Then Y − y₀ ∈ Λ always, and t − y₀ ∈ Λ by (C). Let Λ* = {η ∈ W : η·ℓ ∈ Z for all ℓ ∈ Λ} be the dual lattice, and let C = {η ∈ W : |η| ≤ |η − ζ| for all ζ ∈ Λ*} be its cell around 0, the points at least as close to 0 as to any
other point of Λ*. The translates of C by Λ* cover W and overlap only in measure 0. Fourier inversion on Λ gives
  P_λ(Y = t) = (1/vol C)·∫_C f(η)·e(−η·t) dη,  f(η) = E_λ e(η·Y) = Π_{u∈I} E_λ e(η·v_{z(u)}(x(u))).
(The integrand is E_λ e(η·(Y − t)), and Y − t ∈ Λ, so it is Λ*-periodic.) So we need ∫_C f(η)e(−η·t)dη ≠ 0.

**Λ* and H.** If ζ ∈ R^{2k} represents an element of H, its orthogonal projection ζ_W on W is in Λ*: it differs from ζ by a constant on each block, which does not change its product with elements of Λ ⊂ W.

**Step 1, away from 0.** For all η ∈ C: |f(η)| ≤ exp(−q|η|²/(165k)).
* Take the ε² of the Lemma for θ = η mod 1, and (α′, β′) ∈ H as given there. Lift (α′, β′) to the real vector ζ that is nearest to η coordinate by coordinate. Then |η − ζ|² = k·(E‖α − α′‖² + E‖β − β′‖²) ≤ 220kε². As η ∈ W, |η − ζ_W| ≤ |η − ζ|. As ζ_W ∈ Λ* and η ∈ C, |η| ≤ |η − ζ_W|. So **|η|² ≤ 220kε²**.
* For one free node u, with y, y′ independent from p_u: |E e(F_z(y))|² = E cos 2π(F_z(y) − F_z(y′)) ≤ 1 − 8E‖F_z(y) − F_z(y′)‖², because 1 − cos 2πb = 2sin²πb ≥ 8‖b‖². And s ≤ exp(−(1 − s²)/2) for 0 ≤ s ≤ 1. So the factor of u is at most exp(−4E‖·‖²),
 and E under p_u is at least e^{−0.4} times the uniform average.
* Multiply over u and use (i): |f(η)| ≤ exp(−4e^{−0.4}·(q/2)·ε²) ≤ exp(−1.34qε²) ≤ exp(−q|η|²/(165k)).

**Step 2, near 0.** Let ρ² = 3630k²/q and B = {η ∈ W : |η| ≤ ρ}.
* *B lies in C.* Let 0 ≠ ζ ∈ Λ*. The numbers ζ·v_z(y) − ζ·v_z(y′) are integers, and not all 0, since otherwise the exact formula of section 7 would give ζ = 0. So 1 ≤ 2√5|ζ|, that is |ζ| ≥ 0.22, and 2ρ is far smaller than that (ρ ≤ 4·10⁻¹⁰/k).
 So for η ∈ B, |η − ζ| ≥ |ζ| − ρ ≥ ρ ≥ |η|. In particular the different points of Λ* are much further apart than the size of B; B is the only place in C where f is large.
* *Expansion.* Since E_λY = t, f(η)e(−η·t) = Π_u E e^{iX_u} with X_u = 2πη·(v_{z(u)}(x(u)) − E_λ v_{z(u)}(x(u))), of mean 0 and with |X_u| ≤ b := 4π√5·ρ ≤ 1/2.
 For a variable X of mean 0 with |X| ≤ b ≤ 1/2: E e^{iX} = 1 + w with w = −EX²/2 + (an error of size at most bEX²/6). So |w| ≤ (1/2 + 1/12)EX² ≤ 0.584·EX² ≤ 0.15, and |log(1 + w) − w| ≤ |w|²/(2(1 − |w|)) ≤ 0.59·0.342·(EX²)² ≤ 0.203b²EX² ≤ 0.102·bEX². As 1/6 + 0.102 < 0.27, |log E e^{iX} + EX²/2| ≤ 0.27·b·EX².
* *Sum over u.* Σ_u EX_u² = 4π²ηᵀΓη. So f(η)e(−η·t) = exp(−2π²ηᵀΓη + Rem), with, by (S),
 |Rem| ≤ 0.27·4π√5·ρ·4π²·4.9qρ²/k ≤ 1475·qρ³/k = 1475·3630^{3/2}·k²/√q ≤ 3.3·10⁸·k²/√q ≤ **0.01**, since √q ≥ 1.5·10¹¹k².
* With g(η) = exp(−2π²ηᵀΓη): the real part of f(η)e(−η·t) is at least e^{−0.01}cos(0.01)·g(η) ≥ 0.9g(η) on B.

**Step 3, adding up.**
* *The ball holds at least half of g.* g is, up to a factor, the density of a centred Gaussian on W with covariance (4π²Γ)^{−1}. Its mean of |η|² is at most r·k/(4π²·0.4q) < 0.13k²/q by (S), and ρ² is more than twice that; use Markov.
* *Size of g.* ∫_W g = (2π)^{−r/2}(det Γ|_W)^{−1/2} ≥ (k/(9.8πq))^{r/2} by (S). So Re∫_B f(η)e(−η·t)dη ≥ 0.45·(k/(9.8πq))^{r/2}.
* *The rest of C.* By step 1 it contributes at most ∫_{η∈W, |η|>ρ} exp(−q|η|²/(165k))dη ≤ e^{−qρ²/(330k)}·∫_W exp(−q|η|²/(330k))dη = e^{−11k}·(330πk/q)^{r/2}.
* *Comparison.* As r/2 = k − 1, the second bound divided by the first is at most 2.3·e^{−11k}·(330·9.8·π²)^{k−1} ≤ 2.3·e^{−11k + 10.4(k−1)} < 10⁻⁴.

So ∫_C f(η)e(−η·t)dη has positive real part, P_λ(Y = t) > 0, and some choice on I gives V(x) = τ. **Theorem 1 is proved.** ∎

**On the constant.** It is not optimised. The only place that needs q of order k⁴ is the bound on Rem; asking there for 0.1 in place of 0.01 lets the same text work with 10²¹k⁴. The theorem is stated with 10²⁴, the value referee A read.

## 9. The same for sums, in any finite abelian group
This replaces the remark on Hovey in STEP by a proof. Referee A did not read it; a separate referee did, and it stands ([report](../../tools/meet/referee/step_sec9.md)).

Let A be an abelian group of order k. A tree is **A-cordial** (Hovey 1991) if its nodes can be labelled by A so that the node counts of any two elements differ by at most 1 and so do the counts of the edge values x(a) + x(b).

**Theorem 2.** Every tree with m ≥ 10²⁴k⁴ edges and fewer than k leaves at every node is A-cordial, for every abelian group A of order k ≥ 2. So for each A, "all trees are A-cordial" is a finite check.

For A = Z_k the finite check is **not new**: it is Hovey's own lemma, with trees and rooted forests on k nodes, as quoted by [Driscoll, Krop and Nguyen](https://arxiv.org/abs/1604.02105) and [Driscoll](https://arxiv.org/abs/1909.12351). Some small trees do fail for other groups:
the paths of 4 and 5 nodes are not Z₂×Z₂-cordial, and all other paths are ([Pechenik and Wise 2012](https://eudml.org/doc/270879)).

*Proof.* The finite check: k leaves at one node, taken off and put back with each element once, raise every count by 1. For the rest, repeat sections 2 to 8 with these changes.
1. *Section 2.* Choose I the same way. Colours now only guarantee that no edge joins two free nodes. v_z(y) has its edge entries at y + z_i. The sum of all edge values is Σ_u deg(u)x(u).
2. *Section 3.* Characters of A replace μe/k: H = {α = α₀ − δχ, β = β₀ + χ : χ ∈ Hom(A, R/Z)}. The proof is the same, with z₁ + h for z₁ − h. H is again a finite union of 2-dimensional tori.
3. *Section 4.* Here τ may be any balanced vector: node counts N and edge counts M, each with entries differing by at most 1. Write σ(N) = Σ_a N_a·a ∈ A, and σ(M) likewise. Condition (C) becomes Σ_{u∈R}(deg u − δ)x(u) = σ(M) − δσ(N) in A.
 With d = gcd(exponent of A, all deg u − δ with u ∈ R), the left side is uniform on the subgroup dA, so it takes each value there with probability at least 1/k. We need σ(M) − δσ(N) ∈ dA.
 * δ = 2: a leaf lies in R and has deg − 2 = −1, so d = 1 and every balanced τ will do.
 * δ = 1: we choose τ with σ(M) = σ(N). Let n = ak + b with 0 ≤ b < k. If b ≥ 1, give the elements of a b-element set containing 0 the node count a + 1 and the others a; for the edges take the same counts, but one less at 0. If b = 0, all node counts are a, and the edge counts are a except a − 1 at 0.
 Both are balanced, with totals n and m, and N and M differ only at the element 0, which adds nothing to σ.
4. *Section 5.* (i) is word for word the same. In (ii) sums along a forest are independent and uniform as well, and a balanced vector is within 1 of the average in each coordinate.
5. *Section 6.* Use a = y + z₁, a′ = y′ + z₁, h = z₁′ − z₁, and characters χ of A. The Fourier step holds on any finite abelian group.
6. *Sections 7 and 8* use only: v_z(y) has norm at most √5; for fixed z the average over y of β(y + z_i) is 0, and for fixed y the average over z_i is 0; the claims (C), (i), (ii); and the Lemma. All of these hold. ∎

## 10. Expectations, not results
* The bound on Rem takes the worst point of the ball. Averaging it over the Gaussian might bring k⁴ down to about k³. Not written out.
* We expect this method to need m much larger than k in any form, since it uses each remainder many times. Graceful labellings themselves are the case k > 2m (Proposition 1 of Grannell, Griggs and Holroyd), so we do not expect the method to reach the conjecture.

## 11. Check
`sh notes/proofs/check_step_B/run.sh` (about 30 seconds; python3 with numpy) prints ALL PASSED. The programs are my own. I did not open the check programs of the first writer or of referee A; of the first writer's code I had seen only the top of the script that draws STEP's picture.
**The theorem's size is far beyond any program**: already for k = 2 it speaks of trees with 1.6·10²⁵ edges. The programs test the pieces at small k; the theorem rests on the text above, and no computation is used in it.

| program | what it tests | result | control, which must fail |
|---|---|---|---|
| [`lattice.py`](check_step_B/lattice.py) | section 3: Λ has index k in W ∩ Z^{2k} (δ = 1: k ≤ 14; δ = 2: k ≤ 10) | as stated | slope 1 in place of δ; patterns with z₁ = z₂ only |
| same | section 4: (C) against true membership in Λ, random trees of 6 to 59 nodes, k ≤ 9 | 11974 of 11974 agree, 2756 inside | right side S in place of (1 − δ)S: 2864 disagreements |
| same | section 4: 400 trees built with all weights 2 mod 3 | 3 divides n and S each time | |
| [`lemma.py`](check_step_B/lemma.py) | section 6: hill climbing for the largest ratio, k ≤ 7 | 1.83 or less; 220 allowed | H without its slopes: ratio above 10⁷ |
| [`cov.py`](check_step_B/cov.py) | section 7: the exact formula; (S); section 8: the 0.27 and the 1/165 | 0.487 to 4.083 inside [0.4, 4.9]; 0.126; no failure | η outside W; one pattern only; \|η\| without passing to C |
| [`llt.py`](check_step_B/llt.py) | section 8: exact tilted law of Y against the Gaussian formula, k = 2, 3, up to 640 free nodes | within 0.3% for k = 2, within 7% for k = 3 (48 and 36 free nodes), improving with size | wrong cell volume (off by a factor near k); off the lattice the probability is exactly 0 |
| [`whole.py`](check_step_B/whole.py) | the plan on whole trees of 1720 to 2000 nodes: k = 3, 4, 5, sums in Z₄ and Z₂×Z₂ | 60 of 60 at the first random draw | (C) broken: 0 of 20 |
| [`constants.py`](check_step_B/constants.py) | every numerical inequality, at 10²⁴k⁴ and at 10²¹k⁴, k up to 5000 and powers of ten to 10³⁰ | all hold | 10¹⁹k⁴ fails, at Rem |

At about 200 nodes one random draw on R is often not enough (between 8 and 14 of 16 trees, depending on k). That is expected: with few free nodes the target can lie too far from the middle of the cloud. My first version of this test asked for one draw at 150 to 400 nodes and failed for this reason (success rose from 58 of 96 trees at 150 nodes to 90 of 96 at 400);
the pass test was then moved to 2000 nodes, and also passed with two other random seeds.

## 12. The attack: trying to break it
Three places named by the deputy. The request reached me after sections 1 to 11 were written, so this is a second pass over a finished text, not a first one. **No break found; nothing above had to change.** Program: [`attack.py`](check_step_B/attack.py), in `run.sh`.

**(1) What is fixed when the free nodes are called independent.**
* I depends on the tree only (section 2), not on any number. So do the choice of colouring and the order of the two neighbours in a pattern.
* In sections 6 to 8 the numbers on *all* of R are fixed. Every neighbour of a free node is in R, so every pattern is then a constant, and the term of u depends on x(u) alone. Leaves sharing a parent share a pattern, but their own numbers are independent.
 The tilt λ is a function of x on R, hence also a constant, and the tilted law is a product by definition.
* Before R is fixed the terms are **not** independent, and the proof never says so. Shared parents matter only in (i), where the independent terms are the *parents*, with weights at most k − 1. This is the only use of "fewer than k leaves".
* (C), (i) and (ii) depend on each other. They are combined by adding failure probabilities (1/k against 1/(8k) and a tiny term), which needs no independence.
* Tested: exact laws for 6 free leaves on 3 parents, k = 2, 3, 4: a product once R is fixed (12 of 12); not a product when R is averaged (control, 12 of 12).

**(2) Is H exactly right, for δ = 1 and 2 and every k?**
* Both inclusions are proved in section 3, for every k ≥ 2, with no division by δ or by 2. So even k with δ = 2 is not special: for k = 2 the slope of α is 2μ/2 = 0 mod 1, and H is still right.
* The proof needs *every* pattern to occur among the free nodes. For the lattice alone this is by definition of Λ; for the size of f it is supplied by (i). If only patterns with z₁ = z₂ occurred, the lattice would be a different one (control in `lattice.py`).
* The k components of H are not lost in the integral: Λ* contains their projections, and C is a cell of Λ*, not of the projection of Z^{2k}. So the cell has one large peak, not k.
* Tested exactly for larger k: δ = 1 up to k = 30, δ = 2 up to k = 18.

**(3) Do any constants hide a k?**
| constant | where a k could hide | outcome |
|---|---|---|
| 220 (Lemma) | the Fourier step sums over k characters | only Σ\|ĝ\|² = 1 and the largest term are used; no k enters |
| 0.4 and 4.9 (S) | averaging over k^δ patterns | the exact formula gives 1/k with constant 1; the rest is e^{±0.2} and the factors 1/2 and 2 of (i) |
| 1/165 | passing from averages to the norm on W | the factor k is written out: \|η\|² ≤ 220kε² |
| r₁ and ρ | both grow with k | √5·r₁ ≤ 0.1 needs q ≥ 1.3·10⁷k³; ρ is about k/√q, at most 4·10⁻¹⁰/k |
| Rem | qρ³/k | 3.3·10⁸k²/√q: the one place that needs k⁴ |
| final ratio | dimension 2k − 2 in an exponent | −11k + 10.4(k − 1) < 0 for every k, and q cancels. The margin per step of k is 0.63, so the 11 is needed: with ρ² = 3000k²/q the ratio blows up (control) |

Tested: the Lemma against functions chosen to fool it (slow bends, uneven full turns, chirps, steps, spikes, half slopes) at k = 4, 8, 16, 32. The worst ratio is 1.56, with no growth towards 220. For δ = 2, k = 32 the patterns were sampled (700 of 1024); the other cases are exact.
