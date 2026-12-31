# Every fixed depth: an error below every power of n (reader B, 31 Dec 2026)

**Theorem.** For every D ≥ 1 there is a constant K_D with the following property. Let U be a set of nodes of a tree on n ≥ 2 nodes such that every component of the tree without U contains a neighbour of U that is within D−1 steps of all nodes of the component. Then the nodes can be numbered 0, 1, …, n−1, each number once, so that for every k

  **the k-th shortest edge has length within 2|U| + K_D·2^{c·(log₂ n)^(1 − 1/(D+2))} of k, c = 4D² + 8D + 2.**

So for every ε > 0 the error is at most 2|U| + K(D, ε)·n^ε. **With U = one node: for each fixed D, all trees whose nodes are within D steps of one node (all trees of diameter at most 2D) have an error below every power of n.** Nothing is assumed about degrees. By hand; no step rests on a program.

*Why it matters.* For a general tree the best exponent we have is [6/13](exponent_down_B_31dec.md). At every fixed depth it is 0. So trees that keep the exponent above 0 must get deeper and deeper with n. For D ≤ 3 [uneven_B](uneven_B_31dec.md) is better: a fourth power of log n.

**Reader B's check:** passed, with one repair that is needed. [`EVERY_DEPTH.md`](../../src/blurred/EVERY_DEPTH.md)'s idea is right: every layer in groups, every moment of a layer a moment of the next one, lengths of stretches defined from the bottom up. [Referee A](../../tools/meet/referee/every_depth_A.md)'s gap in the last stretch is real; closed in section 4. Ideas and plan are the writer's.
**New here:** (a) the bound is explicit in n, where the original has n^ε with an unnamed constant; (b) the sorting into families is done with one *round number* per node, so nothing is "run afresh"; (c) slots are counted by monotonicity, so the rates in neighbouring stretches are not needed; (d) drafts and moments agree up to one group, not up to a power of Λ times a group. Since (b) to (d) change the argument, a fresh reader should follow. No status is set here.

![](../../figures/every_depth.png)

*The writer's figure. Left: when groups are placed, layer by layer. Right and below: a real tree numbered by such a plan.*

## 1. Setting, constants, tools

λ = log₂ n. In each component of the tree without U choose one node as in the Theorem, the *hub*; keep its edge to one node of U. The hub is in layer 1, its neighbours in the component in layer 2, and so on to layer D at most. *Children* of a node are its neighbours in the next layer.

**Constants.** Everything depends on n and D only.

| name | value | meaning |
|---|---|---|
| β | λ^(−1/(D+2)) | |
| σ | n^β = 2^{λ^((D+1)/(D+2))} | the unit of loss |
| B | ⌈1/β⌉ + 1 | rounds |
| Q | D²·B^D | bounds the number of families |
| r | (2B)^(2^D) | bounds the number of entries of V |
| Λ | σ³ | regularity |
| η | σ^(−4D−4) | small relative errors |
| μ | σ^(4D+8) | |
| M_s | μ^(D−s) | group size for families in layer s < D |
| z | μ^D | smallest family |
| A | D·(2^(D+1)·r/β + 3)^(D·B^D) | bounds the number of actions in section 2 |

**a ≲ b** means a ≤ (2rQλ)^k·b with k depending on D only. We use this finitely often, and need: *all these factors together, times A, are at most σ.* (1)
That holds for n ≥ n_D: log₂A is of order B^D·log λ, that is λ^(D/(D+2))·log λ, and log₂(2rQλ) of order log λ, while log₂σ = λ^((D+1)/(D+2)). For smaller n the theorem holds by the choice of K_D. So let n ≥ n_D.
No circle: β, B, Q, r, A come first, then σ and its powers.

**Tools,** all proved in [uneven_B](uneven_B_31dec.md), section 1. *Low* nodes take 0, 1, …, *high* ones n−1, n−2, …; *time* = numbers given out; the *tag* of an edge is the time of its child, its *slot* is n−1−length.
* *Counting:* error ≤ 1 + #(edges given up) + max_x |#slots<x − #tags<x| over the others. It does not matter which end is placed first.
* *Choice per item:* items choose one of their options, with given chances; if every option puts a total weight of at most b into the rows, then the choice can be made so that every row ends within 2b of its expected value. ([even_branches_B](even_branches_B_31dec.md), section 3; in uneven_B it is the case of counts.) With dyadic intervals as rows, first parts of a line are then within ≲ b.
* *Shared, lone stretch:* a low node at time p and a high one at q each spread the same amount evenly between, at the end opposite to their own; or a node at p spreads evenly over [p, end of time], half at each end. Then slots and tags have the same law.

## 2. Families

**Vectors.** Suppose the nodes are sorted into *families* so that all parents of the nodes of a family G lie in one family F (G is a *child family* of F), or all in U (*top family*). From the bottom layer up, every node v gets a vector **V(v)** of whole numbers: the entry 1, and for each child family G and each pair a, b of entries the sum of V(c)_a·V(c)_b over the children c of v in G. As V(c) has the entry 1, this contains the number of these children and the sums of each entry of V(c). So these are linear functions of V(v): the number of children in G; the number of nodes of any lower family below v; the *mass*, the number of nodes in families at or below v.
With at most B child families each, V has at most r entries: from 1 entry at the bottom, R entries become at most 1 + BR². Entries are at most n^(2^h − 1), h the number of layers below.

F is **regular** if a(v)² ≤ (Λ/|F|)·Σ_F a² for every v ∈ F and every linear function a of V. As in uneven_B: write ā for the average over F and ‖a‖² for the average of a². Then |a| ≤ √Λ·‖a‖, and for a ≥ 0: max a ≤ Λā, ‖a‖ ≤ Λā. (2)

**Lemma 1.** There is a set Z of at most A·z nodes outside U so that the nodes outside U ∪ Z can be sorted into at most Q families, where U ∪ Z takes the place of U; every family is regular and has at least z nodes.

*Proof.* **Round numbers.** Every node gets a round number i(v) ∈ {1, …, B} or ∞. At first all are 1. The *place* of v is the list of the round numbers on the way from its hub down to v. Nodes of the same place form a family. Nodes with ∞ are in Z; a node below a node of Z has no place for now. So the families below F_p are F_(p,1), …, F_(p,B).
*Order of the places:* (p,1) and all below it, then (p,2) and all below it, …, then p itself.
A family is *in order* if it is empty, or regular with at least z nodes.

![](../../figures/every_depth_B.png)

*Round numbers in the circles, one colour for each family ([script](../../src/figs/every_depth_B.py)).*

**Action.** Take the first place p whose family F is not in order.
* If |F| < z, give all its nodes the number ∞.
* Otherwise *core* it: put N₀ = |F|; as long as there are v in the present F and a linear a with a(v)² > (σ²/N₀)·Σ_F a², **raise** v: its number goes up by 1, and all nodes below it get the number 1.

**What an action does to earlier places:** they lose nodes, and gain none; and no node that stays there changes its V. *Because* the nodes that change place go from p, or from below p, to (…, i+1) or below, which comes after p, or to Z. V(v) changes only if something below v changes its number while v stays; then v is in a place that is a beginning of p, and these come after p.

**Determinants.** For a family F with fixed vectors take the Gram determinant Φ of the V(v), in coordinates of the lattice of whole-number points of their span (uneven_B, Lemma 1). It is a whole number from 1 to n^(r·2^D). It never grows when nodes leave. If a node with a(v)² = h·Σ_F a² leaves, h < 1 the largest such value, Φ is multiplied by 1−h; if h = 1 the rank falls.
* *A coring raises ≲ N₀/σ² nodes:* at most r·2^D·ln n·N₀/σ² + r.
* *After a coring* of F to F₀: a(v)² ≤ (σ²/N₀)Σ_{F₀}a². If later a part F ⊂ F₀, with the same vectors and at least z nodes, is not regular, then for some a: Σ_F a² < (|F|/Λ)·max_F a² ≤ (σ²/Λ)·Σ_{F₀} a² = σ^(−1)Σ_{F₀} a². So Φ has fallen by a factor of at least σ, or the rank has fallen.

**The number of actions.** Consider a time during which no action happens before the place p. Then the family at p only loses nodes and keeps their vectors. So there is at most one action "∞" at p, and at most 1 + r·2^D/β + r corings: in all fewer than C := 2^(D+1)·r/β + 2. Let T_k be the number of actions at the first k places; so T_k ≤ T_{k−1} + C(T_{k−1}+1), and 1 + T_k ≤ (C+1)^k. There are at most D·B^D places. So the process ends, after at most A/D actions.

**Rounds.** Let e_i be the number of raises from i to i+1 in the whole process. A node with number i ≥ 2 owes it to a raise of its own, so at most e_{i−1} nodes have it at any time. By the above e_i ≤ (number of actions)·≲e_{i−1}/σ² ≤ e_{i−1}/σ, with e₀ := n. So at most n·σ^(−(i−1)) nodes have the number i. For i = B this is at most 1 < z: such a family goes to Z, and no node gets the number B+1.

**Z.** An action puts fewer than z nodes there. At the end all families are in order. What is left are the nodes below nodes of Z. Start again with them, with Z in the place of U; they have at least one layer less. The earlier families are not touched: nodes of Z, and what is below them, are in no V. After at most D runs nothing is left: at most A actions and Q families in all. ∎

**From now on Z is part of U.** Each component keeps one edge to U. All other edges between U and components, and those inside U, are given up: |U| − 1 in all.

## 3. Drafts, groups, shares

Let F be a family in layer s. On the span of its V choose coordinates **u** in which the average of uuᵀ is 1. So |u(v)|² ≤ Λ, and a linear a is a = y·u with |y| = ‖a‖.

**Drafts,** from the top layer down. Every node gets an end, low or high, and a *draft*: one of the *stretches* of its parents' family, and a fraction between 0 and 1 in it. (For a top family there is one stretch, all of time.) For a place t (a stretch and a fraction) let P_low(t), P_high(t) be the sums of (1, u, uuᵀ) over the low and high nodes of F with draft before t. We shall have

  **P_low(t), P_high(t) = Π(t) ± E, with the same Π for both ends, E ≲ Λ;** (3)
  **in each stretch Π is linear, and per node it adds (1, ū, 1) up to ζ_s in each coordinate, ζ_s ≤ σ^(4s−4)·η ≤ σ^(−8);** (4)
  **in each stretch Π expects at least M_s/η nodes at each end** (if s < D). (5)

*Top families:* the draft is even over all time, each end has chance ½. (3) by the choice lemma: rows for low and high nodes, for each coordinate, divided by Λ. (4) with ζ₁ = 0. (5) as |F|/2 ≥ z/2 = μ^D/2 ≥ M₁/η.

**Groups.** Let F have child families; so s < D; M := M_s. Cut every stretch of the parents into equal intervals that expect between M and M(1+2η) nodes at each end; possible by (5). Let 0 = t₀ < t₁ < … < t_J be all borders; every border of a stretch is among them. The **group** g_j, j = 0..J−1, is the set of nodes of F with draft in (t_{j−1}, t_{j+1}), at the low end if j is even, at the high end if j is odd. **All of g_j is placed at the moment t_j.** Left over are the nodes of the other end with draft in the last interval, the *extra* nodes; they are placed at t_{J−1} too.

**Shares.** Define x₀ = Σ_{g₀} V and x_j = Σ_{g_j} V − x_{j−1}. Let e be the end of g_j and e′ the other. By induction

  x_j = P_e(t_{j+1}) − P_{e′}(t_j), and 2(x₀ + … + x_{j−1}) = 2P_{e′}(t_j). (6)

(First: Σ_{g_j}V = P_e(t_{j+1}) − P_e(t_{j−1}), and x_{j−1} = P_{e′}(t_j) − P_e(t_{j−1}). Second: x_{i−1} + x_i = Σ_{g_i}V, so the double sum is Σ_{g₀} + … + Σ_{g_{j−1}} + x_{j−1}, which is P_{e′}(t_j) + P_e(t_{j−1}) + P_{e′}(t_j) − P_e(t_{j−1}).) **So sums over many moments have no larger error than one term.**

*There are 0 ≤ θ_v ≤ 1 for v ∈ g_j, j ≥ 1, with Σ(1−θ_v)V(v) = x_{j−1}, Σθ_vV(v) = x_j.* (θ = 1 on g₀.)
Proof. Put Γ = Σ_{g_j} uuᵀ, w = x_j(u) − ½Σ_{g_j}u = ½(x_j − x_{j−1})(u), θ_v = ½ + u(v)·Γ⁻¹w. By (3), (4) Γ ≥ M·1. Two intervals expect the same number of nodes up to 2ηM and the same average of u up to 2ζ_s, so |w| ≲ M(η + ζ_s) + E. Now E ≲ Λ ≤ σ⁴ = ημ ≤ ηM. So |θ_v − ½| ≤ √Λ·|w|/M ≲ σ^(1.5)·σ^(−8) ≤ ½. ∎

**Children.** *Stretch j* of F is the time from t_j to t_{j+1}. A child of v ∈ g_j is drafted, evenly, **at the end opposite to v**, in stretch j with chance θ_v and in stretch j−1 with chance 1−θ_v. *Exception, the last stretch J−1:* a child of a node of g_{J−1} that goes forward, and every child of an extra node, takes each end with chance ½.
So for a child family G and j < J−1 each end expects Σ_{g_j}θ_v(…) = x_j, one from g_j, the other from g_{j+1}. In the last stretch each end expects half of all.
Now use the choice lemma for G, for the coordinates of (1, u, uuᵀ) of low and of high children, divided by Λ, along the line of all stretches. **And, inside the last stretch, for the number of children drafted before any place, counted separately for each of the four cases (end of the parent, end of the child).** (This second set of rows is the repair of referee A's gap.) That is (3) for G.

*(4) for G.* Let a be linear on G with ‖a‖ = 1. For v ∈ F let f, a₁, a₂ be the sums over the children c of v in G of 1, a(c), a(c)²: linear in V(v). As all parents of G are in F, the average of f is f̄ = |G|/|F|, and the average of a₂ is f̄ too. By (2) f, a₂ ≤ Λf̄, so |a₁| ≤ √(f·a₂) ≤ Λf̄. So all three have ‖·‖ ≤ Λf̄. By (6), (3), (4) for F, for b one of them: x_j(b) = N_j·(b̄ ± ≲(ζ_s + η)Λf̄), where N_j ≥ M is what interval j expects; for the extra nodes the same. Divide by x_j(f): per child the averages of a and a² are those over G, up to ≲Λ(ζ_s+η). So ζ_{s+1} ≤ σ⁴(ζ_s + η)/2 ≤ σ^(4s)η. (Averages of products of two coordinates come from squares.)
*(5) for G.* f is whole and not always 0, so 1 ≤ max f ≤ Λf̄: **f̄ ≥ 1/Λ.** (7) So each end expects at least M_s·f̄/2 ≥ M_s/(2Λ) = μM_{s+1}/(2Λ) ≥ M_{s+1}/η. ∎

## 4. Times

*From the bottom up:* the **length** of stretch j of F is the number of nodes the plan puts there. These are: nodes of F itself, 2x_j(1), in the last stretch x_{J−1}(1) + (number of extra nodes); and for each child family G with child families, the lengths of all stretches of G that lie in stretch j; for a child family without child families, the expected number of its nodes there.
*From the top down:* the stretches of a top family fill [0, n′] in proportion to their lengths, n′ := n − |U|. The stretches of G that lie in one stretch of F fill it in proportion to their lengths. A group stands at its moment. A node of a family without child families stands at its drafted fraction of the stretch.

So in every stretch each family below it uses up its planned amount at a constant rate. The masses of the top families add up to n′. Therefore **the plan's amount before time y is exactly y.** (8) The last stretch of every family ends at n′.

**Lemma 2 (drafts and times agree).** Let G be a family in layer s, S a stretch of its parents, N_S the number of nodes Π expects in it at each end. A node of G drafted in S at the fraction φ is placed in S, borders included, at a fraction φ ± ≲M_s/N_S of its time. (Exactly φ if G has no child families; for top families S is [0, n′].)

*Proof.* The node goes to a moment at most one interval away, and that is in S, since the borders of S are moments. It remains to compare φ and time at the moments t_q of G.
*What the plan puts before t_q.* Let H be a family at or below G, reached by G = G₀, G₁, …, G_m = H, each a child family of the one before. Let N(v) be the number of nodes of H at or below v, for v in any G_i: linear in V(v), with average |H|/|G_i|. By (7) |G_i| ≥ |G|/Λ^i, so this average is at most Λ^D·m_H, m_H := |H|/|G|.
t_q is a moment of every G_i that has child families. By (6) for G_i, the sum of 2x(N) over all its stretches before t_q is 2P(t_q)(N) = 2Π_i(t_q)(N) ± ≲E·Λ·Λ^D m_H, by (2). And 2Π_i(t_q)(N), the expected amount at G_i, is by the rule for children exactly the sum of 2x(N) over the stretches of G_{i−1} before t_q. (At the end of time, too: there both sides are all of H.) So step by step from H up to G: the plan puts 2Π₀(t_q)(N) ± ≲EΛ^(D+1)m_H nodes of H before t_q. Add over all H: with m̄ the average mass in G,

  the amount before t_q of G and all below it is 2Π₀(t_q)(mass) ± e·m̄, e ≲ EΛ^(D+1) ≤ σ^(3D+8) ≤ μ ≤ M_s.

*In S,* Π₀(mass) is linear, and by (4), (2) it grows by N_S·m̄(1 ± ≲Λζ_s) ≥ ½N_S·m̄. The time is this amount, scaled to S. So φ and the fraction of time differ by at most ≲e/N_S. ∎

**Real against planned time.** *Before any planned time y, each end has placed y/2 ± δ nodes, δ ≲ M₁* (δ ≲ E if D = 1). Look at one family F with child families, and y in its stretch j. The plan's own nodes of F before t_j are 2P(t_j)(1), at each end half: Π(t_j)(1) ± E. Within the stretch at most 3M more. Really placed, at each end, are the nodes with draft before t_j, and at most those of the next interval: the same up to ≲M. Without child families: both are even, up to E. Add over at most Q families; by (8) and since both ends are planned alike in every stretch, the plan has y/2 at each end. This holds for "≤ y" as for "< y", as the planned amounts are continuous.

## 5. The count

**Edges from G to its parents.** *Planned slots and planned tags, for one family G in layer s, differ below any x by at most ≲M_s* (≲E if G has no child families).
*The even model.* Let the children of each kind lie exactly evenly in time in their stretch. In stretch j < J−1 of F, the children of g_j, at the end opposite to it, have slots (t_j + T)/2, those of g_{j+1} (t_{j+1} + T)/2 (now t_j is the time of the moment): a shared stretch, x_j(f) on each side. In the last stretch, which ends at n′: the children of the nodes at the low end, half of them at each end, and the children of those at the high end, half of them at each end: two lone stretches. So slots and tags have the same law.
*Real drafts and times.* Take the children at one end whose parents are at the other end, in the order of their drafts. The time of the parents' group does not fall along this order (this end is served by g_j, g_{j+2}, …, and at last by the parents at the other end at t_{J−1}); nor does T. So the slot, half their sum, does not fall. So the children with slot below x are those with draft before some place d. In the model it is the same with a place d′. By Lemma 2 the two places are in the same stretch or at its borders, and Π expects at most ≲M_s nodes between them. With (3), and the extra rows in the last stretch, the number of slots below x is that of the model up to ≲M_s.
The children at the same end as their parent are all in the last stretch; their slot n′ − (T − t_{J−1})/2 falls with T: the same argument. The tags: the same argument.
*Top families:* parents at 0, children even over [0, n′], half at each end: one lone stretch, the same argument. ∎

**Sum.** Put U first, all low, then all nodes in the order of planned time; each takes the next free number at its end. As in uneven_B, section 6: real tags are the planned ones + |U| ± 2δ; real slots are the planned ones + [−2δ−1, |U|+2δ+1]; a time of length h holds at most h + 4δ planned tags. With Δ ≲ M₁ for the sum over all families of the differences just bounded,

  error ≤ 1 + (|U|−1) + Δ + (|U| + 4δ + 2) + 4δ = 2|U| + Δ + 8δ + 2, where U contains Z.

|Z| ≤ A·z, and Δ + 8δ + 2 ≲ M₁ = μ^(D−1) (for D = 1: ≲ E ≲ σ³ ≤ μ). By (1) the error is at most 2|U| + σ²·μ^D = 2|U| + σ^(4D²+8D+2), now with the U of the Theorem. As σ = 2^{λ^((D+1)/(D+2))}, this is the Theorem. ∎

*(For a fixed ε take β constant: the same proof gives n^ε directly.)*

## 6. Where the bound comes from, and what is missing for a power of log n

* Sections 3 to 5 cost only a fixed power of Λ·Q·r·log n, and |Z|. If families could always be found with Λ, their number, and |Z| at most powers of log n, the error would be a power of log n for each fixed D. That is the writer's *families question*. For D ≤ 3 the answer is yes ([uneven_B](uneven_B_31dec.md)).
* The loss is the number A of actions: a coring in a later place can spoil earlier families, and the count is a power with the *number of places* as exponent, about B^D. The exponent 1 − 1/(D+2) comes from balancing B^D against β·log n.
* *D growing with n.* r contains 2^D in the exponent and c grows like 4D². So something survives for D growing very slowly; not computed.

## 7. Referee A's points

| point | answer |
|---|---|
| **The last stretch** (needed) | Right: the children there must be halved for each end of the parents. In sections 3 and 5. My control shows the same growth: 200 equal hubs with 100, 300, 900 leaves each: error about 40 when halved, 1,688, 5,089, 15,289 when not |
| "Rates in neighbouring stretches agree" is not argued | True, but no longer used: section 5 needs only that slots do not fall along the drafts |
| Lemma 1: descendants of thrown nodes; possible places; "core it again" | All settled by the round numbers: a raise resets everything below, and the places are fixed lists |
| "For families without children by ρ" | E, in section 4 |
| 1. to 5. of the brief hold | I agree. For (6) of the original, section 4 gives the sharper M_s |
| Unnamed cases | *Leaves and non-leaves in one family:* allowed, V = (1, 0, …). *A layer missing in part of the tree:* nothing refers to it. *Families of few nodes:* none, z. *Many child families:* at most B. *Contacts with U:* \|U\|−1 edges given up, Z included |

## 8. Own check

[`check_every_depth_B/`](check_every_depth_B/run.sh) (`sh run.sh`, about 75 s; [output](check_every_depth_B/run.out)), written from this page; nothing is imported from the writer or from A. The proof's σ is far beyond any tree that can be run. So the two halves are run apart, each with small numbers in place of σ, Λ, M.

| what | result |
|---|---|
| **Sorting** (`sort.py`): 456 random trees with 2 to 4 layers, 9,467 actions | It always ended, all families in order. After *every* action: earlier places only lost nodes, and no V changed there. In 18 trees an action spoiled an earlier family |
| **Plan** (`plan.py`, `deep.py`): 90 trees, 2 to 5 layers, n to about 170,000; one family per layer, or 14 families in 3 layers | no failure. Asserted: (6) with "nothing adds up"; the shares; (8), to 10⁻¹⁴·n; every number once; error ≤ 2\|U\| + Δ + 8δ + 10 with measured Δ, δ |
| the same, sizes in units of M | Lemma 2 at the moments: 0.21; slots against tags: 3.75 per family; δ: 7.0; error: 5.7 at most. They follow M, not n |
| control: last stretch not halved for each end of the parents | error grows with the number of leaves (table above) |
| control: all shares ½ | the balance fails |

**Limits.** In the sorting runs the thresholds are so small that corings often throw out far more than the proof allows; a cap of 12 rounds was needed. So these runs test what an action does to earlier places, not the counts e_i or A, nor that nodes thrown out are few. In the plan runs the groups are far below the proof's, so shares sometimes had to come from a linear program and often did not exist (then M was changed or the tree skipped); families were given, not found by the sorting; the choice lemma was replaced by an even rounding, with E measured at about 5. **Machine-only steps:** none.

## 9. Prior work

As in [uneven_B](uneven_B_31dec.md), section 10: [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331) and [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577) are the nearest on the line; they count different lengths, or allow more numbers. No new search was made. Methods: choice per item, Beck and Fiala 1981; leverage and determinants, standard in statistics; counting actions by the order of a dictionary, standard.

## Words

| word | plain meaning | example |
|---|---|---|
| layer, hub | nodes at the same distance below U; a node of layer 1 | the root's children are hubs |
| family | nodes of one layer, with parents in one family, among which no quantity sits on a few nodes only | in most runs: a whole layer |
| V, mass | the list of quantities a node brings along; how many nodes are at or below it | a node with 3 leaves: V = (1, 3), mass 4 |
| round number, place | how often a node was thrown out of a family; the list of these numbers from the hub down | hub 1, kid 2: place (1, 2) |
| raise, core | throw one node out; throw out all nodes that hold too much of some quantity | |
| in order | regular and not small | |
| moment, group | a time at which many nodes are placed at once, at one end | an upright mark in the figure |
| stretch | from one moment of a family to its next | |
| draft | the place first given to a node, before it moves to a moment | |
| share θ | the part of a node's children that goes into the stretch after it | |
| extra nodes | nodes drafted in the last interval at the end that has no group there | |
| ≲ | up to a factor that is a fixed power of r, Q and log n | |
| time, tag, slot; shared, lone stretch; given up | as in uneven_B | |
