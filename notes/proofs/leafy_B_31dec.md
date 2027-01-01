# Every large tree with bounded degree and a share of leaves is graceful: one proof (reader B, 31 Dec 2026)

*Words added after the [audit of constants and counts](../../tools/meet/referee/almost_all_audit.md), 1 Jan 2027: in §7.4 the matching theorem is applied after thinning. That ω_y(E) is still large enough then also follows by Chernoff's bound, as for the degrees: each ω_y keeps at least a constant share of its mean.*

[Brief](../briefs/2026-12-31_leafy_reader_B.md) · written from [`SCALES`](../../src/blurred/SCALES.md), [`CORNER`](../../src/blurred/CORNER.md), [`STAGE`](../../src/blurred/STAGE.md), [`MIDDLE`](../../src/blurred/MIDDLE.md) (at f7ddbfb) and seven referees' reports · own check [`check_leafy_B/`](check_leafy_B/) · status: **Proved** (31 Dec 2026, set by the acting helm after the [fresh reader](leafy_fresh_31dec.md), whose five changes of wording are made here)

## 0. The result

> **Theorem.** *For all Δ and all δ > 0 there is n₀ such that every tree with n ≥ n₀ [nodes](../../GLOSSARY.md#node), all degrees at most Δ and at least δn [leaves](../../GLOSSARY.md#leaf) is [graceful](../../GLOSSARY.md#graceful-labelling).*

**Why it matters.** For each Δ this settles, up to finitely many trees, all trees with degrees at most Δ in which leaves are a fixed share: for example all those without a node of degree 2, and all those whose bare paths have at most C nodes.

**Credit.** *Random placing that keeps the rest even, and nearly graceful labellings for bounded degree:* [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577). *The nearly perfect random matching:* [Ehard, Glock, Joos](https://arxiv.org/abs/1907.09946). *The sparse pattern in the finish:* [Montgomery](https://arxiv.org/abs/1405.6559). *Larger claims:* that every large tree is graceful is claimed by [Gnang](https://arxiv.org/abs/2202.03178) and by [Younso](https://hexagonmath.org/2612.01789v4), proofs not checked by us.

**One mistake was found in the pages and is mended here** (§10, item 1): the coins of the reserve in MIDDLE §3 miss a share τ of what the finish needs. One factor puts it right. Besides, all "dedicated elements" of STAGE are gone (item 2).

![a graceful tree of 40 nodes and its linear diagram; a few leaves kept for the end in orange](../../figures/middle.png)

*A real graceful tree with 40 nodes. Blue: the longest lengths, placed in earlier stages. Green: the last stage. Orange: a few leaves in the interior, matched last. (It illustrates the order, not the proportions.)*

### 0.1 Words

| handle | plain meaning | example |
|---|---|---|
| low x, high y, place z | the number x; the number y steps from the upper end; place z is the length z steps below the longest | line 0…59: the edge 5–55 joins low 5 and high 4 and has place 9 |
| label of a number | the stage in which it is due, drawn by a coin at the very beginning | |
| stage j, s = s_j | the step that uses all places in [s_j, s_{j+1}) and all numbers with label j | |
| in advance | used before it is due | number 1500 used while places are near 1000 |
| parcel | a connected part of the tree of at most C√s nodes; the unit of the order | |
| end node | a node that cuts a parcel into small pieces, or has a neighbour outside its parcel or its stage | |
| piece | what is left of a parcel between end nodes | |
| near node | a node of a piece at most D steps below a node that has an end node as neighbour | |
| waiting leaf | a leaf placed only after its neighbour (its *parent*) has a number; its *slot* is that number | |
| inner node | every other node of a piece, other leaves included | |
| kept leaf | a waiting leaf set aside for repairs | |
| short length | the length of an edge between two numbers at the same end | 3–7 |
| test | a sum that says that what is free is still evenly spread | |
| mode | an error that the law of a stage cannot take up | too many low numbers |
| reserve A_R, Y_R, D_R | leaves, numbers and lengths in the interior kept for the finish | orange in the picture |
| loose A₁, Y₁, D₁ | much smaller second sets, for the longest lengths left over | |
| q | one node of even degree, placed as the last non-leaf; it sets the parity right | |

### 0.2 Constants, in the order in which they are chosen

We may take Δ ≥ 3 and δ ≤ ½. N = n−1.

| step | constant | choice | chosen after |
|---|---|---|---|
| 1 | γ = 1/10; λ = δ/8 | λ: share of the edges that go to waiting leaves; r = λ/(1−λ) | Δ, δ |
| 2 | C_λ, μ_λ | constants of the limit picture (§2.2) | λ |
| 3 | η | small against μ_λ, λ | 2 |
| 4 | ε; κ = 10ε, ω = ε/20 | ε small against η, μ_λ, 1/C_λ, λ | 3 |
| 5 | μ, ν (small), C (large) | depend on Δ and steps 1–4; μ and ν shrink, C grows from line to line | 4 |
| 6 | e₀ | how far a stage may be from the ideal one (Lemma 6) | 5 |
| 7 | c₂ | how fast the walk forgets (Lemma 7) | 5 |
| 8 | c₃ = min(c₂, γ)/4, c₄ = min(c₃, 1/1000)/2 | error of the tests; size of what a matching leaves | 7 |
| 9 | a = c₄/8 | about s^(1−a) kept leaves in a stage | 8 |
| 10 | c = min(10^(−6), a/(1000(Δ+1))), P_F, τ, τ₁ | P_F = (n\*)^c, τ = n^(−c/200), τ₁ = n^(−30c) (last stage only) | 9 |
| 11 | s₀ | the scale of the first stage | 1–9 |
| 12 | K, C₁, T, B, W, T₁ | the start (§4); T, \|B\|, \|W\| are bounded by a constant, T₁ = (Δ\|W\|)⁴ | 11 |
| 13 | n₀ | last | all |

"Right up to a power of s" means: with a relative error s^(−b), b > 0 depending on steps 1–9 only.

### 0.3 All random choices

| choice | thrown | who looks at it |
|---|---|---|
| label of each number u ≥ 1 | at the very beginning | all stages; fixed once it is typical (§3) |
| reserve and loose numbers and lengths Y_R, D_R, Y₁, D₁ | together with the labels | the last stage only. Earlier stages ignore them |
| side of each parcel | after the start and the order are fixed (they depend on the labels) | the counts in §7.1; fixed once typical |
| which surplus numbers change their label | at the start of a stage | a good choice exists and is fixed (§7.1) |
| the draw of the pieces | in each stage | positive probability; one outcome is fixed |
| thinning and matching (Theorem EGJ) | after the pieces | the same |
| reserve / loose / main, for each waiting leaf of the last stage | after the pieces of the last stage | the same |

Only the first three need a sum of probabilities. In each stage the later ones succeed with positive probability from *any* state, so the stage is used as a plain statement.

### 0.4 Quoted theorems

* **Theorem SW** ([the finish](switches_B_31dec.md), Theorem 1 there). Stated in full in §8.7, where its hypotheses are checked.
* **Theorem EGJ** (Ehard, Glock, Joos, Theorem 1.2, as quoted [there](switches_B_31dec.md), with r = 3, δ = ½). *For D large: let 𝓗 be a 3-uniform hypergraph with maximum degree ≤ D, any two vertices together in at most D^(1/2) edges, at most exp(D^b) edges (b > 0 absolute), and 𝓦 at most exp(D^b) weight functions ω ≥ 0 on the edges with ω(E) ≥ max ω·D^(3/2). Then some matching M has ω(M) = (1±D^(−1/900))ω(E)/D for all ω ∈ 𝓦.*
* **Steinitz's lemma.** *Vectors v₁, …, v_p in ℝ^d with entries at most 1 in size and sum 0 can be ordered so that every partial sum has entries at most d in size.*
* The inequalities of Chernoff, McDiarmid and Azuma.

## 1. The line, the stages, the plan

**The corner.** A path of 2T nodes, T a constant, is numbered back and forth: 0, N, 1, N−1, …. It uses the numbers 0, …, T−1 at both ends and the 2T−1 longest lengths. Put N₁ = N−2T and

> low u: the number T+u; high u: the number N−T−u; place z: the length N₁−z.

An edge from low x to high y has the place **x+y**. Free are the numbers 0 ≤ u ≤ N₁ (low u is high N₁−u) and the places −1 ≤ z ≤ N₁−1. A path node has u = −i, 1 ≤ i ≤ T; i is its *depth*. From now on "number" and "place" are meant in these coordinates.

**Stages.** s_j = s₀(1+κ)^j, j ≥ 0. Stage j uses all places in [s_j, s_{j+1}). *Ordinary stages* are those with s_j < N₁/200. The first j with s_j ≥ N₁/200 is the **last stage**; it uses all the rest.

**Units.** A number is written s(½+εu), a place s(1+εv). Then x+y = z reads u+u′ = v, and the places of a stage are 0 ≤ v < 10.

**Plan.** §2: a law on the line that repeats itself from scale to scale. §3: coins. §4: an order of the tree in which every beginning has few open edges; the start. §5: the law of a stage computed exactly for what is really there. §6: random placing by this law. §7: an ordinary stage: law, placing, matching, and what is left over is pushed inwards. §8: the last stage, where the reserve takes what is left over and Theorem SW matches the reserve.

**The node q.** If every node that is not a leaf has odd degree, there is no q. Otherwise q is one node of even degree that is not a leaf, fixed now. q and its neighbours are kept out of everything until the last stage. Let F₀ be the tree without them: a forest with at most Δ² components.

## 2. The ideal laws

### 2.1 The growing law

At every place z > 0 put one edge: with probability 1−λ an *inner edge* with ends z(½−ξ), z(½+ξ), ξ uniform on [−ε, ε]; with probability λ a *leaf edge*, parent on z(½−ζ), leaf on z(½+ζ), ζ = h+ξ, either end being the parent's with probability ½.

**Lemma 1.** *For ε small there is h with 0 < h ≤ 8ε²/λ ≤ ω such that at every distance t > 0 from each end the numbers are used exactly once, counting an inner end as ½ and a leaf as 1.*

*Proof.* If z has density 1, then zv has density 1/v. So at one end inner edges have ends of density (1−λ)E[1/(½+ξ)] = 2(1−λ)m, m = E[1/(1+2ξ)], 1 < m ≤ 1+2ε²; leaves have density λE[1/(1+2h+2ξ)]. Wanted is G(h) := (1−λ)m+λE[1/(1+2h+2ξ)] = 1. G is continuous and falls; G(0) = m > 1; and E[1/(1+2h+2ξ)] ≤ (1+2ε²)/(1+2h), so G(8ε²/λ) < 1. ∎

*Places below s use s numbers, s/2 at each end* (one number for each place, and symmetry).

### 2.2 The law of an ordinary stage

In this section s = 1. Let α = ½−ε−h, β = (1+κ)(½+ε+h), I = [α, β]; the **core numbers** are I° = [α+4ω, β−4ω], and the **core** is

> R = {(x, y): x low, y high, x, y ∈ I°, x+y ∈ [1, 1+κ), |x−y| ≤ 2(ε−2ω)(x+y)}.

*The limit picture.* In the units u, v, as ε → 0 and h/ε → 0: inner ends have v uniform on [0, 10) and u = v/2+ξ′, ξ′ uniform on [−1, 1]. So numbers u ∈ [−1, 6] occur, with a density that is a trapezoid with slopes on [−1, 1] and [4, 6]. I° is [−0.8, 5.8], and R is |u−u′| ≤ 1.8, 0 ≤ u+u′ < 10. C_λ, μ_λ are constants of this picture.

**Lemma 2.** *There are functions, the same at both ends:*
* *U on I with μ ≤ U ≤ 1, U = 0 outside, Σ_j U(t/(1+κ)^j) = 1 for all t > 0, and U ≤ 1−μ where two terms are positive (never more than two are);*
* *c with μU ≤ c ≤ (1−μ)U, and i on [1, 1+κ) with μ ≤ i ≤ 1−μ;*
* *bounded, piecewise Lipschitz kernels K_I(x, y) ≥ 0 (x low, y high) and K_L(x→y) ≥ 0 (parent x, leaf y, at opposite ends), on x+y ∈ [1, 1+κ), with*

> ∫K_I(x, y)dy = 2c(x), ∫K_L(x→y)dy = rc(x), ∫K_L(x→y)dx = U(y)−c(y); at place z inner edges i(z), leaf edges 1−i(z);

* *all kernels are ≥ μ on R; and each x ∈ I has a set of measure ≥ μ of partners in I° on which they are ≥ μ.*

*Proof.* **(a) Restriction.** Take the edges of 2.1 with places in [1, 1+κ). At one end let 2c\*, p\*, l\* be the densities of inner ends, parents and leaves, U\* = c\*+l\*. By Lemma 1 ΣU\*(t/(1+κ)^j) = 1. Counting by places, ∫c\* = (1−λ)κ/2 and ∫p\* = λκ/2, so ∫p\* = r∫c\*. Parents sit lower than inner ends by hz, so p\* is not rc\*, but

> |p\*−rc\*| ≤ C_λε, d := ∫t(rc\*−p\*)dt = (λ/2)h∫z dz = λhκ(1+κ/2)/2.  (2.1)

**(b) Exchange with the neighbour stage.** Let O = [α, β/(1+κ)], the overlap with the stage before. Let q on O have four bumps, odd about the centre: +1 on the first 4ω, −1 on the last 4ω, and nearer to the centre first − then +, with ∫q = ∫tq = 0 and |q| ≤ 2. This stage gets ηq more, the one before ηq less; so in all it gets ηQ, Q(t) = q(t)−q(t/(1+κ)). Q is +1 on the two **outer zones** (the first 4ω and the last 4ω(1+κ) of I), ∫Q = ∫tQ = 0, and ΣQ(t/(1+κ)^j) = 0. Put U = U\*+ηQ. In the last 4ω of O the share is at most 1−η; in the rest of O outside the first 4ω, U\* is at most 1−μ_λ. So U is as claimed.

**(c) Two slopes.** Let c = c\*+½ηQ+τ₁U\*·(t−t̄), t̄ the mean of U\*, and i = 1−λ+τ₂(z−z̄). The counts do not change. Wanted are, over both ends,

> ∫2c·t = ∫i·z, ∫rc·t+∫(U−c)·t = ∫(1−i)·z.  (2.2)

With V = ∫U\*(t−t̄)² and V_z = ∫(z−z̄)² these say 4τ₁V = τ₂V_z and 2d+2(r−1)τ₁V = −τ₂V_z. So τ₁ = −d/((r+1)V), τ₂ = 4τ₁V/V_z. As V, V_z ≥ μ_λκ³ and λh ≤ 8ε², both changes are at most C_λε.

**(d) Outer zones.** For x in an outer zone the three wanted sums (inner, parent, leaf) are larger than the present ones, by an amount between ¼η·min(1, r) and 2η: the exchange gives at least ½η·min(1, r), and (a), (c) change this by C_λε. Add the missing amount to pairs (x, y), evenly over y at the other end with u ∈ [1.2, 4] if x is near α, u ∈ [−0.7, 3] if x is near β. These y are core numbers and x+y is due. Now all sums at the outer zones are right, and x has its partners with kernels ≥ μ.

**(e) The core.** What is still wrong is a function b on core numbers and places, |b| ≤ C_λ(η+ε), piecewise Lipschitz. *It is orthogonal to the modes of Lemma 5,* which are the functions affine on each kind with sum 0 on every edge. Extend such a mode by the same formula to outer numbers; it has sum 0 on every edge, the outer ones too. So its product with (wanted−present) is its product with the wanted sums, and that is 0 by the counts and (2.2); and at outer numbers wanted = present. By Lemma 5, in the form with all numbers present and integrals for sums, there is f on core numbers and places with |f| ≤ C_λ(η+ε), such that adding f(x)+f(y)+f(z) to the kernels on R makes every sum right (as in Lemma 6, "Solving"). On R they were at least μ_λ (h ≤ ω: the shifted band of the leaf edges contains R). For η, then ε, small they stay ≥ μ_λ/2. f is piecewise Lipschitz, being b minus integrals of a bounded function, divided by a piecewise Lipschitz degree. ∎

*By number:* [`law.py`](check_leafy_B/law.py) carries this out. At ε = 0.001 and 0.0003 the least kernel on R is at least 0.52 of what it was, for λ = 1/16, ¼ and η = λ/60, λ/10; at ε = 0.005, λ = 1/16 at least 0.34.

### 2.3 The law of the last stage

s = s_j ≥ N₁/200. Now a number is just x ∈ [0, N₁], low x and high N₁−x at the same time, and an edge {x, y} has length |x−y|. Let t(x) be the distance from the nearer end and f(x) = Σ_{i≥j}U(t(x)/s_i): the share of numbers with label ≥ j. f is 0 for t < αs, ≥ μ from there on, and 1 for t ≥ 0.6s. Put s₊ = (1+κ)s, w = εs₊.

> **Core of the last stage:** pairs x < y with 1 ≤ y−x ≤ N₁−s, |x+y−N₁| ≤ 1.8εz for z = N₁−(y−x) ≤ s₊ and ≤ 1.8w after, both at distance ≥ (α+4ω)s from both ends.

**Lemma 3.** *There are c with μf ≤ c ≤ (1−μ)f, i(z) with μ ≤ i ≤ 1−μ, and bounded piecewise Lipschitz kernels K_I (symmetric), K_L, in units of s, with*

> inner ends 2c, parents rc, leaves f−c at every number; inner edges i, leaf edges 1−i at every place z ∈ [s, N₁);

*all kernels are ≥ μ on the core, and each number with f > 0 has a set of measure ≥ μs of core numbers as partners with kernels ≥ μ.*

*Proof.* **Constant width.** For z ≥ s₊ put at place z edges from low z/2+ξ to high z/2−ξ, ξ uniform on [−w, w], share 1−λ inner, λ leaf edges, either side the parent's with probability ½. Let Φ(t) = P(t−ξ ≥ s₊/2). Away from the middle the low ends at t have density 2(1−λ)Φ for inner edges, λΦ for parents and λΦ for leaves. *In the middle* the number N₁/2+d is a low end when z = 2(N₁/2+d−ξ) < N₁, that is ξ > d, and a high end when ξ < d; the two chances add up to 1. **So there too each number is used exactly once.**

**The junction.** For z ∈ [s, s₊) take the growing law of 2.1. Compare all this with the growing law on all of [s, ∞), which uses the number at t with the share f\* = ΣU\*(t/s_i), i ≥ j; and f = f\*+ηq(t/s), as the later parts of the exchanges cancel. For places ≥ s₊ the two laws have at t the shares Φ(t) and f\*(t/(1+κ)); these differ by at most C_λε, and both are 1 from u = 6.1 on. So with c\*, p\*, l\* the present inner ends (halved), parents, leaves:

> f = c\*+l\*+ηq+E, |E| ≤ C_λε, E = 0 for u > 6.1, ∫E = 0;  p\*−rc\* is as in (2.1), and 0 for u > 6.1.

(∫E = 0: places below s use s/2 numbers at each end in the growing law, so ∫f\* = N₁−s; and the present law uses one number for each of its N₁−s places.)

**The block core.** Take the core pairs with both numbers at u ≤ 8.5 (counted from their own end) and place v < 16. Each core number up to 8.5 and each place v < 16 has a share of partners in it: u = 8.5 those from 6.7 to 7.5, a place just below 16 the pairs between 7.5 and 8.5. So Lemma 5 for an ordinary stage holds on it, with the same proof and constants of the limit picture. Its modes are those of an ordinary stage, the slope included.

Put c = c\*+½ηq+τ₁·(slope on u ≤ 8.5), i = 1−λ+τ₂·(slope on v < 16), both slopes with integral 0. As in 2.2(c), with the moment of E added to d, two equations fix τ₁, τ₂, and the changes are ≤ C_λε. Treat the lower outer zone as in 2.2(d). What is still wrong has size C_λ(η+ε), is 0 at outer numbers, at u > 8.5 and at v ≥ 16, and is orthogonal to the modes of the block core. So 2.2(e) works on the block core. Numbers and places further in keep the law of constant width. ∎

*By number* ([`law.py`](check_leafy_B/law.py)): least kernel at ε ≤ 0.001 at least 0.55 of what it was; at ε = 0.005, λ = 1/16 still 0.28.

## 3. The coins, and "typical"

*Labels.* Each number u ≥ 1 at each end gets label j ∈ ℤ with probability U(u/s_j), independently (for numbers beyond the middle this is not needed; there the label is "≥ last"). u = 0 gets the label −1. Numbers with label < 0 are called **early**; they lie in 0 ≤ u ≤ s₀, and there are s₀+O(s₀^(2/3)) of them at both ends together.

*Reserve and loose sets.* Let j be the last stage, s = s_j, and

> N\* = [q₀, N₁−q₀], q₀ = ⌈0.6s⌉, n\* = |N\*|, H₀ = ⌊(n\*−1)/2⌋, g(x) = number of y ≠ x in N\* with |x−y| ≤ H₀, G(ℓ) = 2(n\*−ℓ).

So n\*/3 ≤ g ≤ n\* and n\* ≤ G ≤ 2n\*. Independently:
* x ∈ N\* is in **Y_R** with probability τg(x)/n\*; a length ℓ ≤ H₀ is in **D_R** with probability τG(ℓ)/n\*. (These are the probabilities of Theorem 2 of SW.) Both means are (τ/n\*)·(number of ordered pairs at distance ≤ H₀);
* a number with label ≥ j, not in Y_R, is in **Y₁** with probability τ₁; a length ℓ ≤ 0.9n\*, not in D_R, is in **D₁** with the probability, at most 2τ₁, that gives D₁ the mean of Y₁. *No length above 0.9n\* is in D_R or D₁.*

All numbers of N\* have label ≥ j, as f = 1 there. **Earlier stages ignore these sets**: if they happen to use some of their elements in advance or as short lengths, these are lost for the last stage.

**Typical.** Consider sums over one parameter x in an interval of length ≤ 4s, with a weight from a fixed finite list of piecewise Lipschitz functions of x/s and the shifts, the parameters running over all whole numbers or over those of one given parity, of a product of at most 90 conditions "the number (or length) ±x+d_i has a given label, or a label ≥ j, or is, or is not, in Y_R, Y₁, D_R, D₁"; and in the last stage the same with two parameters and conditions on ±x±x′ (halved)+d_i. For all integer shifts d_i the sum is within s^(2/3) (two parameters: s^(5/3)) of its mean, for all stages. One coin changes a sum by O(1) (or O(s)), so by McDiarmid this fails at scale s with probability at most exp(−s^(1/4)) for large s. The sum over all scales is small for large s₀. In the last stage with sets of density τ, τ₁ the means are far larger than s^(2/3), s^(5/3), since c is tiny. *So fix a typical outcome.* In particular

> (T) for each interval A ⊂ I°s of length ≥ ωs/64 and all d, d′ with A+d, A+d′ ⊂ I°s, at least νs numbers x ∈ A have x, x+d, x+d′ all with label j.

## 4. The order of the tree, and the start

### 4.1 An order with few open edges

**Lemma 4 (order).** *Let F be a forest with n_F nodes, degrees ≤ Δ, at most m₀ components, some of its nodes marked, and t₀ ≥ C(Δ), m₀ ≤ √n_F. Its nodes can be ordered and cut into connected parcels so that for every s: the first s nodes have at most C(√s+m₀+t₀) edges to the later ones, and meet at most C(√s+m₀+t₀) parcels, each of at most C√s nodes; and the number of marked nodes among them is (share in F)·s, up to C(s/√t₀+√s+t₀). (C depends on Δ.)*

*Proof.* Let S₀ be all nodes. Given S_k with n_k > t₀ nodes, cut each component of F[S_k] into connected pieces of at most Δ√n_k nodes, all but one per component with at least √n_k nodes (cut off a deepest node whose remaining subtree is that large). If q_k is the number of components, there are p_k ≤ √n_k+q_k pieces. Give a piece the vector (nodes, marked nodes, edges to nodes outside S_k, 1). Divide each coordinate by its largest possible value Δ√n_k, Δ√n_k, Δ²√n_k, 1. By Steinitz the pieces can be ordered so that each beginning has in each coordinate its fair share up to a constant number of these units. S_{k+1} consists of the first ⌊n_k/2⌋ nodes; this cuts at most one piece, which adds at most Δ√n_k components and Δ²√n_k edges. S_{k+1} is then ordered anew inside itself. The last S_k with at most t₀ nodes is taken in any order, each node a parcel. The parcels are the pieces of level k outside S_{k+1} (of a cut piece, its components).

*Components:* q_{k+1} ≤ (½+C/√n_k)p_k+C√n_k. As ½ < 1/√2 and Π(1+C/√n_k) is bounded, q_k, p_k ≤ C(√n_k+m₀2^(−k)). *Edges out of S_k:* those between pieces form a forest on the pieces, so b_{k+1} ≤ (½+C/√n_k)b_k+p_k+C√n_k, b₀ = 0, hence b_k ≤ C(√n_k+m₀(k+1)2^(−k)). For n_{k+1} < s ≤ n_k the first s nodes have at most b_k+p_k+C√n_k ≤ C(√s+m₀) edges out (for s ≤ t₀: at most Δt₀ more), and meet at most Σ_{i≥k}(p_i+C√n_i)+t₀ ≤ C(√s+m₀)+t₀ parcels. *Marked nodes:* the share in S_{k+1} differs from that in S_k by C/√n_k; these add up to C/√t₀; inside a level the error is C√n_k. ∎

*Windows.* If s ≥ t₀², a window of at least νs nodes that ends at position ≤ Cs has the share of F up to o(1), as t₀ → ∞. The complement of a beginning too.

### 4.2 A short path with many branch nodes

**Lemma 4′.** *For all K, Δ, δ′ there is m₀ such that every tree with degrees ≤ Δ, at least δ′n leaves and n ≥ m₀ nodes contains a path with at most m₀ nodes, K of them of degree ≥ 3.*

*Proof.* Forget the nodes of degree 2. This gives a tree R whose nodes are the leaves and branch nodes, at least δ′n of them, its edges being the bare stretches. At most n/C₁ stretches have more than C₁ inner nodes. Cut these: at most n/C₁+1 parts, so one has at least δ′C₁/2 nodes of R. If δ′C₁/2 ≥ Δ^(K+3) it contains a path with K+2 nodes of R; its K inner nodes are no leaves of R, so branch nodes. The stretches on it have at most C₁ inner nodes. ∎

### 4.3 The start

F₀ has at least δn−Δ leaves of the tree and at most Δ² components; so one component has a leaf share of at least δ/(2Δ²) and size → ∞. Take K = 100Δs₀² and in this component the path P of Lemma 4′, one end node more or less so that it has 2T nodes; number it as in §1. A branch node of P has a neighbour in F₀ outside P; call such an edge a **slot**, its depth that of the branch node. At one end, say the low one, there are at least K/2−1 slots, so at least 48Δs₀² with different depths **i ≥ s₀²**.

* **(a) The places z = −1, 0, …, s₀−1,** one after the other: take an unused slot of depth i ≥ s₀² such that high z+i is free, and give high z+i to the neighbour outside P. Each earlier step spoils at most two slots.
* **(b) The early numbers.** For each one, u, take an edge of F₀ with both ends more than 4 steps from all nodes used so far; put one end on u and the other on a number g ∈ [s₀², 3s₀²] at the opposite end with g and the place u+g free. Each earlier step spoils O(1) values g, and there are O(s₀) steps.

Let B be the set of nodes placed. Now all places below s₀ and all early numbers are used; everything else that is used, at most 4s₀ elements, is ≥ s₀²−1. All edges between nodes of B have lengths, all different: P by its numbering, those of (a), (b) by the places; further edges between nodes of B do not exist, as (a) uses neighbours of different path nodes and a tree has no cycle, and the edges of (b) are far apart.

### 4.4 The order of the rest

Let S be the union of the smallest subtrees of the components of F₀ that contain the nodes of B there, Z the nodes outside B with three or more neighbours in S (|Z| ≤ |B|, since the ends of S are in B), and W the set B ∪ Z with all neighbours in F₀. |W| is bounded by a constant.

**A component X₀ of F₀−W has at most two edges to W.** *Proof.* If X₀ misses S, it hangs at the connected set S ∪ W (in its component of F₀) by at most one edge. If it meets S, then X₀ ∩ S is connected and each of its nodes has exactly two neighbours in S; so it is a stretch of a path, with two edges in S to nodes outside X₀. A further edge from X₀ to a node of W, or one to a node outside S, would close a cycle. ∎

F₀−W has at most Δ|W|+Δ² components. Those in which leaves (of the whole tree) have a share below δ/2 contain together at most δn/2 leaves. So one of the others, X₀, has at least δn/C nodes, C a constant depending on s₀. Order X₀ by Lemma 4 (m₀ = 1, t₀ = ⌊√s₀⌋), and let **X₁** be its first T₁ = (Δ|W|)⁴ nodes. Then order the rest F₀−B−X₁ by Lemma 4 with t₀ = ⌊√T₁⌋; it has m₀ ≤ C√T₁ components (X₁ has at most C√T₁ edges out), and the leaf share of the rest is ≥ δ−o(1), as B and X₁ have constant size. **The order is: X₁, then the rest.** For every s ≥ s₀:

> **(O)** the first s nodes have at most C√s edges to later nodes of the order; they meet at most C√s parcels, each of at most C√s nodes; windows of ≥ νs nodes, and what comes after a beginning of ≤ n/100 nodes, have a leaf share ≥ δ/2−o(1). Nodes with a neighbour in B come only at s ≥ T₁, and there are at most s^(1/4) of them; T ≤ s^(1/4) then.

*(The constant C does not depend on s₀.)* Inside a parcel take the nodes in an order in which each beginning is connected.

**Sides.** Each parcel throws a fair coin that says which of its two colours is at the low end. In each beginning of s nodes the numbers of low and high nodes, and of leaves with low and with high neighbours among those that can wait (§7.1), agree up to s^(4/5): the sum of the squares of the parcels' sizes is at most C√s·s, so this fails with probability at most exp(−s^(1/20)). *Fix a typical outcome.*

## 5. The exact law of a stage

### 5.1 The modes

**Lemma 5.** *(Ordinary stage.) Let N_l, N_h be the core numbers with label j at the two ends, and Z₀ all places due. For F on N_l, G on N_h, g on Z₀ let 𝓠 = (1/s)Σ(F(x)+G(y)+g(x+y))² over the pairs of R with both numbers present. Then there are a, b₁, b₂ with F ≈ ax+b₁, G ≈ ay+b₂, g ≈ −az−b₁−b₂, the sum of all squared differences being ≤ C𝓠. For leaf edges, with functions for parents and for leaves at each end and one g, the same holds with one slope and four constants, one relation between them:* **4 modes; for inner edges 3.**
*(Last stage.) For the core of §2.3, the numbers with label ≥ j and all lengths ≤ N₁−s: for inner edges, 𝓠 of F(x)+F(y)+g(|x−y|), F ≈ b, g ≈ −2b:* **1 mode.** *For leaf edges, F(parent)+G(leaf)+g(length): three constants with sum 0:* **2 modes.** *(C depends on ε.)*

*Proof.* Write s(x, y) for the sum at a pair and S = Σs(x, y)² = s𝓠. *One square.* Let A, B be intervals of length w₀ = ωs/2 with A×B ⊂ R. For x, x+d ∈ A present and |d| ≤ w₀/2 put h_d(x) = F(x+d)−F(x). As (x+d)+(y−d) = x+y, for y, y−d ∈ B present

> h_d(x)−h_d(x′) = s(x+d, y−d)−s(x, y)−s(x′+d, y−d)+s(x′, y).

By (T) there are ≥ νs such y. Square, average over y, add over x, x′, d: each s(·,·)² occurs at most Cs² times, so Σ_dΣ_{x,x′}(h_d(x)−h_d(x′))² ≤ CsS. With G₀(d) the mean of h_d (over ≥ νs values x)

> Σ_dΣ_x(h_d(x)−G₀(d))² ≤ CS.  (5.1)

*G₀ is nearly linear.* For d, d′ ≥ 0, d+d′ ≤ w₀/2, average h_d(x)+h_{d′}(x+d) = h_{d+d′}(x) over the ≥ νs numbers x with x, x+d, x+d+d′ present: Σ_{d,d′}(G₀(d)+G₀(d′)−G₀(d+d′))² ≤ CS. So some H between w₀/8 and w₀/4 has Σ_{d≤H}(G₀(d+H)−G₀(d)−G₀(H))² ≤ CS/s. Let ḡ(d) = (1/H)Σ_{1≤h≤H}(G₀(d+h)−G₀(h)). Then Σ_{d≤H}(ḡ(d)−G₀(d))² ≤ CS/s, ḡ(0) = 0, and ḡ(d+1)−ḡ(d) = (1/H)(G₀(d+1+H)−G₀(d+1)) = (1/H)(G₀(H)+r_d), Σr_d² ≤ CS/s. So with a = G₀(H)/H: |ḡ(d)−ad|² ≤ CS/s², and Σ_{d≤H}(G₀(d)−ad)² ≤ CS/s.
With (5.1): Σ_{x, d≤H}(F(x+d)−F(x)−ad)² ≤ CS. So on an interval of length H/2 the function F−ax is constant up to a total squared error CS/s = C𝓠. Boundedly many such intervals, overlapping in ≥ νs present numbers, cover A. The same for G on B, with a slope a′; and h_d(x)+G(y−d)−G(y) = s(x+d, y−d)−s(x, y) gives (a−a′)² ≤ CS/s⁴, so a′ may be replaced by a.
*All of R.* Every point of R lies in such a square, and boundedly many squares, each overlapping the next in a square of side w₀/2, cover R (checked in [`ranges.py`](check_leafy_B/ranges.py), also for the block core of §2.3; where the width is constant it is clear); so the constants agree. Each place has ≥ νs pairs, and g is the mean of s−F−G over them.
*Leaf edges:* parent low and parent high give two such systems with the same g; so the slopes agree, and the sums of the two constants agree.

*Last stage.* With low coordinate x and high coordinate N₁−y the same squares are used, chained up to lengths near 1: their number is a constant depending on ε. In real numbers, inner edges, x < y: F ≈ ax+b₁ on numbers used as lower ends, F ≈ −ay+b₂ as upper ends, g ≈ aℓ−b₁−b₂. In the interval of length w/2 around N₁/2 numbers are both. So a ≈ −a there, that is a ≈ 0, and b₁ ≈ b₂. For leaf edges with parent below: F ≈ ax+b₁, G ≈ −ay+b₂, g ≈ aℓ−b₁−b₂; with parent above: F ≈ a′x+b₃, G ≈ −a′y+b₄, g ≈ −a′ℓ−b₃−b₄. The lengths are the same, so a′ ≈ −a and b₁+b₂ ≈ b₃+b₄; and near N₁/2 numbers are parents in both ways, so a ≈ a′: a ≈ 0, b₁ ≈ b₃, b₂ ≈ b₄. ∎

*By number* ([`modes.py`](check_leafy_B/modes.py), random sets of density 0.7): exactly 3 and 4, and 1 and 2 zero modes; 3 and 4 if the last band is stopped before the middle; the next eigenvalue does not fall when the number of points is doubled twice.

**Stability.** *Lemma 5 stays true, with 2C and the modes restricted, for f orthogonal to the modes, if up to e₀s numbers and places are taken away and up to e₀s core numbers are added, e₀ small.*
*Proof.* *Adding.* An added number v has ≥ μs pairs with typical numbers (typicality holds for all shifts). Let k be the mode near f on the old elements. For such a pair e = {v, y, z}: (f_v−k_v)² ≤ 3s(e)²+3(f_y−k_y)²+3(f_z−k_z)². Average over the pairs and add over v; each y or z is met by at most e₀s added v, so the sum is at most C𝓠. *Taking away.* Let f on what is left be orthogonal to the restricted modes. Extend it by 0 to the lost elements; it is orthogonal to the full modes, so ‖f‖² ≤ C𝓠_full(f). An element is in at most Ce₀s pairs with a lost one (its lost pairs), so 𝓠_full(f) ≤ 𝓠(f)+Ce₀‖f‖². ∎

### 5.2 The law

*Notation for both kinds of stages.* The **class** of a number is its end in an ordinary stage; in the last stage there is one class. m(x) is the number of inner nodes in the class of x. ℓ(x, y) is the length (or place) of the pair. X is the set of free numbers due, Z that of free places due.

**Lemma 6 (exact law).** *There is e₀ > 0 such that for large s the following holds. X and Z differ from the typical sets (numbers with label j, or ≥ j; all places due) in at most e₀s elements, added ones being core numbers.*
*(Ordinary.) Let m_l, m_h, M, n_l, n_h be whole numbers within e₀s of the ideal ones with* |X_l| = m_l+n_l, |X_h| = m_h+n_h, |Z| = M+n_l+n_h. *(n_l: leaves that go to the low end.) Put ϱ(x) = M/m(x), v(x) = (n_h/m_l)c(x) for low x, (n_l/m_h)c(x) for high x.*
*(Last.) Let m, M, n_L be within e₀s of the ideal ones with* |X| = m+n_L, |Z| = M+n_L, *and p₀ a given function on X, 0 ≤ p₀ ≤ e₀. Put ϱ = 2M/m, v(x) = ((n_L+Σp₀)/m)c(x)−p₀(x).*
*Then there are c on X, i on Z, J_I symmetric and J_L ≥ 0 with*

> **(L)** Σ_{class}c = m(class); Σ_yJ_I(x, y) = ϱ(x)c(x); Σ_yJ_L(x→y) = v(x); Σ_xJ_L(x→y) = 1−c(y); at each place in Z inner edges i, leaf edges 1−i;

*μ ≤ c, i ≤ 1−μ; v ≥ μ; all J ≤ C/s; J_L is 0 or ≥ μ/s; J_I, J_L ≥ μ/s where the ideal kernels are ≥ μ.*

*Proof.* Start from c° = c/U (or c/f), the i of Lemma 2 or 3, and K(x/s, y/s)/(sU(x)U(y)) on the pairs present (values of K_L below a small constant are removed first). By typicality all sums are right up to e₁ = C(e₀+s^(−1/3)) plus the small constant, which we count in e₁.
*Counts.* Add constants O(e₁) to c in each class and to i, so that Σc and Σi = M are right. Then by the assumed equations Σv = Σ(1−c) = Σ(1−i) for each kind of leaf edges, and Σϱc = M at each end (last stage: 2M).
*The slope (ordinary stage only).* Wanted are also Σϱc·t = Σi·z and Σv·t+Σ(1−c)·t = Σ(1−i)·z, sums over both ends. Both are right up to Ce₁s². Add τ₁(t−mean) to c at each end: the sum of the two left sides changes by τ₁Σ(ϱ+v/c−1)(t−mean)², where ϱ+v/c−1 ≈ 1+r > 0, and the sum of the right sides, Σ_Z z, does not change. So some τ₁ = O(e₁/s) makes the sum of the equations right; then τ₂(z−mean) added to i makes the first right. The counts are not touched.
*Outside the core.* A number outside the core gets what it lacks, O(e₁) of either sign, evenly on its ≥ μs pairs with core partners and kernels ≥ μ.
*Solving.* What is still wrong is b = O(e₁) on core numbers and places, and orthogonal to all modes: in the ordinary stage as in 2.2(e), in the last stage because only counts are modes. The operator (Lf)(v) = (1/s)Σ_{e∋v}s(e) on the core pairs is symmetric, ⟨f, Lf⟩ = 𝓠(f), and by 5.1 (Stability) ‖f‖₂² ≤ C𝓠(f) for f orthogonal to the modes. So there is f with Lf = b and ‖f‖₂ ≤ C‖b‖₂ ≤ C√s·max|b|. *Single values:* (deg v/s)f_v = b_v−(1/s)Σ(the two other values), the last sum is at most (C/√s)‖f‖₂, and deg v ≥ μs. So |f| ≤ Ce₁. Add s(e)/s to J on the core. For e₀ small and s large all bounds hold. ∎

**This is why errors do not pile up:** the law of a stage needs the incoming error only to be below a constant; it takes it up completely. What goes out is the new error of §6.

## 6. Placing the pieces

This section is used in every stage. It is self-contained; the idea is that of Adamaszek, Allen, Grosu and Hladký.

### 6.1 What is given, and the draw

s, X, Z, and the law of Lemma 6. *End nodes* have numbers already. The **pieces** are trees with at most L = s^(1/2−γ) nodes, together the m inner nodes and M edges of the law, at most s^(1/2+1.2γ) pieces. The top node of a piece has at most one end node as neighbour, on a number g; at most one node of the piece has another end node as neighbour, below it, on g′ (it may be the top). There are no other edges between pieces and placed nodes. In an ordinary stage neighbours have opposite ends. For an end node on g let

> χ_g(y) = 1 if the place g+y is free, otherwise 0 (ordinary stage; such places are not due); χ_g(y) = ι(|y−g|) (last stage).

The pieces are placed in a fixed order. Let μ(x) be the share of the inner nodes in the class of x placed so far, μ_E that of the M edges. Put

> A(x) = 1−μ(x)c(x), B(ℓ) = 1−μ_Ei(ℓ), ι = 1/A or 1/B for an element of X or Z not used yet, ι = 0 once it is used (or not in X, Z).

As c, i ≤ 1−μ, **1 ≤ ι ≤ C for free elements: nothing runs low.**

*Free draw of a piece:* the top is on y with probability ∝ c(y)ι(y)[χ_g(y)]; a child of a node on x is on y with probability ∝ J_I(x, y)ι(y)ι(ℓ(x, y)); a node next to g′ gets the further factor χ_{g′}(y). **The piece is placed by the free draw conditioned on 𝒢: no number and no length is used twice in it.**

### 6.2 The tests

**Core tests** (sums over free y in a class; they have these values at the start, by (L)):

> Σ_y c(y)ι(y)/m = 1 for each class; F_x := Σ_yJ_I(x, y)ι(y)ι(ℓ(x, y))/(ϱ(x)c(x)) = 1 for x ∈ X; H_ℓ := Σ_{pairs with length ℓ}J_I(x, y)ι(x)ι(y)/i(ℓ) = 1 for ℓ ∈ Z.

**Side tests.** Sums over one parameter with terms ≤ P/s, or two with terms ≤ P/s², of products of at most 90 factors: bounded given functions, ι, χ, and V (below). A given element occurs in O(1) terms, or O(s). A term is left out if an element occurs twice in it, or if it has V(x) and ι(x) at the same number. (In the last stage a normaliser with χ_g can contain O(1) terms in which one length occurs twice; leaving them out changes it by O(1/s), which goes into ω.) There are s^(O(1)) of them. *We require that at the start each lies between ν and C, and P ≤ s^(c₃/4).* The aim for a side test is its own value at the start. Always among them are:
* (g) the normalisers with χ: Σcιχ_g/m, Σcιχ_gχ_{g′}/m, Σ_yJ_I(x, y)ι(y)ι(ℓ)χ_{g′}(y)/(ϱc(x));
* (D1) Σ_{y core}J_I(x, y)ι(y)ι(ℓ); (D2) for core x ≠ x′ of one class, |x−x′| ≤ ωs: sΣ_{y core}J_I(x, y)J_I(x′, y)ι(y)ι(ℓ(x, y))ι(ℓ(x′, y)); (D3) Σ_{x∈A}cι/m for a fixed division of the core numbers of each class into intervals of length between ωs/8 and ωs/4;
* (S1), for all x ∈ X, y ∈ X, ℓ ∈ Z, with w̄(x) = (waiting leaves with parent in the class of x)·c(x)/m(x):

> slot x: Σ_y J_L(x→y)/v(x)·ι(y)ι(ℓ); number y: Σ_x J_L(x→y)/((1−c(y))w̄(x))·V(x)ι(ℓ); length ℓ: Σ J_L(x→y)/((1−i(ℓ))w̄(x))·V(x)ι(y).

Here **V(x)** = (waiting leaves at the inner node on x, if there is one)+ρc(x)ι(x)/m(x), ρ the number of waiting leaves with parent in this class in pieces not yet placed. At the start V = w̄, so the tests (S1) are exactly 1.

*(D1)–(D3) are between ν and C at the start:* J_I ≥ μ/s on core pairs, two core numbers at distance ≤ ωs have ≥ μs common core partners, and all these sums are counts typical by §3, up to e₀s missing elements.

### 6.3 The walk forgets where it began

A time is **good** if all core tests are within s^(−2c₃) of 1 and all side tests within s^(−c₃) of their aims. Everything in 6.3, 6.4 is at a good time, for one piece. All normalisers are then ≥ ν/2, so **each node, given those before it, is on a given number with probability ≤ C/s.** (∗)

Let W(x, y) = J_I(x, y)ι(x)ι(y)ι(ℓ(x, y)), symmetric, and π\*(x) ∝ Σ_yW(x, y) = ϱc(x)ι(x)F_x on each class. With e the largest error of a core test, π\* = π(1±O(e)), **π(x) = c(x)ι(x)/m(x)**. If a node has law fπ\* and its child does not touch g′, the child has law f̄π\*, where f̄(y) is the average of f with weights W(·, y).

**Lemma 7.** *There is c₂ > 0, depending on Δ, δ, ε only, such that every node at least D = ⌈γ ln s/(2 ln Δ)⌉ steps below the last node with a factor χ on its path from the top (or in a piece with no such node, every node) has the law π(1±O(e+s^(−2c₂))).*

*Proof.* A top without χ has law ∝ cι, and averaging does not enlarge |f−1|. Otherwise f ≤ C after the node with χ, by (∗) and π\* ≥ ν/s on free numbers. Follow averages backwards: f after two steps at x″ is an average of f at x with weights Q(x″, x) = Σ_yW(x″, y)W(x, y)/(ΣW(x″, ·)ΣW(·, y)). By (D1) one step leads with probability ≥ ν into the core. By (D2) from a core number x two steps lead to each free x′ of its class with |x−x′| ≤ ωs with probability ≥ ν/s; by (D3) each interval A has π\*(A) ≥ ν. In an ordinary stage the core numbers of a class form one interval; in the last stage the core numbers form one interval through the middle. So with k₁ steps, k₁ a constant, every free core number x′ of a fixed class is reached with probability ≥ ν′/s, from every start. So the largest minus the smallest value of f shrinks by a factor 1−ν′ in k₁ steps, while ∫fπ\* = 1. After D steps |f−1| ≤ C(1−ν′)^(D/k₁−1) ≤ s^(−2c₂). ∎

(ν′ and k₁ come from (D1)–(D3), which contain no χ and no V. So c₂ depends on nothing chosen later.) *By number:* the second eigenvalue of two steps is about 0.6 for random ordinary stages, 0.9 for a last stage with w = N/12, and does not grow with the number of points ([`modes.py`](check_leafy_B/modes.py)).

**Near nodes** are those fewer than D steps below a node with a factor χ, that node included. A piece has at most 4Δ·s^(γ/2) of them, all pieces together at most **s^(1/2+2γ) = s^(0.7)**. For them we use only (∗).

### 6.4 The mean change of a test

Let the piece have k nodes, k′ of them near. By (∗): a given element is used with probability ≤ Ck/s; two given elements are both used with probability ≤ Ck²/s²+C/s, the last term only for elements used by one draw next to an end node; P(not 𝒢) ≤ Ck²/s+C/s ≤ Cs^(−2γ) < ½; one piece changes a test by at most CPk/s.

*Rates.* A node that is not near is on x with probability c(x)ι(x)/m·(1±O(e′)), e′ = e+s^(−c₂). An edge whose upper node is not near and whose lower node has no factor χ has (upper, lower) = (x, y) with probability

> π(x)·J_I(x, y)ι(y)ι(ℓ)/(ϱc(x)F_x)·(1±O(e′)) = W(x, y)/(ϱm)·(1±O(e′)),

and ϱm is M (last stage: 2M, both orders). So it has length ℓ with probability i(ℓ)ι(ℓ)H_ℓ/M·(1±O(e′)). All but at most C(1+k′) nodes and edges are of this kind. When the piece is placed, A(x) drops by c(x)/m for each of its nodes in the class, B(ℓ) by i(ℓ)/M for each of its edges. So for a free element the mean change of ι is ι·(relative drop − chance of being used) to first order, and this cancels up to

> C(e′k/s)·ι+C(1+k′)/s+Ck²/s².

*V.* For a free x let the piece have κ′ waiting leaves with parent in the class of x, and k₀ nodes in it. To first order the number of waiting leaves put on x has mean κ′cι/m; and x stays free with probability 1−k₀cι/m, when V becomes (ρ−κ′)cι/m·(1+k₀cι/m). The sum is ρcι/m = V: the first order cancels here too.

*Whole tests.* Multiply out; products of two changes are covered by the bound for two elements; conditioning on 𝒢 costs at most CPk/s·P(not 𝒢). With ω = P[(1+k′)/s+k²/s²+k³/s²]:

> core tests: |mean change| ≤ K₁e′k/s+ω (with P = 1); side tests: |mean change| ≤ CPe′k/s+ω.  (6.1)

K₁ depends on Δ, δ, ε only. *Sum of ω over all pieces:* P[s^(−1/2+1.2γ)+s^(−1/2+2γ)+CL/s+CL²/s] ≤ Ps^(−γ), as L² = s^(1−2γ) and Σk ≤ Cs.

### 6.5 The end of the draw

**Lemma 8 (placing).** *With positive probability all pieces are placed, all times being good.* So at the end the numbers and lengths used are all different, each side test is within s^(−c₃) of its value at the start, and ι(y) = 1/(1−c(y)), ι(ℓ) = 1/(1−i(ℓ)) for free elements of X and Z.

*Proof.* Let T\* be the first time that is not good. The sums of (change − mean change given the past) up to T\* are martingales with steps ≤ CPk/s, and Σ(CPk/s)² ≤ CP²L/s = CP²s^(−1/2−γ). By Azuma, with probability near 1 all s^(O(1)) of them stay below s^(−1/5). Then for core tests, up to T\*, e_i ≤ s^(−1/5)+s^(−γ)+CK₁s^(−c₂)+K₁Σ_{pieces before i}e·k/s, and Σk/s ≤ C, so by the discrete Gronwall inequality e ≤ C(s^(−γ)+s^(−c₂))e^(CK₁) < ½s^(−2c₃). For side tests the error is at most s^(−1/5)+CP(s^(−2c₃)+s^(−c₂)+s^(−γ)) < ½s^(−c₃). So T\* is good: a contradiction. At the end μ = μ_E = 1. ∎

## 7. An ordinary stage

**State at the start of stage j,** s = s_j:

1. All places below s and all numbers with label < j are used.
2. *In advance:* for each t ≥ s/4 at most C_a·t^(1−a) numbers and places in [t, 2t] that are due later are used. (C_a = C/κ.)
3. The nodes of B and the first nodes of the order are placed, except the kept leaves of stage j−1; all edges between placed nodes have different lengths.
4. At most s^(3/5) short lengths are used, all ≤ 4s.
5. For each end and each z ∈ [s, (1+5.1ε)s] at least νs^(1−a) kept leaves of stage j−1 have their parent at this end, on a number x such that the number z−x at the other end is free, has label > j, and lies in [½+4.1ε, ½+7ε]s. *(For j = 0 instead: at least 40s₀² slots of the start with different depths i ≥ s₀² are unused.)*

**Lemma 9 (stage).** *Let s₀ ≤ s < N₁/200. From a state at the start of stage j one gets to a state at the start of stage j+1 by placing the next nodes of the order.*

For j = 0 the start of §4 is such a state: its 4s₀ elements beyond s₀²−1 are far fewer than t^(1−a) for t ≥ s₀²/4, and there are no short lengths.

*Why point 2 passes on.* A stage uses in advance, all in [½s, 4s]: end nodes and their places, places of edges between pieces and end nodes: O(s^(0.7)); repairs: Cs^(1−c₄); the kept leaves of the stage before: Cs^(1−a). (In stage 0 the slots of the start also use at most Cs₀^(1−c₄) numbers z+i ≥ s₀²; for t ≥ s₀²/2 this is below t^(1−a).) An interval [t, 2t] is met by O(1/κ) stages. Nothing depends on what earlier stages did, so C_a is the same for all stages.

### 7.1 The nodes of the stage, and the counts

Take the next |Z|+⌈s^(1−a)⌉ nodes of the order, Z the free places due. (|Z| = κs+O(s^(1−a)).) **End nodes:** inside each parcel, all nodes with a neighbour outside the parcel or the window, or placed already; the nodes cut off when one repeatedly takes a deepest node with more than L remaining nodes below it; and the lowest common ancestors of all these. At most s^(1/2+1.1γ) by (O). The rest falls into pieces of at most L nodes. *A piece has at most one end node above its top and at most one below:* for two below, their lowest common ancestor would lie in the piece. At most s^(1/2+1.2γ) pieces.

*Leaves that can wait:* their neighbour is an inner node of the same parcel. At least a share δ/2−o(1) of the window can. Among those with low parent, and among those with high parent, choose ⌈λκs/2⌉ as waiting leaves and about ½s^(1−a) as kept leaves. All other nodes that are not end nodes are inner nodes. Let n′ be the number of inner nodes and waiting leaves, p that of pieces. Then n′−p = |Z|+O(s^(0.7)). Change waiting leaves into kept ones, or the reverse, until **n′−p = |Z|**. The edges inside pieces and at waiting leaves are n′−p.

*Are there as many numbers?* Imagine the end nodes and these n′ nodes placed. Let 𝒫 be the set of all nodes placed since the start B. The placed nodes always form a forest, so

> |𝒫| = (edges placed since the start)+(change of the number of components).

The edges have used: all places from s₀ to s_{j+1}, less those the start had used; the places used in advance; the short lengths. The components: at most C√s parcels are met; and a component of B is joined to another only by nodes of W, which come at s ≥ T₁ ≥ |B|⁴. So |𝒫| = s_{j+1}−s₀+O(C_as^(1−a)). On the other side the numbers with labels 0, …, j are s_{j+1}−s₀+O(s^(2/3)) (Lemma 1 and typicality; label changes so far were between neighbouring stages ≤ j). And 𝒫 fills all free numbers with labels < j, those used in advance, and is to fill those with label j. So

> **(free numbers with label j)−n′ = O(C_as^(1−a)).**

*This is a count from the first stage on, not from stage to stage; so it does not add up.* The same holds at each end separately, as sides and labels are typical, up to s^(4/5) more. *Move the surplus* σ at each end: if there are too many numbers, σ free ones with label j in [½+4.2ε, ½+5.8ε]s get the label j+1; if too few, σ free ones with label j+1 from the same interval get the label j. There are ≥ νs candidates, and they are core numbers of both stages. Choose them at random: then for each z the kept leaves counted in point 5 lose in the mean at most Cs^(1−a)·σ/(νs), and for a good choice at most s^(1−3a/2) for every z at once. So point 5 survives with ν/2.

Now with m_l, m_h, M = m_l+m_h−p, n_l, n_h: |X_l| = m_l+n_l, |X_h| = m_h+n_h, |Z| = M+n_l+n_h, exactly. All are within o(s) of the ideal values, by typical sides. X and Z are the typical sets up to O(C_as^(1−a)) elements.

### 7.2 End nodes

One after the other. An end node gets a free number y ∈ [1.2s, 1.9s] at the end its side asks for, such that for each placed neighbour on g: if g is at the other end, the place g+y is free; if at the same end, the length |g−y| is no short length used so far; and all these are different. If g is old (g = −i), then s ≥ T₁ and i ≤ s^(1/4), so g+y ≥ 1.1s > s_{j+1}. *Choices:* there are 0.7s numbers y, of which points 2, 4 and the steps before spoil at most C·C_as^(1−a). Short lengths arise only between parcels or at B: O(√s) in this stage, all ≤ 2s; over all stages a geometric sum, below s^(3/5) for s₀ large. They are far from the lengths N₁−z in use, z ≤ 4s ≤ N₁/50.

### 7.3 Inner nodes

Lemma 6 gives the law, §6 places the pieces. *To check:* the edges between pieces and end nodes have places g+y between 1.6s and 2.5s: not due. The tests (g) at the start: J_I ≥ μ/s or c ≥ μ on a set of ≥ νs numbers y, and χ excludes at most C·C_as^(1−a) of them; so they are between ν and C. *Side tests besides those of 6.2,* with V\*(x) = s^a·(kept leaves on x)+(its expected part for pieces to come), the analogue of V. V\* ≤ Cs^a =: P ≤ s^(c₃/4).

* (Q1) (1/s)Σ_xV\*(x)·1[condition], one end each: (i) for z ∈ [(1+5.1ε)s, s_{j+1}): z−x ∈ [½+4.1ε, ½+7ε]s free with label > j; (ii) for a number y ∈ [½+4.5ε, β]s: x ∈ [½+5.6ε, ½+5.8ε]s at the other end, x+y a free place; (iii) for z′ ∈ [s_{j+1}, (1+5.1ε)s_{j+1}]: z′−x ∈ [½+4.1ε, ½+7ε]s_{j+1} free with label > j+1.
* (Q2) for a number y with label j, u < 4.5: (1/s²)Σ_{z, y₂}V\*(z−y)V(z−y₂)ι(y₂)ι(z)1[(z−y₂, y₂) ∈ R], y₂ at the end of y with y₂ ≥ y+εs/2.

*They are at least ν at the start:* there V\* is a constant times c(x), and the conditions hold for ≥ νs values x, or νs² pairs; the elements missing are O(C_as^(1−a)). The ranges, in units u:
(i) x runs over [v−7, v−4.1], which meets the core [−0.8, 5.8] in a length ≥ 1; numbers with u ≥ 4.1 have label j+1 with chance ≥ μ. (ii) The place has v ≥ 10.1: not due. (iii) In units of stage j+1 x runs over [v′−7, v′−4.1], 0 ≤ v′ ≤ 5.1, and the core of stage j is [−5.8, 0.8]. (Q2): for y at u take x at u₁ ∈ [u+0.3, u+0.8] (u ≥ 0) or [−u+0.2, −u+0.7] (u < 0); then v = u+u₁ is due, and y₂ from u+0.5 to v/2+0.9 has length ≥ 0.2. All checked exactly for ε = 1/100, 1/1000, 1/10000 and h = 0, ω ([`ranges.py`](check_leafy_B/ranges.py)).

### 7.4 The leaves

Left are the waiting leaves, and as many numbers with label j, and as many places due. Triples (slot x, y, ℓ(x, y)), all free, with J_L > 0 get the weight w = J_L/(v(x)(1−c(y))(1−i(ℓ))), between μ/s and C/s. As w̄ = v here, by (S1) and Lemma 8 all sums of w at an element are 1±s^(−c₃). Keep each triple with probability ws/C. By Chernoff all degrees are (1±2s^(−c₃))s/C. Two elements are together in at most 2Δ triples. By Theorem EGJ **all but s^(1−c₄) elements of each kind are matched.** The weight functions ω_y (V\*(z−y) on the triples counted in (Q2)) have ω_y(E) ≥ νs² ≥ max ω_y·(Cs)^(3/2); so the matching contains, for each y, triples with total weight ≥ νs.

### 7.5 What is left over is pushed inwards

One step after the other; left over are at most s^(1−c₄) slots, numbers and places. In each step the choice is among at least νs^(1−a), and the steps before have spoiled at most Cs^(1−c₄); c₄ > a. So there is always a choice.

* **A slot** joins the kept leaves of this stage.
* **A place z.** Take a kept leaf with parent on x, with y = z−x as in point 5 (z ≤ (1+5.1ε)s) or (Q1)(i) (z larger), and give it y. *In stage 0* for small z take an unused slot of depth i ≥ s₀² with high z+i free, as in §4.3(a); do not use the at most two slots whose far node is a neighbour of X₀. The far node is taken out of the order; its other neighbours come at s ≥ T₁.
* **A number y with u ≥ 4.5.** Take a kept leaf of this stage with parent on x as in (Q1)(ii); give it y, with place x+y.
* **A number y with u < 4.5: a switch.** Take a kept leaf on x and a matched triple {x₂, y₂, z}, z = x+y, y₂ ≥ y+εs/2, as in (Q2). Give y to the kept leaf, with place z. Now y₂ and the slot x₂ are free: x₂ joins the kept leaves, y₂ is the new left-over number. After at most 12 switches u ≥ 4.5. *(In each step one triple of the matching or one kept leaf used before spoils O(1) choices for a given y.)*

**The kept leaves of stage j−1 that are still there,** at most Cs^(1−a), parents on x ≤ 0.6s: each gets a free number y ∈ [1.2s, 1.9s] at the other end with x+y a free place: ≥ 0.6s choices, Cs^(1−a) of them spoiled.

**The new state.** 1–4 are clear. *Point 5 for stage j+1:* by (Q1)(iii) at least 2νs^(1−a) kept leaves of stage j serve z′. The repairs have used Cs^(1−c₄) of them. The numbers z′−x lie in [½+9ε, ½+13ε]s; after the start of the draw this stage uses no numbers there (repairs: up to u = 7; the kept leaves of stage j−1: from 1.2s on). ∎

| quantity | size at scale s | does it add up over the stages? |
|---|---|---|
| used in advance | C_as^(1−a) | no: O(1/κ) stages reach a scale |
| nodes minus numbers | O(C_as^(1−a)) | no: counted from the first stage on |
| slope (parents and leaves against places) | O(C_as^(2−a)) | no: made 0 in each law |
| error of a law | s^(−c₃) | no: taken up by the next law |
| kept leaves | s^(1−a) | no: gone after one more stage |
| short lengths | O(√s) | yes, a geometric sum |

## 8. The last stage

s = s_j ∈ [N₁/200, (1+κ)N₁/200). All that is not placed yet belongs to this stage. "n" and "s" are of the same order; numbers are now x ∈ [0, N₁], lengths ℓ ≥ 1. We have the state of §7. Used in advance, or as short lengths, are at most Cn^(1−a) elements. Free are all other numbers with label ≥ j and all other lengths ≤ N₁−s. k₁ ≤ Cn^(1−a) kept leaves of stage j−1 wait.

### 8.1 End nodes

Take the whole rest of F₀ except the k₁ kept leaves, and the neighbours of q, as one parcel (a forest). End nodes: all nodes next to a placed node, all neighbours of q, the cut nodes for L = n^(1/2−γ), and lowest common ancestors. There are at most n^(1/2+1.1γ). q is not one of them. Each gets a free number y ∈ [N₁/4, 3N₁/4], not in Y_R or Y₁, such that its lengths to placed neighbours are free, different, and not in D_R or D₁. These lengths are ≤ 3N₁/4+T. All conditions together exclude at most Cτn values.

### 8.2 The counts

The pieces and the at most n^(1/2+1.2γ) edges between pieces and end nodes are as in §6. **Waiting leaves:** n_W = ⌈λ(N₁−s)⌉ leaves whose neighbour is an inner node of a piece (not an end node, not q). Every other node of a piece is an inner node; m is their number, M that of the edges inside pieces, k = deg q.

Every node without a number is an inner node, a waiting leaf, one of the k₁, or q. Every edge without a length lies inside a piece, at a waiting leaf, at one of the k₁, between a piece and an end node, or at q. The tree has N+1 nodes for the numbers 0, …, N, and N edges for the lengths 1, …, N. So

> free numbers = m+n_W+k₁+[q exists], free lengths = M+n_W+k₁+O(n^(1/2+1.2γ))+k[q exists].  (8.1)

Let X, Z be the free numbers and lengths outside reserve and loose sets. |Y_R| and |D_R| have equal means, |Y₁| and |D₁| too, and at most Cn^(1−a) of their elements are used. So |X|−m and |Z|−M are both n_W−|Y_R|−|Y₁|+O(n^(1−a)), and differ by at most n^(1−a/2). Move that many elements, numbers from X to Y₁ or lengths ≤ 0.9n\* from Z to D₁. Then **|X| = m+n_L, |Z| = M+n_L exactly, with one n_L.**

**The coins of the leaves.** For x ∈ X∩N\* let

> **χ(x) = (1−τg(x)/n\*)(1−τ₁), a_R(x) = τg(x)/(n\*χ(x))**,

and a_R(x) = 0 for x ∈ X outside N\*. χ(x) is the probability that x is in neither Y_R nor Y₁. *A parent sits on a number of X; this factor makes up for the numbers of N\* that are not in X.* (§10, item 1.) Let ψ(x) ≥ 0 be a bounded function of x and of coins of *other* numbers and of lengths, as in §3. The coins of x put it into X with probability χ(x) (up to the few elements used or moved), so both sums below have the same mean, and by typicality

> Σ_{x∈X}a_R(x)ψ(x) = Σ_{x∈N\*}(τg(x)/n\*)ψ(x)+O(n^(1−a/2)).  (8.2)

With ψ = 1: S_R := Σ_Xa_R = |Y_R|+O(n^(1−a/2)). **Choose θ by (1−θ)(n_W−S_R) = n_L.** Then θ(n_W−S_R) = n_W−S_R−n_L = |Y₁|+O(n^(1−a/2)), and |Y₁| is of order τ₁n = n^(1−30c), 30c < a/2. So τ₁/C ≤ θ ≤ Cτ₁. Put

> p₀(x) = (1−θ)a_R(x), v(x) = (1−θ)(w̄(x)−a_R(x)), w̄(x) = n_Wc(x)/m.

Then Σv = n_L, and v = ((n_L+Σp₀)/m)c−p₀ since (1−θ)n_W = n_L+Σp₀. p₀ ≤ 2τ is known before the law. X and Z are the typical sets up to Cτn < e₀s elements, and m, M, n_L are the ideal numbers up to Cτn. **So Lemma 6 applies** and gives c, i, J_I, J_L.

### 8.3 Inner nodes, then the leaves' coins

§6 places the pieces. *To check:* for the tests (g): for g ∈ [N₁/4, 3N₁/4] every length |y−g| is ≤ 3N₁/4 < N₁−s, so |y−g| ∈ Z for all but Cτn values y: the values at the start are between ν and C. The edges to end nodes use lengths of Z that are not among the M; at most n^(1/2+1.2γ), covered by ω in §6. *Side tests besides those of 6.2,* with **P := n^(200c) ≤ n^(c₃/4)**; p_R(x) := a_R(x)/w̄(x) ≤ Cτ:

* (R) for y ∈ Y_R, ℓ ∈ D_R, with w_R(x, y, ℓ) = n\*²/(τ²g(x)g(y)G(ℓ)):
 Σ_xV(x)p_R(x)w_R·1[|x−y| ∈ D_R]; Σ_{|x−y|=ℓ, x∈X, y∈Y_R}V(x)p_R(x)w_R (ordered pairs);
* (R2)–(R4): the counts in 8.7, divided by n or n² and by their density in τ, with V(x)p_R(x) for each new slot;
* (R0) for each y ∈ [0, N₁]: (τ²n)^(−1)Σ_xV(x)p_R(x)1[|x−y| ∈ D_R]; for each ℓ ≤ 0.9n\*: (τ²n)^(−1)Σ_xV(x)p_R(x)1[x+ℓ or x−ℓ ∈ Y_R];
* (K) for each ℓ ∈ Z, ℓ > 0.9n\*: (τ₁n)^(−1)Σ_xV(x)1[x+ℓ or x−ℓ ∈ Y₁].

*Their values at the start.* V = w̄ there, so V(x)p_R(x) = a_R(x), **which does not contain the law.** So they are typical sums of §3. (R): the numbers y, the lengths and the parents x have independent coins, as x ≠ y; by (8.2) the first sum is

> Σ_{x∈N\*, 1≤|x−y|≤H₀}(τg(x)/n\*)(τG(ℓ)/n\*)w_R = Σ1/g(y) = 1, up to n^(−a/3),

and the second Σ over the G(ℓ) ordered pairs at distance ℓ of 1/G(ℓ) = 1, up to n^(−a/3). (R0): a number y ∈ [0, N₁] has at least n\*/2−0.6s > n\*/4 numbers of N\* within H₀, and for ℓ ≤ 0.9n\* there are at least 0.1n\* pairs in N\*. (K): each place z ≥ s has ≥ νs core pairs of numbers with label ≥ j; V(x) ≥ μ. (R2)–(R4): 8.7.

**Then each waiting leaf throws its coins,** independently, its parent being on x: with probability p_R(x) it goes to **A_R**; if not, with probability θ to **A₁**; otherwise it is a **main** leaf. The chance of the last is (1−θ)(1−p_R) = v(x)/w̄(x). A sum over leaves changes by at most CP/n when one leaf changes. So by McDiarmid all sums above, with V(x)p_R(x) replaced by the number of leaves of A_R on x, with V(x)θ(1−p_R(x)) by that of A₁, and with V(x)/w̄(x) in (S1) by (main leaves on x)/v(x), are right up to n^(−1/4). Fix such an outcome.

### 8.4 The main part

Triples (main slot x, y ∈ X, ℓ ∈ Z), free, J_L > 0, weight J_L/(v(x)(1−c(y))(1−i(ℓ))). By (S1) all sums are 1±Cn^(−c₃). There are n_L+O(n^(2/3)) main slots. As in 7.4, all are matched **except at most n^(1−c₄) slots, numbers and lengths of X and Z.** The reserve and the loose sets are untouched.

### 8.5 The node q

Its neighbours are on g₁, …, g_k ∈ [N₁/4, 3N₁/4]. Give q a free number y ∈ Y_R∩[3N₁/8, 5N₁/8], of a parity chosen below, with all |y−g_i| ∈ D_R free. These lengths are ≤ 3N₁/8 < H₀, and different unless 2y = g_i+g_{i′}. *Choices:* typically at least ντ^(k+1)n ≥ n^(1−c(Δ+1)/200)ν for each parity and all g_i, and at most Cn^(1−a) of these are spoiled; c(Δ+1)/200 < a. So there is one.

*The parity.* Suppose all nodes have numbers except the leaves A that Theorem SW will match; let ΣA be the sum of their slots, Y, D the free numbers and lengths. The numbers 0, …, N and the lengths 1, …, N have the same sum, and a length has the parity of the sum of its ends. Count how often a placed node occurs, deg v times in ΣA and in used lengths, once as a used number:

> ΣA+ΣY+ΣD ≡ Σ_{v placed}(1+deg v)·(number of v)  (mod 2).  (8.3)

Nodes placed after q are leaves, with weight 2. *So the parity is known now.* If there is no q, all weights are even. If there is one, its weight 1+k is odd; choose the parity of y so that (8.3) is even.

### 8.6 What is left over

**Long lengths,** ℓ > 0.9n\*, at most n^(1−c₄), all in Z. For each take a leaf of A₁ on x and a number y ∈ Y₁ with |x−y| = ℓ. By (K) and θ ≥ τ₁/C there are at least ντ₁²n = νn^(1−60c) choices; the steps before spoil Cn^(1−c₄), and 60c < c₄.

**All the rest:** slots, numbers and lengths ≤ 0.9n\* left by 8.4; all of A₁, Y₁, D₁ not used (the moved elements included); the k₁ kept leaves. Together at most Cn^(1−30c). Cover each by two elements of the reserve: a slot on x by y ∈ Y_R with |x−y| ∈ D_R; a number y by a leaf of A_R on x with |x−y| ∈ D_R; a length ℓ by a leaf of A_R on x and x±ℓ ∈ Y_R. By (R0), and for slots by the coins of §3, there are at least ντ²n = νn^(1−c/100) choices, and the steps before spoil at most Cn^(1−30c).

Now every node without a number is a leaf of A_R, every edge without a length is its edge. So with A ⊂ A_R, Y ⊂ Y_R, D ⊂ D_R what is left, **|A| = |Y| = |D|**, by the count of nodes, numbers, edges and lengths of the whole tree.

### 8.7 The finish

**Theorem SW** ([switches_B](switches_B_31dec.md), Theorem 1). *Let numbers lie in [0, n\*−1], lengths in [1, n\*−1], P_F = (n\*)^c. Given are m\* leaves, at most P_F with parent on any one number, m\* free numbers Y, m\* free lengths D, and a weight w ≥ 0 on the triples {slot a, number y, length |a−y|}, depending on values only; H is the set of triples with w > 0, and 1/(P_Fn\*) ≤ w ≤ P_F/n\* on H. A slot a, a number y and a length z (not necessarily |a−y|) with a+y+z even are* switchable *if a₁ = (a+y−z)/2 ≠ a, y₂ = (a+y+z)/2 ≠ y, and for at least n\*/P_F values t the edges a₁–y₁, a₂–y₂, a–y₁, a₂–y, a₁–y₂ are in H, where y₁ = a₁−t, a₂ = y−t. If n\* is large, and*
* *(S1) each element has Σw = 1±P_F^(−10);*
* *(S2) each even element is in at least n\*/P_F triples of H with three even elements;*
* *(S3) for any two odd elements u ≠ u′ there are at least n\*²/P_F triples {p, q, e} ∈ H, p, q odd, e even, with even f ≠ f′, both ≠ e, such that {u, p, f}, {u′, q, f′} ∈ H;*
* *(S4) for v₁, …, v_k, k ≤ 40, of one kind with different values and one parity, and each choice of parities for the two other kinds that makes the sum even, at least n\*²/P_F pairs of these are switchable with each v_i;*

*and if ΣA+ΣY+ΣD is even, then the leaves can be matched to Y with lengths exactly D.*

*Remark.* SW states c = 10^(−6). Its proof uses c only through upper bounds (12c < 1/4000, 4c < 1/4000, (1−c)/900 > 0.0011, (τ/3)^82 ≥ n^(−0.41c)/C) and through P_F → ∞; so a smaller fixed c is allowed.

**The hypotheses.** Subtract the constant T+q₀ from the numbers of N\*, so that they are 0, …, n\*−1. This changes ΣA+ΣY by an even amount, so by 8.5 the sum is even. At most Δ leaves are on one number. H: all triples of present elements; w = w_R, between 1/(2n\*) and 9/(τ²n\*) ≤ P_F/n\*.

**(S1).** *Slot x:* Σ_y1[y ∈ Y_R, |x−y| ∈ D_R]w_R is 1 up to n^(−1/4) by the coins of §3: the mean is Σ1/g(x) = 1. *Number, length:* (R), up to n^(−a/3)+n^(−c₃)+n^(−1/4). These were sums over A_R, Y_R, D_R. Of these sets 8.5, 8.6 and earlier stages have used at most Cn^(1−30c) elements; each changes a sum by at most 2Δ·9/(τ²n\*). So the change is at most Cn^(−30c+c/100). All this is below P_F^(−10).

**(S2)–(S4): method.** A term asks that at most 82 *new* elements are present. *Two facts.* First, all new elements are in range (slots, numbers in [0, n\*−1], lengths in [1, H₀]) for a constant share of the parameters. Second, **a slot and a number of the same value never occur together**, since a parent's number is not free. So such a coincidence must not be an identity: it must be one linear equation in the parameters, which costs O(n) of n² terms, or O(1) of n. Then the count at the start, with a_R(x) for a slot, is at least ν(τ/3)^82 times n, or n², by typicality. After the placing it is still at least half (Lemma 8). A value x with V(x) ≥ 1 leaves has one in A_R with probability at least p_R(x) ≥ V(x)p_R(x)/Δ. So after the coins the counts are at least ν(τ/(3Δ))^82·n (or n²) ≥ n^(−0.42c)·n (or n²), and 8.5, 8.6 spoil at most Cn^(1−30c) (or n^(2−30c)). This is more than n\*/P_F, n\*²/P_F.

*Ranges* (SW §6; write N₀ = n\*−1; *middle* is [3N₀/8, 5N₀/8]; the *near middle* of x is its half on the side of x).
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

Then y₁, a₂ ∈ [0, N₀], |t| ≤ N₀/8, |g+t| ≤ N₀/2 with g = a−a₁. (For lengths v of a list, v ≤ H₀; for slots and numbers of a list with |a−y| > H₀ nothing is needed, since a–y is none of the five edges.)

*Coincidences of a slot and a number.* (S3): row 1: p = u, p+q = p (never), u′±q = u, u′±q = p+q, p = u′, p+q = p: one equation or impossible; row 2: p = q, p = u, q = u′; row 3: p = q, p = u, q±u′ = u; row 4: p = q, p±u = q±u′; the others impossible. (S4), pairs, members i, j of the list: lengths: a = y, a−y = z_i (a = y₂ or a₁ = y); a₁ for i = y₂ for j needs z_i+z_j = 0, impossible. Slots: y+z = a_i, y = a_i, y₂ for i = a_j, a₁ for i = y₂ for j: 2z = a_i−a_j. Numbers: the same with a. Each is one equation. (S4), values t: **a₂ = y₁ is an identity in t if a₁ = y**; such pairs are left out, one equation for each member; all others fix t. a₁ = a and y₂ = y are one equation each and are left out too. In (S3) also e, f, f′ equal or 0: one equation each. All this was run through a program that treats the elements as linear forms ([`finish.py`](check_leafy_B/finish.py)).

So Theorem SW applies, and **the leaves of A take exactly the numbers Y with exactly the lengths D.**

## 9. The theorem

§4 gives the start; Lemma 9, used for j = 0, 1, … as long as s_j < N₁/200, carries the state to the last stage; §8 ends it. Every number 0, …, N is used by one node, every length 1, …, N by one edge. ∎

*Every node is placed by exactly one step:* P, the far nodes of slots and the edges of (b): §4.3 (or 7.5 in stage 0); end nodes: 7.2, 8.1; inner nodes: §6; waiting leaves: 7.4, 7.5, 8.4, 8.6, 8.7; kept leaves: 7.5, 8.6; neighbours of q: 8.1; q: 8.5. *Leaves in plenty* are used for the share λ in every law. *Bounded degree* is used for the pieces and near nodes (Δ^D), for τ^(Δ+1), and at the start. n₀ is not computed and is astronomically large.

## 10. What was wrong or changed

1. **The reserve's coins (MIDDLE §3, §5.6): false as written, mended.** The page gives a leaf on x the chance τg(x)/(n\*r′c(x)) and says that (S1) at a number is then "the same sum as in SW §6". It is not. In SW a slot and a free number may have the same value; here a parent sits on x only if x ∉ Y_R ∪ Y₁. So the sum runs over X∩N\*, not N\*, and is **1−(about 0.8)τ, not 1±n^(−1/3)**; τ = n^(−c/200), and the finish allows only n^(−10c). For the same reason |A_R| falls short of |Y_R| by a constant times τ²n = n^(1−c/100), far more than the loose numbers, n^(1−30c). So θ is not of order τ₁, and the left-overs of step 5.4 are not Cn^(1−30c). This happens for every tree and every large n. *Smallest numbers tried:* n\* = 400,000, τ = 0.2: (S1) is 0.842 at numbers, 0.844 at lengths, and 9,544 leaves are missing against 800 loose numbers ([`counts.py`](check_leafy_B/counts.py)). *Mend:* divide by the probability χ(x) that x is in neither set: 0.999, 1.001, and 114. It uses only coins the page has. Referee M2 had passed this point, and the page's count program sums over all x of N\*.
2. **No dedicated elements.** STAGE sets aside, by coins, thin sets for seven purposes. They are not needed: a stage really uses only s^(1−a) elements in advance, and once the walk forgets its start (Lemma 7), it is enough that the tests with χ are bounded at the start. The one thin set left is the kept leaves; the surplus numbers could hit it, so they are chosen at random (7.1).
3. **One lemma** (Lemma 6) for STAGE Lemma 3 and MIDDLE Lemma 8, and one placing (§6) for all stages. In the last stage earlier use of the reserve is simply counted as loss.
4. **Missing elements in the lemma on modes.** STAGE lets places be missing inside the proof; the number of y for a pair x, x′ can then be small. Here the lemma is proved with all places, and missing elements are treated after it (Stability).
5. **A slot in stage 0** whose far node is next to X₀ (at most two) must not be used (7.5): its neighbour could already be placed. CORNER says that these neighbours come late; that is true for all but these.
6. **Slot and number with one value in (S2)–(S4)** (8.7). MIDDLE §5.6 only asks for ranges. The coincidences are harmless, but one is an identity in t and has to be excluded.
7. *Small:* r is exactly λ/(1−λ) for a stage (count by places); SCALES' r at a fixed distance is another number. The moment d in (2.1) is exact.

## 11. Own check

**By hand:** all of §§2–8, line by line, as referee of the pages first and again in this form. MIDDLE §§3–5: the counts (8.1), θ, q before the reserve, each hypothesis of the finish. Apart from item 1 they stand. The block core of MIDDLE Lemma 6 stands.

**By program** (`sh notes/proofs/check_leafy_B/run.sh` from the repository root, about 2 minutes; written from the statements, sharing no code with the pages):

| program | what | result |
|---|---|---|
| [`ranges.py`](check_leafy_B/ranges.py) | §§2, 7: overlaps, outer zones, squares and partners in both cores, all repairs, the switch; exact fractions, ε = 1/100, 1/1000, 1/10000, h = 0 and ω | all 84 hold |
| [`law.py`](check_leafy_B/law.py) | Lemmas 2 and 3 as numbers | kernels positive in all 24 cases |
| [`modes.py`](check_leafy_B/modes.py) | Lemma 5, Lemma 7 on random sets | 3, 4, 1, 2 zero modes |
| [`counts.py`](check_leafy_B/counts.py) | item 1 above, before and after | as stated there |
| [`finish.py`](check_leafy_B/finish.py) | 8.7: coincidences, ranges; (8.3) and \|A\| = \|Y\| = \|D\| on 544 random partial placements | no failure |
| [`start.py`](check_leafy_B/start.py) | §4 on random trees with about 9,500 nodes and more, s₀ = 4, 6, a greedy order in place of Steinitz | 20 of 20 starts; at most 2 edges to W; at most 2.8√s open edges |

**What rests on a machine:** nothing. The programs only illustrate; the ranges are few and can be read off by hand in the units u, v.
**What rests on quoted theorems:** Theorem SW ([its page](switches_B_31dec.md), itself resting on Ehard–Glock–Joos and Montgomery), Theorem EGJ, Steinitz's lemma. I read the proof of Theorem SW for the use of c; I did not check the proofs of the published theorems or compare their statements with the print again.
**What I could not check:** no run of a whole stage or of the whole construction is possible (it starts at astronomically large n). At sizes one can run, a stage with random labels has negative kernels ([referee A1](../../tools/meet/referee/stage_A1.md) saw this); the statement is for large s only.

**Where a fresh reader should start:** 8.2 and 8.3 (the factor χ, (8.2), θ); §7 without dedicated elements, above all points 2 and 5 of the state and the surplus in 7.1; Lemma 6 with Stability; Lemma 7.
