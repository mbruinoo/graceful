# Every tree: every length right up to an arbitrarily small power of n (reader B, 31 Dec 2026)

**Theorem 1.** There is an absolute constant K such that for all n ≥ 2, every tree on n nodes and every whole D ≥ 1 the nodes can be numbered 0, 1, …, n−1, each number once, so that for every k

  **the k-th shortest edge has length within n^(1/D) · (K·D·log₂ n)^(e_D) of k, e_D = (2D+2)(2^(D+2)+1).**

* **For every ε > 0 the error is at most K(ε)·n^ε, for every tree.** (Take 1/D < ε.)
* **A rate:** for every ε > 0 the error is at most n^((1+ε)/log₂ log₂ n) once n is large. (Take D about (1−ε/2)·log₂ log₂ n: then D·2^D·log(D·log n) is far below (log₂ n)/D.)

**Theorem 2 (fixed depth).** Let U be a non-empty set of nodes of a tree on n ≥ 2 nodes such that every component of the tree without U has a neighbour of U within D−1 steps of all its nodes. Then there is a numbering with error at most 2|U| + (K·D·log₂ n)^(e_D).

**A statement about growth:** the bound is below n only for enormous n (even with K = 1 only from about 10^750 nodes on, at D = 2). At sizes a program can reach, [4√n](every_tree_B_31dec.md) and [about 1.77√n](tighter_B_31dec.md) are the bounds with content.

Nothing is assumed about degrees. By hand; no step rests on a program. A graceful labelling is error 0; this page does not give one.

*Why it matters.* The conjecture asks for error 0. For all trees the exponent of n was [6/13](exponent_down_B_31dec.md); here it is as close to 0 as we like.

**Reader B's check.** The idea and plan of [`SMALL_POWER.md`](../../src/blurred/SMALL_POWER.md) **hold**: cut the tree into small node *sets*, each part touching at most two cut nodes, and treat a set as [`DEPTH_LOG.md`](../../src/blurred/DEPTH_LOG.md) treats a node. This page needs neither of them; everything is proved here, both theorems at once.
**Changed here:** explicit bounds, with constants that do not depend on D; the count in section 7 (edges against nodes) is done with exact signs, and the given-up edges are counted; edges from sets in Z to their children are kept. Sections 4 to 6 are those of [depth_log_B](depth_log_B_31dec.md), with sets. A fresh reader followed: [the page stands](small_power_fresh_31dec.md); the repairs in wording found there are in.

![](../../figures/small_power.png)

*The writer's figure: a tree with a long path, cut three times, and a numbering. Red: the first cut. Every part between red nodes touches at most two of them.*

## 1. Tools

λ = log₂ n ≥ 1. "x ± e" is a number within e of x. K is an absolute constant that may change.

**Counting.** *Let N(t) be the number of edges of length at most t. If |N(t) − t| ≤ Δ for t = 0, …, n−1, the error is at most Δ.*
*Proof.* Let the k-th shortest edge have length ℓ. Then N(ℓ) ≥ k and N(ℓ−1) ≤ k−1. So ℓ ≥ k − Δ and ℓ−1 ≤ k−1+Δ. ∎

**Low, high, time, slot.** *Low* nodes take the numbers 0, 1, 2, … in the order they are placed, *high* ones n−1, n−2, …. In the plan nodes get *times* in [0, n′]; a node at time y stands, in the plan, at y/2 from its end. The planned **slot** of an edge is n′ − (planned length): for a low and a high node at times p and T it is (p+T)/2; for two low or two high ones n′ − |T−p|/2.

**Shared and lone stretch.** *(a) A node at time p and one at time q, p < q, each have the same number of edges to nodes at the other end, whose times are even over [p, q]. Then the slots are even over [p, q]. (b) A node at p has edges to nodes whose times are even over [p, n′], half at each end. Then the slots are even over [p, n′].*
*Proof.* (a) The slots (p+T)/2 are even over [p, (p+q)/2], the slots (q+T)/2 over [(p+q)/2, q]. (b) At the other end (p+T)/2: even over [p, (p+n′)/2]; at the same end n′ − (T−p)/2: even over [(p+n′)/2, n′]. ∎

**Choice** (method of Beck and Fiala). *Items choose one of their options, with given chances. There are rows; each option adds a number to each row, in absolute value at most b over all rows together. Then one can choose so that every row ends within 2b of its expected value.*
*Proof.* Start with the chances. An option is open while its value is strictly between 0 and 1. Keep the sum 1 of each item, and every row on which the open options have total absolute weight above 2b. With f > 0 open options there are at most f/2 items with open ones (each has two), and fewer than f/2 such rows. So there are fewer conditions than unknowns: move along a line until one more option closes. A row no longer kept changes by at most 2b from then on. ∎
*Along a line.* If the options have places on [0, n′], cut it into halves, quarters, …, until the cells are at most n′/n² wide: at most 2λ+3 levels. Take all these pieces as rows. The first part of the line up to any cell border is made of at most one piece per level.

## 2. Cutting a tree into sets

**Arrangement.** The nodes of the tree are divided into *sets*. One is the *top set* U. Every other set w has a *parent set*. Some edges of the tree are *kept*; each kept edge lies inside a set other than U or joins such a set to its parent set. For a set v let s_v be the number of its nodes, and for v ≠ U let e_v be the number of kept edges inside it and c_v the number of edges to its parent set. We ask:

1. c_v is 1 or 2, for v ≠ U;
2. **identity:** Σ (c_w − 1) over the child sets w of v is s_v − 1 − e_v, for v ≠ U; (1)
3. for v = U the same sum is at most |U|.

The *height* of a set v ≠ U is the number of layers of sets below it. S = the largest s_v, v ≠ U.

> **Theorem 3.** If all heights are at most D−1, there is a numbering with error at most **2|U| + S·Λ^(2D+2)**, with Λ ≤ (K·D·λ)^(2^(D+2)+1) from section 4.

**Theorem 2 follows.** All sets other than U are single nodes. In each component keep all edges and one edge to U, from the node named in the Theorem. All c = 1, s = 1, e = 0, S = 1.

**Theorem 1 follows,** by cutting:

**Lemma 1.** Let C be a connected set of m nodes, Q ⊂ C, |Q| ≤ 2, k ≥ 2 whole. There is W_C with Q ⊂ W_C ⊂ C, W_C not empty, |W_C| ≤ 2k+1, such that every component P of C without W_C has at most m/k nodes and is joined to W_C by one or two edges.
*Proof.* Take as root a node of Q, or any node if Q is empty. Go from the bottom up and mark a node when more than m/k nodes at or below it are not yet cut off by a marked node; it cuts these off. This marks fewer than k nodes. With Q and the root at most k+1 are marked. Mark also, for any two marked nodes, the lowest node above or equal to both; this gives at most 2(k+1) − 1 in all (closing j nodes this way adds at most j−1).
A component P has at most m/k nodes: otherwise its highest node would have been marked. At most one edge leads up from P. If two led down from P, to s and s′, the lowest node above both would lie in P and be marked. ∎

Let k := ⌈n^(1/D)⌉; as n ≥ 2, k ≥ 2. Apply Lemma 1 to the whole tree with Q empty: this gives U. For every component P let Q_P be its nodes joined to U, one or two of them, and apply the lemma to P, Q_P; and so on until nothing is left. A set is the W_C of one part C; its child sets are those of the parts P of C without W_C. Keep all edges but those inside U.
*Every edge that leaves a part C ends, on the side of C, in Q_C ⊂ W_C.* So the smaller parts of C touch nothing but W_C, and every edge lies inside a set or joins a set to its parent set. Condition 1 is Lemma 1.
*Identity.* Let C_v be the part of v. It is connected, so it has |C_v| − 1 edges: e_v inside v, and for every child set w the c_w edges and the |C_w| − 1 inside its part. And |C_v| = s_v + Σ|C_w|. So Σ(c_w − 1) = s_v − 1 − e_v. For U the sum is at most |U| − 1. ∎
*Depth.* Parts i rounds below the top have at most n/k^i nodes, and n/k^(D+1) < 1. So there are at most D layers below U, all heights are at most D−1.
S and |U| are at most 2k+1 ≤ 5n^(1/D). So Theorem 3 gives Theorem 1. ∎

![](../../figures/small_power_B.png)

*Left: the identity. Right: a set and a child set joined by two edges, in the two ways of section 3; whatever the way, both edges have the same length ([script](../../src/figs/small_power_B.py)).*

## 3. Placing a set

Colour the tree with two colours, 0 and 1, so that every edge joins different colours. **A set placed with orientation + has its nodes of colour 0 low and those of colour 1 high; with orientation −, the other way round.** All nodes of a set are placed at one time.
* An edge inside a set at time T joins a low and a high node: slot T.
* An edge from a child set at T to its parent set at p: with the *same* orientation, slot (p+T)/2; with the *other*, n′ − |T−p|/2. Both edges of a set with c = 2 have the same slot.

So for the edges to parent sets, orientations play the part of ends, "same orientation" that of "at the other end" in the stretch lemmas.

## 4. Families of sets

**Constants.** They depend on n and D only, in this order. All K, also the one in ρ, are fixed first, then the large absolute number K₀.

| name | value | what for | depends on |
|---|---|---|---|
| R | ≤ 2Dλ | number of families | |
| r | (10Dλ)^(2^D − 1) | length of the vectors V | R |
| L | 8·2^D·r·λ | regular | r |
| ρ | K·r²·λ² | error of the choices, in weighted numbers of sets | r |
| E | L·ρ | the same, in units (below) | L, ρ |
| **Λ** | K₀·D·8^D·r⁴·λ⁵ ≤ (KDλ)^(2^(D+2)+1) | the unit of loss | all above |
| M_h | Λ^(D+1+h) | sets per group and orientation, height h = 1, …, D−1 | Λ, D |
| N₀ | 4·Λ^(2D+1) | smallest number of sets to sort | Λ, D |

**S does not occur:** all these count sets. What is needed of Λ, for K₀ large:

  (R+1)·√(rL)·E ≤ Λ/K, √r·L^(3/2) ≤ Λ^(1/2)/K, r√L ≤ Λ^(1/2)/K, (R+1)² ≤ Λ/K, E ≤ Λ/K, D ≤ Λ/K, 4r ≤ N₀. (0)

(The first: √(rL)·E = √r·L^(3/2)·ρ ≤ K·2^(1.5D)·r⁴·λ^(3.5), times R+1 ≤ 4Dλ.)

**Lemma 2.** The sets other than U can be sorted into *families* and a rest Z of at most D·N₀ sets, so that all sets of a family have the same height; a family has at least N₀/2 sets; there are at most λ+1 families of each height. With s⁰_v, s¹_v the numbers of nodes of v of colour 0 and 1, and

  **V(v) = (1, s⁰_v, s¹_v, e_v, c_v; for every family G of smaller height, all sums over the child sets w of v in G of V(w)_i·V(w)_j),**

every family F is *regular*: a(v)² ≤ L·(average of a² over F), for all v in F and all linear functions a of V.

*Proof.* Go through the heights 0, 1, 2, …. At height h all child sets are already in families or in Z; those in Z are left out of the sums. So V is known on height h, and it never changes again. Its length is r_h ≤ 5 + R·r_(h−1)², r₀ = 5, so r_h ≤ (5R)^(2^(h+1) − 1) ≤ r. (5R·(…)² has room: R·(5R)^(2^(h+1)−2) is a fifth of the claim.) Its entries are whole numbers up to n^(2^(h+1) − 1).
Let P be the sets of height h not yet in a family. If |P| < N₀, put P into Z and go to the next height. Otherwise throw sets out of P, one at a time, as long as there is a v with a(v)² > (L/|P|)·Σa² for some a, the sum over the sets still there and |P| the number at the start. What is left is a family F; go on with those thrown out. F is regular, as |F| ≤ |P|.
*At most |P|/2 are thrown out.* Let Φ be the determinant of ΣVVᵀ over the sets still there, in a basis of the lattice of whole-number points in the span of their V. It is a whole number ≥ 1. At the start it is at most the same determinant in some of the original coordinates, so at most a product of at most r diagonal entries, each at most n·n^(2^(D+1) − 2). So Φ ≤ n^(r·2^(D+1)). If v leaves, with largest value max_a a(v)²/Σa² = t < 1, Φ is multiplied by 1−t < 1 − L/|P|. If t = 1, the span loses one dimension. Choose the basis so that all but its last vector span the smaller lattice, and let q be the last coordinate of V(v), a whole number, not 0. Then Φ_before = q²·Φ_after: Φ does not grow. So there are at most r + (|P|/L)·r·2^(D+1)·λ·ln 2 ≤ |P|/4 + |P|/4 steps. So each family takes at least half of what is left. ∎

**U*** := U and all sets in Z. They are placed first, at time 0: all with orientation +. u := number of nodes in U*, z* := number of sets in Z. So u ≤ |U| + D·N₀·S.
*From now on "set" means a set in a family, unless we say otherwise.* **n′ := n − u,** the number of nodes in families. (If n′ = 0, then n = u and Theorem 3 is trivial, as no error is above n.)
Kept are now the edges inside sets of families and from them to their parent sets. *Given up are at most u − 1 + z* edges:* sum s_v − e_v − c_v over the sets in families; by (1) this is Σ(c_w − 1) over the sets w with a parent in a family, minus Σ(c_v − 1) over all v in families. What remains is at most Σ(c_w − 1) over w in Z, at most z*. So at least n′ − z* edges are kept, of n−1. (2)

**Words for a family F.** ā = average of a over F. For a ≥ 0: max a² ≤ L·(max a)·ā, so

  **max a ≤ Lā, (average of a²) ≤ Lā².** (3)

*Coordinates ξ:* a basis of the linear functions of V on F in which the average of ξξᵀ is 1. So |ξ_i| ≤ √L, |ξ|² ≤ rL. *An error of e units* is an error of at most e in every coordinate of a sum of ξ's or of ξξᵀ's; for the same sum of a linear a it is at most √r·e·(average of a²)^(1/2), for a ≥ 0 at most √(rL)·e·ā. *E units, for a ≥ 0, is so at most Λā/(K(R+1))*, and at most ΛS/(K(R+1)) if a ≤ S.
Linear in V and ≥ 0 are: s = s⁰+s¹; e; c; f_G(v), the number of child sets in the family G; the *mass* m(v), the number of nodes in all sets of families below v, where what hangs below a set of Z does not count (m = Σ over child sets w in families of s_w + m(w)); and
  b_v := s_v − 1 − e_v, b′_v := Σ(c_w − 1) over the child sets in families. By (1) b_v − b′_v =: z_v is the same sum over the child sets in Z, so z_v ≥ 0, and all z_v together are at most z*. s, e, b, b′ and z are at most S.
*Lane* (F, G): the child sets in G of sets of F. Lane (U*, G): those of sets of U*. If (F, G) is not empty, f_G ≥ 1 somewhere, so by (3) f̄_G ≥ 1/L and

  **|G| ≥ |F|/L.** (4)

F is *inner* if its average mass μ_F is above 0, otherwise *outer*. A parent set of a set in a family is in U* or in an inner family. Inner families have height ≥ 1.

**Order.** For F inner of height h put M_F = M_h, **τ_F = 2M_F·n′/|F|**: the time in which M_F sets of F are expected with each orientation. As |F| ≥ N₀/2, τ_F ≤ n′/Λ. List the inner families by falling τ: F₁, …, F_m; then the outer ones. **Parents come before children:** in a lane (F, G) with G inner, M_G ≤ M_F/Λ, so by (4) τ_G ≤ τ_F·L/Λ < τ_F.

## 5. The plan

We build sets of *moments* {0} = T₀ ⊂ T₁ ⊂ … ⊂ T_m, and *clocks* C₀, …, C_m. C_ℓ gives each moment of T_ℓ a time in [0, n′]. An *interval of level ℓ* goes from one moment of T_ℓ to the next, the last one to n′. The intervals of level ℓ are the *stretches* of F_ℓ. [0, n′] is the only stretch of U*.

**Step ℓ, F = F_ℓ.** All parents of sets of F have been treated. Times are in the clock C_(ℓ−1).

*Drafts.* Every set w of F gets a time and an orientation:
* parent in U*: even over [0, n′], each orientation with chance ½;
* parent v in the group g_j of F_i, with share θ_v (below): in stretch j of F_i with chance θ_v, in stretch j−1 with chance 1−θ_v, even over the stretch, **with the orientation of v**. But in the last stretch of F_i: each orientation with chance ½. Children of *extra* sets (below) all go into the last stretch.

Let Π(t) be the expected sum of (ξ, ξξᵀ) over the sets of F of one orientation with draft before t; it is the same for both, see (8). By the choice lemma we fix the drafts so that the real sums satisfy

  **P₊(t), P₋(t) = Π(t) ± E units;** (5)

and for each lane, each orientation, and separately for child sets with the orientation of their parent and with the other one, the number of edges to parents (weight c) of the sets drafted before t is the expected one ± ρ. (5′)
(Rows: for each orientation the coordinates of ξ and ξξᵀ, divided by L; and the weights c. So b ≤ (r² + r + 2)(2λ+3). The cells are also cut at the moments of T_ℓ, which are fixed before the drafts of F_ℓ. An option is a cell and an orientation, with the even chance of that cell, and the draft is the middle of the cell; so no draft is a moment. *Inside a cell:* for functions that take both signs we use (5) only at moments, which are cell borders. Elsewhere we use it only for a ≥ 0, where the sum lies between its values at the two borders of the cell. A set is spread over a piece of time at least n′/n long, so a cell expects at most about one set, and these values differ by at most about max a ≤ Lā.)

*Moments.* Cut each interval I of level ℓ−1 into max(1, ⌊|I|/τ_F⌋) equal parts. This gives T_ℓ: 0 = t₀ < t₁ < … < t_(J−1), and t_J = n′. **Every interval of level ℓ has a length between τ_F/2 and 2τ_F** ("Lengths", section 6).

*Groups.* g_j = the sets of F drafted in (t_(j−1), t_(j+1)), with orientation + for even j, − for odd j; for g₀ in (t₀, t₁). **All of g_j is placed at t_j.** The *extra* sets, drafted in (t_(J−1), t_J) with the orientation other than that of g_(J−1), are placed at t_(J−1) too. All moments of the parents' families are in T_ℓ. So no set leaves the closed stretch it was drafted in, and it moves by at most one interval.

*Shares.* θ = 1 on g₀ and on extra sets. x₀ = Σ_(g₀)V, x_j = Σ_(g_j)V − x_(j−1). With σ the orientation of g_j and σ′ the other, by induction

  **x_j = P_σ(t_(j+1)) − P_(σ′)(t_j), and 2(x₀ + … + x_(j−1)) = 2P_(σ′)(t_j).** (6)

(x_(j−1) + x_j = Σ_(g_j)V = P_σ(t_(j+1)) − P_σ(t_(j−1)). Second: 2Σ_(q<j)x_q = Σ_(g₀)V + … + Σ_(g_(j−1))V + x_(j−1) = P_(σ′)(t_j) + P_σ(t_(j−1)) + x_(j−1).) So sums over many moments have no larger error than one term.
We need 0 ≤ θ_v ≤ 1 on g_j, j ≥ 1, with **Σθ_v·V(v) = x_j, Σ(1−θ_v)·V(v) = x_(j−1);** section 6.
For the last stretch let x* be half of [Σ_(g_(J−1))θV + the sum of V over the extra sets]. The shares of g_(J−1) use x_(J−1) as in (6); **everywhere below, and in the clock, x* takes the place of x_(J−1) for the last stretch.** All of F is P₊(n′) + P₋(n′), so by (6) x* = Π(n′) − Π(t_(J−1)) ± 2E units; x_(J−1) of (6) is the same up to 2E units. For j < J−1, by (6), x_j = Π(t_(j+1)) − Π(t_j) ± 2E units. (7)

*The child sets.* Let G be a family and A(v) the sum of some product V(w)_i·V(w)_j over the child sets w of v in G: linear in V(v). In stretch j < J−1 of F one orientation expects Σ_(g_j)θA, the other Σ_(g_(j+1))(1−θ)A, and **both are x_j(A). In the last stretch each expects half of all.** So Π for G is the same for both orientations. (8)

**The clock.** For a stretch b of F_i let w_i(b) be the sum over all lanes (F_i, G) of
* the number of *nodes* in the sets of G there: 2x_b(Σ s_w);
* and, if G is inner and not yet treated, the mass below them: 2x_b(Σ m(w)). If G has been treated, that mass is counted in the lanes out of G.

w₀ is the same for the lanes out of U*, with the one stretch [0, n′].
For an interval I of level i ≤ ℓ let C_ℓ(I) = w_i(I) + ΣC_ℓ(I′) over the intervals I′ of level i+1 in I (no sum if i = ℓ). Every node of a family is counted once: at level 0 this is n′. Divide [0, n′] among the intervals of level 1 in proportion to their C_ℓ, each of these among its intervals of level 2, and so on. (All C_ℓ(I) are above 0: proof of (b).)

  **If every lane uses up its amount in each stretch evenly in the clock C_ℓ, the number of nodes before time y is exactly y.** (9)

*Proof.* Going down the levels, suppose that in I, of level i, everything together has density 1. What belongs to levels ≤ i is even over I, with density q say. The rest has total (1−q)|I| = ΣC_ℓ(I′), and each I′ has a length in proportion to C_ℓ(I′). So in every I′ what belongs to levels > i has average density 1−q, and everything together 1. At level ℓ all is even. ∎

**The outer families** are drafted at the end, in the last clock C := C_m, by the same rules, and stay at their drafts. *The same rules* means both (5), with the sums of ξ and ξξᵀ, and (5′): also sets of height 0 differ in size, colours and edges, so counting them is not enough.

## 6. The clock hardly moves, and shares exist

If there are inner families, D ≥ 2. Put **η = Λ²/M₁ = Λ^(−D), ζ = Λ^(−(D+1)/2) ≤ Λ^(−3/2).** By induction on ℓ:

> **(a)** In the clock C_(ℓ−1), at every time, Π for F = F_ℓ grows at the rate (|F|/2n′)·(average of (ξ, ξξᵀ) ± ζ in each coordinate). So for a linear a ≥ 0 at the rate (|F|/2n′)·ā·(1 ± √(rL)·ζ), between half and twice (|F|/2n′)·ā.
> **(b)** From C_(ℓ−1) to C_ℓ every moment of T_ℓ moves by at most Λ·n′/|F_ℓ| = Λτ_(F_ℓ)/(2M_(F_ℓ)).
> **(c)** So in all steps from ℓ on, a moment of T_ℓ moves by at most R·Λ·τ_(F_ℓ)/(2M₁) ≤ ητ_(F_ℓ), as τ falls along the list.

**Lengths.** *In C_(ℓ−1) every interval of level ℓ−1 is at least (1−2η)τ_(F_ℓ) long.* Either it is [0, n′], or it was made at some step i < ℓ, by cutting into parts of length at least τ_(F_i), and has kept its two ends since then; by (c) for i it lost at most 2ητ_(F_i); and τ_(F_i) ≥ τ_(F_ℓ). So after the cuts of step ℓ all lengths are between τ/2 and 2τ. A stretch of F_i has at step i a length between τ_(F_i)/2 and 2τ_(F_i), and later the same up to a factor 1 ± 4η.

**Shares exist.** Let the intervals j−1 and j have lengths l, l′, both between τ/2 and 2τ; b := l′/(l+l′) is between 1/5 and 4/5. Put

  θ_v = b + ξ(v)·Γ⁻¹w, Γ = Σ_(g_j)ξξᵀ, w = x_j(ξ) − b·Σ_(g_j)ξ. So Σθξ = x_j(ξ).

The drafts of g_j are in both intervals, l + l′ ≥ τ. So by (a), (5) Γ is at least M_F/2 times the unit matrix. By (7), (a) the leading terms of w cancel: |w| ≤ K√r(ζM_F + E). So |θ_v − b| ≤ K·r√L·(ζ + E/M_F) ≤ Λ^(1/2)·(Λ^(−3/2) + Λ^(−3)) < 1/5. ∎

**Proof of (a).** Let a be a coordinate of ξ or ξξᵀ on F, and A(v) the sum of a over the child sets of v ∈ F_i in F. As |a| ≤ L, |A| ≤ L·f with f = f_F, and by (3) the average of A² over F_i is at most L³f̄². Take a stretch of F_i, of length l at step i. By (7), and (a) for F_i, each orientation expects there

  x(A) = (|F_i|·l/2n′)·(Ā ± √r·L^(3/2)·f̄·(ζ_i + 8E/M_(F_i))),

ζ_i the error in (a) for F_i; the 2E units were divided by |F_i|·l/2n′ ≥ M_(F_i)/2. It is even over the stretch, whose length in C_(ℓ−1) is l(1 ± 4η), by (c) for the steps before ℓ. Lanes from U* have an exact rate. Add up the lanes into F: Σ|F_i|Ā_i + (sum of a over the child sets of U*) = Σ_F a, and Σ|F_i|f̄_i ≤ |F|. So

  ζ_F ≤ A₀·(max ζ_i + η), A₀ = K√r·L^(3/2) ≤ Λ^(1/2)/2.

**The maximum is over families of parents, and these have larger height.** So this is used at most D−1 times in a row, however long the list: ζ_F ≤ (2A₀)^(D−1)·η ≤ Λ^((D−1)/2 − D) = ζ. The same holds for outer families in the clock C. ∎

**Proof of (b).** From C_(ℓ−1) to C_ℓ one thing changes: the mass below F = F_ℓ. It was even over the stretches of the parents of F; now 2x_j(m) of it belongs to stretch j of F. *Before a moment t_j of T_ℓ* the old amount is exactly 2Π(t_j)(m), as the drafts of F are even over the same stretches; the new one is 2P_(σ′)(t_j)(m), by (6). They differ by at most δ₀ := 2√(rL)·E·μ_F. This does not add up over the moments.
Let I be an interval of level i−1, i ≤ ℓ, and t a moment of T_i in I. H_I := sum of the old C(I′) over the intervals I′ of level i in I (0 for i = ℓ); φ := the fraction of I before t in the old clock. So φH_I of it lies before t. The old mass below F in I is of two kinds: in lanes out of F_k, k ≥ i: part of H_I; in lanes out of F_k, k < i, or out of U*: *even over I*, since stretches of level k < i contain I; let Q_I be its amount in I.
In the new sums the amount of levels ≥ i in I before t is φH_I − (old mass of the first kind before t) + (new mass before t) = φH_I + φQ_I ± 2δ₀. For t = the end of I it is H_I + Q_I ± 2δ₀. So the new fraction is

  φ′ = φ ± 4δ₀/(H_I + Q_I − 2δ₀).

H_I + Q_I is at least the whole old mass below F in I, by (a) at least |F|μ_F|I|/(2n′); as |I| ≥ (1−2η)τ_F in the old clock ("Lengths"), this is at least M_Fμ_F/2, far above δ₀. (So all sums of levels below ℓ are above 0. For a stretch of F itself C_ℓ is 2x_j(m), above 0 by (7) and (a), as M_F is far above √(rL)·E.) So within I the moment moves by at most Kδ₀n′/(|F|μ_F) ≤ K√(rL)·E·n′/|F|, plus at most what the ends of I move. Over ℓ ≤ R levels, by (0), at most Λn′/|F|. ∎

## 7. The count

All times are now in the last clock C. **The model:** in every stretch each lane puts its amounts evenly, the same for both orientations, so 2x_b(…) in all; and child sets of a group in the last stretch are half of each orientation. By (9) the model has y nodes before y; **half of them low:** low are the nodes of colour 0 in + and of colour 1 in −, and both orientations carry the same amounts of s⁰ and s¹.

**Places against the model.** *A set of an inner family G is placed within 4τ_G of its model time,* that is of the draft's fraction of the stretch of its parents, read in C. By (c) the ends of that stretch and all moments of G move by at most ητ_G each from G's step on, and the set is placed at most one interval, 2τ_G, from its draft. For outer G the difference is 0. ∎
By (a), in a piece of time of length Kτ_G the sets of G expected have together at most KM_G·ā of any linear a ≥ 0. ((a) speaks of the clock of G's step; by (c) the piece comes from one at most 2ητ_G longer in that clock, in every lane.) Let **δ := S·Λ^(2D+1).** With (5) and M_G ≤ Λ^(2D), added over all families:

  **at each end, before any y, the planned places have y/2 ± δ nodes.** (10)

(If all families are outer, only the E units count, at most ΛS/K in all.)

**Planned slots.** *For every x in [0, n′] the number of kept edges with planned slot below x is*

  **x − z* − δ ≤ #(slots < x) ≤ x + u + δ.** (11)

*Step 1: the model.* Edges inside sets have the time of the set as slot. Edges of a lane (F, G): in a stretch j before the last, the child sets of g_j have its orientation, those of g_(j+1) theirs, with the same amount x_j(Σc_w) of edges: by the stretch lemma (a) the slots are even over the stretch. In the last stretch all parents stand at t_(J−1), and the child sets of those with orientation +, and of those with −, are each half + and half −: by (b) even. Lanes (U*, G): (b) from time 0. *So in the model the slots of the edges from G to parents are spread like the times of the sets of G, each counted c times.* So with A_G(a, x) for the model amount of a on the sets of G before x:

  #(model slots < x) = Σ_G A_G(e + c, x), and x = Σ_G A_G(s, x) by (9).

As e + c − s = (c − 1) − b, the difference is **Σ_G A_G(c−1, x) − Σ_F A_F(b, x).**
Sort the first sum by the family of the parents. *Parents in U*:* the sum of c−1 over their child sets is at most u: for U at most |U| by condition 3, for a set v in Z at most s_v by (1). *Parents in an outer F:* none. *Parents in F inner:* let B_F(x) be the amount in the lanes out of F. At a moment t_j of F, B_F(t_j) = Σ_(q<j)2x_q(b′) = 2P_(σ′)(t_j)(b′) = 2Π(t_j)(b′) ± 2E units, by (6); it does not add up over q. And A_F(b, t_j) = 2Π(t_j)(b) up to K·M_F·S, since by (c) t_j has hardly moved within the stretches of the parents of F. So B_F − A_F(b) = −2Π(t_j)(z) up to these errors. 2Π(·)(z) grows from 0 to the sum of z over F. Between two moments B_F and A_F(b) grow, each by at most KM_F·S + 2E units. For outer F, B_F = 0 and b = z.
Altogether: the difference lies between −z* and u, up to R·K(Λ^(2D) + Λ/R)·S ≤ δ/2.
*Step 2: planned places.* Edges inside sets: the times move by at most 4τ_G; by (a), (5) this changes the count by at most K(M_G·S + E units). Edges of a lane (F, G): take the child sets of one orientation whose parents have the same orientation, in the order of their drafts. Along this order the time T does not fall. Nor does the time p of the parent: stretch j is served with this orientation by g_j or g_(j+1), whichever has it, and in the last stretch by sets at t_(J−1). So the slot (p+T)/2 does not fall, neither for the planned places nor in the model, where p is the same and T differs by at most 4τ_G. A set whose slot is below x in one and not in the other has a model slot within 2τ_G of x; as p does not fall and T grows, these sets have model times in a piece of time of length at most 8τ_G. By (a), (5′) they have at most K(M_G + ρ) edges. With (5′) once more, the number of slots below x is that of the model up to K(M_G + ρ). Child sets with the other orientation than their parent are all in a last stretch or have their parent in U*; their slot n′ − (T−p)/2 falls with T: the same argument. For outer G only E units and ρ count. Over all families and at most (R+1)² lanes this is at most δ/2. ∎

**Numbers.** Place U* first, then all other nodes in the order of planned time (equal times: by draft), each taking the next free number at its end. Let u₀ + u₁ = u be the numbers of low and high nodes in U*. By (10) a low node with planned time y gets the number y/2 + u₀ ± (δ+1), a high one stands at y/2 + u₁ ± (δ+1) from the top; nodes in U* stand between 0 and u₀ or u₁ from their end, where 0 was planned. (The model grows continuously, so (10) holds for "≤ y" too.) Let the *real slot* of an edge be n−1−length.
* Low and high: real slot = the two distances from the ends added = planned slot + [−2δ−2, u + 2δ+2].
* Both low, or both high: length = planned length + [−2δ−2, u + 2δ+2]; as n−1 = n′ + u − 1, real slot = planned slot + [−2δ−3, u + 2δ+2].

So for 0 ≤ x ≤ n, by (11) (and since beyond n′ all kept edges are counted):
  #(real slots < x) ≤ x + 2δ + 3 + u + δ, #(real slots < x) ≥ x − u − 2δ − 2 − z* − δ.

An edge has length at most t exactly if its real slot is at least n−1−t. By (2) between n−1−(u−1+z*) and n−1 edges are kept; the others count in N(t) or not. So

  N(t) ≤ n−1 − #(real slots < n−1−t) ≤ t + u + z* + 3δ + 2,
  N(t) ≥ n−1−(u−1+z*) − #(real slots < n−1−t) ≥ t − 2u − z* − 3δ − 2.

By the counting lemma **error ≤ 2u + z* + 3δ + 2.** With u ≤ |U| + D·N₀·S, z* ≤ D·N₀, N₀ = 4Λ^(2D+1), δ = SΛ^(2D+1) and (0): error ≤ 2|U| + S·Λ^(2D+2). ∎

**Small cases.** *D = 1 in Theorem 1:* the bound is above n. *D = 1 in Theorem 3:* only outer families and lone stretches. *A star:* U holds the centre, or the centre is a set of its own. *A path:* parts with two edges everywhere; b = b′ is not 0, and the two sums in Step 1 are both large and cancel. *Colours very uneven:* does not matter, both orientations carry the same. *All sets in Z:* n′ = 0. *Both edges of a part at one node of it:* |Q_P| = 1; then c = 2 and the edges go to two different nodes of the parent set.

## 8. The brief's points

| point | answer |
|---|---|
| 1. Cutting, identity (1) | Hold; section 2. Asserted by my program on all its trees |
| 2. Where a node was counted as 1 | In three places: the clock (now nodes, 2x_b(Σs_w)), the mass, and n′. All else counts sets. τ_F and the rates mix both on purpose: \|F\| sets in n′ units of time |
| 3. Telescoping, last stretch, Z, top set | Section 7, Step 1. Z costs z* on one side, U* costs u on the other |
| 4. Where the set size enters | Once, as the factor S: the table in section 4 has no S |
| 5. Uneven colours | V holds s⁰ and s¹; section 7, first lines |
| 6. Unnamed cases | end of section 7 |

**[Referee A](../../tools/meet/referee/small_power_A.md) on [`SMALL_POWER.md`](../../src/blurred/SMALL_POWER.md):** stands, with small repairs. My answers:

| referee A | answer |
|---|---|
| 1. Lane counts must be weighted by the edges per child set | Right, and needed. In (5′) every set counts c times, separately for each lane, orientation and relative orientation; used in section 7, Step 2 |
| 2. Sets of height 0 need the choice lemma with the sums of ξ | Right, and needed. End of section 5: outer families obey (5) and (5′) |
| 3. Wording on \|F_ℓ\|/\|F_q\|; the writer's program cuts a little differently | That inequality is not used here. My program cuts as in Lemma 1, except that the last round takes whole parts, and asserts \|W_C\| ≤ 2k+1 |
| 4. The rate, with D growing, was not checked | Here K is absolute and no "n large" is used in the proof, so the rate follows from Theorem 1 by choosing D |
| The control "all shares ½" does not bite | Nor does mine: section 9 |

## 9. Own check

[`check_small_power_B/sets.py`](check_small_power_B/sets.py), written from this page; nothing is imported from the writer or from A. `sh run.sh`, about 15 s, [output](check_small_power_B/run.out). It cuts the tree by Lemma 1, *finds* the families by the sorting of Lemma 2, runs the plan and the clock, numbers the nodes, and counts the error from the edges. Asserted: every edge in a set or to the parent set; |W_C| ≤ 2k+1; c = 1 or 2; (1); parents before children; the new amount before t_j is 2P_(σ′)(t_j)(m); (9); no set leaves the stretch of its parent; at most u−1+z* edges given up; every number once; error ≤ the bound of section 7 with measured δ and measured slots.

15 trees, all assertions hold:

| tree | n | layers of sets | nodes in U* | error | √n |
|---|---|---|---|---|---|
| star | 5,000 | 2 | 1 | 0 | 71 |
| one path, sets of 1,500 at the top, 3 runs | 300,000 / 600,000 / 1,200,000 | 3 | about 1,650 | 1,724 / 1,980 / 2,473 | 548 to 1,095 |
| one path, four layers | 600,000 | 4 | 1,630 | 3,826 | 775 |
| random trees, 2 trees | 200,000 | 2 | about 2,150 | 613, 637 | 447 |
| random tree | 300,000 | 3 | 2,875 | 1,175 | 548 |
| random trees of large depth, 2 trees | 300,000 | 3 | about 3,700 | 4,149, 4,409 | 548 |
| random tree of large depth, four layers | 400,000 | 4 | 3,712 | 5,883 | 632 |
| path with stars of 0 to 40 leaves, 2 trees | about 362,500 | 3 | about 2,800 | 3,121, 3,259 | 602 |
| many paths of 20 to 400 nodes at one node, 2 trees | about 762,000 | 3 | about 1,590 | 4,100, 4,081 | 873 |

| control | what happens |
|---|---|
| child sets with the *other* orientation than their parent, 3 trees | error 35,410, 82,279 and 165,959 in place of 1,724, 4,149 and 3,121: the count of section 7 fails, as it should |
| all shares ½, 3 trees | no clear effect (3,115, 4,151, 4,070 against 3,121, 4,149, 4,100): at these sizes these runs say nothing about the balance. In [depth_log_B](depth_log_B_31dec.md), section 8, it does bite |

**Limits.** With the sizes used the bound says little: to find families the top set must have thousands of nodes, and the errors, about |U| in size, are mostly *above* √n. So these runs test the bookkeeping, not that the error is small; the [writer's runs](../../src/blurred/small_power.out), with given families and small cuts, reach errors below √n on most trees. The number of layers and the cut sizes are chosen by hand and the last round takes whole parts. M and L were chosen by trial so that shares existed; where the formula for θ left [0, 1], a linear program gave the shares. With four layers V has sums only, no products. The choice lemma is replaced by greedy and even rounding. **Machine-only steps in the proof:** none.

## 10. What is left

* **A power of log n for all trees.** The factor n^(1/D) is the size of a set; the other factor is what D layers cost. With sets of bounded size there would be about log₂ n layers, and the exponent 2^D rules that out. It comes from the products in V. This is the obstacle.
* **Error 0.** Nothing here gives an exact labelling.

## 11. Credit and prior work

Plan: [`SMALL_POWER.md`](../../src/blurred/SMALL_POWER.md) and [`DEPTH_LOG.md`](../../src/blurred/DEPTH_LOG.md). Cutting at a set closed under lowest common ancestors: standard. Choice per item: Beck and Fiala 1981. Leverage and determinants: standard in statistics. Nearest in print, as in [uneven_B](uneven_B_31dec.md), section 10: [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331); [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577). I made no new search; [one is under way](../briefs/2026-12-31_small_power_search.md).

## Words

| word | plain meaning | example |
|---|---|---|
| part, set | a connected piece left by the cuts; the nodes cut out of it, all placed at one time | red nodes in the second figure |
| top set | the first cut | red in the first figure |
| orientation | which colour is low | second figure, right |
| s, e, c | nodes of a set, edges inside it, edges to its parent set | 3, 0; c = 2 for the left part |
| height | number of layers of sets below a set | |
| family | sets of one height among which no quantity sits on a few sets only | |
| V, unit | the list of quantities a set brings along; an error measured in typical sets | |
| mass | number of nodes in all sets below a set | |
| lane | all child sets in one family of the parents in one family | |
| inner, outer | a family with, without something below it | |
| moment, group | a time at which many sets are placed at once, with one orientation | |
| level, stretch | number of a family in the list, coarse ones first; from one of its moments to the next | |
| draft | the time and orientation first given to a set | |
| share θ | the part of a set's child sets that goes into the stretch after it | |
| extra sets | those drafted in the last interval with the orientation that has no group there | |
| clock | the times given to the moments, so that y nodes are planned before time y | [figure](../../figures/depth_log_B.png) |
| model | the plan with everything exactly even | |
| slot | n−1−length; planned: n′ − planned length | |
| kept, given up | an edge that is counted, not counted | |
