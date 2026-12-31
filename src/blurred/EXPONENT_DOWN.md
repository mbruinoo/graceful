# Every tree: error of order n^(6/13), up to logarithms (brief notes/briefs/2026-12-31_exponent_down.md)

**Theorem (unrefereed; 31 Dec 2026).** There are constants K, C so that every tree on n ≥ 2 nodes can be numbered 0..n−1, each number once, with

  **the k-th shortest edge of length within K·n^(6/13)·(log n)^C of k, for every k.**

6/13 = 0.4615…; the [proved bound](../../notes/proofs/below_half_B_31dec.md) has 1/2 − 1/320 = 0.4969. Nothing is assumed about the tree. K and C are not computed: a statement about growth, not about sizes one can draw.
By hand. It uses the lemmas of that page (called **B** here: filling, order, signs, even row, rounding, boxes) and Brouwer's theorem; no step rests on a computation.

**What is new against B.** B puts all pieces into one row, one after the other, so a big piece, or one with many contacts, disturbs everybody, and the loss is counted against the largest piece.
Here pieces are sorted into **classes** of equal pieces (up to a factor 2 in nodes, spine and contacts), and **all classes run side by side, each at a constant speed from beginning to end**. In a class of N pieces every unevenness is 1/N. No piece is "rich", no small powers are given away, and longest steps are bounded by comparison instead of by an energy argument.

![](../../figures/exponent_down.png)

*Left: the plan. Right and below: a tree of 20 nodes with three such classes, numbered so, error 1 ([script](../figs/exponent_down.py) re-checks it).*

> **Added 31 Dec, reader B:** the clean page is [`exponent_down_B_31dec.md`](../../notes/proofs/exponent_down_B_31dec.md): the theorem passes, with (log n)³. Two corrections to section 8 below, both found by [referee A](../../tools/meet/referee/down_A.md): μ(T_b) = b+2 holds for a root on the path, for other roots only μ ≥ b+2;
> and the sentence "with the cut of (i) … only the edges from U to the heavy pieces still need the row" is not shown.

## 1. Set-up

L = log₂ n; K is a constant that may change; "polylog" is a power of L. Conventions (time, tag, slot, box, hub, c, m, ν, local) as in B. Put

  E₁ = n^(6/13)·L^C, h = E₁, E = E₁L², X = n/E, λ = 1/E₁, R̂ = 2X/E₁, w = 1/(8R̂).

Then λR̂⁶ = 64·n⁶/(E₁¹³L¹²) is below any fixed negative power of L if C is large. **This one inequality is what fixes 6/13.** We show error ≤ E·polylog.

**Cut** as in B: |U| ≤ n/X = E, components of at most X nodes. Those with ≥ h nodes are the *pieces*; the others are light branches at U.
**Local branches:** in a piece with c′ light branches the largest min(c′, ⌈E₁⌉) are local. So a piece has at least E₁ steps (if all are local, all its ≥ h nodes are steps), and light nodes ≤ (c′/E₁)·steps.
**Classes:** pieces whose numbers of steps, of (non-local) contacts and of light nodes agree up to a factor 2: at most K·L³ classes. A class with fewer than E₁ pieces is *small*; all small classes together are **lane 0**. Every other class j is a **lane**, with N = N_j ≥ E₁ pieces, S steps, n_j nodes, R = R_j = n_j/S.

* R_j ≤ 1 + X/E₁ ≤ R̂. (a)
* S_j ≥ N_jE₁ ≥ E₁², so S_j/n ≥ K⁻¹/(R̂L²), and N_jR_j = N_jn_j/S_j ≤ n/E₁. (b)
* If there is no lane but lane 0, there are ≤ KE₁L³ pieces, and B's Theorem 2 finishes. So let there be a lane.

**Order and sides in a lane:** B's Lemma 3 with (steps, light nodes, contacts, ν-mass) minus the mean, then Lemma 4 with (top node, steps, contacts, light nodes, ν-mass), high minus low. As all pieces are equal up to a factor 2: *at share v of the steps, the share of pieces begun, of the contacts, light mass and ν-mass of the low hubs, and of the high hubs, is v (times its total) up to K/N*, and high minus low is at most K pieces' worth. (c)
(ν-mass: up to K/N of the light mass.) Write ω = K/N ≤ Kλ. In lane 0: only the signs, for the steps; partial sums ≤ KX.

## 2. The plan

U first, all low. Then, from time |U| to n, all at once, with lane j using the share β_j ≈ n_j/(n−|U|) of all time:
* the light branches at U in solo boxes [|U|, n] (constant speed);
* lane 0: its pieces one after the other, each hub's light branches in a solo box from the hub to n; the steps take what is left of its share (this fits: B, section 4, or Lemma 2 with solo boxes only);
* each lane j: B's row with its own w-windows (B, section 6, with β = 1, r = R_j − 1, on the lane's own clock), pair boxes with the share 1−2θ of the contacts, the rest ℓ_a ∈ [θc_a, 4θc_a] in solo boxes; hubs in the last K/N of the lane have as rest box the last K/N of the lane.

A lane's clock runs at constant speed against time, so boxes are stretches of time. **P and Q are common to all lanes.** B's box identity holds for *any* P, Q: a low hub gives high contacts at rate κdQ, a high hub low contacts at rate κdP, and slots and tags have the same law κdy. So it does not matter which lanes move P and Q.

**The equation for D = Q − P.** In lane j let ō_j = β_jg_i/z_i (speed of its own steps), γ^m_j = Σκ(m_a−m_b)/2, γ^ν_j = Σκ(ν_a−ν_b)/2 over the pair boxes there, s_j = ±1 the colour of the step. Let the steps take the speed o_j = ō_j − D′γ^m_j, so that each lane uses exactly β_j. Counting high minus low,

  D′·(B + Σ_j s_jγ^m_j) = Σ_j s_jō_j + Σ_jγ^ν_j, B = 1 − Σκν̄ (all boxes; ν̄ = (ν_a+ν_b)/2, or ν for a solo box). (1)

As |ν| ≤ m, B ≥ Σ_jō_j up to the small terms of section 3 (lane 0 included).

**Fixed point.** Unknowns: ρ_i for the steps of the lanes, |ρ_i| ≤ K₃λR̂², and the ℓ_a. From them: z in each lane by B's Lemma 2 with g_i = 1+ρ_i; the clocks; κ; D′ from (1); then new ρ_i = ∫_{step i} D′γ^m dy and new ℓ_a = c_a − (contacts used in a's pair boxes, κΔQ or κΔP).
z, κ and the break points are continuous in the unknowns and D′ is bounded and piecewise constant, so the map is continuous. Section 3: it goes into its set. At a fixed point each step's node is placed exactly once (∫o_j = g_i − ρ_i = 1), all contacts are used, each lane ends at n;
P′, Q′ ≥ 0, since (P′,Q′) = (own steps) + A(P′,Q′) with A ≥ 0 and column sums at most 1 − Σō_j + Σ|γ^m_j| < 1.

## 3. The estimates

Fix a lane; its clock is scaled to [0,1], so a step lasts 1/S on average. θ = K₀L^{K}λR̂³.

**(2) Comparison.** Let z⁰ be the time the model of B, section 6, spends on each step. B's Lemma 6: one share v takes model time ≤ 1.25; so z⁰_i ≤ 1.25R nodes, and windows have model length exactly w. Let δ_i = ∂F/∂z_i(z⁰). Then

  **|δ_i|·z⁰_i ≤ η := K(R·ω/w + R·θ·L).**

*Pair boxes:* hubs are at their share up to ω, a model time Kω; the density of boxes over i has variation K/w in the hub's share; by (c) the light speed is the model's up to Kω/w, and z⁰ ≤ KR. The factor 1−2θ costs θ·R.
*ρ_i:* |ρ_i| ≤ Kλ R̂²; it is ∫D′γ^m, in the lane itself ≤ KRω/w by (5). (The set is cut down to this bound lane by lane.)
*Rest boxes:* at model time t they run at a speed ≤ 4θ∫_{s<t} V′(s)ds/(1−s) up to (c), V′ = density of hubs. V′ ≤ K on [w,1−w], where the integral over the first zone is ≤ KwR ≤ K: so ≤ KθL there. In the last zone V′ increases with t, so ≤ KθL·max(1, V′(t)), and z⁰ = R/V′(t) up to a constant: the product is ≤ KθRL. ∎

**(3) Total displacement.** Lemma 2 of B: Σg_iψ(x_i) ≤ Σδ_iz⁰_ix_i with x_i = z_i/z⁰_i − 1 (ψ written in 1+x). With ψ ≥ x²/(2+2|x|), g ≥ ½ and Cauchy–Schwarz, Y = Σ|x_i|/S satisfies Y² ≤ 2ηY(2+2Y), so Y ≤ 8η. Hence Σ|z_i−z⁰_i| ≤ KRηS ≤ Kηn_j:
**every step starts at its model time up to d := Kη.** (B lost another factor R here and a square root.)

**(4) Windows and longest step.** R·d/w ≤ K(R²ω/w² + R²θL/w) ≤ K·polylog·(λR̂⁴ + λR̂⁶) → 0. So pair boxes have their model length up to a factor 1 ± Kd/w. The speed of the steps is g_i/z_i = 1 − Σ W_J/Z_J; replacing Z_J by Z⁰_J in the pair boxes costs Kd/w ≪ 1/R; the rest boxes run at ≤ KθRL ≪ 1/R
(use z ≥ ½, so a box over yS steps lasts yS/2 nodes at least); and |δ_i| ≤ η/z⁰_i. So **½z⁰_i ≤ z_i ≤ 2z⁰_i ≤ 3R**, and ō_j ≥ β_j/(KR_j) all the time. With (b): **B ≥ 1/(KR̂L²).**

**(5) |γ^m_j|, |γ^ν_j| ≤ Kβ_jω/w.** Move hubs to their share: Kω of the steps, by (4) a time ≤ Kω. Then as in B (7) the sum is ∫g dN with one g for low and high hubs (the pairing is symmetric), N = low minus high mass ≤ ω by (c), and var g ≤ K/w: window boxes over i have lengths in [w/2, 2w], and their ends increase with the hub's share. ∎
As ō_j ≥ β_j/(KR_j): Σ_j(|γ^m_j|+|γ^ν_j|)/B ≤ Σ_jKR_jω_j/w ≤ K·polylog·λR̂² → 0. In particular |D′| ≤ 3, and new |ρ_i| ≤ 3·(length of step i)·|γ^m| ≤ KRω/w.

**(6) |D(y) − D(y′)| ≤ D\* := polylog·λR̂²·n, for all times y, y′ ≥ |U|.** By (5) the terms with γ in (1) contribute at most that. There remains Σ_j∫s_jō_j/B.
*B is a function of small variation plus a small error.* In lane k, Σκν̄ is ∫g dN with N now the ν-mass, = (mean ν)·v·(light mass) ± ω: a main part G_k plus an error ≤ Kβ_kω_k/w. G_k is the speed of boxes with hubs spread evenly in share. In the middle, if τ(t) is the real time of the hub at model time t,
G_k ∝ ∫_{t−w}^{t}ds/(τ(s+w)−τ(s)), whose derivative is 1/(τ(t+w)−τ(t)) − 1/(τ(t)−τ(t−w)), at most K|Δ(t+w)−2Δ(t)+Δ(t−w)|/w² with Δ = τ(t)−t of variation ≤ d by (3); its integral is ≤ Kd·w/w² = Kd/w ≤ 1.
In the end zones windows only start, or only stop: variation K; end boxes are nested: K. Rest boxes and lane 0: solo boxes only start, variation ≤ their final speed ≤ K. So B = B⁰ + (error), var B⁰ ≤ K, and |error|/B ≤ Σ_kKβ_kω_k/(wB) ≤ polylog·λR̂² as B ≥ β_k/(KR_k).
*Error part:* Σ_j∫ō_j/B·|error|/B⁰ ≤ polylog·λR̂²·n, as Σō_j ≤ 2B. *Main part:* one step contributes s_i·g_i·(mean of 1/B⁰ over the step). The ρ-part of g_i is ≤ KRω/w, small as before. By parts, with partial sums of s_i at most KX in each lane (c) and in lane 0:
≤ KL³X·(sup + var)(1/B⁰) ≤ polylog·X·R̂², and X ≤ λn. ∎

**(7) The map goes into its set.** On a pair box a low hub uses x_J(1+ΔD/|J|) contacts, a high hub x_J(1−ΔD/|J|), and |ΔD|/|J| ≤ 2D\*/(wn) ≤ θ/2 by the choice of K₀. So θc_a ≤ ℓ_a ≤ 4θc_a, as ω ≪ θ. *No circle:* (2)–(5) use θ only through θR̂²L/w → 0; D\* does not depend on K₀. ∎

## 4. Counting

Round with B's Lemma 5 (branches below h nodes; density of slots Σκ ≤ Σκm < 1), number, and count with B's Lemma 1.
* **Given up:** edges with child in U, ≤ E; edges from U to small classes, ≤ KE₁L³; rest contacts of the last K/N of each lane, ≤ KθX each = polylog·λR̂³·R̂E₁ = polylog·R̂⁴ ≪ E₁.
* **Open:** in each of KL³ lanes one piece at a time: spine edges ≤ X/h ≤ R̂, local contacts ≤ E₁+1, inside a branch < h.
* **Contacts:** equal laws. Rounding KhL² = KE; hubs in U: E.
* **Edges from U to a lane.** Tags: starts of the pieces. Slots: y/2 for a high top node, n − y/2 for a low one, up to D\*/2+|U|. If the starts were even in time, with half of them high, slots and tags would agree (B, section 9). They are, up to a share K/N by (c), d by (3), and KwR because the end zones run faster. Cost in edges:
  K + N·Kd + N·KwR + N·D\*/n + N(|U|+E)/n. By (b), N·R ≤ n/E₁, so NwR ≤ n/(16X) = E/16; N·d ≤ K(R/w + NRθL) ≤ K·R̂² + polylog·(n/E₁)·λR̂³ = polylog·R̂⁴; N·D\*/n ≤ polylog·R̂³; N ≤ n/h. As R̂⁶ ≪ E₁ all are ≤ KE.

Sum over the lanes: E·polylog = n^(6/13)·polylog. ∎

## 5. What binds now

Two losses meet at 6/13; the others have room.
1. **θ:** P and Q drift apart by D\*, a hub then uses a little more or less of its boxes, and the reserve θ for this disturbs the even row (λR̂⁶ ≪ 1). Correcting the weights of the pair boxes themselves, instead of keeping a reserve, would remove this one.
2. **End zones:** the first and last windows of a row run faster by the factor R, so N·wR edges to U start at the wrong time. This forces w ≤ 1/R̂ in the largest class.

The edges given up at U are |U| = n/X. *Not improved here.* Route (b) of the brief, one plan for the whole tree with slots and tags of equal law and bounded rates, was **not attempted**, neither by proof nor by a grid; it stays open.

## 6. Checks ([`exponent_down.py`](exponent_down.py), about two minutes; [output](exponent_down.out))

They test the mechanism; the bound says nothing at such sizes.

| what | result |
|---|---|
| the inequalities as powers of n, exact fractions, 61 × 61 grid of (size, number) of pieces | at 6/13 none is violated; the θ condition is tight; at 6/13 − 1/200 it fails |
| (4), one class with N ≥ 64R⁴, R = 2, 3, 4 (up to 16,400 pieces) | longest step ≤ 1.16R; windows 0.44w to 1.46w, better as N grows |
| the same outside the range, N < R⁴ | (4) fails there: longest step up to 47R, windows down to 0. The condition is used |
| lanes side by side with one P, Q, a class of 2 to 4 large pieces, leaves at the root; 3 shapes, 5 seeds each, 22,000 to 64,000 nodes, pieces *not* put in even order | 12 of 15 settle; 3 do not (these sizes are far below N ≥ 64R⁴, and the proof gives a fixed point, not that iteration finds it). In the 12: P′, Q′ ≥ 0, slots and tags agree to 10⁻¹¹ of up to 47,487 contacts |
| control: contacts of high hubs spread in Q instead of P | off by 45 to 167 contacts |
| the 12 trees really numbered, simple rounding | error 53 to 285, between 0.35√n and 1.13√n. No gain over older constructions is claimed at these sizes |

Not tested: (6), and the rounding lemma.

## 7. For the referee: where to push

1. (6), "B is a function of small variation plus a small error". Without it the variation of 1/B costs another R̂ and the exponent would be 7/15.
2. (2), rest boxes in the last end zone: δ_iz⁰_i ≤ KθRL and not KθR²L.
3. (b): every lane has at least E₁² steps, hence B ≥ 1/(KR̂L²) at every time. This is why small classes may sit in lane 0 with solo boxes only, whatever they look like.
4. Solo boxes add nothing to the right side of (1), only κν to B.

## 8. How far can this kind of proof go? To n^(1/3), and one family shows it

Every proof of this kind so far pays for three things: the cut nodes (|U|), the size h below which a branch counts as light, and d, the most children with at least h nodes below them that one node of T−U has (open spine edges, up to a logarithm). Let **μ(T)** be the least |U| + h + d over all U and h ≥ 2.

**Statement (unrefereed).** (i) μ(T) ≤ 3⌈n^(1/3)⌉ for every tree, rooted anywhere. (ii) For the tree T_b, a path of b nodes, b children at each, b leaves at each child (n = b + b² + b³), **μ = b + 2**, about n^(1/3).

![](../../figures/method_floor.png)

*Proof.* (i) h = t = ⌈n^(1/3)⌉, U = the nodes with more than t children that have ≥ t nodes below them. The nodes with ≥ t nodes below them form a tree; its end nodes have disjoint sets of ≥ t nodes below, so there are at most n/t of them, and Σ(children − 1) over its other nodes is less than that. So t|U| ≤ n/t, |U| ≤ t. Removing U only makes branches smaller, so d ≤ t.
(ii) U = the path, h = 2 leaves stars: d = 0, sum b + 2. Conversely, if |U| ≥ b the sum is ≥ b + 2. If |U| < b, some path node has its whole group untouched: b children with b + 1 nodes each. Then h ≤ b + 1 gives d ≥ b, and h ≥ b + 2 is enough by itself. ∎

*What it says.* Between 6/13 and 1/3 the loss is in the row (section 5), not in the shape of the tree: with the cut of (i) in place of the cut by size, only the edges from U to the heavy pieces still need the row. Below 1/3 this accounting stops at T_b, and a new way to pay for the cut nodes' own edges is needed.
*What it does not say:* that T_b itself is hard. This is a limit of the bookkeeping, not a lower bound for the error of any numbering.
Check: [`method_floor.py`](method_floor.py) ([output](method_floor.out)): (i) on 4,000 random trees to 400 nodes, (ii) by exact search for b = 2, 3.

## Words

| word | plain meaning | example (figure) |
|---|---|---|
| class | pieces alike up to a factor 2 in steps, contacts and light nodes | the 4 blue pieces |
| lane | a class with many pieces, run from beginning to end at constant speed | a coloured bar |
| lane 0 | all pieces from classes with few members, one after the other | |
| R | nodes per step in a lane; R̂ the largest possible | 1 in the figure |
| own speed ō, B | how fast the steps of a lane are placed; B: what is left when each contact's surplus colour is taken off | leaves only: B is the own speed of all |
| D, D\* | high minus low numbers used; its bound | |
| θ, reserve | share of a hub's contacts kept out of the pair boxes | |
| d | how far a step starts from its place in the even plan | |
| polylog | some fixed power of log n | |
