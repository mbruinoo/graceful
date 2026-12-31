# Every fixed depth: every length right up to a power of log n (reader B, 31 Dec 2026)

**Theorem.** There is an absolute constant K with the following property. Let D ≥ 1, and let U be a non-empty set of nodes of a tree on n ≥ 2 nodes such that every component of the tree without U contains a neighbour of U that is within D−1 steps of all nodes of the component. Then the nodes can be numbered 0, 1, …, n−1, each number once, so that for every k

  **the k-th shortest edge has length within 2|U| + (K·D·log₂ n)^(e_D) of k, e_D = (2D+2)(2^(D+1)+1).**

* **U = one node: for each fixed D, all trees of diameter at most 2D are graceful up to an error of a power of log n.** Nothing is assumed about degrees.
* **D may grow:** for every ε > 0, all trees whose nodes are within (1−ε)·log₂ log₂ n steps of one node have an error below every fixed power of n. (Then log₂ of the bound is about D·2^D·log log n, at most (log n)^(1−ε) times a power of log log n.)

By hand; no step rests on a program.

*Why it matters.* For a general tree the best exponent of n we have is [6/13](exponent_down_B_31dec.md). At fixed depth nothing of a power of n is left, so whatever keeps the exponent above 0 is depth. This replaces the bound of [every_depth_B](every_depth_B_31dec.md), which was only below n^ε. For D ≤ 3, [uneven_B](uneven_B_31dec.md) is much better (fourth power).

**Reader B's check:** [`DEPTH_LOG.md`](../../src/blurred/DEPTH_LOG.md) **passes.** No fatal gap. [Referee A](../../tools/meet/referee/depth_log_A.md)'s repairs are right and are in. Idea and plan are the writer's: *a child keeps its family, whichever family its parent is in*, and *the clock*.
**Changed here:** (a) an explicit exponent, with a constant that does not depend on D (the writer's remark on growing D is proved by this); (b) 2|U| in place of K_D·|U|; (c) families with nothing below them go last and are never grouped, so nothing is 0/0; (d) the smallest intervals are followed from the moment they are cut (section 5, "Lengths"): the original's "at least τ/2" had no room left after later changes of the clock; (e) edges are counted along the drafts, as in every_depth_B, so ties do no harm; (f) one family-size inequality of the original, its (3), is not needed. (c) to (f) are small, but the constants and the count are rewritten, so a fresh reader followed: [the page stands](depth_log_fresh_31dec.md); the six repairs in wording found there are in.

![](../../figures/depth_log.png)

*The writer's figure. Left: two families of parents (orange, blue) feed one family of children (green); every moment of one row is a moment of the next. Right and below: a tree of 38 nodes and its linear diagram, numbered by such a plan.*

## 1. Setting and tools

λ = log₂ n ≥ 1. In each component of the tree without U choose one node as in the Theorem and keep its edge to one node of U; it is the *child* of that node. Inside a component, children are the neighbours further from the chosen node. The *height* of a node outside U is the number of layers below it, 0 to D−1.
*Low* nodes take 0, 1, …, *high* ones n−1, n−2, …; *time* = numbers given out; the *tag* of an edge is the time of its child, its *slot* is n−1−length.

**Counting** ([uneven_B](uneven_B_31dec.md), section 1). Error ≤ 1 + #(edges given up) + max_x |#slots<x − #tags<x| over the other edges. It does not matter which end of an edge is placed first.

**Shared and lone stretch** (same place). A low node at time p and a high one at q each spread the same amount evenly over the time between them, each at the end opposite to its own; or a node at p spreads evenly over [p, end of time], half at each end. Then slots and tags have the same law.

**Choice.** *Items choose one of their options, with given chances. There are rows; each option adds a number to each row, in absolute value at most b over all rows together. Then one can choose so that every row ends within 2b of its expected value.* (Beck and Fiala's method.)
*Proof.* Start with the chances. An option is open while its value is strictly between 0 and 1. Keep the sum 1 of each item, and every row on which the open options have total absolute weight above 2b. With f open options there are at most f/2 items with open options (each has two), and fewer than f/2 such rows. So there are fewer conditions than unknowns; move along a line until one more option closes. A row that is no longer kept changes by at most 2b from then on. ∎
*Along a line:* let the options have places on [0, n′]. Take as rows all halves, quarters, … of the line, 2λ+3 levels. The first part of the line up to any place is a union of one interval per level. We use cells n′/n² wide or less; each item is spread over at least n′/(4n), so a cell expects O(1) items and does no harm. The cells are also cut at the moments of T_ℓ, which are fixed before the drafts of F_ℓ, and no draft is itself a moment.

## 2. Families

**Constants.** They depend on n and D only, in this order. K is absolute and may change; all K, also the one in ρ, are fixed first, then the large absolute number K₀.

| name | value | what for | depends on |
|---|---|---|---|
| R | ≤ 2Dλ | number of families | |
| r | (4Dλ)^(2^(D−1) − 1) | length of the vectors V | R |
| L | 4·2^D·r·λ | regular | r |
| ρ | K·r²·λ² | error of the choices, in numbers of nodes | r |
| E | L·ρ | the same, in units (below) | L, ρ |
| **Λ** | K₀·D·8^D·r⁴·λ⁵ | the unit of loss | all above |
| M_h | Λ^(D+1+h) | nodes per group and end, height h = 1, …, D−1 | Λ, D |
| N₀ | 4·Λ^(2D+1) | smallest number to sort | Λ, D |

What is needed of Λ, for K₀ large:

  R·√(rL)·E ≤ Λ/K, √r·L^(3/2) ≤ Λ^(1/2)/K, r√L ≤ Λ^(1/2)/K, (R+1)² ≤ Λ/K, E ≤ Λ/K, 4r ≤ N₀. (0)

(The first: √(rL)·E = √r·L^(3/2)·ρ ≤ K·2^(1.5D)·r⁴·λ^(3.5), times 2Dλ.)

**Lemma 1.** The nodes outside U can be sorted into families and a rest Z with |Z| ≤ D·N₀, so that all nodes of a family have the same height; a family has at least N₀/2 nodes; and there are at most λ+1 families of each height. With

  **V(v) = (1; for every family G of smaller height, all sums over the children c of v in G of V(c)_i·V(c)_j)**

every family F is *regular*: a(v)² ≤ L·(average of a² over F) for all v in F and all linear functions a of V.

*Proof.* Go through the heights 0, 1, 2, …. At height h all children are already in families or in Z; children in Z are left out of V. So V is known on height h, and **it never changes again.** Its length is r_h ≤ 1 + R·r_(h−1)², r₀ = 1, so r_h ≤ (2R)^(2^h − 1) ≤ r. Its entries are whole numbers up to n^(2^h − 1).
Let P be the nodes of height h not yet in a family. If |P| < N₀, put P into Z and go to the next height. Otherwise throw nodes out of P, one at a time, as long as there is a v with a(v)² > (L/|P|)·Σa² for some a, the sum over the nodes still there and |P| the number at the start. What is left is a family F; go on with the nodes thrown out. F is regular, as |F| ≤ |P|.
*At most |P|/2 are thrown out.* Let Φ be the determinant of ΣVVᵀ over the nodes still there, in a basis of the lattice of whole-number points in the span of their V. It is a whole number ≥ 1. At the start it is at most the determinant for some r of the original coordinates, so at most the product of r diagonal entries, at most n^(r·2^D). If v with largest value max_a a(v)²/Σa² = t < 1 leaves, Φ is multiplied by 1−t < 1 − L/|P|. If t = 1, the span shrinks by one dimension. Choose the basis so that all but its last vector span the smaller lattice, and let c be the last coordinate of v, a whole number, not 0. Then Φ_before = c²·Φ_after, so Φ does not grow. So at most r + (|P|/L)·r·2^D·λ·ln 2 ≤ |P|/4 + |P|/4 steps. ∎

**From now on Z belongs to U.** Kept are the edges from the nodes in families to their parents; each such node has one. The other n − 1 − (n − |U|) = |U| − 1 edges are given up.
n′ = n − |U|. (If n′ = 0 then n ≤ |U| and the Theorem is trivial.)

**Words for a family F.** ā = average of a over F. For a ≥ 0: max a² ≤ L·(max a)·ā, so

  **max a ≤ Lā, and (average of a²) ≤ Lā².** (1)

*Coordinates u:* a basis of the linear functions of V on F in which the average of uuᵀ is 1. Then |u_i| ≤ √L and |u|² ≤ rL. *An error of e units* is an error of at most e in every coordinate of a sum of u's or of uuᵀ's. For the same sum of a linear a it is an error of at most √r·e·(average of a²)^(1/2); for a ≥ 0 at most √(rL)·e·ā.
f_G(v) = number of children of v in the family G. *Mass* m(v) = number of nodes of families below v, after Z has joined U: what hangs below a node of Z does not count. Both are linear in V(v): m = Σ_G Σ_(c in G)(1 + m(c)).
*Lane* (F, G): the children in G of nodes of F. Lane (U, G): the children in G of nodes of U. If the lane (F, G) is not empty, f_G ≥ 1 somewhere, so by (1) f̄_G ≥ 1/L and

  **|G| ≥ |F|/L.** (2)

F is *inner* if its average mass μ_F is above 0, otherwise *outer*. A parent of a node in a family is in U or in an inner family. Inner families have height at least 1.

**Order.** For F inner of height h put M_F = M_h and **τ_F = 2M_F·n′/|F|**: the time in which M_F nodes of F are expected at each end. As |F| ≥ N₀/2, τ_F ≤ n′/Λ. List the inner families by falling τ: F₁, …, F_m; then the outer ones. **Parents come before children:** in a lane (F, G) with G inner, M_G ≤ M_F/Λ, so by (2) τ_G ≤ τ_F·L/Λ < τ_F.

## 3. One step of the plan

We build sets of moments T₀ = {0} ⊂ T₁ ⊂ … ⊂ T_m, and clocks C₀, C₁, …, C_m. C_ℓ gives each moment of T_ℓ a time in [0, n′]. An *interval of level ℓ* goes from one moment of T_ℓ to the next, the last one to n′. The intervals of level ℓ are the *stretches* of F_ℓ. [0, n′] is the only stretch of U.

**Step ℓ, F = F_ℓ.** All parents of nodes of F have been treated. Times are in the clock C_(ℓ−1).

*Drafts.* Every node c of F gets a time and an end:
* parent in U: even over [0, n′], each end with chance ½;
* parent v in the group g_j of F_i, with share θ_v: in stretch j of F_i with chance θ_v, in stretch j−1 with chance 1−θ_v, even over the stretch, at the end opposite to v. In the last stretch of F_i, each end with chance ½. Children of *extra* nodes (below) all go into the last stretch.

Let Π(t) be the expected sum of (u, uuᵀ) over the nodes of F at one end with draft before t; it is the same for both ends, see (5). By the choice lemma we can fix the drafts so that the real sums satisfy

  **P_low(t), P_high(t) = Π(t) ± E units;** (3)

and for each lane, each end, and separately for children at the end of their parent and at the other end, the number drafted before t is the expected one ± ρ. (3′)
(Rows: for each end the coordinates of u and uuᵀ, divided by L; and the counts. So b ≤ (r² + r + 2)(2λ+3).)

*Moments.* Cut each interval I of level ℓ−1 into max(1, ⌊|I|/τ_F⌋) equal parts. This gives T_ℓ: 0 = t₀ < t₁ < … < t_(J−1), and t_J = n′. **Every interval of level ℓ has a length between τ_F/2 and 2τ_F.** ("Lengths" in section 5.)

*Groups.* g_j = the nodes of F drafted in (t_(j−1), t_(j+1)), at the low end for even j, at the high end for odd j; for g₀ in (t₀, t₁). **All of g_j is placed at t_j.** The *extra* nodes, those drafted in (t_(J−1), t_J) at the end other than that of g_(J−1), are placed at t_(J−1) too. All moments of the parents' families are in T_ℓ. So **no node leaves the closed stretch it was drafted in,** and it moves by at most one interval.

*Shares.* θ = 1 on g₀ and on extra nodes. x₀ = Σ_(g₀)V, and x_j = Σ_(g_j)V − x_(j−1). With s the end of g_j and s′ the other, by induction

  **x_j = P_s(t_(j+1)) − P_(s′)(t_j), and 2(x₀ + … + x_(j−1)) = 2P_(s′)(t_j).** (4)

(x_(j−1) + x_j = Σ_(g_j)V = P_s(t_(j+1)) − P_s(t_(j−1)). Second: 2Σ_(q<j)x_q = Σ_(g₀)V + … + Σ_(g_(j−1))V + x_(j−1) = P_(s′)(t_j) + P_s(t_(j−1)) + x_(j−1).) So sums over many moments have no larger error than one term.
We need 0 ≤ θ_v ≤ 1 on g_j, j ≥ 1, with **Σθ_v·V(v) = x_j, Σ(1−θ_v)·V(v) = x_(j−1).** They exist: section 5.

**What this gives for the children.** Let G be a family of children of F, and A(v) the sum over the children of v in G of some product V(c)_i·V(c)_j; linear in V(v). In stretch j < J−1 one end expects Σ_(g_j)θA, the other Σ_(g_(j+1))(1−θ)A, and

  **both are x_j(A).** In the last stretch each end expects half of all. So Π for G is the same at both ends. (5)

For the last stretch let x* be half of [Σ_(g_(J−1))θV + the sum of V over the extra nodes]. The shares of g_(J−1) use x_(J−1) as in (4); **everywhere below, and in the clock, x* takes the place of x_(J−1) for the last stretch.** As all of F together is P_s(n′) + P_(s′)(n′), (4) gives x* = Π(n′) − Π(t_(J−1)) ± 2E units; x_(J−1) of (4) is the same up to 2E units. For j < J−1 also x_j = Π(t_(j+1)) − Π(t_j) ± 2E units. (6)

## 4. The clock

**Amounts.** For i ≥ 1 and a stretch b of F_i let w_i(b) be the sum over all lanes (F_i, G) of
* the number of nodes of G there: 2x_b(f_G);
* and, *if G is inner and not yet treated*, the mass below them: 2x_b(Σ of m(c) over the children c in G). If G has been treated, that mass is counted in the lanes out of G instead.

w₀ is the same for the lanes out of U with the one stretch [0, n′].

**The clock C_ℓ.** For an interval I of level i ≤ ℓ let C_ℓ(I) = w_i(I) + Σ C_ℓ(I′) over the intervals I′ of level i+1 in I (no sum if i = ℓ). Every node in a family is counted once, so at level 0 this is n′. Divide [0, n′] among the intervals of level 1 in proportion to their C_ℓ, each of these among its intervals of level 2, and so on down to level ℓ. (All C_ℓ(I) are above 0, by the proof of (b) below.)

  **If every lane uses up its amount in each stretch evenly in the clock C_ℓ, the total amount before time y is exactly y.** (7)

*Proof.* Going down the levels: suppose that in I, of level i, everything together has density 1. What belongs to levels ≤ i is even over I, say with density q. The rest has total (1−q)|I| = ΣC_ℓ(I′), and each I′ has a length in proportion to C_ℓ(I′). So what belongs to levels > i has in every I′ the average density 1−q, and everything together 1. At level ℓ all is even. ∎

![](../../figures/depth_log_B.png)

*Setting the clock again, with small numbers ([script](../../src/figs/depth_log_B.py)). First family: two stretches, each with 4 children of its own (orange). The second family is cut in twice as many; there are 5, 3, 3, 5 nodes below its stretches (green). With equal cuts 7 nodes would come in 6 units of time. Lengths in proportion to 5 : 3 and 3 : 5 repair it, and the first family's moment stays at 12.*

**The outer families** are drafted at the end, in the last clock C := C_m, by the same rules with only the counts (3′), and stay at their drafts.

## 5. The clock hardly moves

Put **η = Λ²/M₁ = Λ^(−D)** and **ζ = Λ^(−(D+1)/2)**; if there are inner families, D ≥ 2 and ζ ≤ Λ^(−3/2). By induction on ℓ:

> **(a)** In the clock C_(ℓ−1), at every time, Π for F = F_ℓ grows at the rate (|F|/2n′)·(average of (u, uuᵀ) ± ζ in each coordinate).
> **(b)** From C_(ℓ−1) to C_ℓ every moment of T_ℓ moves by at most Λ·n′/|F_ℓ| = Λτ_(F_ℓ)/(2M_(F_ℓ)).
> **(c)** So in all steps from ℓ on, a moment of T_ℓ moves by at most R·Λ·τ_(F_ℓ)/(2M₁) ≤ ητ_(F_ℓ), as τ falls along the list.

**Lengths.** *In C_(ℓ−1) every interval of level ℓ−1 is at least (1−2η)τ_(F_ℓ) long.* It was made at some step i < ℓ, by cutting something into parts of length at least τ_(F_i) (or it is [0, n′], and n′ ≥ Λτ), and since then kept its two ends; by (c) for i it lost at most 2ητ_(F_i); and τ_(F_i) ≥ τ_(F_ℓ). So after the cuts of step ℓ all lengths are between τ/2 and 2τ. In particular a stretch of F_i has at step i a length between τ_(F_i)/2 and 2τ_(F_i), and later the same up to a factor 1 ± 4η.

**Shares exist** (by (a) for F). Let the intervals j−1 and j have lengths l, l′; both are between τ/2 and 2τ. b := l′/(l+l′) is between 1/5 and 4/5. Put

  θ_v = b + u(v)·Γ⁻¹w, Γ = Σ_(g_j)uuᵀ, w = x_j(u) − b·Σ_(g_j)u. So Σθu = x_j(u).

g_j has its drafts in both intervals, l + l′ ≥ τ. So by (a), (3) Γ is at least M_F/2 times the unit matrix. By (6), (a) the leading terms of w cancel: |w| ≤ K√r(ζM_F + E). So |θ_v − b| ≤ K·r√L·(ζ + E/M_F) ≤ Λ^(1/2)·(Λ^(−3/2) + Λ^(−3)) < 1/5. ∎

**Proof of (a).** Let a be a coordinate of u or uuᵀ on F, and A(v) the sum of a over the children of v ∈ F_i in F. As |a| ≤ L, |A| ≤ L·f with f = f_F, and by (1) the average of A² over F_i is at most L³f̄². Take a stretch of F_i, of length l at step i. By (6) and (a) for F_i each end expects there

  x(A) = (|F_i|·l/2n′)·(Ā ± √r·L^(3/2)·f̄·(ζ_i + 8E/M_(F_i))),

ζ_i the error in (a) for F_i; the 2E units were divided by |F_i|l/2n′ ≥ M_(F_i)/2. It is spread evenly over the stretch, whose length in C_(ℓ−1) is l(1 ± 4η) by (c), used for steps before ℓ only. Lanes from U have an exact rate. Add up the lanes into F: Σ|F_i|Ā_i + (sum of a over the children of U) = Σ_F a, and Σ|F_i|f̄_i ≤ |F|. So

  ζ_F ≤ A₀·(max ζ_i + η), A₀ = K√r·L^(3/2) ≤ Λ^(1/2)/2.

**The maximum is over families of parents, and these have larger height.** So this is used at most D−1 times in a row, however long the list is: ζ_F ≤ (2A₀)^(D−1)·η ≤ Λ^((D−1)/2 − D) = ζ. The same proof holds for outer families in the clock C. ∎

**Proof of (b).** From C_(ℓ−1) to C_ℓ one thing changes: the mass below F = F_ℓ. It was even over the stretches of the parents of F; now 2x_j(m) of it belongs to stretch j of F. *Before a moment t_j of T_ℓ* the old amount is exactly 2Π(t_j)(m), as the drafts of F are even over the same stretches; the new one is 2P_(s′)(t_j)(m) by (4). So they differ by at most δ₀ := 2√(rL)·E·μ_F. **This does not add up over the moments.**
Let I be an interval of level i−1, i ≤ ℓ, and t a moment of T_i in I. S := sum of the old C(I′) over the intervals I′ of level i in I (S = 0 for i = ℓ); φ := the fraction of I before t in the old clock. So S·φ of it lies before t. The old mass below F in I is of two kinds: in lanes out of F_k, k ≥ i: part of S; in lanes out of F_k, k < i, or out of U: *even over I*, since stretches of level k < i contain I; let Q be its amount in I.
In the new clock's sums the amount of levels ≥ i in I before t is Sφ − (old mass of the first kind before t) + (new mass before t) = Sφ + Qφ ± 2δ₀. For t = the end of I it is S + Q ± 2δ₀. So the new fraction is

  φ′ = φ ± 4δ₀/(S + Q − 2δ₀).

S + Q is at least the whole mass below F in I, which by (a) is at least |F|μ_F|I|/(2n′); as |I| ≥ (1−2η)τ_F in the old clock ("Lengths"), this is at least M_Fμ_F/2, far above δ₀. (So all sums are above 0.) So within I the moment moves by at most Kδ₀n′/(|F|μ_F) ≤ K√(rL)·E·n′/|F|, plus at most what the ends of I move. Over ℓ ≤ R levels, by (0), this is at most Λn′/|F|. ∎

*(The first family of the list is the case ℓ = 1, I = [0, n′], S = 0. A lane that skips heights needs nothing special: only the level of its parents counts.)*

## 6. The count

All times are now in the last clock C. The **model:** in every stretch each lane puts its amount evenly, with the same amount at each end; children of a group at one end in the last stretch are half at each end. By (7) the model has exactly y/2 nodes at each end before y.

**Drafts, places, model.** *A node of an inner family G is placed within 4τ_G of its model time.* Its model time is the draft's fraction of the stretch of its parents, read in C. By (c), going to C the ends of that stretch, and all moments of G, move by at most ητ_G each: T_i ⊂ T_ℓ, and from G's step ℓ on. The node is placed at most one interval, 2τ_G, from its draft. For outer G the difference is 0. ∎
By (a) a piece of time of length Kτ_G expects at most KM_G nodes of G at each end. ((a) speaks of the clock of G's step; by (c) the piece comes from one at most 2ητ_G longer in that clock, in every lane.) So with (3′):

  **at each end, before any y, the nodes placed are y/2 ± δ, δ ≤ (R+1)²·K·Λ^(2D).** (8)

**Edges of one lane (F, G).** *In the model slots and tags have the same law:* in stretch j before the last, the children of g_j lie at the end opposite to it, those of g_(j+1) at the other, x_j(f_G) of each: a shared stretch. In the last stretch all parents stand at t_(J−1), and the children of those at the low end, and of those at the high end, are each split in half: two lone stretches. Lanes (U, G): a lone stretch from time 0.
*Really* (planned places, not yet numbers): take the children at one given end whose parents are at the other end, in the order of their drafts. Along this order the time T of the child does not fall. Nor does the time p of its parent: stretch j is served at this end by g_j or g_(j+1), whichever is at the other end, and in the last stretch by nodes at t_(J−1). So the slot (p+T)/2 does not fall, neither really nor in the model, where p is the same and T differs by at most 4τ_G. So the children whose slot is below x in one and not in the other have a model slot within 2τ_G of x. In the model p does not fall and T grows; so these children lie in a piece of time of length at most 8τ_G. By (a), (3′) they are at most K(M_G + ρ) many. With (3′) once more, the number of slots below x is that of the model up to K(M_G + ρ).
Children at the *same* end as their parent are all in a last stretch, or have their parent in U; their slot n′ − (T−p)/2 falls with T: the same argument. Tags: the same argument.
So **over all lanes planned slots and planned tags below any x differ by at most Δ ≤ (R+1)²·K·Λ^(2D).** ∎

**Sum.** Place U first, all low, then all others in the order of planned time (equal times: by draft), each taking the next free number at its end. As in [uneven_B](uneven_B_31dec.md), section 6, by (8) real tags are the planned ones + |U| ± 2δ, real slots the planned ones + [−2δ−1, |U|+2δ+1], and a piece of time of length h holds at most h + 4δ planned tags. By the counting lemma

  error ≤ 1 + (|U|−1) + Δ + (|U| + 4δ + 2) + 4δ = 2|U| + Δ + 8δ + 2, where U contains Z.

With |Z| ≤ D·N₀ = 4D·Λ^(2D+1) and (0), for the U of the Theorem:

  **error ≤ 2|U| + Λ^(2D+2).**

Λ = K₀·D·8^D·(4Dλ)^(2^(D+1)−4)·λ⁵ ≤ (KDλ)^(2^(D+1)+1). ∎

**Small cases.** *D = 1:* all heights are 0, V = (1), there is at most one family, outer, and one lone stretch from U. *Everything in Z:* n ≤ |U| + D·N₀, and no error is above n. *One inner family only:* one step. *|U| near n:* trivial. *A family whose children are all in Z:* outer. *Families of equal τ:* never parent and child.

## 7. The points of the brief, and referee A's

| point | answer |
|---|---|
| (b), three levels, a skipping lane | Holds; section 5. A lane belongs to the level of its parents; its height drop plays no part |
| S + Q near δ₀ | No: S + Q ≥ M_Fμ_F/2 |
| (a), errors per height | Holds; section 5. (c) is used in it only for steps already done, so there is no circle |
| Lemma 1, dimension r | Holds; the rank step is written out |
| last stretch, children halved per end of the parent | Covered by (3′), in every lane; section 6 |
| **A1: 0/0 in "Times"** | Right. Here such families are outer and get no moments; for inner ones all sums are above 0 |
| A2: ties | Order by drafts; only monotone order is used |
| A3: children of extra nodes | In section 3 |
| A4: "n is large", growing D | No such condition is left: K₀ is absolute |
| **A's balance control does not bite** | On trees with very uneven parents it does: δ in all three trees tried, the error in two of the three. Section 8 |
| not in A: intervals "at least τ/2" | The original says so for old intervals; after a later change of the clock an interval cut to τ/2 could be shorter. Following each interval from its cut repairs it ("Lengths") |

## 8. Own check

[`check_depth_log_B/whole.py`](check_depth_log_B/whole.py), written from this page; nothing is imported from the writer or from A. `sh run.sh`, about 25 s, [output](check_depth_log_B/run.out). **It runs the whole construction in one piece: the families are found by the sorting of Lemma 1, not given.** Small numbers stand in for L, M, N₀. Asserted: parents before children; new amount before t_j = 2P_(s′)(t_j)(m); (7), to 10⁻¹⁰·n; no child leaves the stretch of its parent; every number once; error ≤ 2|U| + Δ + 8δ + 10 with measured Δ, δ.

| trees | families (inner) | lanes (skipping a height) | n | error | \|U\| with Z | moments moved, in nodes |
|---|---|---|---|---|---|---|
| 3 layers, 8 trees | 3 (2) | 3 to 6 (up to 1) | 111,001 to 980,363 | 72 to 694 | 1 to 99 | 6 to 78 |
| 3 layers, two sorts of nodes in a layer, 4 trees | 4 to 6 (3 to 5) | 8 to 14 (1 to 3) | 982,620 to 2,195,458 | 826 to 1,697 | 3 to 1,167 | 13 to 115 |
| 4 layers, 4 trees | 4 (3) | 10 (3) | about 250,000 | 1,842 to 1,956 | 276 to 368 | 52 to 79 |
| 2 layers (D = 2, only an outer family; all other nodes in Z) | 1 (0) | 1 | 19,465 | 300 | 301 | 0 |

No assertion failed. The error is 2 to 14 times the largest M; where Z is large it is about |Z|.

| control | what happens |
|---|---|
| all shares ½, on three trees | δ grows from 425, 258, 562 to 5,077, 3,107, 2,307 in all three; the error from 689, 341 to 1,380, 740 in two, and not in the third (984 and 919) |
| clock never set again, on three trees | in two, (7) fails by 26,000 and δ rises to over 13,000, *but the error does not grow* (541 and 426, against 689 and 341); in the third no shares exist |

**Limits.** All groups are far smaller than the proof asks for; where the formula for θ left [0, 1], a linear program gave the shares (column LP in the output), and M and L were chosen by trial so that shares existed (with smaller M they often do not). The choice lemma is replaced by greedy and even rounding. M is raised by 1.5 per height, not by a power. The controls show that at these sizes a small error alone is weak evidence for a step. So the runs test the plan, the clock and the bookkeeping, not the size of the constants. **Machine-only steps in the proof:** none.

## 9. What is left

* **All trees.** Depth. Cutting a tree into pieces of depth D costs about n/D nodes of U, so depth log log n is far from enough. Needed: layers that are long paths, walked and not placed at one moment.
* **The exponent** 2^(D+1) comes from the products in V, which double the exponent of r with every layer. If balance per lane could be had without products, r would be about R^D, and depth up to about log n / log log n might come within reach. That is a guess.

## 10. Credit and prior work

Plan and clock: [`DEPTH_LOG.md`](../../src/blurred/DEPTH_LOG.md); groups and shares: [`UNEVEN.md`](../../src/blurred/UNEVEN.md). Choice per item: Beck and Fiala 1981. Leverage and determinants: standard in statistics. Prior work as in [uneven_B](uneven_B_31dec.md), section 10: [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331) and [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577) are the nearest; no new search was made.

## Words

| word | plain meaning | example |
|---|---|---|
| height | number of layers below a node | a leaf: 0 |
| family | nodes of one height among which no quantity sits on a few nodes only | orange in the figure |
| V, unit | the list of quantities a node brings along; an error measured in typical nodes | a node with 3 leaves: (1, 3) |
| mass | number of nodes below a node | the same node: 3 |
| lane | all children in one family of the parents in one family | green children of blue parents |
| inner, outer | a family with, without something below it | leaves: outer |
| moment, group | a time at which many nodes are placed at once, at one end | an upright mark |
| level | the number of a family in the list, coarse ones first | orange 1, blue 2 |
| stretch | from one moment of a family to its next | |
| draft | the time and end first given to a node | |
| share θ | the part of a node's children that goes into the stretch after it | |
| extra nodes | those drafted in the last interval at the end that has no group there | |
| clock | the times given to the moments, so that y nodes are planned before time y | second figure |
| model | the plan with everything exactly even | |
| time, tag, slot; shared, lone stretch; given up | as in [uneven_B](uneven_B_31dec.md) | |
