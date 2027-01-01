# A vanishing share of leaves: every large tree of bounded degree with n^(1−c) leaves is graceful (reader B, 31 Dec 2026)

*Words added after the [audit of constants and counts](../../tools/meet/referee/almost_all_audit.md), 1 Jan 2027: in §11.4 the matching theorem is applied after thinning. That ω_y(E) is still large enough then also follows by Chernoff's bound, as for the degrees: each ω_y keeps at least a constant share of its mean.*

[Brief](../briefs/2026-12-31_vanishing_readerB.md) · written from [VANISHING, version 2](../../src/blurred/VANISHING.md), [the leafy proof](leafy_B_31dec.md), [PATHLIKE §1](../../src/blurred/PATHLIKE.md) and the reports of [referee A](../../tools/meet/referee/vanishing_A.md) and [on PATHLIKE](../../tools/meet/referee/pathlike_A.md) · own check [`check_vanishing_B/`](check_vanishing_B/) · **status: Proved** (31 Dec 2026), after the [fresh reader](vanishing_fresh_31dec.md): stands, no argument changed; the six corrections of wording W1–W6 of that report are in the text below. All readers are AI models; no mathematician has read it yet.

## 0. The result

> **Theorem V.** *For each Δ there are c > 0 and n₀ such that every tree with n ≥ n₀ [nodes](../../GLOSSARY.md#node), all degrees at most Δ and at least n^(1−c) [leaves](../../GLOSSARY.md#leaf) is [graceful](../../GLOSSARY.md#graceful-labelling).*

**Why it matters.** The leafy proof needs a fixed share of leaves. Here the share may tend to 0 like a small power of n, for every shape. *At no cost:* put Δ(n) = the largest D with n₀(D) ≤ n; then Δ(n) → ∞, and all trees with degrees ≤ Δ(n) and ≥ n^(1−c(Δ(n))) leaves are graceful.

**Method and credit.** Random placing that keeps the rest even, and nearly graceful labellings for bounded degree: [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577). The nearly perfect random matching: [Ehard, Glock, Joos](https://arxiv.org/abs/1907.09946). The sparse pattern in the finish: [Montgomery](https://arxiv.org/abs/1405.6559). The start from many short paths is of VANISHING. *Larger claims:* all large trees, by [Gnang](https://arxiv.org/abs/2202.03178) and [Younso](https://hexagonmath.org/2612.01789); proofs not checked by us.

**What I found in version 2.** One statement is false as written: that the low and the high end lose equally many numbers up to C/T ((d) of its §3). The far nodes alternate between the ends in the order in which they are *made*, but not in the order of their numbers; so in the middle of the corner the two fronts can differ by a constant times T/g, and the two ends then differ by a constant times **1/g², which is no power of T**. The mend: choose the far nodes two by two, one low and one high, on nearly the same number (§5). By program: with the old rule the difference times g² stays at 0.82 to 0.85 while T grows fourfold (g = 51); with the new rule the difference times T stays below 1.

## 1. Constants, random choices, quoted theorems

Δ ≥ 3. L is the number of leaves, N = n−1.

> **σ = min(L/n, σ₀)**, σ₀ > 0 small, depending on Δ only.

* **Absolute:** depending on Δ only. A denotes large absolute constants, 1/A small ones; A may grow from line to line.
* **Power:** between σ^A and σ^(−A). C denotes large powers, μ and ν small ones; they change from line to line, finitely often. σ₀ is so small that A ≤ σ^(−1) for all A that occur; so products of absolute constants and powers are powers.

| step | constant | choice |
|---|---|---|
| 1 | γ = 1/10; λ = σ/8, r = λ/(1−λ) | λ: share of the edges that go to waiting leaves |
| 2 | η = σ⁴, ε = σ⁹; κ = 10ε, ω = ε/20 | so ε ≤ σ³·ηλ, η ≤ σ²·λ; both far below what is needed |
| 3 | μ, ν, C; e₀ | powers from §§3, 9; e₀ is a small power chosen after them: how far a stage may be from the ideal one |
| 4 | K₁ | absolute, with σ^(K₁) ≤ e₀²/A |
| 5 | C₈; K | absolute, after K₁ (§6 (e)); K = least even number ≥ C₈ln(1/σ). σ₀ makes K larger than every absolute constant of §5 |
| 6 | C₁ = Δ^(9K+60)/σ; g | powers; g odd, K ≤ g ≤ C (Lemma 4) |
| 7 | c₂, c₃ = min(c₂, γ)/4, c₄ = min(c₃, 1/1000)/2, a = c₄/8 | absolute. c₂: how fast the walk forgets (Lemma 11); c₃: error of the tests; c₄: size of what a matching leaves; about s^(1−a) kept leaves in a stage |
| 8 | c₅ = a/8, c₆ = a/16 | absolute; the same as c₃, c₄, for the last stage |
| 9 | K₀; s₀ = ⌈σ^(−K₀)⌉ | K₀ absolute, after all exponents A of powers that occur, and after K₁. So **at each scale s ≥ s₀ each gain s^(−b), b one of the absolute exponents above, beats every power** |
| 10 | m, T = mg/2 | m a whole number, T a power, T ≥ g^(10⁴), T ≥ s₀³ |
| 11 | s₁ | the first stage border ≥ Tσ^(−K₁) |
| 12 | B, W, T₁ = (Δ\|W\|+2s₁)⁴ | the start (§7); powers |
| 13 | c_F = min(10^(−6), a/(10⁴(Δ+1))); P_F, τ, τ₁ | absolute; P_F = (n\*)^(c_F), τ = n^(−c_F/200), τ₁ = n^(−30c_F) (last stage) |
| 14 | c | so small that every power that occurs is ≤ n^(c_F/1000), as σ ≥ n^(−c) or σ = σ₀ |
| 15 | n₀ | last |

No arrow goes back: step 3 uses the density ρ of §6 only through ρ ≤ ½; step 7 depends on Δ only (Lemma 11).

**Random choices, in this order.** (1) Rotations in the zones R₀, then R (§5). (2) Independent coins: 𝒴, 𝒵 (§6); labels, reserve and loose sets (§8). One outcome is fixed for which Lemma 7 holds and all is typical. (3) The side of each parcel (§7). (4) In each stage: which surplus numbers change their label; the draw of the pieces; thinning and matching; coins of the leaves in the last stage. Those of (4) succeed with positive probability from *any* state, so no sum over the stages is needed.

**Quoted.**
* **Theorem SW**, [its page](switches_B_31dec.md), Theorem 1: stated in full in §12.7, hypotheses checked there.
* **Theorem EGJ** (Ehard, Glock, Joos, Theorem 1.2, for r = 3, δ = ½). *For D large: let 𝓗 be a 3-uniform hypergraph with maximum degree ≤ D, any two vertices together in at most D^(1/2) edges, at most exp(D^b) edges (b > 0 absolute), and 𝓦 a set of at most exp(D^b) weight functions ω ≥ 0 on the edges with ω(E) ≥ max ω·D^(3/2). Then some matching M has ω(M) = (1±D^(−1/900))ω(E)/D for all ω ∈ 𝓦.*
* **Steinitz's lemma.** *Vectors in ℝ^d with entries at most 1 in size and sum 0 can be ordered so that every partial sum has entries at most d in size.*
* **McDiarmid.** *If F depends on independent choices and the i-th changes it by at most c_i, then P(|F−EF| ≥ t) ≤ 2exp(−2t²/Σc_i²).* Also the textbook inequalities of Chernoff (sums of independent 0/1 variables) and Azuma (the same bound for martingales with steps ≤ c_i, constant ½ for 2).

## 2. The line, the stages, the plan

**Raw coordinates.** Low x is the number x, high y the number N−y; the edge from low x to high y has raw place x+y and length N−(x+y).

**The corner** (§5) uses the numbers 0, …, T_l−1 at the low end and 0, …, T_h−1 at the high end, |T_l−T_h| ≤ A. Put N₁ = N−T_l−T_h and

> low u: raw low T_l+u; high u: raw high T_h+u; place z: raw place T_l+T_h+z, length N₁−z.

Again an edge from low x to high y has place x+y. Free are the numbers 0 ≤ u ≤ N₁ (low u is high N₁−u) and the places −1 ≤ z ≤ N₁−1. A corner node has u = −i, i ≥ 1 its *depth*. Outside §5 and §6 "number" and "place" are meant in these coordinates.

**Stages.** s_j = s₀(1+κ)^j. Stage j uses all places in [s_j, s_{j+1}). *Ordinary stages:* s_j < N₁/200. The first j with s_j ≥ N₁/200 is the **last stage**, which uses all the rest. **Units:** a number is s(½+εu), a place s(1+εv); then x+y = z reads u+u′ = v, and the places of a stage are 0 ≤ v < 10.

**Plan.** §3: ideal laws. §4: many short paths with K branch nodes each. §5: they fill a corner. §6: the open places of the corner are filled by far nodes that look like coin throws, up to scale s₁. §7: the start and the order of the tree. §8: coins. §9: the exact law of a stage. §10: random placing. §11: an ordinary stage. §12: the last stage. 

**The node q.** If every node that is not a leaf has odd degree, there is no q. Otherwise q is one node of even degree that is not a leaf. q and its neighbours are kept out of everything until the last stage. F₀ is the tree without them, a forest with at most Δ² components.

## 3. The ideal laws

### 3.1 The growing law

At every place z > 0 put one edge: with probability 1−λ an *inner edge* with ends z(½−ξ), z(½+ξ), ξ uniform on [−ε, ε]; with probability λ a *leaf edge*, parent on z(½−ζ), leaf on z(½+ζ), ζ = h+ξ, either end being the parent's with probability ½.

**Lemma 1.** *There is h with 0 < h ≤ 8ε²/λ ≤ ω such that at every distance t > 0 from each end the numbers are used exactly once, counting an inner end as ½ and a leaf as 1.*

*Proof.* If z has density 1, then zv has density 1/v. At one end inner edges have ends of density 2(1−λ)M₀, M₀ = E[1/(1+2ξ)], 1 < M₀ ≤ 1+2ε²; leaves have density λE[1/(1+2h+2ξ)]. Wanted is G(h) := (1−λ)M₀+λE[1/(1+2h+2ξ)] = 1. G is continuous and falls; G(0) = M₀ > 1; and E[1/(1+2h+2ξ)] ≤ (1+2ε²)/(1+2h), so G(8ε²/λ) < 1. ∎

*Places below s use s numbers, s/2 at each end.*

### 3.2 The law of an ordinary stage

Here s = 1. α = ½−ε−h, β = (1+κ)(½+ε+h), I = [α, β]; **core numbers** I° = [α+4ω, β−4ω]; the **core** is

> R = {(x, y): x low, y high, x, y ∈ I°, x+y ∈ [1, 1+κ), |x−y| ≤ 2(ε−2ω)(x+y)}.

*The limit picture* (units u, v; ε, h/ε → 0; h/ε ≤ 8ε/λ): inner edges have v uniform on [0, 10), u = v/2+ξ′, ξ′ uniform on [−1, 1]. Numbers u ∈ [−1, 6] occur, with a density that is a trapezoid with slopes on [−1, 1] and [4, 6]. I° is [−0.8, 5.8], R is |u−u′| ≤ 1.8, 0 ≤ u+u′ < 10. This picture contains neither λ nor ε. So the constants read off from it are absolute.

**Lemma 2.** *There is a function U on (0, ∞), 0 outside I, with μ ≤ U ≤ 1 on I, Σ_jU(t/(1+κ)^j) = 1 for all t > 0, U ≤ 1−μ where two terms of the sum are positive (never more than two are), and U ≥ 1/A on I°. For every function ψ with |ψ−1| ≤ ε on I, of variation ≤ 1, with ∫Uψ = ∫U, there are, the same at both ends:*
* *c with μU ≤ c ≤ (1−μ)U, c ≥ 1/A on I°, ψU−c ≥ μU on I (the share of the leaves), and i on [1, 1+κ), μ ≤ i ≤ 1−μ;*
* *kernels K_I(x, y) ≥ 0 (x low, y high) and K_L(x→y) ≥ 0 (parent x, leaf y, at opposite ends), on x+y ∈ [1, 1+κ), bounded by C, of variation ≤ C in each variable, with*

> ∫K_I(x, y)dy = 2c(x), ∫K_L(x→y)dy = rc(x), ∫K_L(x→y)dx = ψ(y)U(y)−c(y); at place z inner edges i(z), leaf edges 1−i(z);

* *on R: K_L ≥ μ and 1/(Aε) ≤ K_I ≤ A/ε; each x ∈ I has a set of measure ≥ μ of partners in I° on which both kernels are ≥ μ; for x ∈ I∖I° all partners are in I°.*

*Proof.* **(a) Restriction.** Take the edges of 3.1 with places in [1, 1+κ). At one end let 2c\*, p\*, l\* be the densities of inner ends, parents and leaves, U\* = c\*+l\*. By Lemma 1 ΣU\*(t/(1+κ)^j) = 1. Counting by places ∫c\* = (1−λ)κ/2, ∫p\* = λκ/2 = r∫c\*. Parents sit lower than inner ends by hz, and the densities have slope ≤ A/ε, so

> |p\*−rc\*| ≤ Aλh/ε ≤ Aε, d := ∫t(rc\*−p\*)dt = (λ/2)h∫z dz ≤ Aε²κ.  (3.1)

**(b) Exchange with the neighbour stage.** Let O = [α, β/(1+κ)], the overlap with the stage before. Let q on O have four bumps, odd about the centre: +1 on the first 4ω, −1 on the last 4ω, and nearer to the centre first −, then +, with ∫q = ∫tq = 0 and |q| ≤ 2. (In units u: O is [−1, 1]; the outer bumps have first moment −0.36, and inner bumps of width 0.4 at ∓0.5 with height 0.9 cancel it.) This stage gets ηq more, the one before ηq less; so in all it gets ηQ, Q(t) = q(t)−q(t/(1+κ)). Q is +1 on the two **outer zones** (the first 4ω and the last 4ω(1+κ) of I), ∫Q = ∫tQ = 0, ΣQ(t/(1+κ)^j) = 0. Put U = U\*+ηQ. On O, U\* rises from 0 to 1; in the last 4ω of O the share is ≤ 1−η, in the first 4ω it is ≥ η, between them U\* is between 1/A and 1−1/A. So U is as claimed.

**(c) Two slopes.** Let e = (ψ−1)U, so |e| ≤ ε, ∫e = 0, and ē := ∫te, |ē| ≤ Aεκ². Put c = c\*+½ηQ+e+τ₁U\*·(t−t̄), t̄ the mean of U\*, and i = 1−λ+τ₂(z−z̄). The counts do not change. Wanted are, over both ends,

> ∫2c·t = ∫i·z, ∫rc·t+∫(ψU−c)·t = ∫(1−i)·z.  (3.2)

With V = ∫U\*(t−t̄)² ≥ κ³/A, V_z = ∫(z−z̄)² ≥ κ³/A these say 4ē+4τ₁V = τ₂V_z and 2d+2rē+2(r−1)τ₁V = −τ₂V_z. So τ₁ = −(d+(r+2)ē)/((r+1)V), τ₂ = 4(ē+τ₁V)/V_z. As ε = κ/10, |τ₁|, |τ₂| ≤ A, and both changes are at most Aκ = 10Aε.

**(d) Outer zones.** For x in an outer zone the three wanted sums (inner, parent, leaf) are larger than the present ones: the exchange gives η, ½rη, ½η, and (a), (c) change this by Aε, which is far smaller than ηλ. Add the missing amount to pairs (x, y), evenly over y at the other end with u ∈ [1.2, 4] if x is near α, u ∈ [−0.7, 3] if x is near β. These y are core numbers, and x+y is due (0 ≤ v < 10). Now all sums at the outer zones are right, and x has partners with kernels ≥ μ. *All partners of x are core numbers:* those just added; and the natural ones, which have u′ ∈ [0.8, 1.2] for u ∈ [−1, −0.8], u′ ∈ [3.8, 4.2] for u ∈ [5.8, 6], up to o(1).

**(e) The core.** What is still wrong is a function b on core numbers and places, |b| ≤ A(η+ε), of variation ≤ C. *It is orthogonal to the modes of Lemma 9,* the functions affine on each kind with sum 0 on every edge. Extend such a mode by the same formula to outer numbers; it has sum 0 on every edge, the outer ones too. So its product with (wanted−present) is its product with the wanted sums, and that is 0 by the counts and (3.2); and at outer numbers wanted = present. By Lemma 9, with all numbers present and integrals for sums, and the solving step of Lemma 10, there is f on core numbers and places such that adding f(x)+f(y)+f(z) to the kernels on R makes every sum right. In the units u, v this is the limit picture, so |f| ≤ A(η+ε)/ε as a density in x, y. On R the inner kernel was between 1/(Aε) and A/ε, the leaf kernel ≥ λ/(Aε) (h ≤ ω: the shifted band contains R). As η+ε ≤ λσ/A they stay so with another A. c changed by A(η+ε) only, and c\* ≥ 1/A on I°. ∎

*Use.* ψ = 1 in most stages; in the stages with s_j < s₁, ψ(t) = (1−ρ(t))/(1−ρ̄_j) (§6).

### 3.3 The law of the last stage

s = s_j ≥ N₁/200. Now a number is x ∈ [0, N₁], low x and high N₁−x at the same time, and an edge {x, y} has length |x−y|. t(x) is the distance from the nearer end, f(x) = Σ_{i≥j}U(t(x)/s_i) the share of numbers with label ≥ j: 0 for t < αs, ≥ μ from there on, 1 for t ≥ 0.6s. s₊ = (1+κ)s, w = εs₊.

> **Core of the last stage:** pairs x < y with 1 ≤ y−x ≤ N₁−s, |x+y−N₁| ≤ 1.8εz for z = N₁−(y−x) ≤ s₊ and ≤ 1.8w after, both at distance ≥ (α+4ω)s from both ends.

**Lemma 3.** ***(a)*** *There are c with μf ≤ c ≤ (1−μ)f, i(z) with μ ≤ i ≤ 1−μ, and kernels K_I (symmetric), K_L ≥ 0, in units of s, bounded and of bounded variation in each variable (bounds C), with*

> inner ends 2c, parents rc, leaves f−c at every number; inner edges i, leaf edges 1−i at every place z ∈ [s, N₁);

*all kernels are ≥ μ on the core, and each number with f > 0 has a set of measure ≥ μs of core numbers as partners with kernels ≥ μ.*

***(b)*** *Let 1−Cτ ≤ X(x) ≤ 1, 1−Cτ ≤ d(ℓ) ≤ 1, 0 ≤ p(x) ≤ Cτ be functions of bounded variation, with ∫f(1−X) = ∫(1−d). Then there are kernels as in (a), with μ/2 for μ, such that with v = β₀c−pfX, β₀ = (∫(fX−c)+∫pfX)/∫c, so that ∫v = ∫(fX−c):*

> inner ends 2c, parents v, leaves fX−c at every number; inner edges i, leaf edges d−i at every length.

*Proof of (a).* **Constant width.** For z ≥ s₊ put at place z edges from low z/2+ξ to high z/2−ξ, ξ uniform on [−w, w], share 1−λ inner, λ leaf edges, either side the parent's with probability ½. Let Φ(t) = P(t−ξ ≥ s₊/2). Away from the middle the low ends at t have density 2(1−λ)Φ for inner edges, λΦ for parents and λΦ for leaves. *In the middle* the number N₁/2+δ is a low end when z = 2(N₁/2+δ−ξ) < N₁, that is ξ > δ, and a high end when ξ < δ; the two chances add up to 1. So there too each number is used exactly once.

**The junction.** For z ∈ [s, s₊) take the growing law. Compare all this with the growing law on [s, ∞), which uses the number at t with the share f\* = ΣU\*(t/s_i), i ≥ j; and f = f\*+ηq(t/s), as the later parts of the exchanges cancel. For places ≥ s₊ the two laws have at t the shares Φ(t) and f\*(t/(1+κ)); these differ by at most Aε, and both are 1 from u = 6.1 on. So with c\*, p\*, l\* the present inner ends (halved), parents, leaves:

> f = c\*+l\*+ηq+E, |E| ≤ Aε, E = 0 for u > 6.1, ∫E = 0;  p\*−rc\* is as in (3.1), and 0 for u > 6.1.

(∫E = 0: places below s use s/2 numbers at each end in the growing law, so ∫f\* = N₁−s; the present law uses one number for each of its N₁−s places.)

**The block core.** Take the core pairs with both numbers at u ≤ 8.5 (counted from their own end) and place v < 16. Each core number up to 8.5 and each place v < 16 has a share of partners in it: u = 8.5 those from 6.7 to 7.5, a place just below 16 the pairs between 7.5 and 8.5. So Lemma 9 for an ordinary stage holds on it, with the same proof. Put c = c\*+½ηq+τ₁·(slope on u ≤ 8.5), i = 1−λ+τ₂·(slope on v < 16), both slopes with integral 0. As in 3.2(c), with the moment of E added to d, two equations fix τ₁, τ₂, and the changes are ≤ Aε. Treat the lower outer zone as in 3.2(d). What is still wrong has size A(η+ε), is 0 at outer numbers, at u > 8.5 and at v ≥ 16, and is orthogonal to the modes of the block core. So 3.2(e) works on the block core. Numbers and places further in keep the law of constant width.

*Proof of (b).* Keep c and i of (a). Then ∫v = ∫(fX−c) = ∫(d−i) by the choice of β₀ and the assumption (∫c = ∫i, as ∫f = N₁−s). Against (a) the wanted sums change by at most Cτ. A number outside the core gets what it lacks, of either sign, evenly on its core partners with kernels ≥ μ. What is then wrong is b, |b| ≤ Cτ, on core numbers and lengths; it is orthogonal to the modes of Lemma 9 for the last stage, which are counts only. As in 3.2(e) add f₀(x)+f₀(y)+f₀(ℓ) on the core, |f₀| ≤ Cτ, of variation ≤ C. Cτ is far below μ, since τ = n^(−c_F/200) beats all powers. ∎

*The bound ψU−c ≥ μU in Lemma 2:* by the choice of c in (c) of the proof, ψU−c = l\*+½ηQ−τ₁U\*(t−t̄) exactly (e cancels), and the last term is at most Aε. On the outer zones Q = 1, so it is ≥ ½η−Aε ≥ η/4; on the core l\* ≥ (λ/A)U and η, ε are far below λ, so it is ≥ (λ/A)U with another A. Both are far above ε. Lemma 10 uses it as c/(ψU) ≤ 1−μ. In Lemma 3(b) the same is clear, as τ is below every power.

## 4. Many short paths with branch nodes

**Lemma 4 (supply).** *There is an odd g with K ≤ g ≤ C such that F₀ contains at least n^(1/2) paths of g+1 nodes each, any two of them, and each of them and q, at distance > 10, each with at least K branch nodes among its first g nodes that have a neighbour in F₀ outside the path.*

*Proof.* Forget the nodes of degree 2. This gives a tree R whose nodes are the leaves and branch nodes, at least σn of them, and whose edges are the bare stretches. Cut the stretches with more than C₁ inner nodes; there are at most n/C₁, so at most n/C₁+1 parts. Parts with fewer than σC₁/8 nodes of R contain together at most σn/4 of them. In every other part, every node v of R begins a path with 2K+4 nodes of R inside the part, else the part has at most Δ^(2K+4) < σC₁/8 of them. Choose such nodes v one after the other at R-distance > 4K+30 from each other, and > 4K+30 from q: at least σn/(2Δ^(4K+32))−Δ^(4K+32) of them. Their paths are at R-distance ≥ 24. Each has at most (2K+3)(C₁+1)+1 nodes. By the pigeonhole principle a share ≥ 1/C of them has a number of nodes in one range [ℓ, 2ℓ), ℓ a power of 2. Two halves of ℓ nodes each cover the path (they may overlap); one contains at least K+1 of its 2K+2 inner nodes of R. These are no leaves of R, so branch nodes, and each has a neighbour outside the half. Put g = ℓ−1; the last node is dropped from the count, which leaves K. K+1 ≤ ℓ gives g ≥ K. As K = O(ln(1/σ)), Δ^(4K) and C₁ are powers, so the number of paths is n/C > n^(1/2). (Neighbours of q are not on the paths or next to them.) ∎

On each path fix K such nodes among the first g: its **slot nodes**. The edge from a slot node to its neighbour outside the path is a **slot**, the neighbour its *far node*. *Far nodes of different slots are different and not adjacent, and a far node has no neighbour in the paths but its slot node,* since a tree has no cycle and the paths are more than 10 apart.

## 5. The corner

Raw coordinates in this section and in §6 where said. Take m of the paths, 2T = mg.

### 5.1 The zigzag, the order, the two zones

**Zigzag.** Take the numbers in the order low, high, low, …, each time the next one at that end that is not taken. Put on them the m paths, one after the other, g nodes each. If the numbers met before are x at one end and y at the other, the place of two consecutive nodes is x+y. Without taken numbers the places of consecutive nodes are 0, 1, 2, …; each taken number that is passed makes the place jump by one more. So **a place is *jumped* (not used by a path edge) once for each new path, or piece of a path, and once for each taken number that is passed; no other is.** The ends alternate strictly, whatever is taken.

**The order of the paths and two sorts of slots** are fixed from the tree alone. As g is odd, consecutive paths start at different ends; so a slot node at an odd position (positions 1, …, g) is low in one path and high in the next.
* In each path half of the slots at odd positions (rounded up) and half of those at even positions (rounded down) are *greedy*, those with the smallest positions; the others are *stock*.
* The first path is turned so that at least K/2 slots are in its first half. So at least K/4−1 greedy slots are there.
* The other paths are ordered by their number of slots at odd positions.

**(5.1)** *In every run of consecutive paths the numbers of low and high slots of each sort differ by at most 3K; zone paths left out.* For the difference is an alternating sum of a monotone sequence with values between −K and K. (The first path, which stands outside the order, adds at most K where it is in the run.)

**Rotation.** Number the paths k = 0, 1, …, m−1. The **zones** R₀ and R consist of the paths with kg/2 in [0.041T, 0.049T], and in [0.561T, 0.609T]. They are sets of *paths*. In a zone all g+1 nodes 0, …, g of a path are considered; one of them, d, chosen at random, is dropped, and the others are placed in the order d+1, …, g, 0, …, d−1. So node i ≠ d is at position (i−d−1) mod (g+1) ∈ {0, …, g−1}: **each node is at each of the g positions with the same chance 1/(g+1).** The path is now in two pieces (one, if d = 0 or g). The dropped node stays free. All slots of zone paths are kept for §6: they are neither greedy nor stock.

*The two sides of a path node* are right: along a piece the ends alternate.

### 5.2 Which jumped places are filled now, and how

k₀ = ⌈1.1T/g⌉. **All jumped places that come before the last node of path k₀−1 are filled now (the place jumped between that node and the first node of path k₀ stays open), in the order of increasing places, at the time they are jumped. All later ones stay open.** To fill a jumped place z take an unused greedy slot on x and put its far node on y = z−x at the other end, y free and ahead of both fronts, in the range of this table (T-multiples up to 1.1T+AT/g):

| row | z | far node y | so x runs over |
|---|---|---|---|
| 1 | g−1 ≤ z < C₂g | ≥ 3z/4−1 | x ≤ g/4 in the first path |
| 2 | C₂g ≤ z ≤ 0.04T | [7z/8, z] | [0, z/8] |
| 3 | 0.04T < z ≤ 0.06T | [0.6z, 0.04T] | [z−0.04T, 0.4z], below 0.04T |
| 4 | 0.06T < z < T/2 | ≥ 7z/8, > 0.05T, ≤ z | x ≤ z/8 and < z−0.05T, less (0.04T, 0.05T] |
| 5 | T/2 ≤ z < 0.9T | (z/2+0.03T, 0.54T], ≤ z | [z−0.54T, z/2−0.03T), x ≥ 0, less (0.04T, 0.05T] |
| 6 | 0.9T ≤ z | (0.82T, 0.95T), ≤ z | (z−0.95T, z−0.82T), x ≥ 0, less (0.04T, 0.05T] |

In rows 2–6 the room for x is at least z/20, and every x is < z/2−A, so it is already placed.

**The rule of pairs (new).** Cut the numbers at each end into blocks of C₀g consecutive numbers, the same at both ends. *In each of the rows 2–6 the jumps are taken two by two in their order.* The first of a pair chooses a *good block* and puts its far node into this block at the **low** end; the second puts its far node into the same block at the **high** end. A block is good for z if
* for each z″ ∈ [z, z+2g] in the same row it lies in the range of the row for y, and all x ∈ z″−block are in the range for x;
* it contains fewer than C₄ far nodes (both ends together), and fewer than C₄ used slots are on numbers x ∈ z″−block, z″ ∈ [z, z+2g].

If the row ends after the first of a pair, there is no second. In row 1 either end is allowed.

*The constants, all absolute:* C₀ = 32, C₂ = 240C₀; C₃ from (5.2), which uses none of the others; C₄ = 240C₀C₃; then K_\* large, and σ₀ so small that K, g, T/g ≥ K_\*.

**Lemma 5 (corner).** *All places jumped before path k₀ can be filled in this way. At the end*
1. *the corner uses the numbers below T_l, T_h at the two ends once each, and each place below T_l+T_h−1 except the open ones; |T_l−T_h| ≤ A, T_l = T(1±A/g);*
2. *no far node is in (0.04T, 0.05T], (0.54T, 0.82T] or above 0.95T; an interval of g numbers contains at most A of them;*
3. ***at every time the two fronts differ by at most A;** and for every v the numbers of low and high stock slots on numbers ≤ v differ by at most AK;*
4. *there are M ≤ 3T/g open places, at most A in every interval of g places.*

*Proof.* **How many jumps.** H(z) is the number of places < z jumped, z ≤ 1.1T+AT/g. Pieces begun before z: at most 2z/g+2. A far node y made at place z′ < T/2 has y ≥ 0.6z′ (row 1: 3z′/4−1) and is passed at a place ≥ 2y−(difference of the fronts)−1 ≥ z′·1.19, as long as the fronts differ by at most A and g ≥ K_\*. In rows 5, 6 it is passed at a place ≥ z′+0.05T. No place below g−1 is jumped. So

> H(z) ≤ 2z/g+2+H(z/1.19) for z ≤ T/2, H(z) ≤ 2z/g+2+H(z−0.05T) after (13 times at most), so **H(z) ≤ C₃z/g for z ≥ g−1.**  (5.2)

**The fronts.** Let F_e(v) be the number of far nodes on numbers ≤ v at end e. Both nodes of a pair are ≤ v or both are > v unless v lies in their block; so |F_l(v)−F_h(v)| ≤ C₄+2+(number of far nodes made in row 1, at most H(C₂g) ≤ C₃C₂)+5 ≤ A. After n′ path nodes the low front is l = ⌈n′/2⌉+F_l(l), the high front h = ⌊n′/2⌋+F_h(h). If l ≥ h, then l−h ≤ 1+A+F_l(l)−F_l(h) ≤ 1+A+(C₄+2)((l−h)/(C₀g)+2)+C₃C₂, so l−h ≤ A since g is large. The same for l < h. (This and (5.2) are proved together, step by step.)

**There is a choice.** *Row 1:* at least K/4−1 slots; spoiled are those used and those with y taken, together ≤ 2H(C₂g+2g) ≤ 2C₃(C₂+2). *Rows 2–6, first of a pair.* The room for x at one end is ≥ z/20; taking out (0.04T, 0.05T] leaves at most two intervals, and the ranges for z and z+2g differ by at most 2g at each border; so for z ≥ C₂g at least z/(40C₀g) blocks satisfy the first condition. A used slot is counted for at most 2 blocks at each end, a far node for one; together at most 3H(z) ≤ 3C₃z/g counts. So at most half of these blocks have ≥ C₄ of them, and a good block exists. *Slots for it:* the C₀g numbers z″−block at one end are met by at least 2C₀−3 whole consecutive paths (a path takes g/2 numbers at each end, and few numbers are taken); these are no zone paths, as x is outside the zones; they have at least (2C₀−3)(K/2−1) greedy slots, and by (5.1), since C₀ = 32, at least C₀K/4 at each end (61(K/2−1) in all, the two ends differ by at most 6K). Not usable are fewer than C₄+2 used ones and C₄+2 whose y is taken. So K > 16C₄ is enough. *Second of a pair:* the next jump comes at most g+1 places later, since a new path begins after g nodes; so it is some z″ ≤ z+2g, and only one more slot and one more number are spoiled. Its place is not changed by the first far node, which is far ahead.

**Items.** 1: a far node is ahead of the fronts when it is made and is ≤ 0.95T, so it is passed before the end. The last claim on places is the rule of jumps. 2: the table; no block holds more than C₄+2 far nodes of rows 2–6. 3: by (5.1) in runs of paths; numbers and paths correspond at the two ends up to the difference of the fronts, that is up to A numbers. 4: *nodes minus edges is the number of pieces:* in the corner there are 2T path nodes and F far nodes, and T_l+T_h−1 = 2T+F−1 places; path edges and slots fill 2T−(pieces)+F of them. So M = pieces−1 ≤ m+(paths in the zones) ≤ 3T/g. In g places at most 4 pieces begin and A far nodes are passed. ∎

**By program** ([`corner.py`](check_vanishing_B/corner.py), own program, small constants: blocks of 2g numbers): see §16.

### 5.3 What depends on what

Let k₁ = ⌈1.62T/g⌉. The front is at 0.55T or more at path k₀, and at most 0.81T+AT/g < 0.82T at path k₁. So **between path k₀ and path k₁ no far node is passed**; the same in R₀ (its fronts run inside (0.04T, 0.05T]).

* 𝓗₁: the open places at beginnings of pieces of the paths k₀ ≤ k < k₁. 𝓗₂: all other open places. 𝓗 = 𝓗₁ ∪ 𝓗₂.
* **(i) The numbers that the paths of R₀ take are fixed before the first rotation there.** Far nodes ≤ 0.04T are made for z ≤ 0.06T, that is before R₀; and none falls into (0.04T, 0.05T]. They form an interval at each end; the two intervals are equal up to A. *Each of these numbers carries a slot with chance exactly K/(g+1), and one rotation moves the slots of its own path only.* The same holds for R, once the rotations in R₀ are fixed.
* **(ii) 𝓗₁ depends on the rotations in R₀ only through one whole number q′,** the number of far nodes passed before path k₀, both ends together. For the first node of path k has raw place kg−1+q′ with the node before it, and the second piece of a path in R begins at kg−1+q′+(position). So **for fixed q′, 𝓗₁ is a function of the rotations in R.** q′ has at most AT/g values. (Here it matters that the zones are sets of paths, not of numbers.)
* **(iii) 𝓗₂ does not depend on the rotations in R.** Each path takes g numbers whatever its rotation; all far nodes are made before path k₀.

## 6. The cloud beyond the corner looks like coin throws

M/T is about 1/g. That is not below e₀. So the far nodes that fill 𝓗 must look random, and must be compensated from stage to stage.

### 6.1 The density

S is the set of numbers with stock slots, both ends; |S| ≥ 0.8KT/g (the zones contain 5.6% of the paths). |R₀|, |R| are the numbers taken by the zones, both ends. For a number y at one end (u-coordinate y ≥ 0) let

> ρ_e(y) = #{z ∈ 𝓗₁: z−y ∈ R₀}/|R₀| + #{z ∈ 𝓗₂: z−y ∈ R}/|R| + (1/|S|)Σ_{x ∈ S}ρ̄(x+y),  (6.1)

x = z−y always at the other end, places and numbers of 𝓗, R₀, R, S converted to the same coordinates; ρ = ½(ρ_l+ρ_h); and for a place z in stage j

> ρ̄(z) = ρ̄_j = (2/(κs_j))∫U(t/s_j)ρ(t)dt if s_j < s₁, and 0 otherwise.

As ∫U(t/s)dt = κs/2, ρ̄_j is a weighted mean of ρ over [αs_j, βs_j], that is near s_j/2. (Stages with j < 0 are included; there ρ = 0.) *This is a recursion from small to large y:* a stock slot on x has u-coordinate −i, so the place of its edge is z = y−i < y, and ρ̄(z) uses ρ only below βs_j < z. In words: ρ̄_jκs_j is the mean number of cloud numbers with label j; stage j has as many places too many, and they are given in advance to stock slots with far nodes further in.

**Lemma 6.** *(a) ρ_e(y) = 0 for y < 0.005T. (b) ρ(y) ≤ (A/g)·T/(T+y) for y ≤ s₁+2T. (c) For y < y′ ≤ s₁: |ρ(y)−ρ(y′)| ≤ (A/g)((y′−y)/(T+y)+κ+g/T); the variation of ρ over one stage is ≤ 1 (y′ ≤ s₁). (d) |ρ_l(y)−ρ_h(y)| ≤ A/T for every y. (e) Σ_jκs_jρ̄_j ≤ |S|/2.*

*Proof.* **(a)** z ∈ 𝓗₁ is ≥ 1.1T raw and R₀ below 0.05T; z ∈ 𝓗₂ is ≥ k₁g−1+q′, and R below 0.609T+g/2+q′/2+A; so y ≥ 1.01T raw, and T_l, T_h ≤ T(1+A/g). The third part needs ρ > 0 at a smaller number.

**(b)** The first two parts are ≤ A/g, as 𝓗 has at most A elements in g places and the zones have lengths ≥ T/200; they are 0 for y > T(1+A/g). By (5.1) each end has at most (½+AK/|S|)|S| ≤ (½+Ag/T)|S| stock slots. So the third part is at most (½+Ag/T) times the largest ρ̄(z), y−2T ≤ z < y. By induction along y: ρ ≤ A/g everywhere. For Y ≥ 4T let f(Y) = sup of ρ on [Y, ∞). In stage j ρ̄_j is a mean of ρ over t ≥ αs_j ≥ (½−A′ε)z. So f(Y′) ≤ (½+Ag/T)f(Y) for Y′ = 2T+Y/(½−A′ε). Starting with Y = 4T, after k steps Y ≤ A·2^k(1+Aε)^kT and f ≤ (A/g)2^(−k)(1+Ag/T)^k. Only k ≤ A·K₁log₂(1/σ) matters, and εk, gk/T are small. This is (b).

**(c)** *First two parts:* moving y by δ moves an interval over 𝓗: the count changes by at most A(δ/g+1), the denominator is ≥ T/A: change ≤ (A/g)(δ/T+g/T); and they are 0 for y > 2T. *Third part.* Suppose the claim, with constants A₁ in front of (y′−y)/(T+y) and E in place of A(κ+g/T), below 0.6y′. For places z < z′ in stages j ≤ j′ compare the two means of ρ point by point, at s_jt and s_{j′}t, t ∈ [α, β], β < 0.6. As s_{j′}−s_j ≤ (z′−z)+κs_j and s_j ≥ z/(1+κ),

> |ρ̄(z)−ρ̄(z′)| ≤ (1/g)(A₁(s_{j′}−s_j)t/(T+s_jt)+E) ≤ (1/g)(A₁((1+κ)(z′−z)/(T+z)+κ)+E).

*(The two stages are compared directly, not by way of the stages between; so E occurs once.)* Average over x ∈ S at the other end, z = y−i, z′ = y′−i, i ≤ 1.1T: with φ(y) = max(T+y)/(T+z) this gives new constants A₁′ ≤ A+(½+Ag/T)(1+κ)φA₁, E′ ≤ Ag/T+(½+Ag/T)(E+κA₁). Always φ ≤ 2.2, and φ ≤ 1.1 for y ≥ 20T. (If y < 20T and y′ ≥ 40T, the claim follows from ρ ≤ A/g alone.) Going from y to 0.6y′ at most A times leads from 40T below 0.005T, where ρ = 0; so A₁ ≤ A up to 40T; from there on A₁′ ≤ A+0.6A₁, so A₁ ≤ A always. Then E′ ≤ A(κ+g/T)+0.6E, so E ≤ A(κ+g/T). *(If z < 0.005T, then ρ̄(z) = 0, and one starts the comparison there.)* *Variation:* the first two parts have variation ≤ A/g on [0, 2T]; ρ̄ is a step function with ≤ A/κ steps per doubling, each ≤ (A/g)(κ+g/T); so its variation over any window that matters (length T from 0.008T on, or one stage and 2T more) is ≤ A/g+A/(κT) ≤ A/g; the third part is a mean of shifts of ρ̄.

**(d)** Compare the low y and the high y with the same u. *First two parts:* 𝓗 is the same; R₀ and R are intervals at each end, equal up to A (Lemma 5, 3), and T_l−T_h is at most A. So the two counts differ by the number of elements of 𝓗 in O(1) intervals of length A: ≤ A, divided by |R₀| ≥ T/A. *Third part:* the low y sums ρ̄(y−i) over the depths i of the high stock slots, the high y over those of the low ones. For every i the numbers of low and high stock slots of depth ≤ i differ by at most AK: **by Lemma 5, item 3**. By partial summation the two sums differ by at most AK·(sup+variation of ρ̄ on [y−2T, y]) ≤ AK·A/g. Divide by |S| ≥ 0.4KT/g: ≤ A/T.

**(e)** By (b) Σ_jκs_jρ̄_j ≤ (A/g)ΣκTs_j/(T+s_j) ≤ (AT/g)(ln(s₁/T)+A) ≤ (AT/g)(K₁ln(1/σ)+A). As |S| ≥ 0.4KT/g and K ≥ C₈ln(1/σ), this is ≤ |S|/2 once C₈ ≥ A·K₁. **Here the logarithm in K is needed.** ∎

*Why (d) needs the rule of pairs.* If the two fronts differ by D(i) at depth i, the two third parts differ by about D·(slope of ρ̄) = D·A/(gT). With D of order T/g this is of order 1/g², and T does not help.

*What we need later.* By (c) ρ changes by at most (A/g)(κ+g/T)·A ≤ ε/4 over a stage, so **ψ(t) = (1−ρ(t))/(1−ρ̄_j) is as in Lemma 2.** By (d) in a stage at s the two ends lose equally many numbers up to As/T ≤ e₀⁴s. And ρ, ρ̄ ≤ A/g ≤ 1/(100Δ).

### 6.2 The matching

**Lemma 7.** *Throw independent coins: each number y (each end, y ≤ s₁+2T) with chance ρ_e(y) into 𝒴; each place z of a stage with s_j < s₁ with chance ρ̄(z) into 𝒵. With probability → 1 as σ₀ → 0 (rotations and coins together) the slots of R₀ and R and the stock slots contain different ones that can be given to all but T^(1−b) of the places 𝓗 ∪ 𝒵 so that the far nodes use different numbers of 𝒴, all of 𝒴 but T^(1−b) of them; b = 1/2000. At least KT/(10g) stock slots of depth ≥ s₀² remain unused at each end, and at least KT/(1000g) of them have raw number < 0.04T.*

*Proof.* Triples (z, x, y), z = x+y, x and y at opposite ends, y ∈ 𝒴; x a slot in R₀ for z ∈ 𝓗₁, in R for z ∈ 𝓗₂, in S for z ∈ 𝒵. Weight w = 1/(q(x)ρ_e(y)), where q(x) = K|R₀|/(g+1), K|R|/(g+1) or |S| by the kind of x. *Triples with ρ_e(y) < T^(−1/4) are left out.* All w ≤ T^(−1/2).

*Number of slots.* R₀ has |R₀|/g paths, each with K slots less the dropped node if it is a slot node: K|R₀|/(g+1) in the mean, and up to a factor 1±T^(−1/5) always. Same for R.

*At y ∈ 𝒴:* the sum is [Σ_{z∈𝓗₁}1[z−y carries a slot of R₀]/q+(the same with 𝓗₂, R)+Σ_{x∈S}1[x+y ∈ 𝒵]/|S|]/ρ_e(y).
* *First part.* **Fix a value of q′ and the rotations in R. Then 𝓗₁ is a fixed set,** by 5.3(ii), and only the rotations in R₀ are random. By 5.3(i) the mean is #{z ∈ 𝓗₁: z−y ∈ R₀}·(K/(g+1))/q: the first part of ρ_e. One rotation changes the sum by at most K/q (each slot of its path meets one z). There are ≤ T/g rotations and q ≥ KT/(100g). So by McDiarmid the sum is right up to T^(−2/5), but for a chance exp(−T^(1/50)) (g ≤ T^(1/10)). Add over all raw numbers y and *all* AT/g values q′ (T_l, T_h, which also see the rotations, do not enter the first two parts in raw coordinates): so with probability near 1 it is right for the q′ that really occurs.
* *Second part.* Fix the rotations in R₀. Then 𝓗₂ is fixed by 5.3(iii), and so are the numbers of R; only the rotations in R are random. The same estimate.
* *Third part.* Given all rotations, the coins of 𝒵 are independent; the mean is the third part of ρ_e; terms 1/|S|.

So the sum is 1±T^(−1/10), as ρ_e(y) ≥ T^(−1/4).
*At z ∈ 𝓗 ∪ 𝒵:* Σ_x1[z−x ∈ 𝒴]/(qρ_e(z−x)). Given the rotations, the coins of 𝒴 are independent of 𝓗, of 𝒵 and of the slots. The mean is ≤ (number of slots)/q, that is 1±T^(−1/5) if nothing is left out. Terms ≤ T^(1/4)/q; so right up to T^(−1/10).
*At a slot x:* the mean is ≤ |𝓗₁|/q ≤ (3T/g)·(100g/(KT)) ≤ ½ in R₀, the same in R, and ≤ Σκs_jρ̄_j/|S| ≤ ½ in S by (e). Terms ≤ T^(1/4)/q; for S at most 4s₁ coins, each in one term, so the deviation is ≤ (4s₁)^(1/2)T^(1/4)ln T·g/(0.4KT) ≤ T^(−1/4+1/10)σ^(−K₁)·A ln T ≤ T^(−1/10), as K₀ was chosen after K₁.
*Left out:* by the sum at y the mean total weight is ≤ Σ_{y: ρ_e(y)<T^(−1/4)}2ρ_e(y) ≤ 8s₁T^(−1/4) ≤ T^(4/5).

*Matching.* Two elements determine the third. Keep each triple with probability T^(1/2)w ≤ 1. By Chernoff all degrees are T^(1/2)(their sum±T^(−1/10)), so at most D = T^(1/2)(1+2T^(−1/10)). Use Theorem EGJ with the weight functions 1 and 1+1[x ∈ S′], for the set S′ of stock slots at one end, and for that of those with raw number < 0.04T; |𝓗| ≥ T/(2g), so ω(E) ≥ T^(1/2+0.99) is large enough. The number of kept triples is T^(1/2)(|𝓗 ∪ 𝒵|±T^(1−1/12)), since |𝓗 ∪ 𝒵| ≤ |S| ≤ 2T. So all but T^(1−b) of 𝓗 ∪ 𝒵 are matched. |𝒴| and |𝓗 ∪ 𝒵| have the same mean (sum (6.1) over all y at both ends: each z ∈ 𝓗 counts once; for ρ̄, each x ∈ S meets each z once) and agree up to T^(1−1/12); so the same holds for 𝒴. By the difference of the two weights a set S′ loses at most |S′|/2+T^(1−b) slots, and T^(1−b) is far below T/g since g ≤ T^(10^(−4)). At each end there are ≥ 0.4KT/g stock slots, of which at most AKs₀² ≤ AKT^(2/3) have depth < s₀²; and ≥ KT/(100g) have raw number < 0.04T. ∎

## 7. The start and the order of the tree

### 7.1 Finishing the start

* **(α) Open places of 𝓗 left over,** at most T^(1−b): one after the other, take an unused stock slot with raw number x < 0.04T and give its far node the number z−x. As z ≥ 1.1T raw, z−x ≥ 1.05T is beyond the corner. Unusable are the slots used here before and those with z−x ∈ 𝒴 or taken; at most a share A/g+T^(−b/2) of them. *(S is fixed before the coins; for each place z the number of x ∈ S with z−x ∈ 𝒴 is at most (A/g)|S|+|S|^(2/3) by Chernoff, far below KT/(1000g) as g ≥ K_\*. This counts all of S, used or not. (β) and point 5 of the state for j = 0 use the same count.)* (𝒴-numbers are avoided.) Places of 𝒵 and numbers of 𝒴 left over by Lemma 7 are simply not used in advance.
* **(β) The places z = −1, 0, …, s₀−1** (u-coordinates; −1 is the place after the corner): take an unused stock slot of depth i ≥ s₀² with z+i free and not in 𝒴 at the other end, and put its far node on z+i.
* **(γ) The early numbers** (label < 0, §8; O(s₀) of them, all ≤ s₀): for each one, u, take an edge of F₀ with both ends more than 4 steps from all nodes used so far and from q; one end goes on u, the other on a number g′ ∈ [s₀², 3s₀²] at the opposite end with g′ and the place u+g′ free. Each earlier step spoils O(1) values g′. (3s₀² < 0.005T: no element of 𝒴, 𝒵 is there.)

**B** is the set of nodes placed. |B| ≤ C. All edges between nodes of B have lengths, all different: path edges and slots by their places; there are no others (§4; the edges of (γ) are far apart). All places below s₀ and all early numbers are used.

> **(7.1)** *Beyond s₀ the start uses: all of 𝒴 ∪ 𝒵 but at most T^(1−b) elements, those on scales ≥ 0.005T; at most T^(1−b) further elements on scales ≥ 0.03T; and O(s₀) elements ≥ s₀²−1.*

### 7.2 An order with few open edges

**Lemma 8 (order).** *Let F be a forest with n_F nodes, degrees ≤ Δ, at most m₀ components, some of its nodes marked, and t₀ ≥ A, m₀ ≤ √n_F. Its nodes can be ordered and cut into connected parcels so that for every s: the first s nodes have at most A(√s+m₀+t₀) edges to the later ones, and meet at most A(√s+m₀+t₀) parcels, each of at most A√s nodes; and the number of marked nodes among them is (share in F)·s, up to A(s/√t₀+√s+t₀).*

*Proof.* Let S₀ be all nodes. Given S_k with n_k > t₀ nodes, cut each component of F[S_k] into connected pieces of at most Δ√n_k nodes, all but one per component with at least √n_k nodes (cut off a deepest node whose remaining subtree is that large). If q_k is the number of components, there are p_k ≤ √n_k+q_k pieces. Give a piece the vector (nodes, marked nodes, edges to nodes outside S_k, 1). Divide the coordinates by their largest possible values Δ√n_k, Δ√n_k, Δ²√n_k, 1 and subtract the mean. By Steinitz the pieces can be ordered so that each beginning has in each coordinate its fair share up to a constant number of these units. S_{k+1} consists of the first ⌊n_k/2⌋ nodes; this cuts at most one piece, which adds at most Δ√n_k components and Δ²√n_k edges. S_{k+1} is then ordered anew inside itself. The last S_k with at most t₀ nodes is taken in any order, each node a parcel. The parcels are the pieces of level k outside S_{k+1} (of a cut piece, its components).

*Components:* q_{k+1} ≤ (½+A/√n_k)p_k+A√n_k. As ½ < 1/√2 and Π(1+A/√n_k) is bounded, q_k, p_k ≤ A(√n_k+m₀2^(−k)). *Edges out of S_k:* those between pieces form a forest on the pieces, so b_{k+1} ≤ (½+A/√n_k)b_k+p_k+A√n_k, b₀ = 0, hence b_k ≤ A(√n_k+m₀(k+1)2^(−k)). For n_{k+1} < s ≤ n_k the first s nodes have at most b_k+p_k+A√n_k ≤ A(√s+m₀) edges out (for s ≤ t₀: at most Δt₀ more), and meet at most Σ_{i≥k}(p_i+A√n_i)+t₀ ≤ A(√s+m₀)+t₀ parcels. *Marked nodes:* the share in S_{k+1} differs from that in S_k by A/√n_k; these add up to A/√t₀; inside a level the error is A√n_k. ∎

### 7.3 The order of the rest

S′ is the union of the smallest subtrees of the components of F₀ that contain the nodes of B there, Z′ the nodes outside B with three or more neighbours in S′ (|Z′| ≤ |B|, since the ends of S′ are in B), and W the set B ∪ Z′ with all neighbours in F₀. |W| ≤ A|B|. (A node dropped in a zone is a neighbour of B, so in W.)

**A component X₀ of F₀−W has at most two edges to W.** *Proof.* If X₀ misses S′, it hangs at the connected set S′ ∪ W (in its component of F₀) by at most one edge. If it meets S′, then X₀ ∩ S′ is connected and each of its nodes has exactly two neighbours in S′; so it is a stretch of a path, with two edges in S′ to nodes outside X₀. A further edge from X₀ to a node of W, or one to a node outside S′, would close a cycle. ∎

F₀−W has at most Δ|W|+Δ² components. Those in which leaves of the whole tree have a share below σ/2 contain together at most σn/2 leaves; W has only C nodes. So one of the others, X₀, has at least σn/(A|W|) nodes. Order X₀ by Lemma 8 (m₀ = 1, t₀ = ⌊√s₀⌋), and let **X₁** be its first T₁ nodes. Order the rest F₀−B−X₁ by Lemma 8 with t₀ = ⌊√T₁⌋; it has at most A√T₁ components, and its leaf share is ≥ σ(1−o(1)), as B and X₁ have ≤ C nodes. **The order is: X₁, then the rest.** The error of the leaf share is ≤ A/s₀^(1/4), far below σ. For every s ≥ s₀:

> **(O)** the first s nodes have at most A√s edges to later nodes of the order; they meet at most A√s parcels, each of at most A√s nodes; windows of ≥ νs nodes, and what comes after a beginning of ≤ n/100 nodes, have a leaf share ≥ σ/3. Nodes with a neighbour in B lie in W, so they come only at s ≥ T₁, and there are at most s^(1/4) of them; then |B|, |W|, 2s₁ and the size of every number used by the start are ≤ s^(1/4).

Inside a parcel the nodes are taken in an order in which each beginning is connected.

**Sides.** Each parcel throws a fair coin that says which of its two colours is at the low end. In each beginning of s nodes the numbers of low and high nodes, and of leaves with low and with high neighbours among those that can wait (11.1), agree up to s^(4/5): the sum of the squares of the parcels' sizes is at most As^(3/2), so this fails with probability at most exp(−s^(1/20)). Fix a typical outcome.

## 8. The coins, and "typical"

*Labels.* Each number u ≥ 1 at each end gets label j ∈ ℤ with probability U(u/s_j), independently (beyond the middle this is not needed; there the label is "≥ last"). u = 0 gets the label −1. Numbers with label < 0 are **early**: 0 ≤ u ≤ s₀, s₀+O(s₀^(2/3)) at both ends together.

*Reserve and loose sets.* j the last stage, s = s_j;

> N\* = [q₀, N₁−q₀], q₀ = ⌈0.6s⌉, n\* = |N\*|, H₀ = ⌊(n\*−1)/2⌋, g_R(x) = number of y ≠ x in N\* with |x−y| ≤ H₀, G_R(ℓ) = 2(n\*−ℓ).

So n\*/3 ≤ g_R ≤ n\*, n\* ≤ G_R ≤ 2n\* for ℓ ≤ H₀. Independently:
* x ∈ N\* is in **Y_R** with probability τg_R(x)/n\*; a length ℓ ≤ H₀ is in **D_R** with probability τG_R(ℓ)/n\*. Both means are (τ/n\*)·(number of ordered pairs at distance ≤ H₀);
* a number with label ≥ j, not in Y_R, is in **Y₁** with probability τ₁; a length ℓ ≤ 0.9n\*, not in D_R, is in **D₁** with one fixed probability τ₁′ ≤ 2τ₁ that gives D₁ the mean of Y₁. *No length above 0.9n\* is in D_R or D₁.*

All numbers of N\* have label ≥ j. Earlier stages ignore these sets; what they use of them is lost for the last stage. The densities: a number with label ≥ j is in neither set with probability X(x), a length with probability d(ℓ):

> **X(x) = (1−τg_R(x)/n\*)(1−τ₁)** on N\*, 1−τ₁ outside; **d(ℓ) = (1−τG_R(ℓ)/n\*·1[ℓ ≤ H₀])(1−τ₁′1[ℓ ≤ 0.9n\*])**.

∫f(1−X) = ∫(1−d) by the equal means.

*Typical sets.* **Ordinary stage:** the numbers with label j not in 𝒴, and the places due not in 𝒵. For stages with s_j ≥ s₁ put ρ = ρ̄ = 0 here, and do not take 𝒴 out. **Last stage:** the numbers with label ≥ j outside Y_R ∪ Y₁, the lengths ≤ N₁−s outside D_R ∪ D₁.

**Typical.** Consider sums over one parameter x in an interval of length ≤ 4s, with a weight from a given list of at most s^A functions of size ≤ 1, **fixed before these coins** and of variation ≤ C, the parameters running over all whole numbers or those of one parity, of a product of at most 90+2Δ conditions "the number (or place, or length) ±x+d_i has a given label, or a label ≥ j, or is, or is not, in 𝒴, 𝒵, Y_R, Y₁, D_R, D₁"; and in the last stage the same with two parameters and conditions on ±x±x′ (halved)+d_i. For all integer shifts d_i of size at most s^A (in the last stage at most 2n) the sum is within s^(2/3) (two parameters: s^(5/3)) of its mean, for all stages. One coin changes a sum by O(1) (or O(s)), so by McDiarmid this fails at scale s with probability at most exp(−s^(1/4)). The sum over all scales ≥ s₀ is small. (The densities ρ_e, ρ̄ are fixed once the rotations are; sums become integrals up to the variation, C.) *So fix an outcome that is typical and good for Lemma 7.* In particular, since all densities ρ are ≤ ½ and U ≥ 1/A on core numbers:

> **(T)** for each interval J ⊂ I°s of length ≥ ωs/64, all d, d′ with J+d, J+d′ ⊂ I°s and all x₁, x₂ with the places in question due, at least νs numbers y ∈ J have y, y+d, y+d′ in the typical set of numbers and x₁+y, x₂+y in that of places. *(ν = ω/A.)*

## 9. The exact law of a stage

### 9.1 The modes

**Lemma 9.** *(Ordinary stage.) Let N_l, N_h be the core numbers of the typical set at the two ends, Z° its places. For F on N_l, G on N_h, g on Z° let 𝓠 = (1/s)Σ(F(x)+G(y)+g(x+y))² over the pairs of R with all three present. Then there are a₀, b₁, b₂ with F ≈ a₀x+b₁, G ≈ a₀y+b₂, g ≈ −a₀z−b₁−b₂, the sum of all squared differences being ≤ C𝓠. For leaf edges, with functions for parents and for leaves at each end and one g, the same holds with one slope and four constants, one relation between them:* **4 modes; for inner edges 3.**
*(Last stage.) For the core of 3.3 and the typical sets there: for inner edges, 𝓠 of F(x)+F(y)+g(|x−y|), F ≈ b, g ≈ −2b:* **1 mode.** *For leaf edges, F(parent)+G(leaf)+g(length): three constants with sum 0:* **2 modes.** *The same is true with all numbers and places present, and with integrals for sums.*

*Proof.* Write s(x, y) for the sum at a pair and Σ₀ = Σs(x, y)² = s𝓠. *One square.* Let 𝖠, 𝖡 be intervals of length w₀ = ωs/2 with 𝖠×𝖡 ⊂ R. For x, x+δ ∈ 𝖠 present and |δ| ≤ w₀/2 put h_δ(x) = F(x+δ)−F(x). As (x+δ)+(y−δ) = x+y, for y, y−δ ∈ 𝖡 present, with the places x+y, x′+y present,

> h_δ(x)−h_δ(x′) = s(x+δ, y−δ)−s(x, y)−s(x′+δ, y−δ)+s(x′, y).

By (T) there are ≥ νs such y. Square, average over y, add over x, x′, δ: each s(·,·)² occurs at most Cs² times, with weight 1/(νs); so Σ_δΣ_{x,x′}(h_δ(x)−h_δ(x′))² ≤ CsΣ₀. With G₀(δ) the mean of h_δ (over ≥ νs values x)

> Σ_δΣ_x(h_δ(x)−G₀(δ))² ≤ CΣ₀.  (9.1)

*G₀ is nearly linear.* For δ, δ′ ≥ 0, δ+δ′ ≤ w₀/2, average h_δ(x)+h_{δ′}(x+δ) = h_{δ+δ′}(x) over the ≥ νs numbers x with x, x+δ, x+δ+δ′ present: Σ_{δ,δ′}(G₀(δ)+G₀(δ′)−G₀(δ+δ′))² ≤ CΣ₀. So some H between w₀/8 and w₀/4 has Σ_{δ≤H}(G₀(δ+H)−G₀(δ)−G₀(H))² ≤ CΣ₀/s. Let ḡ(δ) = (1/H)Σ_{1≤h≤H}(G₀(δ+h)−G₀(h)). Then Σ_{δ≤H}(ḡ(δ)−G₀(δ))² ≤ CΣ₀/s, ḡ(0) = 0, and ḡ(δ+1)−ḡ(δ) = (1/H)(G₀(δ+1+H)−G₀(δ+1)) = (1/H)(G₀(H)+r_δ), Σr_δ² ≤ CΣ₀/s. So with a₀ = G₀(H)/H: |ḡ(δ)−a₀δ|² ≤ CΣ₀/s², and Σ_{δ≤H}(G₀(δ)−a₀δ)² ≤ CΣ₀/s.
With (9.1): Σ_{x, δ≤H}(F(x+δ)−F(x)−a₀δ)² ≤ CΣ₀. So on an interval of length H/2 the function F−a₀x is constant up to a total squared error CΣ₀/s = C𝓠. Boundedly many such intervals, overlapping in ≥ νs present numbers, cover 𝖠. The same for G on 𝖡, with a slope a₀′; and h_δ(x)+G(y−δ)−G(y) = s(x+δ, y−δ)−s(x, y) gives (a₀−a₀′)² ≤ CΣ₀/s⁴, so a₀′ may be replaced by a₀.
*All of R.* Every point of R lies in such a square, and A squares (their side is ω/2 = ε/40, R has width of order ε), each overlapping the next in a square of side w₀/2, cover R; the same for the block core of 3.3. So the constants agree. Each present place has ≥ νs pairs, and g is the mean of s−F−G over them.
*Leaf edges:* parent low and parent high give two such systems with the same g; so the slopes agree, and the sums of the two constants agree.

*Last stage.* With low coordinate x and high coordinate N₁−y the same squares are used, chained up to lengths near 1. Their number is ≤ A/ε²; along a chain of k squares squared errors are multiplied by at most Ck²; so the constant is still a power. In real numbers, inner edges, x < y: F ≈ a₀x+b₁ on numbers used as lower ends, F ≈ −a₀y+b₂ as upper ends, g ≈ a₀ℓ−b₁−b₂ up to shifts by N₁. In the interval of length w/2 around N₁/2 numbers are both. So a₀ ≈ −a₀ there, a₀ ≈ 0, b₁ ≈ b₂. For leaf edges with parent below: F ≈ a₀x+b₁, G ≈ −a₀y+b₂, g ≈ a₀ℓ−b₁−b₂; with parent above: F ≈ a₀′x+b₃, G ≈ −a₀′y+b₄, g ≈ −a₀′ℓ−b₃−b₄. The lengths are the same, so a₀′ ≈ −a₀ and b₁+b₂ ≈ b₃+b₄; and near N₁/2 numbers are parents in both ways, so a₀ ≈ a₀′: a₀ ≈ 0, b₁ ≈ b₃, b₂ ≈ b₄. ∎

**Stability.** *Lemma 9 stays true, with 2C and the modes restricted, for f orthogonal to the modes, if up to e₀s elements are taken away and up to e₀s core numbers and places due are added.*
*Proof.* *Adding.* An added number or place v has ≥ νs pairs with two typical elements (typicality holds for all shifts). Let k be the mode near f on the old elements. For such a pair {v, y, z}: (f_v−k_v)² ≤ 3s(e)²+3(f_y−k_y)²+3(f_z−k_z)². Average over the pairs and add over v; each y or z is met by at most e₀s added v, so the sum is at most C𝓠. *Taking away.* Let f on what is left be orthogonal to the restricted modes. Extend it by 0 to the lost elements; it is orthogonal to the full modes, so ‖f‖² ≤ C𝓠_full(f). An element is in at most Ae₀s pairs with a lost one, so 𝓠_full(f) ≤ 𝓠(f)+Ae₀‖f‖². As e₀ is chosen after C, done. ∎

### 9.2 The law

*Notation for both kinds of stages.* The **class** of a number is its end in an ordinary stage; in the last stage there is one class. m(x) is the number of inner nodes in the class of x. ℓ(x, y) is the place or length of the pair. X is the set of free numbers due, Z that of free places or lengths due. *Ideal values:* the means of the typical sets, in an ordinary stage inner nodes ½(1−λ)(1−ρ̄_j)κs in each class, waiting leaves ½λ(1−ρ̄_j)κs to each class; in the last stage inner nodes and inner edges (1−λ)(N₁−s) each.

**Lemma 10 (exact law).** *Let X, Z differ from the typical sets in at most Θ₀ elements, those added being places due or numbers with a positive density U (or f); let the numbers below differ from their ideal values by at most Θ₀; Θ := Θ₀/s+s^(−1/4) ≤ e₀.*
*(Ordinary.) m_l, m_h, M, n_l, n_h are whole numbers with* |X_l| = m_l+n_l, |X_h| = m_h+n_h, |Z| = M+n_l+n_h. *(n_l: leaves that go to the low end.) Put ϱ(x) = M/m(x), v(x) = (n_h/m_l)c(x) for low x, (n_l/m_h)c(x) for high x.*
*(Last.)* |X| = m+n_L, |Z| = M+n_L; *p₀ is a function on X that differs from a function p as in Lemma 3(b) by ≤ Θ. Put ϱ = 2M/m, v(x) = ((n_L+Σp₀)/m)c(x)−p₀(x).*
*Then there are c on X, i on Z, J_I symmetric and J_L ≥ 0 with*

> **(L)** Σ_{class}c = m(class); Σ_yJ_I(x, y) = ϱ(x)c(x); Σ_yJ_L(x→y) = v(x); Σ_xJ_L(x→y) = 1−c(y); at each place in Z inner edges i, leaf edges 1−i;

*μ ≤ c, i ≤ 1−μ; v ≥ μ; all J ≤ C/s; J_I, J_L ≥ μ/s where the ideal kernels are ≥ μ. All of c, i, sJ differ by at most CΘ from the **ideal** ones: with c, i, K of Lemma 2 or 3(b)*

> *ordinary:* c/(ψU), i, K(x/s, y/s)/(sψU(x)ψU(y)(1−ρ̄_j)²); *last:* c/(fX), i/d, K/(s·fX(x)fX(y)d(ℓ)).

*Proof.* *The ideal ones have the right sums up to CΘ.* Ordinary: the number y is present with probability U(y)(1−ρ(y)) = (1−ρ̄_j)ψU(y), up to A/T from Lemma 6(d), and the place x+y with probability 1−ρ̄_j, independently. So the sum over y has the mean ∫K dy/(ψU(x)), as wanted. At a present place z a pair has both numbers present with probability (1−ρ̄_j)²ψU(x)ψU(y), so the sum over its pairs has the mean of K along the line: i(z), or 1−i(z). Last: the same with f(y)X(y) and d(ℓ). By typicality the sums are within Cs^(−1/3) of the means. The error A/T is counted in Θ₀.
*Counts.* Add constants O(CΘ) to c in each class and to i, so that Σc and Σi = M are right. Then by the assumed equations Σv = Σ(1−c) = Σ(1−i) for each kind of leaf edges, and Σϱc = M at each end (last stage: 2M).
*The slope (ordinary stage only).* Wanted are also Σϱc·t = Σi·z and Σv·t+Σ(1−c)·t = Σ(1−i)·z, sums over both ends. Both are right up to CΘs². Add τ₁(t−mean) to c at each end: the sum of the two left sides changes by τ₁Σ(ϱ+v/c−1)(t−mean)², where ϱ ≈ 2 and v/c ≈ r, so the bracket is ≈ 1+r > 0; the sum of the right sides, Σ_Zz, does not change. So some τ₁ = O(CΘ/s) makes the sum of the equations right; then τ₂(z−mean) added to i makes the first right. The counts are not touched.
*Outside the core.* A number outside the core gets what it lacks, CΘ of either sign, evenly on its ≥ νs pairs with core partners and kernels ≥ μ.
*Solving.* What is still wrong is b, |b| ≤ CΘ, on core numbers and places, orthogonal to all modes: in the ordinary stage as in 3.2(e), in the last stage because only counts are modes. The operator (𝓛f)(v) = (1/s)Σ_{e∋v}s(e) on the core pairs is symmetric, ⟨f, 𝓛f⟩ = 𝓠(f), and by 9.1 (Stability) ‖f‖₂² ≤ C𝓠(f) for f orthogonal to the modes. So there is f with 𝓛f = b and ‖f‖₂ ≤ C‖b‖₂ ≤ C√s·max|b|. *Single values:* (deg v/s)f_v = b_v−(1/s)Σ(the two other values), the last sum is at most (C/√s)‖f‖₂, and deg v ≥ νs. So |f| ≤ CΘ. Add s(e)/s to J on the core. As Θ ≤ e₀ and e₀ is small against μ, all bounds hold. ∎

**This is why errors do not pile up:** the law of a stage needs the incoming error only to be below e₀; it takes it up completely.

## 10. Placing the pieces

Used in every stage. The idea is that of Adamaszek, Allen, Grosu and Hladký.

### 10.1 What is given, and the draw

s, X, Z, and the law of Lemma 10. *End nodes* have numbers already. The **pieces** are trees with at most L_s = s^(1/2−γ) nodes, together the m inner nodes and M edges of the law, at most s^(1/2+1.2γ) pieces. The top node of a piece has at most one end node as neighbour, on a number g; at most one node of the piece has another end node as neighbour, below it, on g′ (it may be the top). There are no other edges between pieces and placed nodes. In an ordinary stage neighbours have opposite ends. *(In this section g, g′ are such numbers.)* For an end node on g let

> χ_g(y) = 1 if the place g+y is free, otherwise 0 (ordinary stage; such places are not due); **χ_g(y) = ι(|y−g|)/d(|y−g|)** (last stage).

The pieces are placed in a fixed order. μ_cl(x) is the share of the inner nodes in the class of x placed so far, μ_E that of the M edges.

> 𝖠(x) = 1−μ_cl(x)c(x), 𝖡(ℓ) = 1−μ_Ei(ℓ), ι = 1/𝖠 or 1/𝖡 for an element of X or Z not used yet, ι = 0 once it is used (or not in X, Z).

As c, i ≤ 1−μ, 1 ≤ ι ≤ C for free elements.

*Free draw of a piece:* the top is on y with probability ∝ c(y)ι(y)[χ_g(y)]; a child of a node on x is on y with probability ∝ J_I(x, y)ι(y)ι(ℓ(x, y)); a node next to g′ gets the further factor χ_{g′}(y). **The piece is placed by the free draw conditioned on 𝒢: no number and no length is used twice in it.**

### 10.2 The tests

**Core tests** (sums over free y in a class; equal to 1 at the start, by (L)):

> Σ_y c(y)ι(y)/m = 1 for each class; F_x := Σ_yJ_I(x, y)ι(y)ι(ℓ(x, y))/(ϱ(x)c(x)) = 1 for x ∈ X; H_ℓ := Σ_{pairs with ℓ}J_I(x, y)ι(x)ι(y)/i(ℓ) = 1 for ℓ ∈ Z.

**Side tests.** Sums over one parameter with terms ≤ P/s, or two with terms ≤ P/s², of products of at most 90 factors: bounded given functions, ι, χ, and V (below). A given element occurs in O(1) terms, or O(s). A term is left out if an element occurs twice in it, or if it has V(x) and ι(x) at the same number. (In the last stage a normaliser with χ_g can contain O(1) terms in which one length occurs twice; leaving them out changes it by C/s, which goes into ω below.) There are s^(O(1)) of them. *We require that at the start each lies between ν and C, and P ≤ s^(c₃/4)* (last stage: c₅ for c₃). The aim for a side test is its own value at the start. Always among them are:
* (g) in an ordinary stage: the normalisers with χ: Σcιχ_g/m, Σcιχ_gχ_{g′}/m, Σ_yJ_I(x, y)ι(y)ι(ℓ)χ_{g′}(y)/(ϱc(x));
* in an ordinary stage, with values at the start between **absolute** constants:
 (D1) Σ_{y core}J_I(x, y)ι(y)ι(ℓ)/(ϱc(x)), x ∈ X;
 (D2) for core x, x′ ∈ X of one class, |x−x′| ≤ ωs: Σ_{y core}J_I(x, y)J_I(x′, y)ι(y)ι(ℓ(x, y))ι(ℓ(x′, y))·m/(ϱ²c(x)c(x′)c(y)), at least 1/A;
 (D3) Σ_{x∈J}cι/m for a fixed division of the core numbers of each class into intervals J of length between ωs/8 and ωs/4;
* (S1), for all x ∈ X, y ∈ X, ℓ ∈ Z, with w̄(x) = (waiting leaves with parent in the class of x)·c(x)/m(x):

> slot x: Σ_y J_L(x→y)/v(x)·ι(y)ι(ℓ); number y: Σ_x J_L(x→y)/((1−c(y))w̄(x))·V(x)ι(ℓ); length ℓ: Σ J_L(x→y)/((1−i(ℓ))w̄(x))·V(x)ι(y).

**V(x)** = (waiting leaves at the inner node on x, if there is one)+ρ_wc(x)ι(x)/m(x), ρ_w the number of waiting leaves with parent in this class in pieces not yet placed. At the start V = w̄, so by (L) the tests (S1) are exactly 1.

*The values of (D1)–(D3) at the start.* (D1): for x outside the core all partners of the ideal kernel are core numbers, and Lemma 10 adds only such: value 1. For core x restrict to R: J_I ≥ 1/(Aεs), there are ≥ εs/A present core partners y with x+y present, and ϱc(x) ≤ 3. So ≥ 1/A. (D3): c ≥ 1/A on core numbers, there are ≥ εs/A of them in J, and m ≤ Aεs. (D2): on R J_I ≥ 1/(Aεs), since U ≤ 1 and 1−ρ̄ ≤ 1; x, x′ have ≥ εs/A common present core partners y with both places present (typicality; U ≥ 1/A on core numbers); m ≥ εs/A; c ≤ 1, ϱ ≤ 3. So ≥ (1/(Aεs))²·(εs/A)·(εs/A) = 1/A. **No λ and no ε is left.** The elements by which X, Z differ from the typical sets are ≤ e₀s, far below εs/A.

### 10.3 The walk forgets where it began (ordinary stages)

A time is **good** if all core tests are within s^(−2c₃) of 1 and all side tests within s^(−c₃) of their aims. Everything here is at a good time, for one piece. All normalisers are then ≥ ν/2, so **each node, given those before it, is on a given number with probability ≤ C/s.** (∗)

Let 𝖶(x, y) = J_I(x, y)ι(x)ι(y)ι(ℓ(x, y)), symmetric, and π\*(x) ∝ Σ_y𝖶(x, y) = ϱc(x)ι(x)F_x on each class. With e the largest error of a core test, π\* = π(1±3e), **π(x) = c(x)ι(x)/m(x)**. If a node has law fπ\* and its child is drawn without χ, the child has law f̄π\*, where f̄(y) is the average of f with weights 𝖶(·, y).

**Lemma 11.** *There is an absolute c₂ > 0 such that every node at least D_s = ⌈γ ln s/(2 ln Δ)⌉ steps below the last node with a factor χ on its path from the top (or in a piece with no such node, every node) has the law π(1±A(e+s^(−2c₂))).*

*Proof.* A top without χ has law ∝ cι, and averaging does not enlarge |f−1|. Otherwise f ≤ C after the node with χ, by (∗) and π\* ≥ ν/s on free numbers. Follow averages backwards: f after k steps, at x″, is an average of f with weights Q_k(x″, ·), the k-step chances of the walk with steps 𝖶(x, y)/Σ𝖶(x, ·) = J_I(x, y)ι(y)ι(ℓ)/(ϱc(x)F_x). *One step* leads into the core with chance ≥ 1/A from every free number, by (D1). *Two steps* lead from a free core x to a free core x′ of its class with |x−x′| ≤ ωs with chance

> Σ_yJ_I(x, y)ι(y)ι(ℓ(x, y))/(ϱc(x)F_x)·J_I(y, x′)ι(x′)ι(ℓ(x′, y))/(ϱc(y)F_y) ≥ (½)·(D2)·c(x′)ι(x′)/m ≥ π(x′)/A.

*(The bound carries ι(x′) and 1/m; with 1/s instead it would lose a power of σ.)* By (D3) each interval J has π(J) ≥ 1/A; the core numbers of a class are an interval of at most A intervals J. So there is an absolute k₁ such that from every start of a given class, after k₁ steps, each free core x′ of a fixed class is reached with chance ≥ π(x′)/A: one step into the core, then as many double steps as needed from J to J, with one more single step into the core (D1) if the class asks for it. As π(core) ≥ 1/A, any two of the averages after k₁ steps have a common part ≥ 1/A. So the largest minus the smallest value of f shrinks by an absolute factor 1−1/A in k₁ steps, while ∫fπ\* = 1. After D_s steps |f−1| ≤ C(1−1/A)^(D_s/k₁−1) ≤ s^(−2c₂). ∎

**Near nodes** are those fewer than D_s steps below a node with a factor χ, that node included. A piece has at most 4Δ·s^(γ/2) of them, all pieces together at most **s^(1/2+2γ) = s^(0.7)**. For them we use only (∗).

### 10.4 The last stage: one step is enough

A length step is about εn there, and a piece may have too many nodes near its top. Instead there are more tests that must be near 1:

> **(g′)** for χ = χ_g and χ = χ_gχ_{g′}, all end nodes g ≠ g′: Σ_yc(y)ι(y)χ(y)/m, and for every x ∈ X Σ_yJ_I(x, y)ι(y)ι(|x−y|)χ(y)/(ϱc(x)).

A time is **good** in the last stage if all core tests and (g′) tests are within n^(−2c₅) of 1, all side tests within n^(−c₅) of their aims.

*At the start the (g′) tests are 1±C(n^(−1/4)+Θ₀/n).* ι = 1 on Z, 0 outside. By Lemma 10 c and J_I are, up to CΘ, the *ideal* ones, which are **fixed before the coins** (Lemma 3(b) uses only the densities X, d, p). So up to CΘ the test is a typical sum: weight c/(fX)·(1/d(|y−g|)), conditions "y in the typical set", "|y−g| in the typical set"; the mean is what it is without χ_g, as P(|y−g| present) = d(|y−g|) and the coins of y, |y−g|, |y−g′|, |x−y| are independent but for O(1) values y (|y−g| = |y−g′|, or = |x−y|, for one y each; x ≠ g as x is free). The lengths |y−g| are ≤ 3N₁/4 < N₁−s (12.1).

**Lemma 12.** *In the last stage, at a good time, with e the largest error of a core or (g′) test: every node of a piece, except the at most two that are drawn with a factor χ, has the law π(1±Ae).*

*Proof.* A top without χ has law π(1±e). Let a node have law π\*f on free numbers. The next one, drawn without χ, has law π\*f̄. If f = 1±Ae then f̄ = 1±Ae, with the *same* constant. If the node was drawn at the top with χ, f = χ/(its mean)·(1±3e), and

> f̄(x) = [Σ_y𝖶(x, y)χ(y)/Σ_y𝖶(x, y)]/[mean of χ]·(1±3e),

a quotient of (g′) tests and core tests: 1±Ae. If a node is drawn with χ below a parent on x′, its law is the ordinary one times χ(y)/N(x′), N(x′) = 1±Ae a quotient of the second test in (g′) and a core test; the next step averages χ away in the same way. If the parent itself was drawn with χ_g: the law of the parent is π\*·χ_g·const, the child's π\*(y)χ_{g′}(y)·(average of χ_g at y)·(1±Ae), and the average is 1±Ae by (g′). A piece has at most two such nodes, so A is absolute. ∎

In the last stage call only the at most two nodes with χ near.

### 10.5 The mean change of a test

Let the piece have k nodes, k′ of them near. By (∗): a given element is used with probability ≤ Ck/s; two given elements are both used with probability ≤ Ck²/s²+C/s, the last term only for elements used by one draw next to an end node; P(not 𝒢) ≤ Ck²/s+C/s ≤ Cs^(−2γ) < ½; one piece changes a test by at most CPk/s.

*Rates.* A node that is not near is on x with probability c(x)ι(x)/m·(1±Ae′), e′ = e+s^(−c₂) (last stage: e′ = e). An edge whose upper node is not near and whose lower node has no factor χ has (upper, lower) = (x, y) with probability

> π(x)·J_I(x, y)ι(y)ι(ℓ)/(ϱc(x)F_x)·(1±Ae′) = 𝖶(x, y)/(ϱm)·(1±Ae′),

and ϱm is M (last stage: 2M, both orders). So it has length ℓ with probability i(ℓ)ι(ℓ)H_ℓ/M·(1±Ae′). All but at most A(1+k′) nodes and edges are of this kind. When the piece is placed, 𝖠(x) drops by c(x)/m for each of its nodes in the class, 𝖡(ℓ) by i(ℓ)/M for each of its edges. So for a free element the relative growth of ι and the chance of being used cancel to first order. **The mean change of ι at a free element is at most**

> A·e′·(k/m)·ι²+C(1+k′)/s+Ck²/s²,  (10.1)

since the rate itself is c·ι/m ≤ ι/m (or iι/M). *A is absolute.*

*V.* For a free x let the piece have κ′ waiting leaves with parent in the class of x, and k₀ nodes in it. To first order the number of waiting leaves put on x has mean κ′cι/m; and x stays free with probability 1−k₀cι/m, when V becomes (ρ_w−κ′)cι/m·(1+k₀cι/m). The sum is ρ_wcι/m = V: the first order cancels here too.

*Whole tests.* Multiply out; products of two changes are covered by the bound for two elements; conditioning on 𝒢 costs at most CPk/s·P(not 𝒢). Let ω_p = CP[(1+k′)/s+k²/s²+k³/s²], and ι_max = the largest ι of a free element at this time. A core test or (g′) test is a sum of non-negative terms with total 1±e, each with at most four factors ι. So

> core and (g′) tests: |mean change| ≤ A·e′·(k/m)·ι_max+ω_p (P = 1); side tests: |mean change| ≤ CPe′k/s+ω_p.  (10.2)

*Sum of ω_p over all pieces:* CP[s^(−1/2+1.2γ)+s^(−1/2+2γ)+L_s/s+L_s²/s] ≤ Ps^(−γ), as L_s² = s^(1−2γ) and Σk ≤ Cs; the power C is absorbed since 2γ > γ.

### 10.6 The end of the draw

**Lemma 13 (placing).** *With positive probability all pieces are placed, all times being good.* So at the end the numbers and lengths used are all different, each side test is within s^(−c₃) (last stage n^(−c₅)) of its value at the start, and ι(y) = 1/(1−c(y)), ι(ℓ) = 1/(1−i(ℓ)) for free elements of X and Z.

*Proof.* Let T\* be the first time that is not good. The sums of (change − mean change given the past) up to T\* are martingales with steps ≤ CPk/s, and Σ(CPk/s)² ≤ CP²L_s/s = CP²s^(−1/2−γ). By Azuma, with probability near 1 all s^(O(1)) of them stay below s^(−1/5). Let e_I be the error at the start: 0 for core tests, C(n^(−1/4)+Θ₀/n) for (g′).

*The factor from step to step.* c, i ≤ 1−μ, so ι_max ≤ 1/(1−μ_t(1−μ)), μ_t the largest of the shares μ_l, μ_h, μ_E placed so far. Each share rises from 0 to 1 in steps ≤ Ck/s, so

> Σ_{pieces}(k/m)ι_max ≤ A·∫₀¹dt/(1−t(1−μ))+1 ≤ A ln(1/μ)+1,

summed over the (at most three) shares. *(In a piece with k ≥ 2 nodes each class has at least k/(Δ+1) of them, as each node has a neighbour in the other class and degrees are ≤ Δ; and there are ≥ k/2 edges. So k/m is at most A times the growth of each of the three shares. The at most s^(0.62) pieces with one node add at most Cs^(−0.38).)* By the discrete Gronwall inequality

> e ≤ (e_I+s^(−1/5)+s^(−γ)+(A ln(1/μ)+1)s^(−c₂))·exp(A ln(1/μ)+A) = **C**·(…),

a *power*, because of the logarithm. This is < ½s^(−2c₃), as 2c₃ ≤ c₂/2, γ/2. In the last stage there is no term s^(−c₂), and e_I ≤ Cn^(−a/2); 2c₅ = a/4. For side tests the error is at most s^(−1/5)+CP(s^(−2c₃)+s^(−c₂)+s^(−γ)) < ½s^(−c₃) (last stage: CP(n^(−2c₅)+n^(−γ)) < ½n^(−c₅)). So T\* is good: a contradiction. At the end all shares are 1. ∎

## 11. An ordinary stage

𝒰 is the set of used numbers and places that are due later and not in 𝒴 ∪ 𝒵; for s_j ≥ s₁ the elements of 𝒴 count to 𝒰 too.

**State at the start of stage j,** s = s_j:

1. All places below s and all numbers with label < j are used.
2. *In advance:* for each t ≥ s/4 at most C_at^(1−a)+e₀²t elements of [t, 2t] are in 𝒰, or are unused elements of 𝒴 ∪ 𝒵. (C_a = C/κ.) Those of the second summand were made by the start.
3. The nodes of B and the first nodes of the order are placed, except the kept leaves of stage j−1; all edges between placed nodes have different lengths.
4. At most s^(3/5) short lengths are used, all ≤ 4s.
5. For each end and each z ∈ [s, (1+5.1ε)s] at least νs^(1−a) kept leaves of stage j−1 have their parent at this end, on a number x such that the number z−x at the other end is free, has label > j, and lies in [½+4.1ε, ½+7ε]s. *(For j = 0 instead: at each end at least KT/(20g) ≥ s₀² stock slots of different depths i ≥ s₀² are unused.)*

**Lemma 14 (stage).** *Let s₀ ≤ s < N₁/200. From a state at the start of stage j one gets to a state at the start of stage j+1 by placing the next nodes of the order.*

*For j = 0 the start of §7 is such a state.* Point 2 by (7.1): the O(s₀) elements ≥ s₀²−1 are far fewer than t^(1−a), t ≥ s₀²/4. The 2T^(1−b) elements are on scales ≥ 0.005T, and T^(−b)·400 ≤ e₀²/2. The numbers of 𝒴 that count to 𝒰 from s₁ on: at scale t ≥ s₁/4 at most Σ2ρ ≤ AT/g by Lemma 6(b), and AT/g ≤ e₀²t/2, as T/s₁ ≤ σ^(K₁).

*Why point 2 passes on.* A stage uses in advance, all in [½s, 4s]: end nodes and their places, places of edges between pieces and end nodes: O(s^(0.7)); repairs: Cs^(1−c₄); the kept leaves of the stage before: Cs^(1−a). (In stage 0 stock slots also use at most Cs₀^(1−c₄) numbers z+i ≥ s₀²; for t ≥ s₀²/2 this is below t^(1−a).) An interval [t, 2t] is met by O(1/κ) stages. So C_a is the same for all stages, and the second summand is never made by a stage.

Write Θ_s = C(C_as^(−a)+e₀²): the share of elements at scale s that are not as the coins say. It is far below e₀ and ν.

### 11.1 The nodes of the stage, and the counts

Take the next |Z|+⌈s^(1−a)⌉ nodes of the order, Z the free places due; |Z| = (1−ρ̄_j)κs+O(Θ_ss+s^(2/3)). **End nodes:** inside each parcel, all nodes with a neighbour outside the parcel or the window, or placed already; the nodes cut off when one repeatedly takes a deepest node with more than L_s remaining nodes below it; and the lowest common ancestors of all these. At most s^(1/2+1.1γ) by (O). The rest falls into pieces of at most L_s nodes. *A piece has at most one end node above its top and at most one below:* for two below, their lowest common ancestor would lie in the piece. At most s^(1/2+1.2γ) pieces.

*Leaves that can wait:* their neighbour is an inner node of the same parcel. By (O) and the sides at least σ|Z|/7 of the window with low parent can, and as many with high parent. Of each kind choose **⌈λ|Z|/2⌉** (that is about σ|Z|/16) as waiting leaves and about ½s^(1−a) as kept leaves. All other nodes that are not end nodes are inner nodes. Let n′ be the number of inner nodes and waiting leaves, p that of pieces. Then n′−p = |Z|+O(s^(0.7)). Change waiting leaves into kept ones, or the reverse, until **n′−p = |Z|**. The edges inside pieces and at waiting leaves are n′−p.

*Are there as many numbers?* Imagine the end nodes and these n′ nodes placed. Let 𝒫 be the set of all nodes placed since the start B. The placed nodes always form a forest, so

> |𝒫| = (edges placed since the start)+(change of the number of components).

The edges have used: all places from s₀ to s_{j+1}, less those the start had used, which are 𝒵 ∩ [s₀, s_{j+1}) up to O(Θ_ss); the places used in advance; the short lengths. The components: at most A√s parcels are met; and a component of B is joined to another only by nodes of W, which come at s ≥ T₁ ≥ |B|⁴. So |𝒫| = s_{j+1}−s₀−|𝒵 ∩ [s₀, s_{j+1})|+O(Θ_ss). On the other side the numbers with labels 0, …, j are s_{j+1}−s₀+O(s^(2/3)) (Lemma 1 and typicality; label changes so far were between neighbouring stages ≤ j), and the start had used those in 𝒴, up to O(Θ_ss). 𝒫 fills all free numbers with labels < j, those used in advance, and is to fill those with label j. *By the definition of ρ̄_i the number of places of 𝒵 in stage i and that of numbers of 𝒴 with label i have the same mean, for s_i < s₁;* for s_i ≥ s₁ there is no 𝒵, and 𝒴 has at most AT/g ≤ e₀²s elements there. So

> **(free numbers with label j)−n′ = O(Θ_ss).**

*This is a count from the first stage on, not from stage to stage; so it does not add up.* The same holds at each end separately, as sides and labels are typical, up to s^(4/5), and as by **Lemma 6(d)** the two ends have lost equally many numbers to 𝒴 up to Σ_{i≤j}As_i/T ≤ Cs/T ≤ e₀²s. *Move the surplus* at each end: if there are σ′ numbers too many, σ′ free ones with label j in [½+4.2ε, ½+5.8ε]s get the label j+1; if too few, σ′ free ones with label j+1 from the same interval get the label j. There are ≥ νs candidates (not in 𝒴), and they are core numbers of both stages. Choose them at random. For given z the N_z ≥ νs^(1−a) kept leaves counted in point 5 use different numbers z−x (at most Δ leaves each) and lose in the mean at most N_z·Aσ′/(νs) ≤ N_zCΘ_s ≤ N_z/8; for a good choice at most N_z/4 for every z at once (Chernoff, also for choices without repetition). So point 5 survives with ν/2.

Now with m_l, m_h, M = m_l+m_h−p, n_l, n_h: |X_l| = m_l+n_l, |X_h| = m_h+n_h, |Z| = M+n_l+n_h, exactly. X and Z are the typical sets up to Θ₀ = O(Θ_ss) elements; those added are core numbers, unused elements of 𝒴 with label j, and unused places of 𝒵. All counts are within O(Θ_ss+s^(4/5)) of the ideal values. *(This is why ⌈λ|Z|/2⌉ is taken, and not ⌈λκs/2⌉.)* So Lemma 10 applies.

### 11.2 End nodes

One after the other. An end node gets a free number y ∈ [1.2s, 1.9s], not in 𝒴, at the end its side asks for, such that for each placed neighbour on g: if g is at the other end, the place g+y is free and not in 𝒵; if at the same end, the length |g−y| is no short length used so far; and all these are different. If g was used by the start (g = −i, or g a far node, or from (γ)), then s ≥ T₁ and |g| ≤ s^(1/4) by (O), so g+y ≥ 1.1s > s_{j+1}. *Choices:* there are 0.7s numbers y, of which 𝒴 and 𝒵 forbid at most a share (Δ+1)·A/g ≤ 1/50, and points 2, 4 and the steps before at most CΘ_ss+s^(3/4). Short lengths arise only between parcels or at B: A√s in this stage, all ≤ 2s; over all stages at most (A/κ)√s < s^(3/5). They are far from the lengths N₁−z in use, z ≤ 4s ≤ N₁/50.

### 11.3 Inner nodes

Lemma 10 gives the law, §10 places the pieces. *To check:* the edges between pieces and end nodes have places g+y between 1.6s and 2.5s: not due. The tests (g) at the start: J_I ≥ μ/s or c ≥ μ on ≥ νs numbers y, of which χ excludes at most a share 2A/g by the coins of 𝒵 (typical, independent of y and x+y as g+y is another place) and CΘ_ss more; so they are between ν and C. *Side tests besides those of 10.2,* with V\*(x) = s^a·(kept leaves on x)+(its expected part for pieces to come), the analogue of V; V\* ≤ Cs^a ≤ P := s^(2a) ≤ s^(c₃/4). "Free" for numbers and places not due yet includes: not in 𝒴, 𝒵.

* (Q1) (1/s)Σ_xV\*(x)·1[condition], one end each: (i) for z ∈ [(1+5.1ε)s, s_{j+1}): z−x ∈ [½+4.1ε, ½+7ε]s free with label > j; (ii) for a number y ∈ [½+4.5ε, β]s: x ∈ [½+5.6ε, ½+5.8ε]s at the other end, x+y a free place; (iii) for z′ ∈ [s_{j+1}, (1+5.1ε)s_{j+1}]: z′−x ∈ [½+4.1ε, ½+7ε]s_{j+1} free with label > j+1.
* (Q2) for a number y with label j, u < 4.5: (1/s²)Σ_{z, y₂}V\*(z−y)V(z−y₂)ι(y₂)ι(z)1[(z−y₂, y₂) ∈ R], y₂ at the end of y with y₂ ≥ y+εs/2.

*They are at least ν at the start:* there V\* is a constant (≥ ν) times c(x), and the conditions hold for ≥ νs values x, or νs² pairs, by typicality, less CΘ_ss elements. The ranges, in units u:
(i) x runs over [v−7, v−4.1], 5.1 ≤ v < 10, which meets the core [−0.8, 5.8] in a length ≥ 1; numbers with u ≥ 4.1 have label j+1 with chance ≥ μ. (ii) The place has v ≥ 10.1: not due. (iii) In units of stage j+1 x runs over [v′−7, v′−4.1], 0 ≤ v′ ≤ 5.1, and the core of stage j is [−5.8, 0.8]: a length ≥ 1; and a number at u ≥ 4.1 of stage j+1 has a label > j+1 with chance ≥ μ. (Q2): for y at u take x at u₁ ∈ [u+0.3, u+0.8] (u ≥ 0) or [−u+0.2, −u+0.7] (u < 0); then v = u+u₁ is due, and y₂ from u+0.5 to v/2+0.9 has length ≥ 0.2. (These ranges are those of the leafy proof, checked there by [exact fractions](check_leafy_B/ranges.py); they can be read off by hand.)

### 11.4 The leaves

Left are the waiting leaves, and as many numbers with label j, and as many places due. Triples (slot x, y, ℓ(x, y)), all free, with J_L > 0 get the weight w = J_L/(v(x)(1−c(y))(1−i(ℓ))) ≤ C/s. As w̄ = v here, by (S1) and Lemma 13 all sums of w at an element are 1±s^(−c₃). Keep each triple with probability ws/C. By Chernoff all degrees are (1±2s^(−c₃))s/C. Two elements are together in at most 2Δ triples. By Theorem EGJ (D = (1+2s^(−c₃))s/C) **all but s^(1−c₄) elements of each kind are matched**: s^(−1/900) and s^(−c₃), times a power, are below s^(−c₄). The weight functions ω_y (V\*(z−y) on the triples counted in (Q2)) have ω_y(E) ≥ νs² ≥ max ω_y·(Cs)^(3/2), as max ω_y ≤ Cs^a; so the matching contains, for each y, triples with total weight ≥ νs.

### 11.5 What is left over is pushed inwards

One step after the other; left over are at most s^(1−c₄) slots, numbers and places. In each step the choice is among at least νs^(1−a), and the steps before have spoiled at most Cs^(1−c₄); c₄ > a. So there is always a choice.

* **A slot** joins the kept leaves of this stage.
* **A place z.** Take a kept leaf with parent on x, with y = z−x as in point 5 (z ≤ (1+5.1ε)s) or (Q1)(i) (z larger), and give it y. *In stage 0* for small z take an unused stock slot of depth i ≥ s₀² with z+i free (and not in 𝒴), as in 7.1(β); do not use the at most two slots whose far node is a neighbour of X₀. The far node is taken out of the order; its other neighbours come at s ≥ T₁.
* **A number y with u ≥ 4.5.** Take a kept leaf of this stage with parent on x as in (Q1)(ii); give it y, with place x+y.
* **A number y with u < 4.5: a switch.** Take a kept leaf on x and a matched triple {x₂, y₂, z}, z = x+y, y₂ ≥ y+εs/2, as in (Q2). Give y to the kept leaf, with place z. Now y₂ and the slot x₂ are free: x₂ joins the kept leaves, y₂ is the new left-over number. After at most 12 switches u ≥ 4.5. *(In each step one triple of the matching or one kept leaf used before spoils O(1) choices for a given y, each of weight ≤ Cs^a; and νs > s^a·Cs^(1−c₄).)*

**The kept leaves of stage j−1 that are still there,** at most Cs^(1−a), parents on x ≤ 0.6s: each gets a free number y ∈ [1.2s, 1.9s], not in 𝒴, at the other end with x+y a free place not in 𝒵: ≥ 0.6s choices, at most CΘ_ss of them spoiled.

**The new state.** 1–4 are clear. *Point 5 for stage j+1:* by (Q1)(iii) at least 2νs^(1−a) kept leaves of stage j serve z′ (ν being made smaller once). The repairs have used Cs^(1−c₄) of them. The numbers z′−x lie in [½+9ε, ½+13ε]s; after the start of the draw this stage uses there only Cs^(1−c₄) numbers for repairs (end nodes and the kept leaves of stage j−1 are at ≥ 1.2s). The label "> j+1" was fixed before the draw; the next surplus move is counted in 11.1. ∎

| quantity | size at scale s | does it add up over the stages? |
|---|---|---|
| used in advance, not as the coins say | C_as^(1−a)+e₀²s | no: O(1/κ) stages reach a scale; the second part is made by the start only |
| 𝒴, 𝒵 | share ≤ A/g | no: part of each law |
| low against high | s^(4/5)+Cs/T | no: counted from the first stage on |
| nodes minus numbers | O(Θ_ss) | no: the same |
| slope | O(Θ_ss²) | no: made 0 in each law |
| error of a law | s^(−c₃) | no: taken up by the next law |
| kept leaves | s^(1−a) | no: gone after one more stage |
| short lengths | A√s | yes, a geometric sum |

## 12. The last stage

s = s_j ∈ [N₁/200, (1+κ)N₁/200). All that is not placed yet belongs to this stage. Numbers are x ∈ [0, N₁], lengths ℓ ≥ 1. We have the state of §11. Used in advance, or as short lengths, are at most Cn^(1−a) elements: the second summand of point 2 was made by the start, which used ≤ C elements in all, and C ≤ n^(c_F). Free are all other numbers with label ≥ j and all other lengths ≤ N₁−s. k₂ ≤ Cn^(1−a) kept leaves of stage j−1 wait.

### 12.1 End nodes

Take the whole rest of F₀ except the k₂ kept leaves, and the neighbours of q, as one parcel (a forest). End nodes: all nodes next to a placed node, all neighbours of q, the cut nodes for L_n = n^(1/2−γ), and lowest common ancestors. There are at most n^(1/2+1.1γ). q is not one of them. Each gets a free number y ∈ [N₁/4, 3N₁/4], not in Y_R or Y₁, such that its lengths to placed neighbours are free, different, and not in D_R or D₁. These lengths are ≤ 3N₁/4+C. All conditions together exclude at most Aτn values.

### 12.2 The counts

The pieces and the at most n^(1/2+1.2γ) edges between pieces and end nodes are as in §10. **Waiting leaves:** n_W = ⌈λ(N₁−s)⌉ leaves whose neighbour is an inner node of a piece (not an end node, not q); by (O) there are enough. Every other node of a piece is an inner node; m is their number, M that of the edges inside pieces, k_q = deg q.

Every node without a number is an inner node, a waiting leaf, one of the k₂, or q. Every edge without a length lies inside a piece, at a waiting leaf, at one of the k₂, between a piece and an end node, or at q. The tree has N+1 nodes for the numbers 0, …, N, and N edges for the lengths 1, …, N. So

> free numbers = m+n_W+k₂+[q exists], free lengths = M+n_W+k₂+O(n^(1/2+1.2γ))+k_q[q exists].  (12.1)

Let X, Z be the free numbers and lengths outside reserve and loose sets. |Y_R| and |D_R| have equal means, |Y₁| and |D₁| too, and at most Cn^(1−a) of their elements are used. So |X|−m and |Z|−M are both n_W−|Y_R|−|Y₁|+O(Cn^(1−a)), and differ by at most n^(1−a/2)/2. Move that many elements, numbers from X to Y₁ or lengths ≤ 0.9n\* from Z to D₁. Then **|X| = m+n_L, |Z| = M+n_L exactly, with one n_L.**

**The coins of the leaves.** For x ∈ X∩N\* let

> **a_R(x) = τg_R(x)/(n\*X(x))**, and a_R(x) = 0 for x ∈ X outside N\*.

*A parent sits on a number of X; the factor X(x), the probability that x is in neither Y_R nor Y₁, makes up for the numbers of N\* that are not in X.* Let ψ₀(x) ≥ 0 be a bounded function of x and of coins of *other* numbers and of lengths, as in §8. The coins of x put it into X with probability X(x) (up to the few elements used or moved), so both sums below have the same mean, and by typicality

> Σ_{x∈X}a_R(x)ψ₀(x) = Σ_{x∈N\*}(τg_R(x)/n\*)ψ₀(x)+O(Cn^(1−a/2)).  (12.2)

With ψ₀ = 1: S_R := Σ_Xa_R = |Y_R|+O(Cn^(1−a/2)). **Choose θ by (1−θ)(n_W−S_R) = n_L.** Then θ(n_W−S_R) = |Y₁|+O(Cn^(1−a/2)), and |Y₁| is of order τ₁n = n^(1−30c_F), 30c_F < a/2. So τ₁/A ≤ θ ≤ Cτ₁. Put

> p₀(x) = (1−θ)a_R(x), v(x) = (1−θ)(w̄(x)−a_R(x)), w̄(x) = n_Wc(x)/m.

Then Σv = n_L, and v = ((n_L+Σp₀)/m)c−p₀ since (1−θ)n_W = n_L+Σp₀. p₀ ≤ 2τ.

*The ideal values, fixed before the coins.* m₀ = M₀ = (1−λ)(N₁−s); S₀ = ∫_{N\*}τg_R/n\*; n_{L,0} = ∫fX−m₀ = ∫d−M₀ (equal, by ∫f = N₁−s and §8); θ₀ by (1−θ₀)(λ(N₁−s)−S₀) = n_{L,0}; p = (1−θ₀)a_R. **Lemma 3(b) is applied to these X, d, p**; its ideal kernels depend on no coin. Real and ideal values differ by O(Cn^(1−a/2)): for m by (12.1) and typicality (free numbers = N₁−s+O(Cn^(1−a)+n^(2/3))), for M by its difference from m, for n_L, S_R, θ as shown, |θ−θ₀| ≤ Cn^(−a/2). X, Z are the typical sets up to Cn^(1−a/2) elements. **So Lemma 10 applies with Θ ≤ Cn^(−a/2)** and gives c, i, J_I, J_L.

### 12.3 Inner nodes, then the leaves' coins

§10 places the pieces, with 10.4 in place of 10.3. *To check:* the end nodes are on g ∈ [N₁/4, 3N₁/4], so |y−g| ≤ 3N₁/4 < N₁−s: the (g′) tests start at 1±Cn^(−a/2). The edges to end nodes use lengths of Z that are not among the M; at most n^(1/2+1.2γ), covered by ω_p. (End nodes on other numbers, placed earlier, have only end nodes as neighbours.) *Side tests besides those of 10.2,* with **P := n^(200c_F) ≤ n^(c₅/4)**; p_R(x) := a_R(x)/w̄(x) ≤ Cτ:

* (R) for y ∈ Y_R, ℓ ∈ D_R, with w_R(x, y, ℓ) = n\*²/(τ²g_R(x)g_R(y)G_R(ℓ)):
 Σ_xV(x)p_R(x)w_R·1[|x−y| ∈ D_R]; Σ_{|x−y|=ℓ, x∈X, y∈Y_R}V(x)p_R(x)w_R (ordered pairs);
* (R2)–(R4): the counts in 12.7, divided by n or n² and by their density in τ, with V(x)p_R(x) for each new slot;
* (R0) for each y ∈ [0, N₁]: (τ²n)^(−1)Σ_xV(x)p_R(x)1[|x−y| ∈ D_R]; for each ℓ ≤ 0.9n\*: (τ²n)^(−1)Σ_xV(x)p_R(x)1[x+ℓ or x−ℓ ∈ Y_R];
* (𝖪) for each ℓ ∈ Z, ℓ > 0.9n\*: (τ₁n)^(−1)Σ_xV(x)1[x+ℓ or x−ℓ ∈ Y₁].

*Their values at the start.* V = w̄ there, so V(x)p_R(x) = a_R(x), **which does not contain the law.** So they are typical sums of §8. (R): the numbers y, the lengths and the parents x have independent coins, as x ≠ y; by (12.2) the first sum is

> Σ_{x∈N\*, 1≤|x−y|≤H₀}(τg_R(x)/n\*)(τG_R(ℓ)/n\*)w_R = Σ1/g_R(y) = 1, up to n^(−a/3),

and the second Σ over the G_R(ℓ) ordered pairs at distance ℓ of 1/G_R(ℓ) = 1, up to n^(−a/3). (R0): a number y ∈ [0, N₁] has at least n\*/2−0.6s > n\*/4 numbers of N\* within H₀, and for ℓ ≤ 0.9n\* there are at least 0.1n\* pairs in N\*. (𝖪): each place z ≥ s has ≥ νs core pairs of numbers with label ≥ j; V(x) = w̄(x) ≥ ν there. (R2)–(R4): 12.7. The values of (S1) at the start: by (L), Σ_xJ_L(x→y)/(1−c(y)) = 1 with V = w̄.

**Then each waiting leaf throws its coins,** independently, its parent being on x: with probability p_R(x) it goes to **A_R**; if not, with probability θ to **A₁**; otherwise it is a **main** leaf. The chance of the last is (1−θ)(1−p_R) = v(x)/w̄(x). A sum over leaves changes by at most CP/n when one leaf changes. So by McDiarmid all sums above, with V(x)p_R(x) replaced by the number of leaves of A_R on x, with V(x)θ(1−p_R(x)) by that of A₁, and with V(x)/w̄(x) in (S1) by (main leaves on x)/v(x), are right up to n^(−1/4). Fix such an outcome.

### 12.4 The main part

Triples (main slot x, y ∈ X, ℓ ∈ Z), free, J_L > 0, weight J_L/(v(x)(1−c(y))(1−i(ℓ))). By (S1) all sums are 1±Cn^(−c₅). There are n_L+O(n^(2/3)) main slots. As in 11.4, all are matched **except at most n^(1−c₆) slots, numbers and lengths of X and Z.** The reserve and the loose sets are untouched.

### 12.5 The node q

Its neighbours are on g₁, …, g_k ∈ [N₁/4, 3N₁/4], k = k_q. Give q a free number y ∈ Y_R∩[3N₁/8, 5N₁/8], of a parity chosen below, with all |y−g_i| ∈ D_R free. These lengths are ≤ 3N₁/8 < H₀, and different unless 2y = g_i+g_{i′}. *Choices:* typically at least τ^(k+1)n/A ≥ n^(1−c_F(Δ+1)/200)/A for each parity and all g_i, and at most Cn^(1−a) of these are spoiled; c_F(Δ+1)/200 < a/2. So there is one.

*The parity.* Suppose all nodes have numbers except the leaves A that Theorem SW will match; let ΣA be the sum of the numbers of their parents, Y, D the free numbers and lengths. The numbers 0, …, N and the lengths 1, …, N have the same sum, and a length has the parity of the sum of its ends. Count how often a placed node occurs, deg v times in ΣA and in used lengths, once as a used number:

> ΣA+ΣY+ΣD ≡ Σ_{v placed}(1+deg v)·(number of v)  (mod 2).  (12.3)

Nodes placed after q are leaves, with weight 2. *So the parity is known now.* If there is no q, all weights are even. If there is one, its weight 1+k is odd; choose the parity of y so that (12.3) is even.

### 12.6 What is left over

**Long lengths,** ℓ > 0.9n\*, at most n^(1−c₆), all in Z. For each take a leaf of A₁ on x and a number y ∈ Y₁ with |x−y| = ℓ. By (𝖪) and θ ≥ τ₁/A there are at least ντ₁²n = νn^(1−60c_F) choices; the steps before spoil Cn^(1−c₆), and 60c_F < c₆/2.

**All the rest:** slots, numbers and lengths ≤ 0.9n\* left by 12.4; all of A₁, Y₁, D₁ not used (the moved elements included); the k₂ kept leaves. Together at most Cn^(1−30c_F). Cover each by two elements of the reserve: a slot on x by y ∈ Y_R with |x−y| ∈ D_R; a number y by a leaf of A_R on x with |x−y| ∈ D_R; a length ℓ by a leaf of A_R on x and x±ℓ ∈ Y_R. By (R0), and for slots by the coins of §8, there are at least ντ²n = νn^(1−c_F/100) choices, and the steps before spoil at most Cn^(1−30c_F).

Now every node without a number is a leaf of A_R, every edge without a length is its edge. So with A ⊂ A_R, Y ⊂ Y_R, D ⊂ D_R what is left, **|A| = |Y| = |D|**, by the count of nodes, numbers, edges and lengths of the whole tree.

### 12.7 The finish

**Theorem SW** ([switches_B](switches_B_31dec.md), Theorem 1). *Let numbers lie in [0, n\*−1], lengths in [1, n\*−1], P_F = (n\*)^(c_F). Given are m\* ≥ 1 leaves, at most P_F with parent on any one number, m\* free numbers Y, m\* free lengths D, and a weight w ≥ 0 on the triples {slot a, number y, length |a−y|}, depending on values only; H is the set of triples with w > 0, and 1/(P_Fn\*) ≤ w ≤ P_F/n\* on H. A slot a, a number y and a length z (not necessarily |a−y|) with a+y+z even are* switchable *if a₁ = (a+y−z)/2 ≠ a, y₂ = (a+y+z)/2 ≠ y, and for at least n\*/P_F values t the edges a₁–y₁, a₂–y₂, a–y₁, a₂–y, a₁–y₂ are in H, where y₁ = a₁−t, a₂ = y−t. If n\* is large, and*
* *(S1) each element has Σw = 1±P_F^(−10);*
* *(S2) each even element is in at least n\*/P_F triples of H with three even elements;*
* *(S3) for any two different odd elements u, u′ there are at least n\*²/P_F triples {p, q, e} ∈ H, p, q odd, e even, with even f, f′, e, f, f′ different, such that {u, p, f}, {u′, q, f′} ∈ H;*
* *(S4) for v₁, …, v_k, k ≤ 40, of one kind with different values and one parity, and each choice of parities for the two other kinds that makes the sum even, at least n\*²/P_F pairs of these are switchable with each v_i;*

*and if ΣA+ΣY+ΣD is even, then the leaves can be matched to Y with lengths exactly D.* (All numbers of ways counted with one representative leaf for each value.)

*Remark.* SW states c = 10^(−6). Its proof uses c only through upper bounds (12c < 1/4000, 4c < 1/4000, (1−c)/900 > 0.0011) and through P_F → ∞; so a smaller fixed c_F is allowed. c_F is absolute, so "n\* large" does not depend on σ.

**The hypotheses.** Subtract the constant T_l+q₀ from the raw numbers of N\*, so that they are 0, …, n\*−1. This changes ΣA+ΣY by an even amount, so by 12.5 the sum is even. At most Δ leaves are on one number. H: all triples of present elements; w = w_R, between 1/(2n\*) and 9/(τ²n\*) ≤ P_F/n\*.

**(S1).** *Slot x:* Σ_y1[y ∈ Y_R, |x−y| ∈ D_R]w_R is 1 up to n^(−1/4) by the coins of §8: the mean is Σ1/g_R(x) = 1. *Number, length:* (R), up to n^(−a/3)+n^(−c₅)+n^(−1/4). These were sums over A_R, Y_R, D_R. Of these sets 12.5, 12.6 and earlier stages have used at most Cn^(1−30c_F) elements; each changes a sum by at most 2Δ·9/(τ²n\*). So the change is at most Cn^(−30c_F+c_F/100). All this is below P_F^(−10), as 10c_F < c₅.

**(S2)–(S4): method.** A term asks that at most 82 *new* elements are present. *Two facts.* First, all new elements are in range (slots, numbers in [0, n\*−1], lengths in [1, H₀]) for a constant share of the parameters. Second, **a slot and a number of the same value never occur together**, since a parent's number is not free. So such a coincidence must not be an identity: it must be one linear equation in the parameters, which costs O(n) of n² terms, or O(1) of n. Then the count at the start, with a_R(x) for a slot, is at least (τ/3)^82/A times n, or n², by typicality. After the placing it is still at least half (Lemma 13). A value x with V(x) ≥ 1 leaves has one in A_R with probability at least p_R(x) ≥ V(x)p_R(x)/Δ. So after the coins the counts are at least (τ/(3Δ))^82/A·n (or n²) ≥ n^(−0.42c_F)·n (or n²), and 12.5, 12.6 spoil at most Cn^(1−30c_F) (or Cn^(2−30c_F)). This is more than n\*/P_F, n\*²/P_F.

*Ranges* (N₀ = n\*−1; *middle* is [3N₀/8, 5N₀/8]; the *near middle* of x is its half on the side of x).
(S2): v slot or number: the other within H₀, both parities as asked. v length: x ∈ [0, N₀−v], x+v.
(S3):

| u, u′ | p | q | e | f | f′ |
|---|---|---|---|---|---|
| two slots | number, near middle of u | length ≤ N₀/8 | slot p+q | length \|u−p\| | number u′±q |
| slot, number | number, near middle of u | slot, near middle of u′ | length \|p−q\| | length \|u−p\| | length \|u′−q\| |
| slot, length | number, near middle of u | slot, middle | length \|p−q\| | length \|u−p\| | number q±u′ |
| two lengths | slot, middle | number, middle | length \|p−q\| | number p±u | slot q±u′ |

(+ if the number before it is ≤ N₀/2, − otherwise; two numbers, number and length: exchange slots and numbers.) (S4), with t ∈ [1, N₀/8], negative for a list of numbers with y < N₀/2:

| list of | pair | a₁ | y₂ |
|---|---|---|---|
| lengths | a, y middle | N₀/8 to 5N₀/8 | ≤ 7N₀/8 |
| slots | y middle, z ≤ N₀/8 | N₀/8 to 13N₀/16 | ≤ 7N₀/8 |
| numbers | a middle, z ≤ N₀/8 | N₀/8 to 13N₀/16 | ≤ 7N₀/8 |

Then y₁, a₂ ∈ [0, N₀], |t| ≤ N₀/8, |a−a₁+t| ≤ N₀/2. (For lengths v of a list, v ≤ H₀; for slots and numbers of a list with |a−y| > H₀ nothing is needed, since a–y is none of the five edges.)

*Coincidences of a slot and a number.* (S3): row 1: p = u, p+q = p (never), u′±q = u, u′±q = p+q, p = u′: one equation or impossible; row 2: p = q, p = u, q = u′; row 3: p = q, p = u, q±u′ = u; row 4: p = q, p±u = q±u′; the others impossible. (S4), pairs, members i, j of the list: lengths: a = y, a−y = ±z_i (a = y₂ or a₁ = y); a₁ for i = y₂ for j needs z_i+z_j = 0, impossible. Slots: y+z = a_i, y = a_i, y₂ for i = a_j, a₁ for i = y₂ for j: 2z = a_i−a_j. Numbers: the same with a. Each is one equation. (S4), values t: **a₂ = y₁ is an identity in t if a₁ = y**; such pairs are left out, one equation for each member; all others fix t. a₁ = a and y₂ = y are one equation each and are left out too. In (S3) also e, f, f′ equal or 0: one equation each.

So Theorem SW applies, and **the leaves of A take exactly the numbers Y with exactly the lengths D.**

## 13. The theorem

§§4–7 give the start; Lemma 14, used for j = 0, 1, … as long as s_j < N₁/200, carries the state to the last stage; §12 ends it. Every number 0, …, N is used by one node, every length 1, …, N by one edge. ∎

*Every node is placed by exactly one step:* path nodes and far nodes of slots: §§5–7 (or 11.5 in stage 0); the edges of 7.1(γ); end nodes: 11.2, 12.1 (nodes dropped in the zones, and all other neighbours of B, are among them); inner nodes: §10; waiting leaves: 11.4, 11.5, 12.4, 12.6, 12.7; kept leaves: 11.5, 12.6; neighbours of q: 12.1; q: 12.5.

**Where an error of size 1/g could enter, and does not:**

| place | why not |
|---|---|
| mean of the slots in R₀, R | no far node in the zones; the chance K/(g+1) is exact (5.3(i)) |
| places 𝓗₁ | moved as a whole by q′; add over q′ |
| low against high | rule of pairs, order by parity: A/T (Lemma 6(d)) |
| share of numbers and places missing in a stage | in the law, by ψ and ρ̄_j (Lemmas 2, 10) |
| ρ not constant over a stage | (A/g)κ, taken up by Lemma 2, not by e₀ |
| number of waiting leaves | ⌈λ\|Z\|/2⌉ |
| places against numbers | equal by the definition of ρ̄_j |
| choices of end nodes, tests with χ | a share A/g of the choices; only "at least a constant share" is needed |

## 14. Words

| handle | plain meaning | example |
|---|---|---|
| low x, high y, place z | the number x; the number y steps from the upper end; place = low + high, counted from the longest length (raw), or from the end of the corner | line 0…59: the edge 5–55 joins low 5 and high 4, raw place 9, length 50 |
| absolute, power | depending on Δ only; between σ^A and σ^(−A), A absolute | |
| slot node, slot, far node | a branch node on a path; its edge to a third neighbour; that neighbour | |
| waiting slot | in §§9–12: the number of a placed node at which a leaf waits | |
| zigzag | through the free numbers from both ends inwards, by turns | places 0, 1, 2, … |
| jumped place | a place the zigzag does not use: a new piece begins, or a taken number is passed | path 1 ends on high 1, path 2 begins on low 2: place 3 |
| front | the first number of an end that the zigzag has not met | |
| rule of pairs | far nodes are chosen two by two, low and high, in the same block of 32g numbers | far nodes on low 700 and high 712 |
| zone R₀, R; rotation | two sets of consecutive paths; one random node is dropped and the two parts change places | nodes 0…5, drop 2: order 3, 4, 5, 0, 1 |
| greedy slot, stock | used at once for jumped places; kept for the cloud | |
| cloud, 𝒴, 𝒵 | far nodes' numbers ahead of the corner or of a stage; the numbers, and the places given away in return, as coins choose them | |
| ρ, ρ̄_j | the chance of a number, of a place in stage j, to be in 𝒴, 𝒵 | about 5/g at the corner, half as much at twice the distance |
| 𝓗₁, 𝓗₂ | open places before and after path k₁ | |
| label of a number | the stage in which it is due, drawn at the beginning | |
| stage j, s = s_j | the step that uses all places in [s_j, s_{j+1}) and all numbers with label j | |
| in advance; 𝒰 | used before it is due; such elements that are not in 𝒴, 𝒵 | number 1500 used while places are near 1000 |
| parcel; end node; piece | a connected part of at most A√s nodes; a node that cuts a parcel into small parts, or has a neighbour outside; what is left between end nodes | |
| near node | fewer than D_s steps below a node next to an end node | |
| waiting leaf, kept leaf, inner node | a leaf placed only after its neighbour (*parent*); one of these set aside for repairs; every other node of a piece | |
| short length | the length of an edge between two numbers at the same end | 3–7 |
| test, mode | a sum that says that what is free is evenly spread; an error the law of a stage cannot take up | too many low numbers |
| reserve A_R, Y_R, D_R; loose A₁, Y₁, D₁ | leaves, numbers, lengths kept for the finish; smaller second sets for the longest lengths left over | |
| q | one node of even degree, placed as the last non-leaf; it sets the parity right | |

*The rule of pairs, small:* jumps at places 1000 and 1040, g = 41. Without the rule: low 880 and high 1035; between 880 and 1035 the low end has one taken number more, and all low numbers there are one step behind. With the rule: low 950 and high 958.

## 15. Every change I made to the argument

Against VANISHING version 2 (and the mends it uses):

1. **(d) of its §3 is false as written; mended by the rule of pairs (§5.2).** *Claim:* low and high agree up to C/T "by the order of the paths and Abel summation". The order of the paths counts slots by *paths*. The sum is over *numbers*, and between the two countings lies the difference of the fronts. Alternating ends bound it only where all far nodes made so far are behind (at the zones and at the end), not in the middle of the corner, where the stock lies. *Smallest instance:* the first two jumps after Cg, low far node at 7z/8, high one at z: from 7z/8 to z the fronts differ by one more; with z/g such pairs open at the same time, by a constant times z/g. *Size:* (T/g)·(slope 1/(gT)) = 1/g², while e₀² is needed and g may be as small as C₈ln(1/σ). *With the mend* the fronts agree up to a constant at every time; this also replaces the arguments of version 2 for the fronts at the zones and at the end. **New argument;** read and passed by the [fresh reader](vanishing_fresh_31dec.md).
2. *Good blocks* replace "at most C_\* far nodes in one window" and its count; needed for item 1.
3. *First row of the table:* the greedy slots of the first path must be those with the smallest positions; otherwise all of them could lie in its second half.
4. **Lemma 2 with a factor ψ** in place of the separate Lemma 2⁺: numbers thinned by 1−ρ, places by 1−ρ̄_j are treated once, in (c) of its proof.
5. *Unused elements of 𝒴, 𝒵* are "added" elements for the exact law: also places, and numbers outside the core. Stability and Lemma 10 now allow them.
6. *Lemma 9 is proved with the random places missing* (condition (T) with two places).
7. *Small values of K_L are not removed.* The leafy proof removes them; in the last stage that would be an error that does not fall with n, against the (g′) tests. The lower bound it was for is not used.
8. *PATHLIKE 1.2 and 1.4 with the mends of their referee,* written out: (D2) carries c(x′)ι(x′)/m; the ideal law of the last stage contains the densities X, d, p, all fixed before the coins (Lemma 3(b), Lemma 10 with Θ).
9. *(D1) in the outer zones:* all partners are core numbers; the reason given in PATHLIKE was wrong.
10. *Point 2 of the state* names what is not as the coins say (𝒰 and unused 𝒴, 𝒵); 𝒴 beyond s₁ is counted to 𝒰.
11. *σ = min(L/n, σ₀):* so the leafy theorem need not be quoted for large shares.
12. *Weights in "typical"* need bounded variation and to be fixed before the coins, not a fixed finite list: ρ is a step function.
13. *(c) of Lemma 6:* two stages are compared directly; the few generations near level T are treated apart, since there the ratio of the levels is not near 1.
14. *Lemma 7:* weight functions show that stock is left at each end and at small numbers.
15. *End nodes, kept leaves and repairs avoid 𝒴 and 𝒵.*
16. *T ≥ g^(10⁴)* in place of g^(10): the matching leaves T^(1−1/2000) elements, and this must be far below T/g, the size of 𝓗 and of the stock. Harmless, T is any power.

Items 2–16 are repairs of wording or short additions; item 1 is a change of the construction.

## 16. Own check

**Machine first, then by hand:** the proof rests on **no** computation. The ranges in 5.2, 9.1, 11.3 and 12.7 are few and can be read off by hand. It rests on Theorem SW, Theorem EGJ (used three times: Lemma 7, 11.4, 12.4), Steinitz, and three textbook inequalities. I did not check the proofs of the quoted theorems, nor compare their statements with the print again.

**By program** (`sh notes/proofs/check_vanishing_B/run.sh` from the repository root; [`corner.py`](check_vanishing_B/corner.py), [`exponents.py`](check_vanishing_B/exponents.py); written from this page, no code shared):

| program | what | result |
|---|---|---|
| `corner.py` | 7 corners by the rule of pairs, g = 51 to 201, K = 48 to 100, T = 163,200 to 652,800; slots at random, crowded at one end of the path, or all at odd or all at even positions; inside a block the unlucky choice (low nearest, high farthest) | every number and every place used once, no far node where it should not be; \|T_l−T_h\| ≤ 6, **fronts never more than 24 apart**; M = 2.11T/g; ρ·g·(T+u)/T ≤ 5.7 up to level 64T |
| the same with the ends only alternating | low far nodes in the nearest third of the range, high ones in the farthest | also filled exactly, but **fronts up to 7,532 apart, growing like T/g** |
| the third part of ρ, low against high | rule of pairs: largest difference times T | 0.3, 0.6, 0.3 for g = 51 (T as below); 1.7, 3.8 for g = 101, slots by parity; 0.5, 0.3 for g = 151, 201 |
| all of ρ, low against high | rule of pairs: times T | 62 to 124, no growth with T (73, 124, 63 for g = 51): the first two parts, whose steps are 1/\|R₀\| = 62/T |
| the third part again | alternating: times g² | 0.82, 0.84, 0.85 for T = 163,200, 326,400, 652,800; 1.03 to 1.24 for the other g |
| 5.3 | rotations in R₀ thrown again; in R thrown again (g = 151, 201) | 𝓗₁ shifted as a whole (by 23, by −9); 𝓗₂ and the numbers of both zones the same |
| `exponents.py` | the table of 5.2 as ranges at 11,000 values z; all inequalities between the exponents of §1 for Δ ≤ 59 | all hold; least room for x: z/15 |

*Expected before the run:* the old rule shows a difference near 1/g², the new one C/T. So it came out.

**What the programs do not show.** Lemma 7 at sizes where chance wins: the errors there are about g^(1/2)T^(−1/4), below 1/10 only from T of about 10⁷·(g/50)² on. No stage and no whole tree was run. For small g the page's demand A·T/g < 0.01T fails (g ≤ 101: about 0.012T far nodes at each end), and then far nodes of row 6 are passed before path k₁: the program saw 𝓗₁ break into two shifts there. That is why g ≥ K_\* is asked.

**Where a fresh reader should start:** 5.2 (rule of pairs, good blocks) and Lemma 6(c), (d); 5.3 and the first part of Lemma 7; Lemma 2(c) with ψ; Lemma 10 with Θ in the last stage, and 10.4; 11.1.

**My own lead: what the exponent needs.** Reading the constants backwards: the only place where the *shape* of the tree enters is Lemma 4, and it asks for K = C₈ln(1/σ) branch nodes on a path, with C₈ from the number of doublings between T and s₁. Each doubling costs one far node per cloud number. If a cloud number could be paid for by leaves that earlier stages left waiting at smaller numbers, and not by slots of the corner, the stock would only have to last for a bounded number of doublings, and K could be absolute. That does not help Theorem V (Δ^K is a power anyway), but it would let Lemma 4 use paths of bounded branch number, and is the natural question for trees with fewer leaves. *Not tried further.*
