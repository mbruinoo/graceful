# A smaller bound: 10⁷·k²·ln(16k) edges in place of 10²⁴·k⁴ (30 Dec 2026)

**Theorem (status: first version, unrefereed).** Let k ≥ 2. Every tree with **m ≥ 10⁷ k² ln(16k)** edges and fewer than k leaves at every node is k-gracious.

| k | new bound, edges | old bound 10²⁴k⁴ |
|---|---|---|
| 2 | 1.4·10⁸ | 1.6·10²⁵ |
| 8 | 3.1·10⁹ | 4.1·10²⁷ |
| 9 | 4.0·10⁹ | 6.6·10²⁷ |
| 11 | 6.3·10⁹ | 1.5·10²⁸ |

**Superseded the same day by an elementary argument (§8–§9, no Fourier analysis, no local limit theorem; §9 first version, unrefereed).** Every tree with fewer than k leaves at every node and
**m ≥ max(3·10⁵ k ln(32k²), 180 c k ln(8k²))** edges is k-gracious, c ≤ k − 1 being the most leaves at one node. For k = 8, 9, 11 that is 1.8·10⁷, 2.1·10⁷, 2.7·10⁷ edges. §3–§7 below are kept as the first route.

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

## 8. Trees with many leaves need no Fourier step: k·ln k for these (own lead)
**Status: superseded by the clean proof [`short_B_30dec.md`](../../notes/proofs/short_B_30dec.md), Proved.** Hall's theorem (M. Hall, *A combinatorial problem on abelian groups*, Proc. AMS 3 (1952) 584–587): if c₁, …, c_k ∈ Z_k add to 0, there are orderings y_i and l_i of Z_k with y_i − l_i = c_i.
Erdős–Ginzburg–Ziv (1961): any 2k − 1 residues contain k that add to 0.

**Theorem A (adding k leaves anywhere).** Let x be a k-gracious labelling of T, and p₁, …, p_k nodes of one colour, repeats allowed, with **Σ x(p_i) ≡ 0**. Then T with a new leaf at each p_i is k-gracious.
*Proof.* The leaves get y_i and their edges have length y_i − x(p_i), or x(p_i) − y_i, by the colour. Hall's theorem with c_i = x(p_i) gives y_i and l_i = y_i − x(p_i), each all of Z_k once; the edge's length is l_i or −l_i, the same sign for all i, so it makes the y_i and the lengths each all of Z_k once, so every count rises by 1, as the wanted counts do. ∎

![five leaves added mod 5](../../figures/add_leaves.png)

(The k leaves at one node of step B's corollary are the case p_i all equal. Not found in what we searched, one web search; not a literature review.)

**Theorem B.** Let k ≥ 2 and let T have at least (m + 1)/9 leaves, at most c < k of them at any node, and
**m ≥ max(7·10⁴ k ln(32k²), 180 c k ln(8k²))**. Then T is k-gracious.
With c bounded this is of order k ln k; in the worst case c = k − 1 of order k² ln k. For k = 8 and 11 the first term is 4.3·10⁶ and 6.4·10⁶.

*Proof.* n = m + 1; I = the leaves of the commoner colour, q ≥ n/18; colour so that I is top; R the rest, numbered uniformly at random; z_u = the number on the neighbour of u ∈ I. Let N_y, M_l be how many more nodes numbered y and edges of length l
are wanted (wanted counts less those in R). Both add to q. We need a bijection from I to pairs (y_u, l_u) with y_u − l_u = z_u using each y N_y times and each l M_l times.
1. *Patterns.* n_z = #{u : z_u = z} is a sum over parents of independent terms of size ≤ c, with mean q/k and variance ≤ cq/k. Bernstein: P(n_z < q/(2k)) ≤ e^{−q/(10ck)}. Since q ≥ 10ck ln(8k²), all z have n_z ≥ q/(2k) with failure ≤ 1/(8k).
2. *Wanted counts nearly flat.* Each of N_y, M_l is within 1 of q/k in mean, and is a binomial away from its mean. With L = ln(32k²), Δ = √(3nL/k), Bernstein gives all 2k within Δ + 1 of q/k with failure ≤ 1/(8k). (The variance of each binomial is at most n/k and n ≥ 3kL, so the exponent is at least 9L/8 above and 3L/2 below; its mean may be far smaller than n/k.)
3. *Sum condition* (C): Σ_I z_u + Σ_l l·M_l − Σ_y y·N_y ≡ 0. It is step B's (C), of probability ≥ 1/k. So some numbering of R has 1, 2 and (C).
4. *Take off the flat part.* s = the least of all N_y, M_l (≥ 0), a_y = N_y − s, b_l = M_l − s, all at most β ≤ 2Δ + 2, and Σa = Σb = d = q − ks.
5. *The excess.* Match the multiset {y, a_y times} with {l, b_l times} at random. The number X_z of pairs with y − l = z has mean Σ_y a_y b_{y−z}/d ≤ β, and by Chatterjee's inequality for random matchings (*Probab. Theory Related Fields* 138 (2007), Prop. 1.1),
 P(X_z ≥ E X_z + t) ≤ 2 exp(−t²/(4E X_z + 2t)). With t = β + 6 ln(4k) the union over z is at most 1/2. So some matching has all X_z ≤ 2β + 6 ln(4k), which is ≤ q/(2k) ≤ n_z when n/k ≥ 7·10⁴ L. Give each pair (y, l) its own free node of pattern y − l.
6. *The rest* is ks free nodes. Their z add to Σ_I z − Σ(y − l) over the pairs = Σ_I z − Σ y N_y + Σ l M_l ≡ 0 (the s's cancel). By Erdős–Ginzburg–Ziv split them into s blocks of k, each adding to 0 (the last block is what remains). Hall's theorem finishes each block,
 using every y once and every l once. So each y is used N_y times and each l M_l times. ∎

**It runs.** `check_hall.py` carries out these steps and recounts the whole tree. Ten random trees each, at least half the nodes leaves: all ten finish at 48 nodes (k = 3), 80 (k = 5), 704 (k = 11), 3968 (k = 31). (Sampled; the program redraws R up to 200 times.)

## 9. Few leaves: choose the neighbours' numbers together
**Status: superseded by the clean proof [`short_B_30dec.md`](../../notes/proofs/short_B_30dec.md), Proved.** The route (choose the two neighbours' numbers as z and z + h) is the acting helm's sketch; the proof below follows it.

**Theorem C.** Let k ≥ 2 and let T have fewer than (m + 1)/9 leaves and **m ≥ 3·10⁵ k ln(32k²)** edges. Then T is k-gracious. (No condition on the number of leaves at a node.)
**Theorem D.** With B and C: every tree with at most c < k leaves at each node and m ≥ max(3·10⁵ k ln(32k²), 180 c k ln(8k²)) is k-gracious. So a smallest tree that is not k-gracious has fewer than max(3·10⁵ k ln(32k²), 180 (k − 1) k ln(8k²)) edges.

*Proof of C.* n = m + 1, L = ln(32k²), w = n/k ≥ 3·10⁵ L.

**Free nodes and merged tree.** By §2 there is a set I of q ≥ n/18 nodes of one colour with disjoint closed neighbourhoods, each u ∈ I of degree 2 with both neighbours v, w of degree 2. Colour so that u is top.
Fix h_u ∈ {0, 1} in advance, with h_u = 1 for n₁ = ⌈q/4⌉ of them. Delete u and identify v with w, for every u: the result T\* is a tree. Number the nodes of T\* uniformly at random and give v the number z_u of the merged node, w the number z_u + h_u.
Every other node of T outside I takes its number from T\*. The edges not touching I are exactly the edges of T\*, and their lengths are those of T\* shifted by constants: **independent and uniform**. A free node numbered y gives lengths y − z_u and y − z_u − h_u.
Let N_y, M_l be the numbers and lengths still wanted from I: Σ N = q, Σ M = 2q.

1. **Sum condition** (C): Σ_I (2z_u + h_u) ≡ 2Σ_y y·N_y − Σ_l l·M_l. By step B's computation this reads Σ_{r ∉ I} (w_T(r) − 2)·x(r) ≡ const, with w_T = ±degree. In the numbers of T\* a merged node has coefficient −4 − 4 = −8 and a leaf −1 or −3.
 These have no common factor, so the left side is uniform: **(C) has probability exactly 1/k**.
2. **Flatness.** The count of a number y outside I is a sum over nodes of T\* of independent terms in {0, 1, 2}, with mean (n − q)/k and variance ≤ 2n/k; a length count is binomial. With Δ = √(6nL/k), Bernstein gives all 2k counts within Δ of their means with failure ≤ 1/(8k).
 So each N_y is within Δ + 1 of q/k and each M_l within Δ + 1 of 2q/k.
3. **Patterns.** n_{z,h} = #{u : z_u = z, h_u = h} is binomial (the merged nodes are different), so all n_{z,h} are at least half their means with failure ≤ 1/(8k).

So some numbering of T\* has (C), 2 and 3. Fix it.

4. **Flat part.** s = min(min_y N_y, min_l ⌊M_l/2⌋) − 6 ≥ 0, a_y = N_y − s, b_l = M_l − 2s. Then 6 ≤ a_y ≤ 2Δ + 9, b_l ≥ 12, Σa = d = q − ks and Σb = 2d.
5. **Cut the excess lengths into d pairs**, each of type 0, {l, l}, or type 1, {l, l − 1}. Call l its *top*: a free node with h = type, z = y − top and number y gives exactly that pair of lengths.
 * Since Σb is even, there is a set J of edges j—(j+1), j = 0, …, k − 2, of the path on Z_k whose vertices of odd degree are the l with b_l odd (j ∈ J iff b₀ + … + b_j is odd). Take a type 1 pair for each.
 * A **move** at j replaces the pairs {j, j}, {j+1, j+1} by two copies of {j+1, j}: two more type 1 pairs, and the sum of all tops goes up by 1. Make m moves, at j = 0, 1, …, m − 1 (mod k), with k ≤ m < 2k. All other lengths are paired as doubles; b_l ≥ 12 leaves enough.
 * t₁ = |J| + 2m is the number of type 1 pairs; 2k ≤ t₁ < 5k.
6. **The number of moves.** We want t₁ ≡ n₁ (mod k). For odd k this fixes one m. For even k the parity of t₁ is that of Σ_l l·b_l (each pair has l + l′ ≡ h), and (C) says n₁ ≡ Σ l·b_l (mod 2): so two values of m work, differing by k/2.
 Let Z = Σ_pairs (y − top) = Σ y·a_y − Σ tops, the sum of z over the nodes to be used; it goes down by 1 per move. By (C), 2Z ≡ 2Σ_I z_u − n₁ + t₁ ≡ 2Σ_I z_u. So Z ≡ Σ_I z_u for odd k; for even k the two values of m give Z differing by k/2, and **exactly one gives Z ≡ Σ_I z_u**.
7. **Give the pairs their y.** Let S₁ = Σ z_u over the u with h_u = 1, and pick one type 1 pair P. The other t₁ − 1 < 5k type 1 pairs take y's drawn without replacement from five copies of each value. Then choose the y of P so that Σ_{type 1} (y − top) ≡ S₁; a_y ≥ 6 leaves a copy.
 The type 0 pairs take the rest of the multiset {y, a_y times} in random order. By Chatterjee (as in §8, padding the first draw with 5k − t₁ + 1 blank pairs): with failure under 1/2 in all, every z is asked for at most 11 + 6 ln(8k) times by type 1 pairs, and at most 2β + 6 ln(8k) times by type 0 pairs, β = 2Δ + 9.
 Both are below n_{z,h} ≥ half its mean when n/k ≥ 3·10⁵ L. So each pair gets its own free node of pattern (y − top, type).
8. **The rest.** In each class h the free nodes left over number ≡ 0 (mod k) (class 1: n₁ − t₁; class 0: q − d = ks less that) and their z add to 0 (class 1 by the choice of P; class 0 because Z is the sum of all z). Split each class into zero-sum blocks of k by Erdős–Ginzburg–Ziv.
 Hall gives each block numbers y using every value once with every y − z once; then y − z − h is every value once too. A block adds 1 to each number count and 2 to each length count, which fills s·1 and s·2. ∎

**It runs.** `check_two.py`: steps 4 to 8 on random wanted counts not from trees, 300 of 300 for every k from 2 to 12; then whole labellings, recounted, on random trees with long paths (six each): all six finish at 100 nodes (k = 2), 250 to 500 (k = 5), 2000 (k = 10), 2200 (k = 11), 2400 (k = 12).
Sampled, at sizes far below the theorem's.

**What is left.** The c in Theorem D comes only from many-leaf trees whose leaves sit on few nodes (§8 step 1), and only matters for k above about 1800 with these constants. Whether k·ln k holds there is open; not tried.
(For two neighbours numbered freely the Hall analogue is false: k = 3, patterns (0,0), (0,0), (1,2). That is why they are chosen together.)

## 10. Below n/ln n: k = n/C with C constant (measurement, 30 Dec)
`python3 slack_scan.py` (50 s): 2,000 nodes, at most 3 edges per node, ten trees per cell, every success recounted. "Bushy" trees have many leaves (§8), "stringy" ones long paths (§9).

| C (k) | §8 as proved | §9 as proved | bushy, core numbered by descent instead of at random |
|---|---|---|---|
| 50 (40) | 0 of 10 | 0 of 10 | 10 of 10 |
| 20 (100) | 0 of 10 | 0 of 10 | 10 of 10 |
| 10 (200) | 0 of 10 | 0 of 10 | 9 of 10 (the tenth never met the sum condition) |

**The first step that breaks is "number the rest at random".** A random core uses some number or length more often than the whole tree may, so the flat part does not exist. (On paper "every pattern has many free nodes" fails too at constant C; in the runs it was not the limit:
the excess was matched by swapping partners until each pattern asked for existed.) With the core numbered by descent towards flat counts, the same leaf finish (matching, then Erdős–Ginzburg–Ziv and Hall) goes through.
So for these trees what is missing is a way to number the core with no number or length used too often, with the leaves (about a quarter of the tree) as slack. **Expectation only:** a random greedy with quotas, followed by the differential-equation method, is the natural route and would give k = n/C.
The stringy trees were not tried with a balanced core: §9's fixed offsets (six spare copies of each number) do not fit when a remainder has only one or two free nodes.

## Check
`python3 check_bound.py` (numpy, seconds) prints ALL PASSED: the lemma of §4 by hill-climbing (largest |η|²/(kΔ) found 0.16, allowed 4; control without the slopes of H: above 10⁴); the δ = 1 inequality of §3 on 3000 instances;
the two averages against sampling; q ≥ n/18 on 1500 trees; the constants (control: 10⁵ in place of 10⁷ fails).
`python3 check_hall.py` (seconds) runs §8 and prints the counterexample quoted at the end of §9 as its control. `python3 check_two.py` (about a minute) runs §9; it asserts that exactly one admissible number of moves satisfies the sum.
