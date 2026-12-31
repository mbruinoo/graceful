# The stage lemma: one scale placed exactly, and errors that do not grow (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_stage_lemma.md), [second brief](../../notes/briefs/2026-12-31_stage_repairs.md) · continues [`SCALES.md`](SCALES.md) (§§1, 2, 5 and words) · **AA** = [`almost_all_B`](../../notes/proofs/almost_all_B_31dec.md), **SW** = [`switches_B`](../../notes/proofs/switches_B_31dec.md) · checks [`stage_modes.py`](stage_modes.py) ([output](stage_modes.out)), [`stage_walk.py`](stage_walk.py) ([output](stage_walk.out)) · referees of the first version: [A1](../../tools/meet/referee/stage_A1.md), [A2](../../tools/meet/referee/stage_A2.md). **Third version:** the second was read as a whole by referee C ([report](../../tools/meet/referee/stage_C.md)): *Lemma S stands with changes*; their five changes are made here and marked (C). Reader B's clean version is still to be written.

## 0. What was found

**Errors do not grow from stage to stage.** The law of a stage is computed afresh from the numbers and places that are really there. It can absorb every small error except a few *modes*: the counts, and one sum (parents + leaves = places). Each of these is steered inside the stage. So an error that comes in is used up; only the stage's own new random error goes out, and it is smaller by a power of s.

**Lemma S (unrefereed), §3:** *behind the corner and away from the middle, each stage can be carried out exactly, and leaves the next stage a state as good as the one it received.*

The corner behind the start is done in [`CORNER.md`](CORNER.md) (unrefereed), for all trees with degrees at most Δ and at least δn leaves, whatever their bare paths. The last part, up to the middle, is in [`MIDDLE.md`](MIDDLE.md) (unrefereed).

![a graceful tree of 60 nodes built part by part, and its linear diagram](../../figures/scales.png)

*The picture of SCALES: one colour is one stage. "Exactly" means that each colour has a full range of lengths. (Found by a random search; an illustration of the order only.)*

### 0.1 Words (others as in SCALES)

| handle | plain meaning | example |
|---|---|---|
| stage j, s | s = s_j = s₀(1+κ)^j; its places are [s_j, s_{j+1}) | s = 1000, κ = 0.2: places 1000–1199 |
| due | to be used in this stage | number 480 due in stage j |
| in advance | a number or place used before it is due | a node on 1300 while places are near 1000 |
| dedicated | a number or place set aside, by a coin at the very beginning, for one purpose of one stage *before* it is due; if it is not used for that, it is used normally when due | |
| end node | a node that cuts the tree into small pieces, or has a neighbour in another parcel | |
| near node | a node of a piece at most D ≈ log s steps below a node that touches an end node | |
| kept leaf | a waiting leaf not matched at once, used for repairs, at last put far out | |
| mode | an error the leaves cannot absorb | too many low numbers |

### 0.2 Constants, in the order in which they are chosen

δ, Δ given; γ = 1/10; λ = δ/8 (the waiting leaves' share of the edges). Then η, small against λ. Then ε, small against η and λ (also for MIDDLE Lemma 6); **κ = 10ε**; ω = ε/20. h ≤ 8ε²/λ is the shift of SCALES Proposition 1, so h ≤ ω. Then μ, ν, C: positive constants depending on all these (C grows, μ and ν shrink from line to line). Then powers: c₂ (forgetting, §4.2), c₃ = min(c₂, γ)/4, c₄ = min(c₃, 1/1000)/2. **Last a₀, tiny against c₄**, and ρ = s^(−a₀), P = s^(Ka₀) with K an absolute multiple of Δ. s₀ after everything.

*Sizes to remember:* dedicated about s^(1−a₀); really used in advance at most Cs^(1−4a₀)/κ; kept leaves s^(1−4a₀); choices for one repair s^(1−5a₀); left over by the matching s^(1−c₄).

## 1. The ideal stage

**Units.** Write numbers as s(½+εu) and places as s(1+εv). Then the places of a stage are 0 ≤ v < 10, and x+y = z becomes u+u′ = v. An offset ξ = εξ′ puts the ends of an edge at u = v/2 ± ξ′, up to O(ε). *So as ε → 0 the picture has a limit:* v uniform on [0, 10), ξ′ uniform on [−1, 1], h/ε → 0; numbers u ∈ [−1, 6], in density a trapezoid with slopes on [−1, 1] and [4, 6]; inner ends, parents and leaves have the same shape. All constants below called C_λ, μ_λ come from this limit picture and depend on λ only.

**Lemma 1.** *Let α = ½−ε−h, β = (1+κ)(½+ε+h), I = [α, β], I° = [α+4ω, β−4ω] (the core numbers). There are functions, the same for low and high:*
* *U with μ ≤ U ≤ 1 on I, 0 outside, and Σ_jU(t/(1+κ)^j) = 1 for all t > 0. A number is in at most two of the stretched intervals, and U ≤ 1−μ if in two;*
* *c with μ ≤ c/U ≤ 1−μ, and i on [1, 1+κ) with μ ≤ i ≤ 1−μ, |i−(1−λ)| ≤ μ_λ/10;*
* *kernels K_I(x, y) ≥ 0 (inner edges, x low, y high) and K_L(x→y) ≥ 0 (parent x, leaf y, opposite ends), on x+y ∈ [1, 1+κ), at most C, with*

> ∫K_I(x, y)dy = 2c(x), ∫K_L(x→y)dy = rc(x) with r constant, ∫K_L(x→y)dx = U(y)−c(y); at place z inner edges i(z), leaf edges 1−i(z);

* *all kernels ≥ μ on the core R = {x+y ∈ [1, 1+κ), x, y ∈ I°, |x−y| ≤ 2(ε−2ω)(x+y)}; and each x ∈ I has a set of measure ≥ μ of partners y ∈ I° on which all kernels are ≥ μ.*

*Proof.* **(a) What the restriction gives.** Take the edges of SCALES Proposition 1 (offsets uniform on [−ε, ε]) at places in [1, 1+κ). Let 2c*(x), p*(x), l*(x) be the densities of inner ends, parents and leaves at x, and U* = c*+l*. Their supports differ by h, and so (A1) p* is *not* a constant times c*: with r = ∫l*/∫c* we have only, in units of the full density,

> |p*−rc*| ≤ C_λh/ε ≤ C_λε, ∫p* = r∫c*, |∫t(p*−rc*)dt| ≤ C_λ·h·κ.  (1)

ΣU*(t/(1+κ)^j) = 1, as every number is used once when all places are taken. In I° all three densities are ≥ μ_λ.

**(b) Exchange with the neighbour stage.** Let O = [α, β/(1+κ)] be the overlap with the stage before. Let q on O have four bumps, odd about the centre of O: +1 on the first 4ω, −1 on the last 4ω, and between them, near the centre, first − then +, with ∫q = ∫tq = 0. (Outer bumps of mass 1 at distance d, inner ones of mass d/d′ at distance d′: ∫tq = −2d+2d′·d/d′ = 0.) This stage gets ηq more and the one before ηq less. In all this stage gets ηQ, Q(t) = q(t)−q(t/(1+κ)): it is +1 on the two **outer zones** (the first 4ω and the last 4ω(1+κ) of I), has integral and first moment 0, and ΣQ(t/(1+κ)^j) = 0. Put U = U*+ηQ, c₁ = c*+½ηQ.

**(c) Two slopes.** Let c = c₁+τ₁U*·(t−t̄) at both ends (t̄ the mean of U*), and i(z) = 1−λ+τ₂(z−z̄). The counts do not change. We want ∫2c·t (both ends) = ∫i(z)z and ∫rc·t+∫(U−c)t (both ends) = ∫(1−i)z. With V = ∫U*(t−t̄)², V_z = ∫(z−z̄)² = κ³/12, and d = ∫t(rc*−p*) at one end, these say 4τ₁V = τ₂V_z and 2(r−1)τ₁V+2d = −τ₂V_z. Solution: τ₁ = −d/((r+1)V), τ₂ = 4τ₁V/V_z. By (1) and V ≥ μ_λκε², the changes |τ₁(t−t̄)| and |τ₂(z−z̄)| are at most C_λh/ε ≤ C_λε.

**(d) The outer zones.** For x in an outer zone all three wanted sums are larger than what the restriction gives, by an amount between ¼ηr′ and 2η, r′ = min(1, r): the exchange gives at least ½ηr′, and (1), (c) change this by C_λε, which is smaller as ε is small against η. Add the missing amounts to pairs (x, y), evenly over y ∈ I° with x+y ∈ [1, 1+κ) in an interval of length ≥ ε: for x near α, y in [½+1.2ε, ½+4ε]; for x near β, y in [½−0.7ε, ½+3ε]. Now all sums at the outer zones are exactly right.

**(e) The core.** What is still wrong is a function β on the core numbers and the places, |β| ≤ C_λ(η+ε). It is **orthogonal to the modes** of §2: such a mode is affine on numbers and places with sum 0 on every triple x+y = z. Extend it by the same formula to all numbers. It has sum 0 on *every* edge, the outer ones too. So its product with (wanted sums − present sums) is its product with the wanted sums, and this is 0 by the counts and (c); and at outer numbers the difference is already 0. By Lemma 2 in its continuous form (all numbers present; in the units above the constants are C_λ) there is f with Lf = β, |f| ≤ C_λ(η+ε) (single values as in Lemma 3), and adding f(x)+f(y)+f(z) to the kernels on R makes everything right. On R they were at least μ_λ. For η, then ε, small they stay ≥ μ_λ/2. ∎

*Remark.* A1's program did this construction for λ = 0.25, ε = 0.018 and 0.005 with a grid of numbers, and all core values stayed positive.

**All numbers get a stage in advance.** *At the very beginning each number t chooses stage j with probability U(t/s_j), independently.* N_j is the set of numbers of stage j (at each end).

**Dedicated elements, also at the very beginning.** There are seven purposes: E1, F, K1 for numbers, E2, O, G, K2 for places. A number in [½s_j, 2s_j] or a place in [s_{j+1}, 4s_j] is *in the range* of stage j. Each element throws one die: for each stage j in whose range it is and each purpose, it is dedicated to this pair with probability ρ_j = s_j^(−a₀), and to at most one pair. (An element is in the range of O(1/κ) stages.) A number is dedicated to a stage only if it is due later. Notation: O_j is the set of places dedicated to (j, O), and so on.

**Typical.** *All random choices of this page about numbers and places are now made; nothing about them is revealed later.* At each scale s we ask for: sums over N_j of products of kernels at boundedly many given shifts, and counts of numbers x in an interval of length ≥ ω²s/64 for which boundedly many given shifts x+d, d′−x lie in given sets among N_j, N_{j±1}, O_j, F_j, …, are right up to a relative error s^(−1/3). By Chernoff scale s fails with probability at most exp(−s^(1/5)). So for large s₀ all scales are typical together with probability near 1. In particular

> (T) for each end, each interval A ⊂ I°s of length ≥ ωs/64, and all d, d′ with A+d, A+d′ ⊂ I°s: at least νs numbers x ∈ A have x, x+d, x+d′ all in N_j.

This stays true, with ν/2, if at most νs/6 numbers are taken away.

## 2. The linear question

Let N_l, N_h be the core numbers due and Z the places due. Give the pairs of R equal weight 1/s. For f = (F on N_l, G on N_h, g on Z) let s(x, y) = F(x)+G(y)+g(x+y) and 𝓠(f) = (1/s)Σ_R s(x, y)².

**Lemma 2 (the modes, and nothing else).** *Under (T), and if at most e₀s places are missing: there are a, b₁, b₂ with F ≈ ax+b₁, G ≈ ay+b₂, g ≈ −az−b₁−b₂, the sum of all squared differences being ≤ C·𝓠(f).*

*Proof.* Write S = Σ_R s². *One square.* Let A, B be intervals of length w = ωs with A×B ⊂ R. For |d| ≤ w/2, x, x′, x+d, x′+d ∈ N_l∩A and y, y−d ∈ N_h∩B:

> [F(x+d)−F(x)]−[F(x′+d)−F(x′)] = s(x+d, y−d)−s(x, y)−s(x′+d, y−d)+s(x′, y),

as x+d+y−d = x+y. Square and add over d, x, x′, y: each s-value occurs at most Cs² times. For fixed d, x there are at least cs² pairs x′, y. So with G₀(d) the mean of F(x+d)−F(x) over x,

> Σ_d Σ_x (F(x+d)−F(x)−G₀(d))² ≤ CS.  (2)

*G₀ is linear.* For d, d′ ≥ 0, d+d′ ≤ w/2, take the mean over the ≥ cs numbers x with x, x+d, x+d+d′ present: Σ_{d,d′}(G₀(d)+G₀(d′)−G₀(d+d′))² ≤ CS. Choose H between w/8 and w/4 with Σ_{d≤H}(G₀(d+H)−G₀(d)−G₀(H))² ≤ CS/s. Let ḡ(d) = (1/H)Σ_{h′=1}^{H}(G₀(d+h′)−G₀(h′)), 0 ≤ d ≤ H. Then Σ_d(ḡ(d)−G₀(d))² ≤ CS/s, ḡ(0) = 0, and ḡ(d+1)−ḡ(d) = (1/H)(G₀(d+1+H)−G₀(d+1)) = (1/H)(G₀(H)+r_d) with Σr_d² ≤ CS/s. So |ḡ(d)−ad|² ≤ (1/H²)·H·CS/s, a = G₀(H)/H, and in all Σ_{d≤H}(G₀(d)−ad)² ≤ CS/s.
With (2), F₁ = F−ax has Σ_{x, d≤H}(F₁(x+d)−F₁(x))² ≤ CS. So on each interval of length H/2 (≥ ωs/16; (T) covers it) F₁ is constant up to a squared error CS/s in total; neighbouring intervals overlap, there are boundedly many: F is affine on A. In the same way G is affine on B, and the display alone shows that the slopes agree.
*All of R* is covered by boundedly many such squares, each overlapping the next in a square of side w/2; so the constants agree. Then g(z) is the mean of s−F−G over the ≥ cs pairs at z. *Missing places:* pairs at missing places are left out; for e₀ small each count above keeps half its size. ∎

*Leaf edges* form two systems, parent low and parent high, joined by the same places. So F ≈ ax+b₁, G ≈ ay+b₂, F′ ≈ ax+b₃, G′ ≈ ay+b₁+b₂−b₃: **four modes; for inner edges three.**

*Checked* by eigenvalues for random sets, s = 100 to 800: exactly 3 and 4 zero modes, and the next eigenvalue stays at 0.034 for s = 200, 400, 800. (Expected result written down before the run.) A1 found the same numbers of modes with a program of their own, to s = 6400.

**Lemma 3 (the exact law of a stage).** *There is e₀ > 0 such that for s ≥ s₀ the following holds. Let N_l, N_h, Z be the sets N_j at the two ends and the places [s, s_{j+1}), after adding or taking away at most e₀s elements in all (added numbers in I°s). Let whole numbers m_l, m_h (inner nodes at each end), M (inner edges), n_l, n_h (leaves at each end) be given with*

> |N_l| = m_l+n_l, |N_h| = m_h+n_h, |Z| = M+n_l+n_h,  (3)

*each within e₀s of the value of the ideal law. Then there are c on N_l ∪ N_h, i on Z, J_I and J_L ≥ 0 with*

> Σ_{N_l}c = m_l, Σ_{N_h}c = m_h; Σ_yJ_I(x, y) = (M/m_l)c(x) for low x, (M/m_h)c(x) for high x; Σ_yJ_L(x→y) = (n_h/m_l)c(x) or (n_l/m_h)c(x); Σ_xJ_L(x→y) = 1−c(y); at place z inner edges i(z), leaf edges 1−i(z);

*μ ≤ c, i ≤ 1−μ; all J ≤ C/s; J_L is 0 or ≥ μ/s; J_I, J_L ≥ μ/s where the kernels of Lemma 1 are ≥ μ.*

*Proof.* Start from c° = c/U, the i of Lemma 1, and K(x/s, y/s)/(s·U(x/s)U(y/s)) on the pairs of numbers present (values of K_L below a small constant are first removed, at the price of a small error). By typicality all sums are right up to e₁ = C(e₀+s^(−1/3)).
*Steering.* The wanted sums must be orthogonal to the modes. The counts: these are Σc = m_l, m_h, Σi = M and (3); get the first by adding constants O(e₁) to c at each end and to i. The slope a asks for

> (inner) (M/m_l)Σ_low c·x+(M/m_h)Σ_high c·y = Σi(z)z,
> (leaves) (n_h/m_l)Σ_low c·x+(n_l/m_h)Σ_high c·y+Σ(1−c)·(number) = Σ(1−i(z))z.

Both are right up to Ce₁s². Add τ₁·(t−mean) to c at both ends: the *sum* of the two left sides changes by τ₁·Σ(M/m+n/m−1)(t−mean)², where M/m+n/m−1 ≈ 1+r > 0; the total of the right sides, Σ_Zz, does not change. So a τ₁ = O(e₁/s) makes the sum of the equations right. Then add τ₂·(z−mean) to i; this makes the first right, so both. The counts are not touched. All changes are O(e₁).
*Solving.* Numbers outside the core: add what is missing (of either sign, O(e₁)) evenly to their pairs with kernels ≥ μ, partners in the core. The rest β is O(e₁) at each core number and place, and orthogonal to the modes for the reason given in Lemma 1(e). The operator (Lf)(v) = (1/s)Σ_{e∋v}s(e) is symmetric with ⟨f, Lf⟩ = 𝓠(f), and its kernel is the space of modes (Lemma 2). So Lf = β has a solution orthogonal to the modes, ‖f‖₂² ≤ C⟨f, β⟩, ‖f‖₂ ≤ C√s·max|β|. For single values: (degree of v)/s·f_v = β_v−(1/s)Σ(two other values), and the last sum is at most (C/√s)‖f‖₂ ≤ C·max|β|; every core number and place has degree ≥ μs. So |f| ≤ Ce₁; add s(e)/s to J on the core. For small e₀ all bounds hold. ∎

**Answer to the linear question.** *The map "incoming error → outgoing error" is zero.* Counts and sum are steered in the stage itself; every other error is absorbed by the leaves. The law needs the incoming error only to be below the constant e₀. What goes out is the new error of §4.

## 3. The lemma

**The order and the sides** (C)**.** Take an order with connected parcels such that for every s ≥ s₀: the first s nodes placed after the start have at most C√s edges out (edges to the start not counted) and are cut into at most C√s parcels, and every window has leaf share ≥ δ/2−o(1). CORNER §4 gives it, from SCALES Lemma 2. *Each parcel tosses a coin* which of its two colours is at the low end. A window of κs nodes has about √s parcels; so in every window the numbers of low and high inner nodes and waiting leaves agree up to s^(4/5), except with probability exp(−s^(1/20)). An edge between two parcels may then join two numbers at the same end; it gets a *short* length.

**Waiting leaves.** In each window choose leaves at random so that they are the share λ of the edges (there are enough: the order gives at least a share δ/2−o(1)), and further leaves, about s^(1−4a₀) in a stage, as **kept** leaves. Only leaves whose neighbour is in the same parcel and is not an end node. Every other node, other leaves included, is called an inner node.

**State at the start of stage j** (s = s_j):
1. all places below s are used, and all numbers of the stages before j;
2. (C) in advance have been used: elements dedicated to stages before j, at most Cs′^(1−4a₀)/κ of them at each scale s′; at most Cs^(1−4a₀)/κ numbers exchanged between the stages j−1 and j; and at most 5s₀ elements of the start, all ≥ s₀²−1 ([`CORNER.md`](CORNER.md));
3. all edges between placed nodes are used, except those of the kept leaves of stage j−1, which have no numbers yet;
4. at most s^(3/5) short lengths are used, all ≤ 4s;
5. **where the kept leaves are:** for each end and each place z ∈ [s, (1+5.1ε)s] there are at least s^(1−5.5a₀) kept leaves of stage j−1 whose parent is at this end, on x, with z−x ∈ F_j (F_j ⊂ [(½+4.1ε)s, (½+7ε)s]). In the first stage old open edges do their work, see CORNER §5.

> **Lemma S.** *Let all random choices of §1 and of the parcels be typical, s₀ ≤ s = s_j ≤ N/100. From a state at the start of stage j one gets to a state at the start of stage j+1 by placing the next nodes of the order.*

*Why the bound in 2 passes on* (C). One stage really uses in advance: end nodes and their places s^(1/2+2γ), places of O_j s^(1/2+2γ), F_j and G_j at most Cs^(1−c₄), K1_j and K2_j at most 2s^(1−4a₀). An element is in the range of O(1/κ) stages. **So the error coming in is below e₀, whatever happened before.** *And it is a small share of the thin counts too:* the numbers y ∈ N_j with g+y ∈ O_j are about s^(1−a₀), with two conditions s^(1−2a₀); both are more than Cs^(1−4a₀)/κ, whichever elements are missing.

*The counts.* The stage takes n′ nodes, end nodes and kept leaves not counted; let p be the number of its pieces (§4.1), p ≤ s^(1/2+2γ). Inside pieces and at waiting leaves there are n′−p edges. Take n′ so that n′−p = |Z|, the number of free places due; differences up to s^(2/3) are removed by declaring some waiting leaves kept, or the reverse. Are there n′ numbers due? *Count from the first stage on, not from stage to stage:* the nodes placed since then, up to the end of this stage, number (edges placed since then)+(components formed since then). These edges have used all places from the first stage's up to s_{j+1}, those in advance and the short ones. The numbers of the stages from the first to j are as many as these places, up to O(s^(2/3)). So numbers and nodes agree up to O(s^(1−4a₀)/κ)+(components), and there are at most C√s components. *This is a statement about the total, so these differences do not add up over the stages.* The same holds up to O(s^(4/5)) more at each end separately. Move the surplus at each end, at most Cs^(1−4a₀)/κ numbers, not dedicated: take them from N_{j+1} ∩ I°s_j, or give them from N_j ∩ I°s_{j+1}, that is from [½+4.2ε, ½+5.8ε]s (C). There are ≥ νs of each. Then (3) holds. (The surplus is counted from the first stage and not added up, so this too passes on.)

## 4. Proof of Lemma S

### 4.1 End nodes

*Pieces.* As AA 4.1, inside each parcel, with L = s^(1/2−γ): cut nodes, all their lowest common ancestors, and all nodes with a neighbour in another parcel or outside the stage's window are **end nodes**. There are at most s^(1/2+1.1γ). The components of the rest are the pieces: at most L nodes, at most two edges to end nodes of the same parcel, to different end nodes.

*Placing them, first of all,* one after the other. An end node w gets a number y ∈ [1.2s, 1.9s] at the end its side asks for, y ∈ E1_j, so that for each neighbour already placed, on g: if g is at the other end, g+y ∈ E2_j; if at the same end, |g−y| is a short length not used so far. As y ≥ 1.2s > s_{j+1}, all these places are in [1.2s, 4s]. *Choices:* at least νρ^(Δ+1)s by typicality. Used so far: at most s^(1/2+2γ) elements, each spoiling O(1) values y. So there is always a choice. Short lengths: only for edges between parcels, O(√s) in the stage. ∎ (For s ≤ N/100 the short lengths, at most 4s, are far from the lengths N−z in use.)

### 4.2 The pieces

Lemma 3 gives c, i, J_I, J_L for the actual N_l, N_h, Z. We follow AA §§4.2–4.7, with n replaced by s, one piece at a time.

**The draw.** Let μ_l, μ_h, μ_E be the shares placed so far of the low inner nodes, the high ones, and the inner edges. A(x) = 1−μ_lc(x) or 1−μ_hc(x), B(z) = 1−μ_Ei(z); ι = 1/A or 1/B for a free element due, 0 when used. As c, i ≤ 1−μ, **A, B ≥ μ: nothing runs low.** For an end node on g let χ_g(y) = 1/ρ if g+y ∈ O_j is free, otherwise 0. The top of a piece is drawn with probability ∝ c(y)ι(y)χ_g(y); a child of a node on x with probability ∝ W(x, y) = J_I(x, y)ι(y)ι(x+y); a node that touches a second end node on g′ gets the further factor χ_{g′}(y). The piece is conditioned on using no element twice.

*Places g+y are in [1.6s, 2.6s], not due, and compete with nothing.* At most s^(1/2+2γ) places of O_j are ever used, of about ρs.

**The tests.** Those of AA that involve no end node are **core tests**: Σc(y)ι(y)/m_l and /m_h (value 1), the row sums of the walk Σ_yW(x, y)/((M/m)c(x)) (value 1), and Σ_{x+y=z}J_I(x, y)ι(x)ι(y) (value i(z)). They have these values at the start by Lemma 3. All others are **side tests**. *The ideal value of a side test is its own value at the start;* we need only that this value is between ν and C. They are:
* (g) the normalisers with χ: Σc(y)ι(y)χ_g(y)/m, the same with χ_gχ_{g′}, and Σ_yW(x, y)χ_{g′}(y)/((M/m)c(x));
* (D1) Σ_{y ∈ I°s}W(x, y)/((M/m)c(x)); (D2) for x ≠ x′ in the core at one end, |x−x′| ≤ ωs: sΣ_{y ∈ I°s}J_I(x, y)J_I(x′, y)ι(y)ι(x+y)ι(x′+y); (D3) Σ_{x ∈ A}c(x)ι(x)/m for a fixed division of I°s into intervals A of length ωs/4;
* (S1) as in AA (C), over both systems, n_h/m_l standing for n_l/m_h in the second: for a slot on x: Σ_yJ_L/((n_h/m_l)c(x))·ι(y)ι(z); for a number y: Σ_xJ_L/((n_h/m_l)c(x)(1−c(y)))·V(x)ι(z); for a place z: ΣJ_L/((n_h/m_l)c(x)(1−i(z)))·V(x)ι(y). At the start they are exactly 1. At the end ι(y) = 1/(1−c(y)) and ι(z) = 1/(1−i(z)) for free elements, up to a power of s; so they are the sums of w = J_L/((n_h/m_l)c(x)(1−c(y))(1−i(z))) over the free triples;
* (Q1), (Q2) for kept leaves, §4.4.

*Why the values at the start are between ν and C.* J_I ≤ C/s everywhere and ≥ μ/s for a set of ≥ μs/2 partners y; so each sum is, up to constants, a *count* of numbers y ∈ N_j with y ∈ I°s, g+y ∈ O_j, and so on, divided by its mean. Such counts were fixed at the beginning and are typical (§1); missing elements change them by a small share. **No statement is needed about how the law of this stage depends on the past.** (This replaces the wrong claim of the first version, A2's gap 1, that the (g) tests start at 1. They start at 1−θ with a θ of size s^(−a₀), different for different g.)

**The walk forgets where it began.** A time is *good* if all core tests are within s^(−c₃) of their value and all side tests at least half of theirs. All at one good time, with W fixed for the piece. The measure J_I(x, y)ι(x)ι(y)ι(x+y), normed, on pairs (low, high) has the marginals π*_l ∝ c(x)ι(x)F_x and π*_h, F_x the row test; and π* = π(1±O(e)), π = cι/m, e the largest error of a core test. One step of the walk takes the law fπ* to f̄π*, f̄(y) the average of f with weights W(·, y).

> **Lemma 4.** *There are c₂ > 0 and k₁, depending on Δ, δ, ε only, such that at a good time: if a node has a law ≤ P/s at each number, then every node D = ⌈γ ln s/(2 ln Δ)⌉ or more steps below it (with no factor χ between) has the law π*(1±s^(−2c₂)).*

*Proof.* Let x be any number, and follow the average backwards. By (D1) one step leads with probability ≥ ν into the core at the other end, two steps into the core at the same end. From x in the core two steps lead to a given free x′ with |x−x′| ≤ ωs with probability ≥ (ν/s) by (D2), that is ≥ ν²π*(x′). By (D3) each interval A has π*(A) ≥ ν. So after as many double steps as there are intervals A, every free core number x′ is reached with probability ≥ ν′π*(x′), from every start. So with k₁ steps in all, f̄ = (average over a fixed law, weight ν′)+(rest): max f̄−min f̄ ≤ (1−ν′)(max f−min f). At the start f ≤ CP, and ∫fπ* = 1 always. After D steps |f−1| ≤ CP(1−ν′)^(⌊D/k₁⌋) ≤ s^(−2c₂) for a c₂ > 0 that does not depend on a₀. ∎

*Checked:* for random stages in the units of §1 the second singular value of one step is 0.66, 0.67, 0.66, 0.68 at 30, 60, 120, 240 numbers for each unit. (Expected before the run: a constant below 1.)

**Near nodes are few.** Below each of the at most two nodes of a piece that touch end nodes there are at most 2Δ^D ≤ 2Δs^(γ/2) **near** nodes. There are at most s^(1/2+1.2γ) pieces, so at most s^(1/2+2γ) = s^(0.7) near nodes in the stage. *For near nodes we use only that each is at a given number with probability at most P/s.* That is clear, as all normalisers are ≥ ν/2.

**Drift.** All other nodes have the law π(1±O(e′)), e′ = e+s^(−c₂), by Lemma 4 (also below the second touching node). So AA 4.6 goes through for them: pairs (upper, lower) have the normed law J_Iιιι·(1±O(e′)), a place z is used at the rate i(z)ι(z), and the first-order terms cancel in every factor. The near nodes of a piece, k′ of them, add at most Pk′/s to the expected change of a test, like the "exceptional items" of AA. With q_C = k/s·C, k the size of the piece:

> core tests: |E ΔΦ| ≤ K₁e′q_C+ω(C); side tests: |E ΔΦ| ≤ P·e′q_C+ω(C); ω(C) = P(1+k′)/s+Pk²/s²+Pk³/s².

Σq_C ≤ C. Σω(C) ≤ P(s^(−1/2+2γ)+2s^(−2γ)) ≤ s^(−γ). *A side test's error enters no law:* it is only needed to stay within half of its value at the start. K₁ depends on Δ, δ, ε only.

**End of the draw.** As AA 4.7 (Azuma, steps ≤ 2kP/s; discrete Gronwall): core tests have an error e_T ≤ CP(s^(−γ)+s^(−c₂))e^(CK₁) ≤ s^(−2c₃), and side tests one of at most s^(−c₃), because a₀ was chosen after c₂, c₃, K₁. So all pieces are placed; **the (S1) tests are 1±s^(−c₃)**, all other side tests at least half of their value at the start.

### 4.3 The leaves

Left are the waiting leaves (kept ones apart), as many numbers due, and as many places due. The triples (slot x, number y, place x+y) with J_L > 0 have weights w between μ/s and C/s, and (S1) says that all sums of w are 1±s^(−c₃). Keep each triple with probability w·s/C and apply Theorem EGJ (SW §2) with r = 3: two elements are together in at most Δ triples. **All but s^(1−c₄) elements of each kind are matched.** The weight functions (Q2) below are given along.

### 4.4 Pushing outwards

Kept leaves of this stage are drawn with the tests like the waiting ones: V*(x) = (kept leaves on x)·s^(4a₀)+(its expected part for pieces not yet placed), as in AA 4.3. The steps are made one after the other. Left over are at most s^(1−c₄) slots, numbers, places. A left-over slot joins the kept leaves. *In all that follows a choice is made among at least s^(1−6a₀), while the steps before have spoiled at most Cs^(1−c₄).* So there is always one.

**A place z due is left over.** Take a kept leaf with parent on x such that y = z−x ∈ F_j is free; give y to the leaf. (F_j is taken in [(½+4.1ε)s, (½+7ε)s] only: numbers of stage j+1 or later.)
* z ≤ (1+5.1ε)s: point 5 of the state.
* z larger, z = (1+τ)s: x runs over [(½+τ−7ε)s, (½+τ−4.1ε)s], of which a part of length ≥ ε s lies in the core numbers of stage j. *Test (Q1):* (1/ρ)Σ_xV*(x)·1[z−x ∈ F_j]/s, a side test, at the start a count of x ∈ N_j with z−x ∈ F_j: between ν and C.

**A number y due is left over,** y = υs at one end.
* υ ≥ ½+4.5ε: take a kept leaf of this stage with parent on x ∈ [(½+5.6ε)s, (½+5.8ε)s] at the other end (core numbers), x+y ∈ G_j. As x+y ≥ (1+10.1ε)s > s_{j+1}, this place is not due. Test (Q1) with 1[x+y ∈ G_j].
* υ < ½+4.5ε: *a switch* moves the gap outwards. Take a kept leaf with parent x such that z = x+y is due and was matched to a leaf edge {x₂, y₂, z} with y₂ ≥ y+εs/2 at the same end as y. Give y to the leaf at x, with place z. Free are now y₂ and the slot x₂; x₂ becomes a kept leaf. *That there are such x, y₂:* in the core y₂ may be up to z/2+0.9ε, and up to ½+5.8ε. For υ near ½−ε take x near ½+5ε: z = 1+4ε, y₂ up to ½+2.9ε. For υ = ½+4.5ε: x near ½+5ε, z = 1+9.5ε, y₂ up to ½+5.6ε. In between z/2+0.9ε ≥ y+ε whenever x ≥ y+0.3ε. (A2 checked all values on a grid.) *Test (Q2):* the weight function on triples {x₂, y₂, z} that counts kept leaves on z−y, for y₂ in the range; its total is ≥ νs² in the units of V*, as V*, V and ι enter as in a side test with two parameters. By EGJ at least νs^(1−4a₀) such triples are in the matching. After at most 11 switches υ ≥ ½+4.5ε.

**Kept leaves of stage j−1 that are still there,** parents on x ≤ 0.6s: each gets a number y ∈ K1_j∩[1.2s, 1.9s] of the opposite end with x+y ∈ K2_j: νρ²s choices, and only Cs^(1−4a₀) elements are used.

**The new state.** Points 1–4 are clear. *Point 5 for stage j+1:* for z′ ∈ [s_{j+1}, (1+5.1ε)s_{j+1}] we need kept leaves of stage j with parents on x, z′−x ∈ F_{j+1}. In units of s_{j+1} the numbers x run over [½+τ−7ε, ½+τ−4.1ε], 0 ≤ τ ≤ 5.1ε, and the core numbers of stage j over [½−5.9ε, ½+0.7ε]: they have a part of length ≥ ε in common. This is a third test (Q1), made *in stage j* with 1[z′−x ∈ F_{j+1}]; F_{j+1} was fixed at the beginning. So at the end at least νρs^(1−4a₀) such kept leaves exist; the repairs have used up at most Cs^(1−c₄). ∎

### 4.5 Why nothing piles up: the whole count

| quantity | size at scale s | adds up over stages? |
|---|---|---|
| used in advance | ≤ Cs^(1−4a₀)/κ | no: only O(1/κ) stages reach a scale |
| nodes minus numbers due | O(s^(1−4a₀)/κ+√s) | no: counted from the first stage on (§3) |
| low minus high | O(s^(4/5)) for nodes, O(s^(1−4a₀)/κ) for numbers | no: the same |
| sum of parents and leaves minus sum of places | O(s^(2−4a₀)/κ) | no: steered to 0 in each law |
| error of the law of a stage | s^(−2c₃) | no: absorbed by the next law |
| kept leaves | s^(1−4a₀) | no: gone after one more stage |
| short lengths | O(√s) for each stage | yes: O(√s) in all, a geometric sum |
| chance of failure | exp(−s^(1/20)) | yes: small for large s₀ |

(The random placing in 4.2 succeeds with positive probability *from any state*. So Lemma S is used as a plain statement; only the choices made at the beginning need a sum of probabilities.)

## 5. What is still missing for Target A

1. *The corner:* done in [`CORNER.md`](CORNER.md), unrefereed. There numbers and places are counted from the corner, not from the end of the line; x+y = z stays true.
2. *The last part,* from s of order N/200 to the middle: [`MIDDLE.md`](MIDDLE.md), unrefereed.

*Kept back for MIDDLE:* thin random sets of numbers and lengths (the reserve and the loose sets), and one node q with its neighbours. *Why the stages are not disturbed.* Numbers due before the last stage are not kept back at all. Numbers and places that a stage uses in advance may be. These sets are larger than the thin sets O_j, F_j, …, so it is not enough that "few elements are missing". But their coins are independent of all other coins of §1. So they take from each count of §1 only the share that their probabilities say, at most half, up to s^(−1/3) (Chernoff); *Typical* is asked with these coins included. Keeping back q and its neighbours adds at most Δ² components and open edges.

**Larger degrees:** Δ enters through ρ^(Δ+1) in §4.1 and Δ^D in §4.2. Not done.

**Method and credit.** The random placing: Adamaszek, Allen, Grosu, Hladký, as in AA. The matching: Ehard, Glock, Joos. Repair scale by scale: iterative absorption (Barber, Kühn, Lo, Osthus). Lemma 4: Doeblin's condition. "G₀ is linear": the usual stability argument for Cauchy's equation (Hyers–Ulam). *Forgetting as the repair of gap 1:* proposed by referee A2; the two slopes in Lemma 1: referee A1.

## 6. What changed, and what a referee should look at first

| doubt | answer |
|---|---|
| A2 gap 1: the (g) tests do not start at 1 | true. Their ideal value is now their own start value; the bias touches only near nodes (Lemma 4), s^(0.7) of them |
| A2 gap 2: where kept leaves' parents are | point 5 of the state, test (Q1) made one stage earlier with a set fixed at the beginning |
| Do dedicated sets depend on the past? | no longer asked: all coins are thrown at the beginning, and only counts up to constants are used |
| A1: parents are not r times inner nodes after the restriction | Lemma 1 rewritten: true support, two slopes, tilted i |
| A1: why the rest is orthogonal to the modes | Lemma 1(e) |
| p depends on n′; (Q3) undefined | §3; (Q3) removed |

| C: numbers moved between stages could empty a thin set | true. What is really used or moved is s^(1−4a₀), less than every thin count |

First to check: **Lemma 4 and "Near nodes are few"** (that c₂ does not depend on a₀); **Lemma 1(d), (e)** (constants of the limit picture, order η then ε); **point 5** (ranges).
