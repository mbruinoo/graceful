# Every tree, with an error of smaller order than √n

**Theorem 1 (unrefereed; 31 Dec 2026).** There is a constant K such that every tree on n nodes can be numbered 0, 1, …, n − 1, each number once, so that for every k
the k-th shortest edge has length within **K·n^(1/2 − 1/320)** of k.

*Later: exponent 6/13 (unrefereed), [`EXPONENT_DOWN.md`](EXPONENT_DOWN.md), by running classes of equal pieces side by side.*

The bound known for every tree before was [4√n](../../notes/proofs/every_tree_B_31dec.md), and [`EVEN_BRANCHES.md`](EVEN_BRANCHES.md) went below √n only when no node has about √n or more heavy branches.
Here nothing is assumed about the tree. The gain in the exponent is tiny and K is not computed, so this is a statement about growth, not about sizes one can draw; section 9 says what happens at such sizes.

**Theorem 2 (unrefereed; on the way).** Let U be any set of nodes, and h ≥ 2. Of the components of the tree without U, let N have at least h nodes, and let each of these have at most X nodes. Then the error is at most
2|U| + N + X/h + K·h·(log₂ n + 1)².

![A pair of hubs, the row of pieces, and measured errors](../../figures/below_half.png)

*Left: a real tree with a graceful labelling, the smallest form of the new step: a low hub and a high hub fill the stretch between them together, and every length occurs once. Middle: how the step is used on many pieces. Right: measured.*

## Words

| handle | meaning | small example |
|---|---|---|
| error | the largest \|#(edges longer than t) − (n − 1 − t)\| over t; if it is F, the k-th shortest edge is within F of k | graceful: 0 |
| low, high, time | numbers are given out from both ends, one end per colour class; the p-th low node (from 0) gets p, the q-th high node gets n − 1 − q; time = nodes placed so far | 0, 11, 10, 1 … |
| P(y), Q(y), D | low and high nodes placed by time y, P + Q = y; D = Q − P | |
| tag, slot | tag of an edge = time its child is placed; slot = n − 1 − length. Error 0 means: as many slots as tags below every K | low p, high q: slot p + q |
| U | a few cut nodes, placed first | the root in the right-hand picture |
| piece | a component of the tree without U | |
| spine, light branch, contact | inside a piece: nodes with ≥ h nodes at or below them; a component of the rest; the light branch's node next to the spine | a leaf at a hub: contact = the leaf |
| hub | a spine node with light branches; c = their number, m = mean size, ν = mean of (nodes of the contact's colour − other nodes); \|ν\| ≤ m | c leaves: m = ν = 1 |
| step | one spine node, and the stretch of time until the next one | |
| box | a set of consecutive steps over which some light branches are spread | |
| κ | the rate of a box: contacts per unit of time | |
| K | an absolute constant, not always the same one | |

## 1. The idea

*Why √n was there.* Take one root with √n pieces of √n nodes, each with a clump of √n/2 leaves somewhere. If a clump is put next to its hub, its edges are too bunched: error about √n. If it is spread from the hub to the end of time
(the plan of `EVEN_BRANCHES.md`), the spine is walked fast at first and slowly later, so the √n edges at the root are bunched instead.

*What is new.* A clump need not be spread to the end. **A low hub at time s and a high hub at time s′ can share the stretch from s to s′**: contacts of the first on high numbers, contacts of the second on low numbers. The first fills the slots
of one part of the stretch, the second exactly the rest (section 3). This is true for any two times, so pieces can be paired with pieces nearby, time passes the pieces at an even pace, and the root's edges are even too.
Two things make it work without any assumption on shapes: a concave function whose maximum *is* the plan (section 2), and two classical facts about putting vectors in an even order (section 5).

## 2. Filling lemma

Steps 1, …, S; boxes J (sets of consecutive steps) with weights w_J ≥ 0; numbers g_i > 0. For z ∈ (0, ∞)^S write Z_J = Σ_{i∈J} z_i.

**Lemma 1.** F(z) = Σ_J w_J log Z_J + Σ_i g_i log z_i − Σ_i z_i has exactly one maximum. There z_i = g_i + z_i·Σ_{J∋i} w_J/Z_J for all i, so z_i ≥ g_i and Σ z_i = Σ g_i + Σ w_J. The maximum point is continuous in (w, g).
*Proof.* F is strictly concave (the terms g_i log z_i), tends to −∞ when some z_i → 0 or → ∞, and the equation is z_i ∂F/∂z_i = 0; sum it over i. Continuity: unique maximum, and for (w, g) in a compact set with g > 0 the maximum stays in a compact set. ∎

*In words:* z_i is the length of step i; it has room for g_i nodes of spine and for all light branches whose boxes contain step i, **each box being used up at a constant rate over its whole length**. So any wish list of boxes can be met exactly.

**Lemma 2 (closeness).** Let z* be the maximum, z any point, δ_i = ∂F/∂z_i(z), ψ(t) = t − 1 − log t. Then Σ g_i ψ(z*_i/z_i) ≤ Σ δ_i (z*_i − z_i).
*Proof.* F(z) ≤ F(z*). Every term of F lies below its tangent at z, and for g_i log z_i the gap is g_i ψ(z*_i/z_i). ∎

## 3. Exact boxes

P and Q are now nondecreasing functions of time with P(y) + Q(y) = y, 0 ≤ y ≤ n.

**(a) Pair box.** A low hub at s_a and a high hub at s_b; J = [s_a, s_b] if s_a < s_b, else [s_b, s_a]. The low hub has high contacts at rate κ dQ over J, the high hub has low contacts at rate κ dP over J.
*Tags:* κ(dQ + dP) = κ dy, even over J. *Slots, s_a < s_b:* the first hub gives P(s_a) + Q(y), at rate κ from s_a to P(s_a) + Q(s_b); the second gives Q(s_b) + P(y), at rate κ from there to s_b. Even over J. For s_b < s_a the same with the letters exchanged.
So slots and tags have the *same law*, whatever P and Q are. Number of contacts used: κ·ΔQ and κ·ΔP (differences over J).

**(b) Solo box.** One hub at s, J = [s, n], contacts high at rate κ dQ and low at rate κ dP. For a low hub the slots are P(s) + Q(y), from s to P(s) + Q(n), and n − P(y) + P(s) (a low–low edge of length P(y) − P(s), slot off by at most 1), from n − P(n) + P(s) = Q(n) + P(s) to n.
Even over J, as the tags. High hub: exchange the letters. (This is the plan of `EVEN_BRANCHES.md`.)

*Nodes.* A light branch whose contact is high has m-part (m + ν)/2 on the high side on average, one whose contact is low the same on the low side. So over a step with q high and p low nodes, z = p + q, d = q − p, spine side ±1 (+ for high):
z = 1 + z·Σ_J κ_J (m_a + m_b)/2 + d·Σ_J κ_J (m_a − m_b)/2,  d = ±1 + d·Σ_J κ_J (ν_a + ν_b)/2 + z·Σ_J κ_J (ν_a − ν_b)/2,  (1)
sums over the boxes containing the step; a solo box counts with m_a = m_b = m and ν_a = ν_b = ν.

## 4. From a plan to a numbering

A *plan* is: spine steps in some order; for every light branch a probability law on (time, side of the contact); P, Q, with (1) at every step.

**Lemma 3 (rounding).** One can choose one time and side for every light branch so that for every y the numbers of (i) nodes, (ii) low nodes in light branches with time ≤ y, (iii) contacts with time ≤ y, (iv) contacts with planned slot ≤ y differ from the plan by at most ρ = 4(h+1)(M+1)² + 2h + 2, M = ⌈log₂ n⌉.
*Proof.* Cut time and slots into unit cells. Unknowns: x(branch, time cell, slot cell, side) ≥ 0, with sum 1 for every branch. Rows: for each of the four counts and each dyadic interval of cells the count in it. One unknown occurs in at most M + 1 intervals per count, with weights < h, < h, 1, 1:
its column has sum at most Δ = (2h+2)(M+1). Now move as Beck and Fiala do: keep the row sums of the branches that still have fractional unknowns, and the dyadic rows whose fractional weights sum to more than 2Δ. With f fractional unknowns, each such branch has at least two of them, so there are at most f/2 rows of the first kind,
and fewer than f/2 of the second; so the f unknowns can be moved along a line until one more becomes 0 or 1. A dropped row changes by at most 2Δ afterwards. A prefix is a union of at most M + 1 dyadic intervals; a partly used cell costs at most 2h + 2. ∎

*Numbering.* Go through time. A spine node takes the next free number at its end; a light branch is placed whole, contact first and parents first, each colour at its end. Number and time of every node are then within Kρ of the plan's.

**Lemma 4 (counting).** Let every edge be counted once at the time its child is placed. The error is at most 1 + (A) + (B) + (C), where
(A) = the largest number of *open* edges at one time: parent placed, child not, over a chosen set of low–high edges, plus the number of edges one gives up on (each costs at most 1); (B) = the largest |#planned slots < y − #planned tags < y| over the other edges; (C) = Kρ, provided the planned slots and the tags in (B) have density at most 1.
*Proof.* n − 1 nodes are children, so #tags < K is K up to 1, and error at t is |#slots < K − K| with K = n − 1 − t. For a low–high edge with parent placed before the child the slot p + q lies between the two times, so such an edge counts differently at K only if it is open at time K. For the other edges, moving numbers and times by Kρ changes a count by at most the number of planned slots or tags in a stretch of length Kρ, plus the rounding error. ∎

**Proof of Theorem 2.** Order: U (all low), then the components with at least h nodes one after the other; in each, take its spine (nodes with ≥ h nodes of the component at or below them), depth first. The smaller components are light branches at U.
All light branches get solo boxes, from their hub (for U: from time |U|) to n. All boxes have m_a = m_b, so Lemma 1 with g = 1 gives z, the second equation of (1) gives d (its bracket 1 − Σκν ≥ 1 − Σκm = 1/z > 0), and p, q ≥ 0 since (p, q) solves a system with nonnegative entries and column sums < 1.
Give up the edges whose child is in U and those from U to large components: at most |U| + N, and |U| more for the hubs of U, whose numbers are not 0 but below |U|. Open edges: inside one light branch < h; spine edges: the unvisited children of visited nodes head disjoint sets of ≥ h nodes, so at most X/h. (B) = O(1) by 3(b), and contacts have density ≤ 1. ∎

With U empty this gives `EVEN_BRANCHES.md` again when few spine edges are open, with log² in place of log³.

## 5. Cutting the tree, and an even order

Fix **a = 1/320** and X = n^(1/2+a), h = n^(1/2−2a), η = n^(−2a), w = n^(−9a), ω = n^(−73a). n is large; small n are covered by K.

**Cut.** Root the tree; while more than X nodes are left below some node, take a lowest such node into U and remove everything at and below it. Each round removes more than X nodes: |U| ≤ n^(1/2−a), and all components of T − U have at most X nodes. Every component but one hangs by its top node at a node of U; edges whose child is in U: at most |U|.
*Pieces:* components with ≥ h nodes; N ≤ n/h = n^(1/2+2a) of them. The others are light branches at U. **If N ≤ n^(1/2−a), Theorem 2 finishes.** Assume N is larger.

**Padding.** In a piece with c′ light branches, call the ⌈ηc′⌉ largest *local*: they hold at least the share η of the nodes in light branches. A local branch is walked with the spine, straight after its hub; from now on "spine", "step" include local branches. Cost: open edges, at most ηX + 1 + h at a time (pieces are walked one at a time).

**Rich pieces.** Let C be the number of contacts at hubs of the pieces not yet set aside. While C > n^(1/2−a) and some piece has more than ωC contacts, set it aside. C falls by the factor 1 − ω each time, so at most ω⁻¹ log n pieces are set aside. They are walked right after U, with solo boxes; the edges from U to them are given up.
The remaining pieces are **the row**: S steps, light mass M_ℓ, C contacts, at most ωC in one piece. (If the loop ended with C ≤ n^(1/2−a), make all light branches of the row local and give their contact edges up. Then there are no boxes in the row, and what follows is only simpler.)
Let **R = n/S**. The row has at least ½N·h ≥ ½n^(1−3a) nodes, so S ≥ ½n^(1−5a), R ≤ 2n^(5a). Also X ≤ ωS, and U and the rich pieces together take at most ωS steps and have light branches (not counting U's) of at most ωS nodes: X·ω⁻¹·log n ≤ ω·S because 1/2 + a + 73a < 1 − 5a − 73a.

**Order.** (Steinitz; constant by Grinberg and Sevastyanov.) *Vectors in R^d of norm ≤ 1 with sum 0 can be ordered so that all partial sums have norm ≤ d.* Use it for the pieces of the row with (steps/X, light nodes/X, contacts/(ωC)), minus the average, d = 3.
**Sides.** (Bárány and Grinberg.) *For vectors v₁, v₂, … of norm ≤ 1 in R^d there are signs with all partial sums of ±v_k of norm ≤ 2d − 1.* A piece may be put in either way round (which colour is low). Use it with d = 5 for: 1 (is the top node high or low); high steps − low steps; contacts, light nodes and ν-mass Σcν at low hubs minus those at high hubs; each divided by its maximum.

*Result (2).* When the share v of the steps of the row is done: the share of its pieces begun is v up to Kω (a piece has on average ≥ ηh/2 steps, so K·X steps are at most K·X/(ηh) = K·n^(5a) pieces, out of ½N ≥ ½n^(1/2−a)); the share of the low hubs' contacts begun, and of the high hubs', is v up to Kω; light mass begun is v·M_ℓ up to KX, half of it at low hubs up to KX; high minus low steps, and ν-mass at low minus at high hubs: at most KX; top nodes high minus top nodes low: at most 9.

## 6. The even row (closed form)

Continuous model, time 0 ≤ t ≤ 1, light mass r per unit of spine (r = M_ℓ/S), total speed β ≤ 1 (the rest goes to the light branches of U and of the rich pieces), w ≤ 1/8, rw ≤ 1/8.
*Window hubs*: spine at speed v_m·h(t), h = ½ on [0, w) and (1 − w, 1], 1 between: half of the hubs at t are paired with hubs at t + w, half with t − w. Their boxes [t, t + w] give light mass at speed r·v_m·k(t), k = min(1, t/w, (1−t)/w).
*End hubs*: speed v_e(t) on [0, w) and mirrored; hub at t paired with hub at 1 − t. Their boxes give speed r·I(t), I(t) = ∫₀^t 2v_e/(1−2u) du for t ≤ w, constant from w to 1 − w.
Total speed β: v_e = β − v_m(h + rk) − rI on [0, w), and 0 on [w, 1−w].

**Lemma 5.** There is a solution with v_e ≥ 0, 0.8·β/(1+r) ≤ v_m ≤ β/(1+r), and total spine speed v = v_m h + v_e between v_m and 2.05(1 + r)v_m and at most β, continuous, equal to v_m on [w, 1−w].
*Proof.* Put Y(t) = (I(w) − I(t))/v_m. Then v_e/v_m = ½ + r(1 − t/w) + rY, −Y′ = 2(v_e/v_m)/(1−2t), Y(w) = 0: a linear equation solved backwards, Y ≥ 0. With 2/(1−2t) ≤ 8/3 and rw ≤ 1/8: Y ≤ 2w(1 + r). The condition at w is v_m(1 + r + rY(0)) = β, and rY(0) ≤ (1+r)/4. ∎ (Also checked by computer for 18 pairs (r, w).)

Let V(t) = ∫₀^t v / ∫₀^1 v, the share of the row done at time t; V′ ≥ 0.8. The pairing is a measure π on [0,1]², **symmetric, with both marginals uniform**: the image under V of "t with t + w" and "t with 1 − t".

## 7. The plan for all of the tree

Order: U, the rich pieces, the row. **Boxes.**
* Branches at U and at rich pieces: solo boxes, everything.
* Row, main part: pair the low hubs with the high hubs by π, using shares of contacts: the low hub that owns share v with the high hub that owns share v′. Box J of low hub a and high hub b gets x_J = (1 − 2θ)·min(C_low, C_high)·π(shares of a × shares of b). So Σ_{J∋a} x_J is c_a(1 − 2θ) up to a factor 1 − Kω, the same for b. Rate κ_J = 2x_J/Z_J.
* Row, rest: ℓ_a contacts of hub a, with a solo box; for hubs in the last X steps a box over the last X steps, both sides as in 3(b).

θ = K₀·ωR⁵/w² with a large constant K₀; θ is a small negative power of n: −73 + 25 + 18 = −30, so θ ≤ n^(−30a)·K.

The numbers ℓ_a must be what the main part leaves over, and that depends on P and Q, which depend on ℓ. So:

**Fixed point.** Let ρ̄ = K₃·ωR⁴/w (K₃ from (9); powers −73 + 20 + 9, so ρ̄ is small, and smaller than θ). On the compact convex set of (ρ, ℓ), ρ_i ∈ [−ρ̄, ρ̄] for every step, ℓ_a ∈ [θc_a, 4θc_a] for every hub of the row, define a map:
1. z = the maximum in Lemma 1 with g_i = 1 + ρ_i and weights x_J(m_a + m_b) for pair boxes, ℓ_a m_a for the rest, c·m for U and the rich pieces;
2. κ from z; then d_i from the second equation of (1); then P, Q: D = Σ d_i, P = (Z − D)/2, Q = (Z + D)/2;
3. new ℓ_a = c_a − (contacts of a used by the main part), new ρ_i = d_i·Σ_{J∋i} κ_J(m_a − m_b)/2.

Section 8 shows that the map is defined and continuous and goes into the set. By Brouwer it has a fixed point. There (1) holds at every step, every light branch is used up exactly once, and p, q ≥ 0 (as in Theorem 2: the system for (p, q) has column sums < 1 by (6), (7)).
**At a fixed point the contacts of U, of the rich pieces and of the row have equal slot and tag laws**, by section 3, except for the rest-contacts of the hubs in the last X steps.

## 8. The estimates

Here (ρ, ℓ) is any point of the set. Boxes of the row's main part have at least ½wS steps (V′ ≥ 0.8 and (2)) and z ≥ ½, so **Z_J ≥ wn/(4R)**. (3)

**Comparison point.** z⁰_i = the time the model of section 6 spends on step i, scaled to the length of the row's time, with β = 1 − (rates of U and the rich pieces); on U and the rich pieces 1/(1 − rates). By Lemma 5, ½ ≤ z⁰_i ≤ 1.25R up to a factor 1 + KωR, Σz⁰ ≤ 2n, and boxes have length ≥ ½wn.

**(4) |∂F/∂z_i(z⁰)| ≤ δ̄ := K·θ·R·log n** (this contains ρ̄, Kω/w and KωR). *Proof.* In the model the derivative is 0. Differences: (i) by (2), box ends move by a time ≤ Kωn, which changes 1/(length) by the factor 1 ± Kω/w and the set of boxes over step i by a mass Kωn, divided by ½wn; light mass is spread like steps up to KX ≤ KωS, summed against 1/length, a function of bounded variation K/(wn): all ≤ Kω/w.
(ii) the factor 1 − 2θ: ≤ Kθ. (iii) Rest-boxes: hubs whose distance to the end is between y and 2y steps, y ≥ X, have light mass ≤ K(yR + X), and their boxes have length ≥ y/2: rate ≤ Kθ·R for each of the ≤ log₂ n doublings; the last X steps: mass 4θ·K·XR over ≥ X/2. (iv) ρ_i/z⁰_i: ≤ 2ρ̄. ∎

**(5)** By Lemma 2, Σψ(z_i/z⁰_i) ≤ 2δ̄(Σz + Σz⁰) ≤ Kδ̄n = Kδ̄R·S.

**(6) z_i ≤ 1000R for all i.** *Proof.* On U and the rich pieces the rates are at most 1 − 1/(2R), clear. In the row let z_{i*} = Z be largest, and suppose Z > 1000R. Put ζ = max(2/Z, K₁ωR/w, K₁θR log n) (< 1/(400R)). The rate at i* is 1 − g/z ≥ 1 − 2/Z ≥ 1 − ζ.
Going from i* by at most τS steps, τ = ζw/(K₂R), changes the rate of the pair boxes by at most (mass of boxes with an end there)/(shortest length) ≤ K(τ + ω)n·4R/(wn) ≤ ζ, and rest-boxes have total rate ≤ Kθ R log n ≤ ζ (as in (iii), with z ≥ ½ only). U and the rich pieces have constant rate over the row. So the rate is ≥ 1 − 3ζ on τS steps on one side of i* inside the row, z ≥ 1/(6ζ) there, z/z⁰ ≥ 1/(8ζR) ≥ 50, ψ ≥ half of that.
Hence Σψ ≥ τS/(16ζR) = wS/(16K₂R²), against ≤ Kδ̄RS: so w ≤ Kδ̄R³ ≤ K·ωR⁹·log n/w². In powers of n^a: −27 on the left of w³ ≤ KωR⁹ log n, −73 + 45 = −28 on the right. False for large n. ∎

**(7) For every i: |Σ_{J∋i} κ_J(ν_a − ν_b)| and |Σ_{J∋i} κ_J(m_a − m_b)| are ≤ KωR³/w.** *Proof.* As functions of contact shares both sums are 2∫g(v)(dN_low − dN_high), up to moving ends: N_low(v) = ν-mass (or light mass) of low hubs up to share v, g(v) = Σ over partners v′ with the step between, of π(dv′|v)/length; the symmetry of π makes g the same for low and high hubs.
Moving hubs to their share moves box ends by Kω S steps, a time ≤ KωS·1000R = Kωn; by (3) this costs ≤ KωR/w. g has variation ≤ K/min(length) + K·max(length)/min(length)² ≤ KR³/(wn), since window boxes have ≤ KwRS steps and so length ≤ KwRn (the lengths go up and down only as time passes the two ends). |N_low − N_high| ≤ K(X + ωn) ≤ Kωn. Product: KωR³/w. ∎

**(8) |D| ≤ G := KωR⁴n/w.** *Proof.* Let B_i = 1 − Σκ(ν_a+ν_b)/2 ≥ 1 − Σκ(m_a+m_b)/2 = g_i/z_i ≥ 1/(2000R). Then d_i = ±1/B_i + z_i(…)/(2B_i) with (…) ≤ KωR³/w: the second part sums to ≤ n·KωR⁴/w. First part: the partial sums of ±1 are ≤ KX plus U and rich steps, ≤ KωS; 1/B_i is ≤ 2000R with total variation ≤ KR²·(sum of the rates of all boxes) ≤ KR²·n·4R/(wn) = KR³/w (rest-boxes add ≤ KθR log n to the sum); Abel: ≤ KωS·R³/w. ∎

**(9) The map goes into the set.** |d_i| ≤ 2000R(1 + 1000R·KωR³/w) ≤ KR, so by (7) the new |ρ_i| ≤ KωR⁴/w: this K is K₃. A low hub's box uses κ_JΔQ = x_J(1 + ΔD/Z_J) contacts, a high hub's x_J(1 − ΔD/Z_J); by (3) and (8) |ΔD/Z_J| ≤ 2G·4R/(wn) = KωR⁵/w² ≤ θ/2 by the choice of K₀.
So hub a keeps between θc_a and 4θc_a. Continuity: Lemma 1, and B_i > 0. ∎

(Order of constants: the K in (7), (8), (9) do not depend on K₀; nor on K₃; K₀ is chosen after them, K₁, K₂ after K₀, then n large. (6) is used with its bound 1000R only, which holds for all large n whatever K₀, K₃ are.)

**(10) Time passes the row evenly.** By (5) and Cauchy–Schwarz (ψ(1+x) ≥ x²/(2+2|x|)), Σ|z_i/z⁰_i − 1| ≤ K√(δ̄R)·S, so the time at which step i starts differs from the comparison by ≤ 1.25R·K√(δ̄R)S = Kn√(δ̄R); −73 + 25 + 18 + 5 + 5 = −20, so this is ≤ n^(1−9a).
In the comparison, all but the end zones have constant speed, and the end zones hold a share ≤ KwR of the steps. So by (2), the number of row pieces begun by time y is N_row·y/n with error ≤ N·K(wR + ω + n^(−9a)) ≤ K·n^(1/2+2a−4a), **half of them with a high top node** (± 9).

## 9. End of the proof of Theorem 1

Take the fixed point, round it (Lemma 3), number, and count (Lemma 4).
* **Given up:** edges with child in U, and the hubs of U having numbers below |U| instead of 0: 2|U| ≤ 2n^(1/2−a). Edges from U to rich pieces: n^(73a)·log n < n^(1/4). Rest-contacts of the last X steps: ≤ 4θ·K(XR + X) ≤ n^(1/2−20a).
* **Open:** spine edges ≤ X/h + h; local contacts ≤ ηX + 1 = n^(1/2−a) + 1; inside light branches ≤ h. (Contacts given up when C ≤ n^(1/2−a): n^(1/2−a).)
* **Edges from U to the row.** A high top node placed at y: slot Q(y) + O(|U|) = y/2 + O(G + |U|). A low one: length P(y) − O(|U|), slot n − y/2 + O(G + |U|). By (10), for K ≤ n/2 the slots below K are those of high top nodes with y < 2K ± O(G+|U|): ½N·2K/n = N·K/n, the number of tags below K; for K ≥ n/2 the same from the other end.
  Error ≤ K·n^(1/2−2a) + N·K(G + |U|)/n, and N·G/n ≤ n^(1/2+(2−73+20+9+1)a).
* **All other contacts:** equal laws, 0; densities ≤ 1, since tags are at most one per unit of time and slots have the same law. **Rounding:** Kρ ≤ K·n^(1/2−2a)·log² n.

Together ≤ K·n^(1/2−a), a = 1/320. ∎

*Machine-only steps:* none. *Not optimised:* the powers of R and w in section 8 are crude, and 1/320 with them.

## 10. Checks (`python3 below_half.py`, `python3 below_half_compare.py [N]`; each under two minutes)

These test the mechanism, not Theorem 1's bound, which says nothing at such sizes (n^(1/320) is below 1.05 at n = 10⁶).
* Lemma 1: 300 random spines and box families, total length right to 10⁻¹⁵.
* The plan of section 7 (w = 1/20, θ = 1/50, found by iterating the map): rows of N pieces with N steps under one root, N = 60, 200, 500; the same clump in every piece, three random clumps per piece, and lopsided spines (three quarters of one half of each spine on one side). **Slot law and tag law of all contacts agree to 10⁻⁹ contacts or better in all nine cases**, with up to 500,000 nodes.
  The random rows were *not* put in an even order, and there some ℓ_a come out negative (down to −0.12·c_a): the identity still holds, but the plan would not be usable. That is what section 5 is for.
* As labellings of real trees, rounded in the simplest way (contacts at quantiles, random offset), root with N pieces, each a path of N nodes with N leaves at one of them:

| n | √n | row plan | steady filling (`EVEN_BRANCHES.md`, best of h = 2, 4, 8) | 4√n construction |
|---|---|---|---|---|
| 7,201 | 85 | 14 | 30 | 67 |
| 28,801 | 170 | 17 | 62 | 137 |
| 80,001 | 283 | 37 | 101 | 229 |
| 245,001 | 495 | 41 | 145 | 405 |
| 500,001 | 707 | 48 | 270 | 579 |
| 2,000,001 | 1,414 | 80 | 410 | 1,163 |

One run each with random offsets; another run of the first, third and fifth row gave 9, 22, 38.

> **Added 31 Dec:** in section 4 the boxes at U must start at time |U|−1, or a star has no step ([referee C](../../tools/meet/referee/half_C.md)). The clean page is [reader B's](../../notes/proofs/below_half_B_31dec.md).

## 11. For the referee, and what is left

*Where to push:* (6), the one place where the powers are tight (−27 against −28); (7), the claim that g is the same function for low and high hubs; (4)(iii), rest-boxes near the end; Lemma 3 with the slot cells, which depend on the hub's planned number; the order of constants.
**Lead 1: more in the exponent.** The first real limits are 2|U| = 2n/X and the padding ηX; everything else is loss from crude powers. A cut that treats U's own edges without giving up |U| of them would be next.
**Lead 2: sizes one can run.** A bound for every tree with explicit constants is in [`TIGHTER_CONSTANT.md`](TIGHTER_CONSTANT.md) (1.77√n + lower terms). The row plan does much better on rows; a program for every tree (cut, order, signs, fill, round) with a measured error is the natural companion, and needs no theorem. Not done.
**Lead 3: exact.** The pair box is exact before rounding, and for two hubs with c leaves each it is a graceful labelling (picture, left). When can a whole row of pair boxes be rounded with error 0? For equal hubs one after the other it can (the pair tile in `EVEN_BRANCHES.md`, section 6).

**Method and credit.** Rounding: Beck and Fiala 1981, in the form with "choose one" rows (Karp, Leighton, Rivest, Thompson, Vazirani, Vazirani 1987). Even order: Steinitz 1913, constant d by Grinberg and Sevastyanov 1980. Signs: Bárány and Grinberg 1981. Fixed point: Brouwer. These are cited from memory and were not reread for this page.
The counting by open edges is Theorem A of [reader B](../../notes/proofs/exact_blocks_B_31dec.md). Nearest results: section 5 of [`BOUNDED_ERROR.md`](BOUNDED_ERROR.md) and section 6 of `EVEN_BRANCHES.md`.
