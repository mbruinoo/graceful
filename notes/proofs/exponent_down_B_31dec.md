# Every tree can be numbered with an error of order n^(6/13)·(log n)³ (reader B, 31 Dec 2026)

**Theorem.** There is a constant K such that the nodes of every tree on n ≥ 2 nodes can be numbered 0, 1, …, n−1, each number once, so that for every k

  **the k-th shortest edge has length within K·n^(6/13)·(log₂ n)³ of k.**

The bound so far was [K·n^(1/2−1/320)](below_half_B_31dec.md); 6/13 = 0.4615…. Nothing is assumed about the tree. K is not computed: this is a statement about growth.
By hand; the only result used without proof is Brouwer's fixed point theorem.

**Reader B's check:** passed. [`EXPONENT_DOWN.md`](../../src/blurred/EXPONENT_DOWN.md) (called **W**) is correct in every step of its theorem; small repairs in section 7. The idea and the architecture (classes of equal pieces, run side by side at constant speed, with common P and Q) are its writer's.
**New here:** the power of the logarithm is 3 (W: "some power C"), because the free constant C of W can be taken 0; the variation step (6) is a separate lemma with its constant, and is tested; every estimate is written out in one unit. No status is set here.

![](../../figures/exponent_down.png)

*From the writer's page. Left: the plan. Right and below: a tree of 20 nodes with three classes, numbered so, error 1.*

## 0. What is used from the earlier page

[`below_half_B_31dec.md`](below_half_B_31dec.md) is called **H**. Its conventions stay: low nodes get 0, 1, …, high nodes n−1, n−2, …; *time* = nodes placed so far; P(y), Q(y) low and high nodes at time y, P+Q = y, D = Q−P; *tag* = time an edge's child is placed, *slot* = n−1−length. The error is at most F if slots and tags agree below every K up to F.
A *hub* has c light branches of mean size m; ν = mean of (nodes of the contact's colour − others), |ν| ≤ m. From H:

* **H1 (counting).** For any order and ends: error ≤ 1 + (most low–high edges open at one time, parent placed first) + (most by which slots and tags of the *other* edges differ below some K). An edge may be given up at cost 1.
* **H2 (filling).** For weights W_J on boxes J (runs of steps) and g_i > 0 there is exactly one z with z_i = g_i + z_iΣ_{J∋i}W_J/Z_J, Z_J = Σ_{i∈J}z_i. It is continuous in (W, g), z_i ≥ g_i, Σz_i = Σg_i + ΣW_J. For every z⁰ > 0, with δ_i = g_i/z⁰_i + Σ_{J∋i}W_J/Z⁰_J − 1 and ψ(t) = t−1−log t: Σg_iψ(z_i/z⁰_i) ≤ Σδ_i(z_i−z⁰_i).
* **H3, H4 (order, signs).** Vectors in R^d with entries ≤ 1 in size and sum 0 can be ordered with all partial sums ≤ d; any sequence of such vectors has signs with all partial sums ≤ 2d. (Steinitz, Grinberg–Sevastyanov; Bárány–Grinberg.)
* **H5 (rounding).** A plan whose contacts (those not given up) have slots and tags of equal law, density ≤ 1, light branches < h nodes, can be made a numbering at cost K·h·(log₂n+1)². (Beck–Fiala.)
* **H6 (even row).** For r ≥ 0, w ≤ 1/8, rw ≤ 1/8 there is a row on the time interval [0,1] with total speed 1: spine speed v = v_mH + v_e, light mass r per unit of spine, window boxes [t,t+w] and end boxes [t,1−t]. v is continuous, equal to v_m on [w,1−w], decreasing on [0,w], mirrored; v_m ≤ v ≤ 1.25(1+r)v_m, and v_m ≤ ∫v ≤ 1.25v_m.
  V = share done, so **V′ ≥ 0.8**, V′ ≤ 1.25(1+r). π = the measure on [0,1]² saying which shares are paired: symmetric, uniform marginals; a share has at most three partners, monotone in the share, with weights monotone on three intervals.
* **H, Theorem 2.** If U is a set of nodes and T−U has N components with ≥ h nodes, each ≤ X: error ≤ 3|U| + N + X/h + Kh(log₂n+1)².
* **H, section 2 (boxes).** *Pair box* on a stretch J between a low hub and a high hub: the low hub gets high contacts at rate κdQ, the high hub low contacts at rate κdP. *Solo box* of one hub, from the hub to n: high contacts at κdQ, low ones at κdP. Slots and tags then both have the law κdy, **for any P and Q**.

K is an absolute constant that may change; K₀, K₃ are fixed. n is large (small n: enlarge K).

## 1. Sizes, cut, lanes

L = log₂n and

  **E₁ = n^(6/13), h = ⌈E₁⌉, E = E₁L², X = n/E, λ = 1/E₁, R̂ = 2X/E₁, w = 1/(8R̂).**

So R̂ = 2n^(1/13)L^(−2) and

  **λR̂⁶ = 64·L^(−12). (1)**

This fixes 6/13. By (1), λR̂^k for k ≤ 5 is a negative power of n up to logarithms: any power of L times it tends to 0.

**Cut.** Root the tree; while some node has more than X remaining nodes at or below it, put a lowest such node into U and remove all of them. |U| ≤ n/X = E; components of T−U have ≤ X nodes. *Pieces*: components with ≥ h nodes. The others are light branches at U.
In a piece the *spine* is the set of nodes with ≥ h nodes of the piece at or below them; the rest falls into light branches. **Of the c′ light branches of a piece the min(c′, ⌈E₁⌉) largest are *local***: walked node by node right after their hub. *Steps* = nodes of the spine and of local branches. "Contacts", c, m, ν from now on mean the non-local branches.
A piece has at least E₁ steps (if all branches are local, all its nodes are steps), and its light nodes are at most c′/E₁ ≤ X/E₁ times its steps.

**Classes.** Two pieces are in one class if their numbers of steps, of contacts and of light nodes are each both 0 or in the same interval [2^k, 2^(k+1)). At most KL³ classes. Classes with fewer than E₁ pieces are put together as **lane 0**: at most KL³E₁ pieces. Every other class is a **lane** j: N_j ≥ E₁ pieces, S_j steps, n_j nodes, R_j = n_j/S_j, ω_j = 1/N_j ≤ λ.

* R_j ≤ 1 + X/E₁ ≤ R̂. (2)
* S_j ≥ N_jE₁ ≥ E₁² = 2n/(R̂L²), and N_jR_j = n_jN_j/S_j ≤ n_j/E₁. (3)

*If there is no lane*, H Theorem 2 gives error ≤ 3E + KL³E₁ + R̂ + KhL², which is the theorem. (This covers the star and every tree without pieces.) From now on there is a lane.

**Order and sides in a lane.** Order by H3 (d = 4) with (steps, contacts, light nodes, ν-mass Σcν) minus the mean, then choose which colour is high by H4 (d = 5) with (1 for the top node, steps, contacts, light nodes, ν-mass), high minus low; each entry divided by its largest possible size in the class. Pieces of a class are equal up to a factor 2, so a bounded number of pieces is a share ≤ Kω of anything:

**(4)** *When the share v of the lane's steps is done, the share done of its pieces, of the contacts, of the light mass and of the ν-mass (this one relative to the light mass) is v ± Kω, for low hubs and for high hubs alone too; high minus low, for each of these and for steps, is at most K pieces' worth; high minus low top nodes ≤ 10.*

In particular C_low, C_high = ½C(1 ± Kω), and a hub's share of contacts and its place in steps agree up to Kω. In lane 0 only signs are chosen (d = 1, steps): partial sums of high minus low steps are ≤ 3X.

## 2. The plan

U first, all low: time 0 to |U|. **Then all lanes at once, from |U| to n.** A lane has its own clock, which counts the lane's nodes; it is stretched by a constant factor to fill [|U|, n]. So a box that is even on the lane's clock is even in time.

* *Light branches at U:* solo boxes from |U|.
* *Lane 0:* pieces one after another, solo boxes for all contacts; z by H2 with g = 1.
* *Lane j:* the row of H6 with r = R_j−1 and the common w (rw ≤ 1/8 by (2)). Each low hub owns an interval of length c_a/C_low of [0,1], in order; high hubs likewise. Pair box J = (a,b) gets x_J = (1−2θ)·min(C_low,C_high)·π(interval of a × interval of b). The hub keeps ℓ_a contacts, about 2θc_a, its *reserve*, in a solo box. For hubs in the last K/N_j of the lane the reserve box is that last K/N_j. (A lane without contacts has z = 1 and nothing below is needed for it.)

  **θ = K₀L⁵λR̂³.** By (1), θ times R̂² and any power of L tends to 0.

**Fixed point.** Unknowns, for the lanes: ρ_i for every step, |ρ_i| ≤ Λ_j := K₃R_jω_j/w; ℓ_a for every hub, θc_a ≤ ℓ_a ≤ 4θc_a. Note Λ_j ≤ KλR̂². From them:
1. z in lane j from H2 with g_i = 1+ρ_i, weights W_J = x_J(m_a+m_b) and ℓ_am_a. Its clock runs to Σz_i; the *speed* of the lane is β_j = Σz_i/(n−|U|), and step i lasts z_i/β_j in time.
2. κ_J = 2x_J/|J|, |J| the length of the box in time; for solo boxes κ = ℓ_a/|J|.
3. *Own speed* ō_j = β_jg_i/z_i. *Unevenness* γ^m_j = Σκ_J(m_a−m_b)/2, γ^ν_j = Σκ_J(ν_a−ν_b)/2 over the pair boxes of lane j at that time. s_j = ±1: the step's end (+ high). ν̄ = (ν_a+ν_b)/2, or ν for a solo box.

   **D′·(B + Σ_js_jγ^m_j) = Σ_js_jō_j + Σ_jγ^ν_j, B = 1 − Σκν̄ over all boxes at that time; D = −|U| at time |U|. (5)**
4. New ρ_i = ∫_{step i}D′γ^m_jdy; new ℓ_a = c_a − (contacts a uses in its pair boxes: Σκ_JΔQ if low, Σκ_JΔP if high).

*Why (5).* In a pair box nodes are placed at rate κ(Q′m_a+P′m_b) = κ(m_a+m_b)/2 + D′κ(m_a−m_b)/2, high minus low at rate κ(Q′ν_a−P′ν_b) = κ(ν_a−ν_b)/2 + D′κν̄. By H2 a lane's speed is β_j = ō_j + Σκ(m_a+m_b)/2; so if its steps are placed at rate o_j = ō_j − D′γ^m_j the lane uses β_j in all, and D′ = Σs_jo_j + (boxes) is (5).

**At a fixed point** everything fits. Step i is placed exactly once: ∫o_j = g_i − ρ_i = 1. All contacts are used. The clock of lane j is right: with Δ_J = ΔD/|J| the light nodes are Σx_J[(1+Δ_J)m_a + (1−Δ_J)m_b] + Σℓ_am_a, and Σx_JΔ_J(m_a−m_b) = ∫D′γ^m_j = Σρ_i, so Σz_i = S_j + Σρ_i + Σx_J(m_a+m_b) + Σℓ_am_a = n_j.
So all speeds add to 1. And P′, Q′ ≥ 0: (P′,Q′) solves (p,q) = (own steps, o_j ≥ 0) + A(p,q), A ≥ 0, with column sums Σκm_a and Σκm_b ≤ 1 − Σō_j + Σ|γ^m_j| < 1 by (8), (9).

**Speeds and B.** Off the fixed point the clocks change by ≤ K(θ+λR̂²) of n, so the speeds add to 1 ± K(θ+λR̂²) and

  B ≥ 1 − Σκ(mean size) ≥ Σ_jō_j − K(θ+λR̂²), lane 0 included. (6)

## 3. One lane against the even row

*Unit:* the lane's own clock scaled so that n_j nodes are 1. Write N, S, R, ω for N_j, …. z⁰_i = (time the row of H6 spends on the i-th share 1/S)·n_j. By H6, **1 ≤ z⁰_i ≤ 1.25R**, Σz⁰_i = n_j; a share v takes model time ≤ 1.25v; model boxes are ≥ w long.

**(7) |δ_i|·z⁰_i ≤ η := K(Rω/w + RθL).** *Proof.* In the row the total speed is 1. Compare term by term; each error in speed is multiplied by z⁰_i ≤ 1.25R, or by z⁰_i ≤ K·R/V′(t), t the model time of step i.
* *Spine:* 1/z⁰_i is a value v within the step, where v changes by ≤ (K/w)·(1.25/S). Fine, S ≥ N. ρ_i: at most Λ = K₃Rω/w.
* *Pair boxes.* Move every hub to its share: by (4) it moves by a share Kω, a time ≤ Kω. Lengths change by a factor 1 ± Kω/w. Boxes that begin or stop to contain i have an end within Kω (in share) of i; their contacts are ≤ Kω of all, and so is their light mass, by (4) and the monotone partners in H6; over length ≥ w/2 this is a speed ≤ Kω/w.
  Replacing the light mass by one spread evenly over the shares changes ∫g dN with var g ≤ K/w and |N − even| ≤ Kω: again Kω/w. min(C_low,C_high): a factor 1 ± Kω. The factor 1−2θ: ≤ 2θ.
* *Reserves.* Their speed at t is ≤ 4θ∫dN(s)/(1−s) over hubs s < t. Hubs in the first zone or the middle, with 1−s in [2^(−k), 2^(1−k)], have mass ≤ K·2^(−k), so ≤ Kθ for each of ≤ KL values of k (the first zone has mass ≤ 1 and 1−s ≥ 7/8). In the last zone V′ increases, so a group with 1−s in [u,2u] before t has mass ≤ KuV′(t), and Kω more from (4).
  The latter counts ω/u ≤ KV′(t): if u ≥ w/4 it is ≤ 4ω/w ≤ 1; if u < w/4, then V′ differs by a bounded factor from s to the end, and the share left at s is ≥ Kω and ≤ KuV′(t). The common box of the last hubs: mass ≤ Kθω, length ≥ ω/(KV′(1)), speed ≤ KθV′(t). In all ≤ KθL·max(1,V′(t)), and z⁰_i ≤ KR/V′(t), V′ ≥ 0.8. ∎

**(8) Every step starts within d := Kη of its model time, and Σ|z_i−z⁰_i| ≤ d·n_j. Moreover Rd/w → 0, ½z⁰_i ≤ z_i ≤ 2z⁰_i ≤ 3R, pair boxes keep their model length up to a factor 1 ± 2d/w, and ō_j ≥ β_j/(4R_j) ≥ 1/(KR̂L²) at every time.**
*Proof.* Let x_i = z_i/z⁰_i−1 and Y = Σ|x_i|/S. H2 with g ≥ ½ and ψ(1+x) ≥ x²/(2+2|x|): Σx_i²/(2+2|x_i|) ≤ 2ηYS. Cauchy–Schwarz: Y² ≤ 2ηY·(2+2Y), so Y ≤ 8η, and Σ|z_i−z⁰_i| ≤ 1.25R·8ηS.
Next Rd/w ≤ K(R²ω/w² + R²θL/w) ≤ K(λR̂⁴ + K₀L⁶λR̂⁶) → 0, the last by (1): it is 64KK₀L^(−6). Box ends move by ≤ d; lengths are ≥ w.
Finally g_i/z_i = 1 − Σ_{J∋i}W_J/Z_J, while g_i/z⁰_i = 1 + δ_i − ΣW_J/Z⁰_J. The pair parts differ by ≤ Kd/w. The reserves run at ≤ KθRL in z (z ≥ ½, so a box over yS steps lasts ≥ yS/2 nodes, and the hubs between y and 2y from the end have light mass ≤ Kyn_j) and in z⁰. |δ_i| ≤ η/z⁰_i. All three are o(1/R), and g_i/z⁰_i ≥ 1/(3R): so z_i = z⁰_i(1+o(1)).
Then ō_j = β_jg_i/z_i, β_j ≥ n_j/(2n), and (3). ∎ With (6): **B ≥ ½Σ_jō_j ≥ 1/(KR̂L²)**, because (θ+λR̂²)R̂L² → 0.

**(9) |γ^m_j|, |γ^ν_j| ≤ Kβ_jω/w.** *Proof.* Divide by β_j: the lane's own unit. Move hubs to their shares: a share Kω is KωS steps, a time ≤ Kω by z_i ≤ 3R; as in (7) this costs Kω/w. Now, π being symmetric, the sum is ∫g dN with **one** g for low and high hubs, g(v) = Σ over partners v′ with the present moment between, weight/(time between), and N(v) = (light mass, or ν-mass) of low hubs minus that of high hubs up to share v, |N| ≤ Kω by (4).
Variation of g: window boxes over one moment have lengths in [w/2,2w], and both ends increase with v while they stay within 2w of that moment; so the length has variation ≤ Kw, its inverse ≤ K/w. End boxes are ≥ ½ long: K. ∎

So Σ_j(|γ^m_j|+|γ^ν_j|)/B ≤ Σ_jKR_jω_j/w ≤ KL³λR̂² → 0. Hence |D′| ≤ 3 by (5), as Σō_j ≤ 2B, and the new ρ_i is ≤ 3·(z_i/β_j)·Kβ_jω/w ≤ K·R_jω_j/w: this K is **K₃**. (The K in (9) comes from "lengths in [w/2,2w]" and "z ≤ 3R" only, which hold for large n whatever K₀, K₃ are.)

## 4. High minus low stays small

**Lemma 7 (windows on a displaced clock).** Let τ be increasing on [0,1], τ(u+w)−τ(u) ≥ w/2 for 0 ≤ u ≤ 1−w, and let τ(t)−t have total variation ≤ d. Then I(t) = ∫ du/(τ(u+w)−τ(u)) over the u in [0,1−w] with u ≤ t ≤ u+w has variation ≤ 4 + 8d/w.
*Proof.* For t in [w,1−w], I′ = 1/(τ(t+w)−τ(t)) − 1/(τ(t)−τ(t−w)), of size ≤ (4/w²)·|Δ(t+w)−2Δ(t)+Δ(t−w)|, Δ(t) = τ(t)−t. Since ∫|Δ(t+w)−Δ(t)|dt ≤ w·var Δ, the integral of the second difference is ≤ 2wd. So the middle has variation ≤ 8d/w. On [0,w) windows only begin, on (1−w,1] they only end, and I ≤ w·(2/w) = 2. ∎

**(10) |D(y)−D(y′)| ≤ D\* := KL⁵λR̂²n for all y, y′ ≥ |U|.**
*Proof.* **Step 1.** By (9), replacing (5) by D′ = Σ_js_jō_j/B changes D′ by ≤ KL³λR̂².

**Step 2: B = B⁰ + (error), var B⁰ ≤ K, |error|/B ≤ KL³λR̂².** Take the pair boxes of lane k in Σκν̄, divided by β_k. As in (9), moving hubs to their shares and then replacing the ν-mass of low and of high hubs by one spread evenly costs Kω/w each (var g ≤ K/w, and (4)). What is left is a multiple, at most 1 in size, of ∫∫π(dv,dv′)/|T(v′)−T(v)| over the pairs with the present moment between, T(v) the real clock at share v.
In model time, τ(s) = T(V(s)), its window part is a constant ≤ K times I(τ^(−1)(·)) of Lemma 7: τ(s)−s has variation ≤ d by (8) (inside steps ≤ KRω more, from the change of v), and d/w → 0. The coefficient is (light share of the lane)·v_m/∫v ≤ 1. End boxes [τ(s),τ(1−s)] are nested, so they first only begin and then only end, and their speed is ≤ K. So variation ≤ Kβ_k.
The solo boxes of U are constant; those of lane 0 and the reserves only begin (the last box of a lane begins once), so their variation is at most their final speed, ≤ Kβ_k. Sum: var B⁰ ≤ KΣβ_k ≤ K. The error is ≤ ΣKβ_kω_k/w, and B ≥ β_k/(KR_k) for each k.

**Step 3.** As Σō_j ≤ 2B, the error contributes ≤ KL³λR̂²n. In Σ_j∫s_jō_j/B⁰ step i contributes s_i(1+ρ_i)·(mean of 1/B⁰ over the step); the ρ-parts sum to ≤ K·max|ρ|·n ≤ KλR̂²n. For the rest sum by parts in each of the ≤ KL³ lanes: partial sums of s_i are ≤ KX by (4), in lane 0 too; and 1/B⁰ has size and variation ≤ K(R̂L²)². So ≤ KL³·X·R̂²L⁴ = KL⁷R̂²·λn/L², as X = n/(E₁L²). ∎

**(11) The map goes into its set.** The new ρ: end of section 3. In pair box J a low hub uses x_J(1+Δ_J) contacts, a high hub x_J(1−Δ_J), and |Δ_J| ≤ D\*/|J| ≤ D\*·3/(wn) ≤ KL⁵λR̂³ ≤ θ/2 by the choice of K₀. As Σ_bx_J = c_a(1−2θ)(1±Kω) and ω ≤ λ is far below θ, the new ℓ_a is between θc_a and 4θc_a.
*Continuity:* z is continuous (H2), so are the clocks and κ; D′ is bounded and constant between finitely many times that move continuously, so its integrals are continuous. ∎ Brouwer gives the fixed point.

*Order of constants, no circle.* (7)–(9) need of θ only θR̂²L/w → 0, true for every fixed K₀; the constants in (9), (10) and K₃ do not depend on K₀. First K₃, then K₀, then n large.

## 5. Counting

Take a fixed point, round by H5 (all densities are ≤ Σκ·(mean size) < 1; contacts given up are left out), number, count by H1. Nodes are where the plan has them up to KhL² + KL³ numbers (a step is one node, whenever it falls inside its stretch).

| edges | cost |
|---|---|
| child in U; hubs of U numbered below \|U\| where \|U\| is planned | ≤ 2E |
| U to the pieces of lane 0 (given up) | KL³E₁ |
| reserves of the last K/N of each lane (given up: that box begins before the hub) | KθX per lane; in all KL⁸λR̂³·R̂E₁ = KL⁸R̂⁴ ≪ E₁ |
| open: each lane is in one piece at a time | per lane: spine edges ≤ X/h ≤ R̂, local contacts ≤ E₁+1, inside a branch < h. In all KL³E₁ |
| all other contacts: equal laws | 0, and rounding KhL² = KE |
| **U to the lanes** | below: ≤ KE |

**U to a lane.** Tag: the time y of the top node. Slot: Q(y)+O(|U|) = y/2 + O(D\*+|U|) if the top node is high, n − y/2 + O(D\*+|U|) if low. *If* starts were even in time and half of them high, there would be N_jK/n slots below K, for K ≤ n/2 from the high ones with y < 2K, for K ≥ n/2 from the other side as well; and N_jK/n tags.
They are even up to: Kω of the pieces by (4), d by (8), and KwR_j, because V(t) = t ± KwR_j in the row. So the cost in edges is at most
K + KN_jd + KN_jwR_j + KN_j(D\*+E+L³)/n + (rounding, ≤ KN_jE/n). By (3), summed over lanes:
* ΣN_jR_jw ≤ (n/E₁)·w = E₁L²/16 = E/16, since n/E₁ = ½R̂E₁L²;
* ΣN_jd ≤ ΣK(R_j/w + N_jR_jθL) ≤ KL³R̂² + K(n/E₁)·L⁶λR̂³ ≤ KL³R̂² + KL⁸R̂⁴ ≪ E₁;
* N_jD\*/n ≤ KL⁵λR̂²·R̂E₁L² = KL⁷R̂³ ≪ E₁, and N_jE/n ≤ E/E₁ = L².

**Total: K·E₁·L³ = K·n^(6/13)·(log₂ n)³.** ∎

*Machine-only steps:* none.

## 6. What binds, and a lead

Two places are tight in powers of n: the reserve θ in (8), λR̂⁶ → 0, and the end zones, ΣNwR ≤ E. Everything else has room.

**Lead (not checked).** The reserve is counted too harshly. In (11) a low hub's reserve is 2θc_a − c_aΦ and a high hub's 2θc_a + c_aΦ, with the *same* function Φ of the share (π is symmetric). So the uneven parts of low and high reserves cancel up to Kω in (7), like γ in (9). What disturbs the row is then only the uniform reserve 2θ, which is known beforehand.
If the row of H6 can be rebuilt with a uniform reserve inside (steps still ≤ KR, windows still between w/2 and 2w), the condition λR̂⁶ → 0 falls away, λR̂⁴ → 0 is left, and the same counting would give the exponent **4/9**. The gap is that new row: the reserve speeds up near the end, so windows are no longer exactly even.

## 7. Check of W, and answer to referee A

**W's theorem: correct.** Its places to push:
1. *(6), variation of B:* right. It is Lemma 7 with step 2 of (10). 7/15 is not needed.
2. *(2), reserves in the last zone:* right; the one thing to add is the error Kω of (4) inside each group, done in (7).
3. *B ≥ 1/(KR̂L²) from (b):* right, and it needs only one lane.
4. *Solo boxes add only κν to B:* right.

| [A's repair](../../tools/meet/referee/down_A.md) | here |
|---|---|
| 1. Section 8 (ii), "μ = b+2" fails for some rootings | **A is right**, and my own search agrees: T₃ gives 5 from path nodes and children, 6 from a leaf. Section 8 below has the corrected statement and proof |
| 2. Section 8, "only the edges from U to the heavy pieces still need the row" is not shown | **A is right.** Dropped. Section 8 says only what is proved |
| 3. "B ≥ Σō up to small terms": write the term | Done: (6), and its use after (8) |

*Mine, none changes the result:* (a) C can be 0, so the power of the logarithm is 3; (b) in W (6) the clock inside a step is not the model's: KRω more, harmless; (c) W (3) bounds the displacement, what (6) needs is its *variation*: the same sum bounds it, now said.

## 8. A floor for this way of counting (W, section 8, corrected)

Root T. For a set U of nodes and h ≥ 2 let d be the largest number of children of a node of T−U that have at least h nodes of T−U at or below them (connected through T−U). μ(T) = least |U| + h + d.

**(i) μ(T) ≤ 3⌈n^(1/3)⌉ for every tree and root. (ii) Let T_b be a path of b ≥ 2 nodes, b children at each, b leaves at each child, n = b+b²+b³. Then μ ≥ b+2 for every root, with equality when the root is on the path.**
*Proof.* (i) t = ⌈n^(1/3)⌉ = h. Call a node heavy if ≥ t nodes are at or below it. Heavy nodes form a tree; its end nodes lie above disjoint sets, so there are ≤ n/t of them, and Σ(heavy children − 1) over the other heavy nodes is < n/t. U = the nodes with more than t heavy children: t|U| < n/t, so |U| ≤ t. Removing U makes nothing heavy, so d ≤ t.
(ii) U = the path, h = 2: only stars with their centre on top are left (root on the path), d = 0, sum b+2. For the lower bound: if |U| ≥ b, the sum is ≥ b+2. If |U| < b, some *group* (path node, its children, their leaves) misses U. If one such group does not hold the root, its path node has b children with b+1 nodes each: h ≤ b+1 gives d ≥ b, sum ≥ b+2; h ≥ b+2 is enough alone.
If the only such group holds the root, |U| ≥ b−1, and its path node still has ≥ b−1 such children: h ≤ b+1 gives a sum ≥ (b−1)+2+(b−1) ≥ b+2. ∎

This is a limit of one way of counting, on the three costs |U|, h, d. It does not say that T_b is hard to number, nor that the plan above can reach n^(1/3).

## 9. Checks ([`check.py`](check_down_B/check.py), written from this page; [`run.sh`](check_down_B/run.sh), about a minute; [output](check_down_B/run.out))

They test the mechanism; the bound says nothing at such sizes. Taken over from my earlier check of H: the solver for H2 and the algorithms for H3, H4. In part T the program gets a tree as a parent list and does everything itself: cut, pieces, local branches, classes, order, signs, fixed point, numbering.

| what | result |
|---|---|
| every comparison of powers, exact fractions, grid of (R, N) | at 6/13 none violated; equal, as they should be, in (8) for the reserve (the logarithms decide), in ΣNwR ≤ E, and in X ≤ λn; at 6/13 − 1/500 the reserve condition fails |
| Lemma 7 alone, 850 displaced clocks | never above 4 + 8d/w; the middle part at most 2.13 d/w (bound 8) |
| **(10) step 2 in a real plan** (A: "checked by hand only"): two classes, 59 to 497 pieces per lane | the error of B falls like 1/N: N·(error) stays between 5 and 34; the main part's variation stays 0.45 to 1.16 |
| (8), (9), (10) in the same runs, n = 2,536 to 20,322 | steps go from 0.72–1.76 to 0.92–1.34 of the model's; N·γ ≤ 6.2 throughout; (range of D)·N/n between 1.6 and 2.4 |
| whole trees: 9 runs of part T (1,884 to 11,967 nodes, up to 8 cut nodes, up to 4 lanes and lane 0, T₁₂ and T₁₆ among them) and 5 of the scan above | **11 of 14 settle**, in 6 to 10 rounds. In the 7 of part T: speeds add to 1, P′, Q′ ≥ 0, B ≥ own speeds, slots and tags agree to 2·10⁻¹² of up to 3,182 contacts. **3 do not:** a reserve goes below 0 (one-class tree, seed 1; T₁₂ with θ = 0.1, while θ = 0.25 works; the scan at N = 100). My reading: too few pieces for that θ, far from the proof's range |
| control: contacts of the high hub put at the low hub's place | slots and tags differ by 10 to 19 contacts |
| the 7 trees of part T that settled, really numbered, simple rounding | errors 15 to 97, between 0.35√n and 0.89√n. No gain over older constructions is claimed |
| μ(T_b) for b = 2 (every root), b = 3 (path, child, leaf) | 4; and 5, 5, 6 |

**Not tested:** the rounding H5 at its constants; large R (these lanes have R ≤ 2.4); (7) for the reserves near the end on its own; the lead in section 6.

## 10. Prior work

Method: the page H and W; rounding, order and signs are credited in section 0 and proved in H. Nearest results: [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331), error εn for every large tree, without a rate; [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577), degrees up to order n/log n. See [`lit_nearly_31dec.md`](../lit_nearly_31dec.md).

## Words

| word | plain meaning | example |
|---|---|---|
| low, high, time, tag, slot | as in H | in a graceful numbering the slots are 0, 1, …, n−2 |
| piece, U | a part left when the few cut nodes U are removed | the branches at one root |
| step | a node of a piece's backbone, or of a branch walked with it | |
| class, lane | pieces alike up to a factor 2; a class with many pieces, run from beginning to end at constant speed | a coloured bar in the picture |
| lane 0 | the pieces of all small classes, one after the other | |
| R; R̂ | nodes per step in a lane; the most possible | 1 if all branches are walked |
| own speed ō | how fast a lane's own steps are placed | |
| B | 1 minus the surplus colour of all light branches being placed | only leaves: B = sum of own speeds |
| D, D\* | high minus low numbers given out; the bound for its change | |
| reserve θ, ℓ | contacts a hub keeps out of its pair boxes, to even out what it uses | |
| d | how far a step starts from its time in the even row | |
| ω | one piece's share of its lane, 1/N | |
