# A smaller bound: 10⁷·k²·ln(16k) edges in place of 10²⁴·k⁴ (30 Dec 2026)

**Theorem (status: first version, unrefereed).** Let k ≥ 2. Every tree with **m ≥ 10⁷ k² ln(16k)** edges and fewer than k leaves at every node is k-gracious.

| k | new bound, edges | old bound 10²⁴k⁴ |
|---|---|---|
| 2 | 1.4·10⁸ | 1.6·10²⁵ |
| 8 | 3.1·10⁹ | 4.1·10²⁷ |
| 9 | 4.0·10⁹ | 6.6·10²⁷ |
| 11 | 6.3·10⁹ | 1.5·10²⁸ |

Still far beyond any exhaustive check. The corollary of [step B](../../notes/proofs/step_B_30dec.md) holds with the new number: a smallest tree that is not k-gracious has fewer than 10⁷k² ln(16k) edges.
The proof is step B's, with four steps replaced (below). Its sections 1, 3, 4 and the frame of sections 7 and 8 are used unchanged and not repeated.

**Method and nearest work.** Keeping the third- and fourth-moment terms of the characteristic function and averaging them over the Gaussian, in place of bounding them at the worst point, is how Barvinok and Hartigan treat
contingency tables and integer points ([arXiv 0910.2497](https://arxiv.org/abs/0910.2497); seen in a search summary only). A local limit theorem for densities in dimension d with n ≫ d² summands is claimed by Katsevich
([arXiv 2510.21545](https://arxiv.org/abs/2510.21545); search summary only), the same square.

## Words
| word | meaning | example |
|---|---|---|
| free nodes I, q of them | separate nodes of one colour numbered last; R is the rest | the leaves of one colour |
| pattern z_u | the numbers on the neighbours of the free node u | a leaf beside a node numbered 0: (0) |
| Δ(θ) | how far θ is from giving no oscillation: 1 − E_z\|E_y e(θ·v_z(y))\|² | Δ = 0 on H |
| h, \|h\|²_Γ | h = 2πη, and hᵀΓh | under g, \|h\|²_Γ is chi-square with r = 2k − 2 degrees |
| s\* | the largest \|Z\|²_{Γ⁻¹}: the weight of one free node in the whole spread | about 33k/q |

## 1. The Halász bound does not help
[`Halasz.lean`](https://github.com/constantterm/gln/blob/main/GaussianModel/AllRanks/SmallDirections/Halasz.lean) (anonymous; read, not run, not used) states: for a prime p and x taking no value mod p more than 2/3 of the time,
Σ_{j≠0} φ(j)^{m+1} ≤ ε Σ_{j≠0} φ(j)², with m depending on ε only. Halász-type inequalities over F_p are in print (Ferber and Jain, [arXiv 1904.10425](https://arxiv.org/abs/1904.10425); search summary only).
It replaces nothing here. The starting point (numbers on R nearly even) is concentration of independent variables; the region far from the dual lattice never needed q of order k⁴ (it is now a three-line lemma with a better constant, §4);
the k⁴ came from the Taylor remainder near 0, where no tool of this kind applies. It is also stated for primes, and our k is any integer.

## 2. More free nodes: q ≥ n/18
If there are L ≥ n/9 leaves, take those of the commoner colour (δ = 1). Otherwise call a node *good* if it and both its neighbours have degree 2. Branch nodes number fewer than L and have total degree at most 3L, so at most
L + L + 4L = 6L < 2n/3 nodes are not good. Take the commoner colour among good nodes (more than n/6). Two of them have disjoint closed neighbourhoods unless at distance 2, and each has at most two such partners: greedily q ≥ n/18 (δ = 2). ∎

## 3. What is asked of R
1. δ = 2: every pattern z ∈ Z_k² occurs at least q/(2k²) times (patterns are independent; fails with probability ≤ k² e^{−q/(8k²)}).
 δ = 1: μ := max_{χ≠0} |Σ_u χ(z_u)|/q ≤ 1/2. **Not every pattern need occur.** The sum is Σ_p c_p χ(x_p) over parents p, with c_p ≤ k − 1 leaves and Σc_p² ≤ (k − 1)q; Hoeffding on real and imaginary parts gives failure ≤ 4k e^{−q/(16k)}.
2. |t − EY| ≤ D := √(2n)(1 + √ln 16k) + √(2k). *Proof:* each block of U − mean is a sum of independent centred unit vectors (nodes of R; edges inside R, which form a forest). Its length has mean ≤ √n and changes by ≤ √2 when one term
 changes, so by McDiarmid it exceeds √n + √(n ln 16k) with probability ≤ 1/(16k). τ is within 1 of the mean in each coordinate. ∎ (Step B used Markov here, losing a factor k/ln k.)

The failures add to less than 1/k, so some x on R has these and condition (C).

**Consequences.** For every η = (α, β) ∈ W, Σ_u Var_y(η·v_{z_u}(y)) ≥ q|η|²/(2k). (δ = 2: step B's exact formula. δ = 1: the sum is (q/k)(|α|² + |β|²) plus a cross term of size at most μ(q/k)(|α|² + |β|²), by Parseval.)
Also Σ_u (1 − |E_y e(F_{z_u}(y))|²) ≥ (q/2)Δ(θ). (δ = 2 is clear. δ = 1: with g = e(α), h = e(β), E_y g(y)h(y−z) = Σ_χ c_χ χ(z) where Σ_χ|c_χ| ≤ 1 and Σ|c_χ|² = 1 − Δ.
Summing |·|² over u gives q(1 − Δ) plus off-diagonal terms of size at most μq((Σ|c|)² − Σ|c|²) ≤ μqΔ.) ∎

**Tilt.** Allow |λ·v_z(y)| ≤ 1/4, that is |λ| ≤ r₁ = 1/(4√5). Then p_u(y) ≥ e^{−1/2}/k, so Γ_λ ≥ γ := e^{−1/2} q/(2k) on W, and Φ > 0 on |λ| = r₁ as soon as D < γr₁/2 (about q/(59k)). So there is λ with E_λY = t, as in step B.

## 4. Far from the dual lattice: |η|² ≤ 4kΔ
**Lemma.** For η in the cell C and θ = η mod 1: |η|² ≤ 4kΔ(θ). (Step B had 220kε².)

*Proof.* Since θ′ = 0 is in H, |η|² ≤ k/2; so let Δ ≤ 1/8. Let a_χ = |ĝ(χ)|², b_χ = |ĥ(χ)|², two probability vectors. Fourier gives 1 − Δ = ⟨a, c⟩ with c(χ) = b^{∗δ}(χ̄) (δ-fold convolution), also a probability vector.
So Δ = ((1 − |a|²) + (1 − |c|²) + |a − c|²)/2, and |a|² ≤ max a, |c|² ≤ |b|² ≤ max b. Hence (1 − a₁) + (1 − b₁) ≤ 2Δ ≤ 1/4 for the largest entries a₁ at χ_a and b₁ at χ_b.
The two characters match: otherwise, as c(χ̄_b^δ) ≥ b₁^δ ≥ 9/16, ⟨a, c⟩ ≤ a₁·7/16 + (1 − a₁) < 7/8. So χ_a = χ̄_b^δ, which is the slope condition of H. Now E‖α − α′‖² ≤ E|g − e(α₀)χ_a|²/16 ≤ (1 − a₁)/8, and the same for β.
With θ′ = (α′, β′) ∈ H: |η|² ≤ k(1 − a₁ + 1 − b₁)/8 ≤ kΔ/4. ∎

Hence, as E_{p⊗p} ≥ e^{−1}·uniform, **|f(η)| ≤ exp(−qΔ/(4e)) ≤ exp(−q|η|²/(44k)) on all of C.**

## 5. Near 0: the remainder on average
Let Z_u = v_{z_u}(x(u)) − E_λ, m_j = E(h·Z_u)^j, g = exp(−Σm₂/2) = exp(−|h|²_Γ/2), and let E_g, P_g be for the Gaussian of density g/∫g. Put T = −Σm₃/6, **Q = Σ_u m₄**. Note |Z_u|² ≤ 10 and s\* ≤ 10/γ.

**Two averages.** E_g T² ≤ s\*r/2 and E_g Q ≤ 3s\*r.
*Proof.* Write Z̃ = Γ^{−1/2}Z, so that Σ_u E Z̃Z̃ᵀ = I on W, and s = |Z̃|². Q: E(w·a)⁴ = 3|a|⁴, so E_gQ = 3Σ E s² ≤ 3s\*ΣEs = 3s\*r.
T: E[(w·a)³(w·b)³] = 6⟨a,b⟩³ + 9|a|²|b|²⟨a,b⟩, so E_gT² = (6A + 9B)/36 with A = Σ_{u,u′} E⟨Z̃_u, Z̃′_{u′}⟩³ (Z′ an independent copy) and B = |Σ_u E s Z̃_u|².
A ≤ s\*·ΣΣE⟨·,·⟩² = s\*·tr(I²) = s\*r. For a unit vector w, w·ΣE sZ̃ ≤ (ΣEs²)^{1/2}(ΣE(w·Z̃)²)^{1/2} ≤ (s\*r)^{1/2}, so B ≤ s\*r. ∎

Both are of order **k²/q**. That is the whole gain: the worst point of the ball had |Rem| of order k²/√q.

**Splitting.** ρ₀ = 1/(2π√10), inside C. On M = {|η| ≤ ρ₀}, |X_u| = |h·Z_u| ≤ 1. There, for each u:
(a) log E e^{iX} = −m₂/2 − i m₃/6 + R_u with |R_u| ≤ m₄/3 (Taylor: E e^{iX} = 1 + w, |w| ≤ m₂/2 ≤ 1/2);
(b) |E e^{iX}| ≤ exp(−m₂/2 + m₄/6) (from |Ee^{iX}|² = E cos(X − X′)), and so also ≤ exp(−(2/3)·m₂/2).
So f e(−η·t) = g·exp(iT + R) with |R| ≤ Q/3, |f| ≤ g e^{Q/6} and |f| ≤ g^{2/3}. Let T₀ = 3.3r + 30 and cut M into three.

* **M1** (Q ≤ 1, |h|²_Γ ≤ T₀): Re f e(−ηt)/g ≥ cos T − |e^R − 1| ≥ 1 − T²/2 − 0.47Q. So Re∫_{M1} ≥ (P_g(M1) − E_gT²/2 − 0.47 E_gQ)∫g ≥ 0.99∫g.
 (P_g(not M1) ≤ P_g(|η| > ρ₀) + E_gQ + P(χ²_r > T₀), each small: the first is at most 66k²/q.)
* **M2** (Q > 1, |h|²_Γ ≤ T₀): here Q ≤ Σm₂ ≤ T₀. F = Q^{1/4} is a norm of h with Lipschitz constant s\*^{1/4} in Γ^{1/2}h (because Σ E(w·Z̃)⁴ ≤ s\*|w|⁴), and E F ≤ (E Q)^{1/4} ≤ 1/2. Gaussian concentration:
 P_g(Q > t) ≤ exp(−√t/(8√s\*)) for t ≥ 1. As s\*T₀ ≤ 9/64, integrating e^{t/6} against this gives ∫_{M2}|f| ≤ (e^{1/6 − 1/(8√s\*)} + (T₀/6)e^{−1/(16√s\*)})∫g, negligible.
* **M3** (|h|²_Γ > T₀): ∫ g^{2/3} there is at most 3^{r/2}e^{−T₀/6}∫g ≤ e^{−5}∫g.

**Outside M, inside C.** By §4, ∫ ≤ e^{−qρ₀²/(88k)}(88πk/q)^{r/2}. As tr Γ ≤ 5q, ∫g ≥ (k/(10πq))^{r/2}. The ratio is at most (880π²)^{k−1}e^{−qρ₀²/(88k)}, negligible.

Adding: Re ∫_C f(η)e(−η·t)dη ≥ (0.99 − 0.01 − negligible)∫g > 0, so Y = t has positive probability. **The theorem follows.** ∎

Every inequality at m = 10⁷k² ln(16k) is run by `check_bound.py` for k ≤ 3000 and powers of ten to 10¹²; for larger k each condition only gets easier (every error is a multiple of 1/ln k or exponentially small in it). The proof itself uses no computation.

## 6. Where the constant and the logarithm come from
| step | free nodes q it asks for |
|---|---|
| patterns even enough (§3.1) | k² ln k for δ = 2, k ln k for δ = 1 |
| tilt (§3, D ≤ q/(59k)) | about 1.3·10⁵ k²(1 + √ln 16k)²: **the binding one** |
| far region against the Gaussian (§5, outside M) | about 3·10⁵ k² |
| the two averages (§5) | a few thousand k² |

Then m ≤ 18q. The logarithm is only the price of making (C), of probability 1/k, survive beside §3.2. A sup-norm bound on λ in place of the length |λ| should lower the tilt to k ln k; the far region would then set k²; not written.
Version for sums (step B, section 9): the same changes should carry over; **not written or checked**.

## 7. The true size (measurement, not proof)
`python3 size_bound.py`: target = the mean, no tilt; the point probability divided by the Gaussian value, by sampling the Fourier integral near 0 (other parts of the cell are not measured). Ratio at δ = 2 (δ = 1, free leaves of random trees, is close: at most 0.03 lower for k ≤ 11 and at most 0.09 lower for k = 31):

| free nodes q | k = 5 | k = 11 | k = 31 |
|---|---|---|---|
| k ln k | (too few) | 0.42 | 0.26 |
| 3k ln k | 0.77 | 0.74 | 0.65 |
| k² | 0.78 | 0.83 | 0.86 |
| 2k² | 0.89 | 0.91 | 0.93 |
| 4k² | 0.94 | 0.95 | 0.96 |

The correction is about c·k²/q with c near 0.15 to 0.2, and from q = k² on it matches exp(E R₄ − E T²/2), the two averages computed exactly (E R₄ = E Σ(m₄ − 3m₂²)/24), to 0.01. So the counts look Gaussian (to about 10%) from q ≈ 2k²: **k² is the true size for the Gaussian shape, and the proof now has that order up to the logarithm.**
The lost factor is in the constant: about 2k² measured against 5·10⁵ k² ln(16k) proved.

## 8. Own lead (expectation only)
The probability stays well above 0 where the shape is no longer Gaussian (q = k ln k). The theorem needs only "positive". To get below k² one would have to keep the factor exp(E R₄ − E T²/2) instead of asking it to be near 1
(exponential moments of T), or give up the point probability and finish by exchanges (the absorbing method). Neither was tried.

## Check
`python3 check_bound.py` (numpy, seconds) prints ALL PASSED: the lemma of §4 by hill-climbing (largest |η|²/(kΔ) found 0.16, allowed 4; control without the slopes of H: above 10⁴); the δ = 1 inequality of §3 on 3000 instances;
the two averages against sampling; q ≥ n/18 on 1500 trees; the constants (control: 10⁵ in place of 10⁷ fails).
