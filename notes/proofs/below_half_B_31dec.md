# Every tree can be numbered with an error of smaller order than √n (reader B, 31 Dec 2026)

**Theorem 1.** There is a constant K such that the nodes of every tree on n nodes can be numbered 0, 1, …, n−1, each number once, so that for every k

  **the k-th shortest edge has length within K·n^(1/2 − 1/320) of k.**

**Theorem 2.** Let U be a set of nodes of a tree on n nodes, h ≥ 2. Of the components left when U is removed, let N have at least h nodes, each of these at most X. Then the same holds with
3|U| + N + X/h + K·h·(log₂ n + 1)² in place of K·n^(1/2−1/320), K an absolute constant.

The bound for every tree so far was [4√n](every_tree_B_31dec.md). Nothing is assumed about the tree. K is not computed, and the gain is a statement about growth: n^(1/320) is below 1.05 at a million nodes.
By hand; the only result used without proof is Brouwer's fixed point theorem.

**Reader B's check:** passed. [`BELOW_HALF.md`](../../src/blurred/BELOW_HALF.md) is correct in all its steps, up to the small repairs in section 10. The idea and the architecture (pair boxes, the concave function, the fixed point) are its writer's.
**New here:** the tight inequality is gone: with w = n^(−8a), ω = n^(−75a) the comparison in (6) is n^(−24a) against n^(−30a), where it was −27 against −28; the order and sign lemmas are proved on the page; the comparison point is written out. Verdict formed without referee A's page. No status is set here.

![A pair of hubs, the row of pieces, and measured errors](../../figures/below_half.png)

*From the writer's page. Left: a low hub and a high hub fill the stretch between them together; every length occurs once.*

## 0. Conventions

Numbers are given out from both ends. The p-th *low* node gets p, the q-th *high* node gets n−1−q (p, q = 0, 1, …). *Time* = nodes placed so far. An edge has a **tag**, the time at which its child is placed, and a **slot**, n−1−length.
Low p with high q: slot p+q. Two low nodes p < p′: slot n−1−(p′−p).

Let e(t) = #(edges longer than t) − (n−1−t). If |e| ≤ F for all t, the k-th shortest length is within F of k ([proof](even_branches_B_31dec.md), section 0). With K = n−1−t we have e(t) = #(slots < K) − K, and #(tags < K) is K or K−1. So **we must make slots and tags equally many below every K.**

K also denotes an absolute constant that may change from line to line; the subscripted K₀…K₃ are fixed, in an order given in section 8.

**Lemma 1 (counting).** In any order of placing and any choice of ends, let G be the low–high edges whose parent is placed before the child. Then |e| ≤ 1 + max_K #{edges of G open at K} + max_K |#slots < K − #tags < K| over the edges not in G. (*Open at K*: parent's time < K ≤ child's time. An edge may also be given up, at cost 1.)
*Proof.* Let the parent be placed at time s, the child at time u > s. Say the child is high: it is number q = Q(u), the parent is p with P(s) = p ≤ P(u), so s ≤ p + Q(s) ≤ p+q ≤ P(u)+Q(u) = u. So slot and tag lie on different sides of K only if s < K ≤ u. Same with the ends exchanged. ∎

## 1. Three tools

**Lemma 2 (filling).** Steps 1..S; *boxes* J, sets of consecutive steps, with weights W_J ≥ 0; g_i > 0. For z ∈ (0,∞)^S put Z_J = Σ_{i∈J} z_i and F(z) = Σ_J W_J log Z_J + Σ g_i log z_i − Σ z_i. Then F has exactly one maximum z*, it is continuous in (W, g), and there

  z_i = g_i + z_i·Σ_{J∋i} W_J/Z_J,  so z_i ≥ g_i and Σ z_i = Σ g_i + ΣW_J.

Moreover for every z, with δ_i = ∂F/∂z_i(z) and ψ(t) = t − 1 − log t:  **Σ g_i ψ(z*_i/z_i) ≤ Σ δ_i (z*_i − z_i).**
*Proof.* F is strictly concave and tends to −∞ when some z_i → 0 or ∞; the equation is z_i ∂F/∂z_i = 0. For the last claim use F(z) ≤ F(z*) and bound every term of F(z*) by its tangent at z; for g_i log z_i the tangent exceeds it by g_i ψ(z*_i/z_i). ∎

*In words:* step i lasts z_i; it holds g_i nodes of its own, and each box is used up at the constant rate W_J/Z_J over its whole length.

**Lemma 3 (order).** Vectors v₁..v_N in R^d with all coordinates at most 1 in size and sum 0 can be ordered so that every partial sum has all coordinates at most d in size. (Steinitz 1913; this constant and proof: Grinberg and Sevastyanov 1980.)
*Proof.* We find sets V_N ⊃ V_{N−1} ⊃ … ⊃ V_d, |V_k| = k, and α on V_k with 0 ≤ α ≤ 1, Σα = k−d, Σα(v)v = 0. Start: α = (N−d)/N. From V_k (k > d): the α' in [0,1]^k with Σα' = k−1−d, Σα'(v)v = 0 form a polytope, nonempty (scale α).
A vertex of it has at least k−d−1 coordinates 0 or 1. If none is 0, these are ones and the d+1 or fewer others are positive, so the sum exceeds k−1−d. So some coordinate is 0: drop that vector. The sum over V_k is Σ(1−α(v))v, of size at most Σ(1−α) = d; for k < d there are at most d terms. ∎

**Lemma 4 (signs).** For v₁, v₂, … in R^d with coordinates at most 1 in size there are signs with all partial sums of ±v_k at most 2d in size. (Bárány and Grinberg 1981, with 2d−1.)
*Proof.* Keep x with −1 ≤ x_i ≤ 1, Σ_{i≤k} x_i v_i = 0 and at most d coordinates not ±1 ("free"). Vector k+1 enters with x = 0; if d+1 are free, move along a linear relation among them until one becomes ±1, then it is fixed for good. The final signs differ from x at time k only at the ≤ d free places, by less than 2 each. ∎

## 2. Exact boxes

Let P(y) + Q(y) = y be planned numbers of low and high nodes at time y ∈ [0,n]; D = Q − P. For a box J write [y₀,y₁] for its stretch of time and ΔP, ΔQ for the increments. A *hub* is a node with light branches; the node of the branch next to the hub is its *contact*.

**Pair box.** A low hub at s_a, a high hub at s_b, J the stretch between them. The low hub gets high contacts at rate κ dQ, the high hub low contacts at rate κ dP.
*Tags:* κ(dP+dQ) = κ dy. *Slots,* if s_a < s_b: P(s_a) + Q(y) runs from s_a to P(s_a)+Q(s_b), and Q(s_b) + P(y) from there to s_b, both with density κ. If s_b < s_a: Q(s_b)+P(y) from s_b to Q(s_b)+P(s_a), then P(s_a)+Q(y) from there to s_a.
**So slots and tags have the same law, κ dy on J, for any P, Q and either order of the hubs.** The first hub uses κΔQ contacts, the second κΔP.

**Solo box.** One hub at s, J = [s,n], contacts high at rate κ dQ and low at rate κ dP. For a low hub the slots are P(s)+Q(y), from s to P(s)+Q(n), and n−P(y)+P(s) (off by 1 at most), from n−P(n)+P(s) = P(s)+Q(n) to n. Again κ dy on J. For a high hub exchange the ends.

**Nodes used.** At a hub let c be the number of light branches, m their mean size, ν the mean of (nodes of the contact's colour − others); |ν| ≤ m, m ≥ 1. A light branch is placed whole, each colour at its end. In a step let q high and p low nodes be placed, z = p+q, d = q−p, own node ±1 (+ high). Then

  z = 1 + z·Σκ(m_a+m_b)/2 + d·Σκ(m_a−m_b)/2,  d = ±1 + d·Σκ(ν_a+ν_b)/2 + z·Σκ(ν_a−ν_b)/2,  (1)

sums over the boxes J containing the step, a its low and b its high hub; for a solo box m_a = m_b = m, ν_a = ν_b = ν.

## 3. From a plan to a numbering

A *plan*: steps in an order; for each light branch (fewer than h nodes) a probability law on (time, end of the contact); nondecreasing P, Q with (1) in every step. A hub is planned at the start of its step.

**Lemma 5 (rounding).** One time and end can be chosen for each light branch so that, for every y, the numbers of (i) light nodes with time ≤ y, (ii) low ones among them, (iii) contacts with time ≤ y, (iv) contacts with planned slot ≤ y are within ρ = 4(h+1)(M+1)² + 2h + 2 of the plan, M = ⌈log₂ n⌉, if the planned slots have density at most 1.
(Beck and Fiala 1981; with choices, Karp, Leighton, Rivest, Thompson, Vazirani, Vazirani 1987.)
*Proof.* Cut time and slots into unit cells. Unknowns x(branch, time cell, slot cell, end) ≥ 0, sum 1 for each branch; rows: each of the four counts over each dyadic interval of cells. An unknown lies in at most M+1 intervals per count, with weights below h, h and equal to 1, 1, so its column sum is at most Δ = (2h+2)(M+1).
Hold the branch sums of branches with fractional unknowns, and the dyadic rows whose fractional unknowns have weight more than 2Δ. With f fractional unknowns the first are at most f/2 (two unknowns at least in each), the second fewer than f/2. So there is a line along which all held rows stay constant; move until another unknown is 0 or 1.
After it is let go a row changes by at most 2Δ. A prefix is a union of at most M+1 dyadic intervals; a cell cut by y costs at most 2h+2. ∎

*Numbering.* Go through time; a step's own node takes the next number at its end, a light branch is placed whole, contact first, parents before children. Real numbers and times of all nodes are within Kρ of the planned ones.

*Given-up contacts:* if some contact edges are given up, the counts (iii), (iv) are taken over the contacts that are kept; the proof is the same.

**Consequence.** Let the contact edges not given up have planned slots and tags with equal laws of density ≤ 1. Then together they contribute at most Kρ to the last term of Lemma 1: moving slots by Kρ changes a count by at most the number of planned slots in a stretch of length Kρ, plus 2ρ.

## 4. Proof of Theorem 2

If n < h there is nothing to prove. Order: U, all low; then the components with at least h nodes, one after the other. In such a component the *spine* is the set of nodes with at least h nodes of the component at or below them, walked parents first; the components of the rest are light branches at the spine. Components with fewer than h nodes are light branches at U
(the contact edge goes up from the component's top node; the component that holds the root has none: give it to any node of U as a branch without a contact edge, cost 1).
All light branches get solo boxes, from their hub to n; those at U from time |U|−1, the start of the last step of U, so that there is a step even when no component has h nodes, as in a star; the hubs of U are planned there. (If U is empty and n ≥ h the whole tree is one component with at least h nodes, so there is always a step.) All g_i = 1. Lemma 2 with W = c·m gives z; its first equation is the first of (1). The second gives d = ±1/(1−Σκν), and 1−Σκν ≥ 1−Σκm = 1/z > 0, so |d| ≤ z and p, q ≥ 0. Total time Σz = n. Tags have density Σκ ≤ Σκm < 1.
* Given up: edges with child in U, at most |U|; edges from U to large components, at most N + 1.
* Hubs in U have numbers below |U| where |U|−1 was planned: slots move by less than |U|, cost |U|.
* Open: inside the one light branch being placed, < h; spine edges: unvisited children of visited nodes lie above disjoint sets of ≥ h nodes of one component, ≤ X/h.
* Contacts: Kρ. ∎

## 5. Cutting, order, sides

**Sizes.** a = 1/320, X = n^(1/2+a), h = n^(1/2−2a), η = n^(−2a), w = n^(−8a), ω = n^(−75a). n is large (small n: enlarge K). Powers of n^a are compared throughout; logarithms never matter, since every comparison with a logarithm has a power to spare.

**Cut.** Root the tree. While some node has more than X remaining nodes at or below it, put a lowest such node into U and remove all remaining at and below it. So |U| ≤ n/X = n^(1/2−a), and all components of T−U have at most X nodes; each but at most one hangs by its top node at a node of U.
*Pieces:* components with ≥ h nodes, N ≤ n/h = n^(1/2+2a) of them. The others are light branches at U. **If N ≤ n^(1/2−a), Theorem 2 gives Theorem 1.** Let N > n^(1/2−a).

**Padding.** In a piece with c′ light branches call the ⌈ηc′⌉ largest *local*; they hold at least the share η of its light nodes. They are walked node by node, straight after their hub. *Steps* are now: nodes of U, of spines and of local branches. A piece has at least ηh steps. Light branches, c, m, ν from now on mean the non-local ones.

**Rich pieces.** Let C be the number of contacts in the pieces not yet set aside. While C > n^(1/2−a) and one of them has more than ωC contacts, set it aside. Each time C falls by the factor 1−ω, so at most ω⁻¹ log n + 1 < n^(1/4) pieces are set aside (75/320 < 1/4). The others form **the row**: at least N/2 pieces, S steps, light mass M_ℓ, C contacts.
If C ≤ n^(1/2−a) at the end, make all light branches of the row local and give up their C contact edges ("bare row").
* R := n/S. The row has at least ½N·h ≥ ½n^(1−3a) nodes, so S ≥ ½n^(1−5a), **R ≤ 2n^(5a)**.
* **U and the rich pieces have at most ωS steps, the rich pieces at most ωS light nodes, and X ≤ ωS:** (1/2+a)+75a < 1−5a−75a, as 156a < 1/2.

**Order and sides.** Order the row by Lemma 3 with (steps/X, light nodes/X, contacts/(ωC)) minus the mean, d = 3. A piece can be used either way round (which colour is low). Choose by Lemma 4, d = 5, with the vectors: 1 (is the top node high or low); high minus low steps; and contacts, light nodes, ν-mass Σcν, each at low hubs minus at high hubs; each entry divided by its bound (1, X, ωC, X, X). Turning a piece round changes the sign of all five.

**(2)** *At the step where the share v of the row's steps is done:* the share of its pieces begun is v ± Kω; the share of the contacts of the low hubs, and of the high hubs, is v ± Kω; the light mass begun at low hubs, and at high hubs, is ½vM_ℓ ± KX(1+r), r = M_ℓ/S ≤ R, and the two differ by at most KX; high minus low steps, and ν-mass at low minus at high hubs, are at most KX; high minus low top nodes at most 10.
(After k pieces: steps kS/N_r ± 4X, etc., N_r the number of pieces in the row; divide by S and use X ≤ ωS. For the light mass: it is kM_ℓ/N_r ± 3X, and k = vN_r ± 4XN_r/S, which gives the term X·M_ℓ/S.) Note X(1+r) ≤ ωS(1+R) ≤ 2ωn. In particular C_low, C_high = ½C(1 ± Kω).

## 6. The even row

Continuous time 0 ≤ t ≤ 1, light mass r = M_ℓ/S per unit of spine, total speed β ≤ 1; w ≤ 1/8, rw ≤ 1/8 (true for large n: r ≤ R).
*Window hubs*, speed v_m·H(t), H = ½ on [0,w) and (1−w,1], else 1: hubs at t are paired with hubs at t+w and at t−w, speed ½v_m each where these exist. The boxes [t,t+w] give light nodes at speed r·v_m·min(1, t/w, (1−t)/w).
*End hubs*, speed v_e(t) on [0,w) and its mirror image: hub at t with hub at 1−t. Their boxes give speed r·I(t), I(t) = ∫₀^t 2v_e/(1−2u)du up to w, constant on [w,1−w], mirrored.

**Lemma 6.** The total speed can be made constantly β, with v_e ≥ 0 and 0.8β/(1+r) ≤ v_m ≤ β/(1+r). The spine speed v = v_mH + v_e is then continuous, v_m on [w,1−w], decreasing on [0,w], and v_m ≤ v ≤ min(β, 1.25(1+r)v_m).
*Proof.* On [w,1−w] the condition is v_m(1+r) + rI(w) = β. With Y = (I(w)−I)/v_m, on [0,w] it becomes v_e/v_m = ½ + r(1−t/w) + rY; and −Y′ = 2(v_e/v_m)/(1−2t), Y(w) = 0. Solve this linear equation backwards: Y ≥ 0, decreasing. As 2/(1−2t) ≤ 8/3 and rw ≤ 1/8, and ∫₀^w(½ + r(1−t/w))dt = w(1+r)/2,
Y(0) ≤ (8/3)·w(1+r)/2·e^(1/3) < 2w(1+r), so rY(0) ≤ (1+r)/4. Now v_m = β/(1+r+rY(0)), and v = v_m(1+r(1−t/w)+rY). ∎

Let V(t) = ∫₀^t v/∫₀¹ v, the share of the row done. ∫₀¹v ≤ v_m(1 + rw + 2w·(1+r)/4) ≤ 1.25v_m, so **V′ ≥ 0.8**, and V′ ≤ KR.
Let **π** be the measure on [0,1]² that says which shares are paired: from (V(t), V(t+w)) and its mirror image under exchange, weight ½v_m dt each, and from (V(t), V(1−t)), weight v_e dt, all over ∫v. **π is symmetric and both its marginals are uniform** (hubs at t are used with total speed v(t)).
Given one share v′, its partners are at most three, monotone in v′, with weights that are monotone functions of v′ on [0,V(w)], [V(w),V(1−w)], [V(1−w),1]. (M)

*Uniformity in use.* Let N₁(v) be the light mass of the low hubs owning contact shares ≤ v, N₂ for high hubs; by (2) both are ½vM_ℓ ± K(X(1+r)+ωM_ℓ) = ½vM_ℓ ± Kωn. Integrals ∫g dN₁ of a function g of variation and size at most B therefore equal ½M_ℓ∫g dv ± KωnB. (U)

## 7. The plan

Order: U, rich pieces, row.
* Light branches at U and at rich pieces: solo boxes, those at U from time |U| (here the row always gives steps after U, so the start at |U|−1 of section 4 is not needed).
* Row, *main part*. Each low hub owns an interval of length c_a/C_low of [0,1], in order; high hubs the same with C_high. Pair box J = (a,b) gets the number x_J = (1−2θ)·min(C_low,C_high)·π(interval of a × interval of b), rate κ_J = 2x_J/Z_J. So Σ_b x_J = c_a(1−2θ)(1 ± Kω).
* Row, *rest*: ℓ_a contacts of hub a, solo box from a to n; for a hub within the last X steps, instead the box of the last X steps, with both ends used as in a solo box.

θ = K₀ωR⁵/w², a power −75+25+16 = −34 of n^a. ρ̄ = K₃ωR⁴/w, power −47.

**The map.** On the set of all (ρ_i, ℓ_a) with |ρ_i| ≤ ρ̄ for every step, θc_a ≤ ℓ_a ≤ 4θc_a for every hub of the row:
1. z = the maximum of Lemma 2 for g_i = 1+ρ_i and weights x_J(m_a+m_b), ℓ_am_a, and cm at U and rich hubs;
2. κ from z; d_i from the second equation of (1); D = Σd_i, P = (y−D)/2, Q = (y+D)/2, y = Σz_i;
3. new ℓ_a = c_a − (contacts used by a in its pair boxes: Σκ_JΔQ for a low hub, Σκ_JΔP for a high one); new ρ_i = d_i·Σ_{J∋i}κ_J(m_a−m_b)/2.

Section 8: the map is continuous and goes into its set. By Brouwer it has a fixed point. **At a fixed point** (1) holds in every step, each hub's contacts are used exactly, so Σz = n; and p, q ≥ 0: the equations (1) for (p,q) read (p,q) = (own node) + A(p,q) with A ≥ 0 and column sums Σκm_b (from p), Σκm_a (from q),
each at most 1 − g_i/z_i + |Σκ(m_a−m_b)/2| ≤ 1 − 1/(2000R) + KωR³/w < 1 by (6), (7). By section 2, slots and tags of all contacts have equal laws, except the rest-contacts of the last X steps.

(Bare row: no boxes in the row, ρ = 0, no fixed point needed. The rate σ of the solo boxes is constant on the row, so z = 1/(1−σ), d = ±1/(1−Σκν) there, and (8), (10) below hold trivially.)

## 8. The estimates

(ρ,ℓ) is any point of the set. Z_J, z, κ, d belong to it. z_i ≥ g_i ≥ ½.

**(3) Z_J ≥ wn/(4R) for pair boxes.** Paired shares differ by at least 0.8w; hubs are at their share ± Kω; so J has at least ½wS steps. ∎

**Comparison point z⁰.** On U: z⁰ = 1+ρ_i; no box contains these steps, so this is z_i. Let A be the number of rich steps, W the light mass at U and rich pieces, n₀ = n−|U| = A+S+M_ℓ+W, and β = 1 − W/n₀. On rich steps z⁰ = 1/β. On the row take the model of section 6 with this β, lasting T = (S+M_ℓ)/β, and let z⁰_i be the time it spends on the i-th share 1/S.
Total: (A+S+M_ℓ)/β = n₀. By Lemma 6, **1 ≤ z⁰_i ≤ 1.25(1+r)/β = 1.25T/S ≤ 1.25R**, also 1/β ≤ n₀/S ≤ R; and T ≥ (1−Kω)n₀; the model's boxes have length ≥ ½wn.

**(4) |∂F/∂z_i(z⁰)| ≤ δ̄ := KθR log n for every step not in U.** The derivative is g_i/z⁰_i + Σ_{J∋i}W_J/Z⁰_J − 1.
*Rich steps:* 1/z⁰ = β; the boxes of U have total weight W minus at most ωS, and length n₀; the rich boxes add at most KωS/n₀. So it is ≤ Kω. *Row:* compare with v + (light speed of the pair boxes) + (1−β) = 1.
(i) 1/z⁰_i is a value of v within the step, and changes in v there are ≤ K·R/(wn) ≤ ω. Solo boxes of U and rich pieces: W/n₀ ± Kω.
(ii) Pair boxes. Their speed is Σ over low and high hubs of (light mass) × ∫(1/length)·1[i in the box] over partners. As a function of the hub's share this has variation ≤ K/(wn) by (M), as the model's lengths are wT or T(1−2t); so by (U) replacing real light mass by the uniform one costs Kωn/(wn). Hubs are off their share by KωS steps, a time ≤ Kωn; this changes 1/length by a factor 1 ± Kω/w,
and changes which boxes contain i only for boxes with an end within Kω of i: mass ≤ Kωn by (M), (U), over ½wn. In all Kω/w. The factor 1−2θ costs Kθ.
(iii) Rest boxes: hubs between y and 2y steps from the end, y ≥ X, have light mass ≤ yr + KX(1+r) ≤ KyR by (2), of which 4θ is used, in boxes of length ≥ y: rate ≤ KθR for each of ≤ log₂n doublings. The box of the last X steps: mass ≤ KθXR, length ≥ X.
(iv) |ρ_i|/z⁰_i ≤ ρ̄. — All are ≤ KθR log n since ω/w, ρ̄ ≤ Kθ. ∎

**(5)** Lemma 2 gives Σψ(z_i/z⁰_i) ≤ 2δ̄·Σ(z_i+z⁰_i) ≤ Kδ̄n = Kδ̄R·S.

**(6) z_i ≤ 1000R for every i.** On U z_i ≤ 2. Let σ be the rate of all solo boxes of U and rich pieces on the row. Summing z_i(1−σ) ≥ g_i over the row, 1−σ ≥ ½S/Σz ≥ 1/(3R); on rich steps the rate is at most σ, so z_i ≤ 6R.
In the row let z be largest at i*, value Z > 1000R. Put ζ = max(2/Z, K₁ωR/w, K₁θR log n); then ζ < 1/(400R) for large n (powers −75+10+8 and −34+10). The rate Σ_{J∋i*}W_J/Z_J is 1−g/Z ≥ 1−ζ. Go at most τS steps from i*, inside the row, on a side where there is room, τ = ζw/(K₂R).
Pair boxes lost have an end in between: their mass is ≤ K(τ+ω)n by (M), (U), so the rate lost is ≤ K(τ+ω)·4R/w ≤ ζ. Rest boxes have total rate ≤ KθR log n ≤ ζ (as (iii), with z ≥ ½). So on these τS steps the rate is ≥ 1−3ζ, z_i ≥ 1/(6ζ), z_i/z⁰_i ≥ 1/(8ζR) ≥ 50, and ψ is at least half of that:
Σψ ≥ τS/(16ζR) = wS/(16K₂R²). With (5): w ≤ Kδ̄R³ = KθR⁴log n, that is **w³ ≤ KωR⁹ log n**. The powers are −24 on the left and −75+45 = −30 on the right: false for large n. ∎

**(7) |Σ_{J∋i}κ_J(m_a−m_b)| and |Σ_{J∋i}κ_J(ν_a−ν_b)| are ≤ KωR³/w.** Solo boxes contribute 0. *Move every hub to its share* (its place in the row = its share of contacts): places move by KωS steps, times by ≤ KωS·1000R = Kωn, so by (3) lengths change by factors 1 ± KωR/w, and boxes that begin or stop to contain i have mass ≤ Kωn, rate ≤ KωR/w. Also C_low/C_high = 1 ± Kω. After this, by the symmetry of π,
the sum is 2(1−2θ)∫g dN with N(v) = (light mass, or ν-mass) of low hubs up to share v minus that of high hubs, and **one and the same g** for both: g(v) = Σ over the partners v′ of v with i between, weight/(time between v and v′). By (2), |N| ≤ K(X+ωn) ≤ Kωn (ν-mass is at most light mass).
Variation of g: the weights give K/min length ≤ KR/(wn); the length of a box is (start time of one end) − (start time of the other), and in each of the families of (M) both are monotone functions of v. Window boxes that contain i have their ends within the largest window length of i, at most KwRS steps or a time KwRS·1000R = KwRn, so each end's time changes by at most that in all, and the length has variation ≤ 2KwRn. The ends of end boxes stay in the two end zones, again KwRS steps. This gives KwRn/(wn/4R)² = KR³/(wn). Product: KωR³/w. ∎

**(8) |D| ≤ G := KωR⁴n/w.** B_i = 1−Σκ(ν_a+ν_b)/2 ≥ 1−Σκ(m_a+m_b)/2 = g_i/z_i ≥ 1/(2000R), and d_i = ±1/B_i + z_iΣκ(ν_a−ν_b)/(2B_i). The second parts sum to ≤ n·KωR³/w·R. For the first: partial sums of ±1 are ≤ KωS; 1/B has variation ≤ KR²·(sum of all rates, each box twice) ≤ KR²(n·4R/(wn) + 2 + KθR log n) ≤ KR³/w. By parts: ≤ KωS(R³/w+R). ∎

**(9) The map goes into its set.** By (6)–(8) |d_i| ≤ 2000R(1+1000R·KωR³/w) ≤ KR, so new |ρ_i| ≤ KωR⁴/w: this K is K₃. On a pair box a low hub uses κ_JΔQ = x_J(1+ΔD/Z_J), a high hub x_J(1−ΔD/Z_J), and |ΔD|/Z_J ≤ 2G·4R/(wn) = KωR⁵/w² ≤ θ/2 by the choice of K₀. So hub a keeps between c_a(1−(1−2θ)(1+θ/2)(1+Kω)) > θc_a and c_a(1−(1−2θ)(1−θ/2)(1−Kω)) < 4θc_a.
Continuity: Lemma 2, and B_i > 0. ∎

*Order of constants.* The constants in (6) (the 1000), (7), (8) and K₃ do not depend on K₀, K₁, K₂, K₃. First K₃, then K₀, then K₁, K₂, then n large.

**(10) Time passes the row evenly.** ψ(1+x) ≥ x²/(2+2|x|), so with x_i = z_i/z⁰_i−1 Cauchy–Schwarz gives (Σ|x_i|)² ≤ Kδ̄RS·(2S+Σ|x_i|), Σ|x_i| ≤ K√(δ̄R)·S. Hence steps start at the comparison's times up to 1.25R·K√(δ̄R)S = Kn√(δ̄R), of power (−34+10)/2 = −12 up to a logarithm.
In the comparison the row starts at time ≤ Kωn and has constant speed but for end zones holding a share ≤ KwR, power −3. With (2): **the number of row pieces begun by time y is N_r·y/n ± N·K·n^(−3a), that is ± K·n^(1/2−a), and half of them (± 5) have a high top node.**

## 9. End of the proof of Theorem 1

Take a fixed point, round (Lemma 5), number, count (Lemma 1).
* **Given up:** edges with child in U, ≤ |U| ≤ n^(1/2−a); edges from U to rich pieces, < n^(1/4)·2; rest-contacts of the last X steps, ≤ KθXR = K·n^(1/2−28a); for a bare row its C ≤ n^(1/2−a) contacts.
* **Open:** pieces are walked one at a time: spine edges ≤ X/h = n^(3a); contact edges of local branches ≤ ηX+1 = n^(1/2−a)+1; inside a branch < h.
* **Edges from U to the row.** Planned tag: the time y of the top node. Slot: high top node Q(y)+O(|U|) = y/2 + O(G+|U|); low top node (length P(y)−O(|U|)) n − y/2 + O(G+|U|). For K ≤ n/2 the slots below K are those of the high top nodes with y < 2K, by (10) ½N_r·2K/n = N_rK/n; for K ≥ n/2 all high ones and the low ones with y > 2(n−K), ½N_r + ½N_r(2K/n−1) = N_rK/n. The tags below K are N_rK/n too.
  Error K·n^(1/2−a) + K·N(G+|U|+ρ)/n, and N·G/n has power 1/2 + (2−75+20+8)a.
* **All other contacts:** equal laws. Density: Σκ ≤ Σκ(m_a+m_b)/2 < 1. Hubs in U have numbers below |U| where |U| was planned: ≤ |U|. Rounding: Kρ ≤ K·n^(1/2−2a)log²n.

Everything is ≤ K·n^(1/2−a), a = 1/320. ∎

## 10. Check of the original page

**[`BELOW_HALF.md`](../../src/blurred/BELOW_HALF.md): correct.** Its own list of places to push:
* *(6), −27 against −28:* right, and true for large n, but the logarithm rides on a single n^a. Not needed: see the sizes above.
* *(7), same g for low and high hubs:* right, but only after hubs are moved to their shares and the ratio C_low/C_high is counted; both cost less than the bound.
* *(4)(iii):* right. The doubling starts at y = X, where the error X in (2) is absorbed.
* *Lemma 3 with slot cells:* right. The hubs' planned numbers are fixed before rounding starts, so a slot cell is part of the option.
* *Order of constants:* no circle.

Repairs, all written in above: (a) the comparison point's β was defined through rates that depend on the comparison itself, and on U the value 1/(1−rates) must mean 1, since U's boxes start after U; (b) in (4) and (6) the mass of boxes "with an end there" needs the partner's branches too, which are not controlled by the light mass near i; statement (M) with (U) does it;
(c) slots of hubs in U cost another |U| (3|U| in Theorem 2); (d) "p, q ≥ 0" and Σz = n hold at the fixed point only, which is where they are used; (e) the bare row needs its own line.

**No step is machine-only**, there or here.

**Referee C** ([a fresh read](../../tools/meet/referee/half_C.md), 31 Dec, after the above): Theorem 1 stands. One hole in Theorem 2 that everyone before had missed: when every component left by U is small (a star), the boxes at U held no step. Mended in section 4 in one line, C's wording, with C's smaller points in sections 1, 4 and 6; no bound changes. (Put in by the acting helm; reader B agrees, and added C's point on given-up contacts in section 3, a clause in section 7, and a test of the star case.)

**Answer to [referee A](../../tools/meet/referee/half_A.md)** (read after this page was written and pushed; A's verdict: stands, small repairs; A also finds no circle and no gap).

| A's repair | here |
|---|---|
| 1. Section 5, light mass begun is v·M_ℓ up to KX(1+r), not KX | **Right, and my first version had the same slip.** Changed: (2), (U) and (4)(iii). Nothing after them changes, because X(1+r) ≤ 2ωn and (U) had already allowed Kωn; (7) uses the difference low minus high, which is ≤ KX directly from the signs |
| 2. (4)(i): KωR/w in place of Kω/w | Not needed here: each cost in (4)(ii) is a mass ≤ Kωn over a length ≥ ½wn, or a relative change of a length, Kωn/(wn); with item 1 put in this is still Kω/w. A's weaker bound would also do |
| 3. (7): the reason for the variation of g | My reason was as short as the original's. Changed: the monotone ends are now written out, for window boxes and end boxes |
| 4. Lemma 5 there (Lemma 6 here): ∫(1−t/w) = w/2 must be used | Already used here; now said |

*The cited theorems:* what is used of Steinitz, Grinberg–Sevastyanov and Bárány–Grinberg is proved in section 1 (Lemmas 3 and 4; signs with 2d in place of 2d−1, hence 10 for 9), so nothing rests on the exact statements in print.
*A's runs that did not converge* (N = 60 with 12 steps, and uneven orders) are outside the proof's range. The runs below settle at N = 60 with 5 to 9 spine nodes per piece, even order, no clipping; that is evidence about other trees, not an explanation of A's.

**This page.** [`check.py`](check_half_B/check.py), written from the argument, not from the writer's programs; [`run.sh`](check_half_B/run.sh), under a minute; [output](check_half_B/run.out). It tests the mechanism; the bound itself says nothing at such sizes.

| what | result |
|---|---|
| every comparison of powers, in exact fractions, for both choices of (ω, w) | none violated; least slack where it must be strict: 1 there, 3 here, in units of a |
| Lemma 6 for the pairs from r ≤ 200, w ≤ 1/8 with rw ≤ 1/8 | bounds hold; total speed constant to 3·10⁻¹¹ |
| Lemmas 3 and 4 run as algorithms, 12 random families each | partial sums ≤ 1.45 (bound 3) and ≤ 7 (bound 10) |
| Lemma 1 in whole numbers, 4,000 random trees, orders and ends | no failure |
| the whole plan (cut nodes, a rich piece, local branches, mixed branch shapes, order, signs, fixed point by iteration) on 8 trees of 1,204 to 15,702 nodes, w = 1/10 | the iteration settles in 4 to 7 rounds; p, q ≥ 0, Σz = n; slot and tag laws agree to 10⁻¹¹ contacts out of up to 4,424 |
| the same 8 trees numbered, simple rounding (not Lemma 5) | error 14 to 47, between 0.29√n and 0.52√n |
| no step after U: stars and 200 random trees whose components without U are all small, boxes from time \|U\|−1 (referee C's case, added after C's report) | Σz = n, p, q ≥ 0, laws agree to 3·10⁻¹⁰; stars get error 0, the others (simple rounding) at most 21, or 1.51√n, the latter at n = 7 |
| control: both halves of a pair box at one hub | laws differ by 669 contacts |
| control: no even order, no signs (one tree) | the plan still exists at this size, but error 74 where the ordered row gave 35 |

Not tested: Lemma 5 at its constants (they exceed such n), and (6), (7) at the sizes where they bite.

## 11. Prior work

Rounding, order and signs are credited where they stand; the two short proofs in section 1 are the known ones, written from memory; that the constant d is Grinberg and Sevastyanov's was confirmed by a web search, the papers were not opened.
Nearest results on the line: [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331), at least (1−ε)n distinct lengths on every large tree, which gives an error εn, without a rate; [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577), degrees up to order n/log n.
In the notebook: [4√n for every tree](every_tree_B_31dec.md); [d·log₂n + 56h(log₂n+2)²](even_branches_B_31dec.md), of which Theorem 2 is the version with a set U taken out. See [`lit_nearly_31dec.md`](../lit_nearly_31dec.md).

## 12. What is left in the exponent

The powers are still crude. What cannot be bought by better powers in this plan: |U| = n/X edges between cut nodes and pieces above them, and the ηX local contacts open at once. A plan that places U's own edges evenly, instead of giving them up, would be the next real gain. *A lead, not checked.*

## Words

| word | plain meaning | example |
|---|---|---|
| low, high, time | numbered from the bottom, from the top; how many nodes are numbered so far | 0, 11, 10, 1: low, high, high, low |
| tag, slot | time at which an edge's lower end in the tree (the child) is placed; n−1−length | in a graceful numbering the slots are 0, 1, …, n−2 |
| error | largest \|#(edges longer than t) − (n−1−t)\| | graceful: 0 |
| piece, U | a part left when the few cut nodes U are removed | the branches at one root |
| spine, light branch, contact | nodes with ≥ h nodes at or below them in the piece; what hangs there; its node next to the spine | a leaf at a hub: contact = the leaf |
| hub; c, m, ν | node with light branches; their number, mean size, mean of (contact's colour − other colour) | c leaves: m = ν = 1 |
| box, rate κ | a stretch of time over which some light branches are spread evenly; contacts per unit of time | |
| pair box, solo box | a box shared by a low and a high hub at its two ends; a box of one hub up to the end of time | left picture |
| local branch | a light branch walked together with the spine | |
| row, rich piece | the pieces that share boxes; a piece with too many contacts, treated alone | |
| share | position in the row, from 0 to 1, counted in steps or in contacts (the same up to Kω) | |
