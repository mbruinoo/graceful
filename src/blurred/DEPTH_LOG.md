# Every fixed depth: every length is right up to a power of log n (31 Dec 2026)

**Theorem (unrefereed).** For every D there is a constant K_D with the following property. Let a tree on n ≥ 2 nodes have a set U of nodes so that in every component of the tree without U, some neighbour of U is within D−1 steps of all nodes of the component. Then the tree can be numbered 0..n−1, each number once, with

  **the k-th shortest edge of length within K_D·|U| + (log₂ n)^{K_D} + K_D of k, for every k.**

**With U = one node: all trees whose nodes are within D steps of one node, that is, all trees of any fixed diameter, are graceful up to an error of a power of log n.** Nothing is assumed about degrees. By hand.

*Why it matters.* This is the aim of the [brief](../../notes/briefs/2026-12-31_every_depth.md). It contains, with worse powers, the [diameter 6 theorem](../../notes/proofs/uneven_B_31dec.md), and it replaces the n^ε of [`EVERY_DEPTH.md`](EVERY_DEPTH.md): it answers the *families question* of its section 5 by asking for less.

**Remark (deeper trees).** All powers of log n below grow by at most a constant factor in the exponent per layer. So K_D ≤ K^D for an absolute K, and the error is still n^{o(1)} when D grows with n up to c·log log n, for a small c > 0.

![](../../figures/depth_log.png)

*Left: a real run. Two families of parents (orange, blue) feed one family of children (green); every moment of one row is a moment of the next. Right and below: a tree of 38 nodes and its linear diagram, numbered by the program of section 6 ([script](../figs/depth_log.py) re-checks it).*

## 1. The idea

In [`EVERY_DEPTH.md`](EVERY_DEPTH.md) all parents of a family had to lie in *one* family. So throwing a node out of a family took its children out of theirs, and the sorting had to be repaired again and again: that cost n^ε.
[Reader B](../../notes/proofs/uneven_B_31dec.md) (sections 3 and 7) remarked that inside a group it does not matter whose child a kid is, and suggested this may break the circle. It does, in this form: **a child keeps its family, whichever family its parent ends up in.** Then

1. sort from the bottom up; nothing already sorted is ever touched again, and each layer needs only log₂ n + 1 families;
2. the price: one family of children is fed by several families of parents, placed at different moments. Treat the families one after another, coarse ones first, each keeping all moments of the earlier ones. After each, set the clock again so that the planned number of nodes before time y is exactly y;
3. show that the clock moves so little that nothing decided before is spoiled.

## 2. Families

Tools, words and the counting lemma: [`EVERY_DEPTH.md`](EVERY_DEPTH.md), section 2 (low, high, time, tag, slot, shared and lone stretch). K is a constant depending on D only and may change; n is large.
In each component take the node next to U of the theorem as its root. The *height* of a node outside U is the number of layers below it, 0..D−1.

**Lemma 1.** The nodes outside U can be sorted into R ≤ D(log₂ n + 1) families and a rest Z, |Z| ≤ D·N₀, so that: all nodes of a family have the same height; every family has at least N₀/2 nodes; and every family is regular with L. Here, for v in a family F of height h,

  **V(v) = (1; for every family G of smaller height, the sums over the children c of v in G of all products V(c)_i V(c)_j),**

*regular with L* means max_F a(V)² ≤ L·(average over F of a(V)²) for every linear a, and the length r of all V, and L, are at most (log₂ n)^K. N₀ is any number ≥ (log₂ n)^K.

*Proof.* Heights 0, 1, 2, … in turn. At height h all children are already sorted (or in Z; those are not counted in V). So V is defined on all nodes of height h **and never changes again.** Its length is r_h ≤ 1 + R·r_{h−1}², a power of log n; its entries are whole numbers ≤ n^{2^{h+1}}.
Let P be the nodes of height h not yet in a family. If |P| < N₀, put P into Z; next height. Otherwise throw out of P, one at a time, nodes whose leverage max_a a(V(v))²/Σa² (sum over those still there) is above L/|P|; those left are a family; go on with those thrown out.
*At most |P|/2 are thrown out:* use the determinant of ΣVVᵀ in a basis of the lattice of whole vectors in the span of the V's. It is a whole number ≥ 1, at the start at most n^{Kr} (Cauchy–Binet: it is at most a determinant of ΣVVᵀ taken on some of the original coordinates). A step multiplies it by less than 1 − L/|P|, or lowers the rank, and then it does not grow ([reader B](../../notes/proofs/uneven_B_31dec.md), Lemma 1, the same argument in any dimension). So there are at most r + K·r·log n·|P|/L steps, below |P|/2 if L = K′·r·log n and N₀ ≥ 4r.
So a height has at most log₂ n + 1 families. *Regular:* a(V(v))² ≤ (L/|P|)Σ_F a² ≤ L·average, as |F| ≤ |P|. ∎

Consequences, for a with a(V) ≥ 0 on F, average ā: **max a ≤ Lā, and (average of a²) ≤ Lā².** (1)
Z is added to U from now on. A child in family G of a node in family F is said to be in the *lane* (F, G); a child in G of a node of U is in the lane (U, G). Edges from Z upward are given up, at most |Z|. The roots of the components are in lanes (U, G). f_G(v) = number of children of v in G. If lane (F, G) is not empty, f_G ≥ 1 somewhere, so by (1)

  **average of f_G over F ≥ 1/L, and |G| ≥ |F|/L.** (2)

## 3. Constants, and the order of the families

n′ = number of nodes in families. Mass of v = number of nodes below v in families, without v; linear in V(v); μ_F its average over F. So |F|·μ_F ≤ n′.
ρ: the error of the choice lemma ([even_branches_B](../../notes/proofs/even_branches_B_31dec.md), section 3: 2B, with B the total weight of the rows an item meets, times log for prefixes): here a power of log n, as an item meets at most K r² log n rows.
In F use coordinates u for V with average of uuᵀ equal to 1; |u|² ≤ rL. "An error of E units" is an error of at most E in each coordinate of a sum of u's or uuᵀ's; for a ≥ 0 linear it is an error of at most r E L·ā in a. E := K r L ρ.

**Λ := (log₂ n)^κ, κ = κ(D) so large that every product below of boundedly many of R, r, L, ρ, E and constants is ≤ Λ.** A family of height h ≥ 1 gets
  M_F := Λ^{2D+3+2h},  **τ_F := 2M_F·n′/|F|** (the time in which M_F of its nodes are expected at each end), N₀ := Λ^{4D+6}, so τ_F ≤ n′/Λ.

*List the families of height ≥ 1 in the order of falling τ:* F₁, F₂, …, F_m; then the family (or families) of height 0. By (2), for a lane (F, G) with G of height ≥ 1: τ_G ≤ 2M_F Λ^{−2} n′ L/|F| < τ_F. **So parents come before children.** And for ℓ < q: |F_ℓ|/|F_q| ≤ M_{F_ℓ}/M_{F_q} ≤ Λ^{2D}. (3)

## 4. The plan

For ℓ = 0, 1, …, m we build a set T_ℓ of moments, T₀ = {0} ⊂ T₁ ⊂ T₂ ⊂ …, and a *clock* C_ℓ that gives every moment in T_ℓ a time in [0, n′]. "Interval of level ℓ" = from one moment of T_ℓ to the next; the last ends at n′. An interval of level ℓ is called a *stretch* of F_ℓ.

**Step ℓ, F = F_ℓ.** All parents of nodes of F are in U or have been treated. Each node c of F has a random *draft*, a time and an end:
* lane (U, F): even over [0, n′], each end with chance ½;
* lane (F_i, F), parent v in the group g_j of F_i, share θ_v (below): in stretch j of F_i with chance θ_v, in stretch j−1 with chance 1−θ_v, even over the stretch in the clock C_{ℓ−1}, at the end opposite to v. In the last stretch: each end with chance ½.

By the choice lemma every node gets one draft so that for each end the prefix sums of u and uuᵀ over F, and the prefix counts of every lane, separately for children at their parent's end and at the other, are within E units (within ρ) of the expected ones. The expected ones at both ends are the same, Π(t) (shown in (5)):

  P_low(t) = Π(t) ± E, P_high(t) = Π(t) ± E. (4)

*Moments.* Cut each interval I of level ℓ−1 into max(1, ⌊|I|/τ_F⌋) equal parts, in the clock C_{ℓ−1}. This is T_ℓ = {t₀ = 0 < t₁ < … < t_{J−1}}, t_J = n′. By (7) below old intervals are at least τ_F/2 long, so all new ones have lengths between τ_F/2 and 2τ_F.
*Groups.* g_j = the nodes of F drafted in (t_{j−1}, t_{j+1}), at the low end for even j, at the high end for odd j; g₀ only from (t₀, t₁). All are placed at t_j. The nodes of the other end drafted in (t_{J−1}, t_J), the *extra* ones, are placed at t_{J−1} too, with all children in the last stretch. As T_ℓ contains all moments of the parents' family, *no node leaves the closed stretch it was drafted in.*
*Shares.* θ = 1 on g₀; then Σ_{g_j}(1−θ_v)V(v) = x_{j−1}, x_j := Σ_{g_j}θ_v V(v). In sums this forces, with s the end of g_j and s′ the other,

  x_j = P_s(t_{j+1}) − P_{s′}(t_j) = Π(t_{j+1}) − Π(t_j) ± 2E. (5)

So in stretch j < J−1 both ends expect the same children: the high end those of the front share of one group, the low end those of the back share of the other, and each quantity linear in V is x_j at both. In the last stretch both ends expect half. That is why the expected values in (4) agree at the two ends.

**The clock.** *Amounts:* for a lane (F_i, G), stretch b of F_i holds 2x_b(f_G) nodes of G themselves (in its last stretch: all children of the extra nodes and the front share of g_{J−1}); and, *if G is not yet treated*, also the mass below them, 2x_b(Σ of the masses of the children in G). If G has been treated, that mass is counted at the lanes out of G instead. Lanes (U, G): the same with the one stretch [0, n′].
C_ℓ(I), for I an interval of level i ≤ ℓ := all amounts of lanes out of F_i in I, plus the sum of C_ℓ(I′) over the intervals I′ of level i+1 in I. At level 0 this is n′.
*Times:* [0, n′] is divided among the intervals of level 1 in proportion to C_ℓ; each of these among its intervals of level 2 in the same way; and so on.
**So in the clock C_ℓ every lane uses its amount in each stretch at a constant rate, and the total amount before time y is exactly y, for all y.** (6)
(Each interval of level i is used up evenly by what belongs to level i and by what belongs to levels > i.)
At the end the nodes of height 0 are drafted in the last clock C := C_m and stay at their drafts.

## 5. The proof that it works

**(7) Rates and clocks.** *Put ζ := Λ^{−2}. (a) In the clock C_{ℓ−1}, F = F_ℓ is supplied at each end, at every time, with u and uuᵀ at the rate (|F|/2n′)·(average ± ζ in each coordinate). The same holds for F_ℓ of height 0 at the end. (b) Passing from C_{ℓ−1} to C_ℓ, moments in T_ℓ move by at most Λ·n′/|F_ℓ|. (c) So from step ℓ on, a stretch of F_i, i ≤ ℓ, changes its length by a factor within 1 ± Λ^{−2D−3} in all, and a moment in T_ℓ moves by at most Λ^{2D+2}n′/|F_ℓ| in all.*

*Proof, by induction on ℓ.*
*(a)* Let a be a coordinate of u or uuᵀ on F; A_i(v) = sum of a over the children of v ∈ F_i in F. It is linear in V(v). For a lane out of F_i, by (5) and (a) for F_i, a stretch of length λ in C_{i−1} holds at each end x_b(A_i) = (|F_i|λ/2n′)·(average of A_i ± error); as |a| ≤ rL, |A_i| ≤ rL·f_F, and by (1) the error is at most Λ^{1/2}·f̄·(ζ_i + E/M_{F_i}), with f̄ the average of f_F over F_i, ζ_i the error for F_i, and λ ≥ τ_{F_i}/2. The last stretch likewise: all minus the others. By (c) the length changes by a factor 1 ± Λ^{−2D−3} until C_{ℓ−1}. Lanes from U: rate exact.
Add the lanes: Σ|F_i|·(average of A_i) + (sum of a over children of U) = Σ_F a, and Σ|F_i|f̄ ≤ |F|. So the rate is (|F|/2n′)(average ± ζ_F), with ζ_F ≤ Λ(max ζ_i + Λ^{−2D−3}). **The maximum is over parents, which have larger height;** so this is applied at most D−1 times: ζ_F ≤ (2Λ)^{D−1}Λ^{−2D−2} ≤ Λ^{−2}.
*(b)* From C_{ℓ−1} to C_ℓ only one thing changes: the mass below F, so far spread evenly over the stretches of the parents, is now put into the stretches of F: 2x_j(mass) into stretch j. At a moment t_j the old amount before it was exactly 2Π(t_j)(mass); the new one is Σ_{q<j}2x_q(mass) = P_low(t_j) + P_high(t_j) ± 2E units (*this does not add up over q:* by definition x_q + x_{q−1} is the sum over g_q). So the two differ by at most δ₀ := KrEL·μ_F.
Now go down the levels. Let I be an interval of level i−1, i ≤ ℓ, t in I a moment of level i, φ the fraction of I before t in the old clock, S the sum of the old C(I′) over the I′ of level i in I. The old mass below F is of two kinds: in lanes of level ≥ i it is part of S; in lanes of level < i it is even over I, amount Q in I. So in the new clock the amounts of level ≥ i in I before t are φ(S+Q) ± 2δ₀, in all of I they are S + Q ± 2δ₀. The new fraction is φ ± 4δ₀/(S+Q−2δ₀). And S + Q is at least the mass below F in I, which by (a) is at least |F|μ_F|I|/(2n′). So t moves, within I, by at most Kδ₀n′/(|F|μ_F) ≤ K r E L n′/|F|; plus at most what the ends of I move. Over ℓ ≤ R levels: at most Λn′/|F|.
(If μ_F = 0 nothing moves.)
*(c)* By (b) and (3) later steps q move a moment of T_ℓ by at most Σ_q Λn′/|F_q| ≤ RΛ·Λ^{2D}n′/|F_ℓ| ≤ Λ^{2D+2}n′/|F_ℓ|. For a stretch of F_i and steps q ≥ i: Λn′/|F_q| = Λτ_{F_q}/(2M_{F_q}) ≤ Λ^{1−2D−5}τ_{F_i}, R times. ∎

*Shares between 0 and 1 exist.* Let λ, λ′ be the lengths of the intervals j−1 and j, both between τ/2 and 2τ, b = λ′/(λ+λ′) ∈ [1/5, 4/5]. Put θ_v = b + u_v·Γ⁻¹w, Γ = Σ_{g_j}uuᵀ, w = x_j(u) − b·Σ_{g_j}u. By (a) and (4), Γ ≥ (M_F/2)·1, and |w| ≤ K√r(ζM_F + E). So |θ_v − b| ≤ √(rL)·K√r·(ζ + E/M_F) ≤ Λ^{−1/2} < 1/5. ∎

**The count.** All times are now in the last clock C.
*Nodes.* Let F have height ≥ 1. Its nodes are drafted at most two intervals from their moment, and since then the clock moved by at most Λ^{2D+2}n′/|F|. By (a), (4) and (6): *at each end, the number of nodes of F, and of each lane into F, before y is the planned amount, even in each stretch of the parents, up to Λ^{4D+4}.* For height 0: up to ρ. So by (6), before planned time y there are y/2 ± Λ^{4D+5} nodes at each end. Place U first, all low, then all others in the order of planned time. All numbers and times are then the planned ones up to K(|U| + Λ^{4D+5}).
*Edges of a lane (F, G).* In a stretch b of F from t_b to t_{b+1}, not the last, the children of g_b are at one end and those of g_{b+1} at the other, the same amount x_b(f_G) of each. *If they were even over the stretch:* slots (t_b + T)/2 and (t_{b+1} + T)/2, together even over the stretch, as the tags are. In the last stretch, and in lanes (U, G): lone stretches, the same law again. *Really,* prefix counts of the children of each kind are off by at most Λ^{4D+4}, by the line above; within each kind the slot does not fall (or does not rise) with T, also from stretch to stretch; and the slots of the even model have the density of the even tags. So prefix counts of slots and of tags are off by at most KΛ^{4D+4}.
*Sum* over at most (R+1)² lanes: planned slots and planned tags below any x differ by at most Λ^{4D+6}. Real against planned: at most K(|U| + Λ^{4D+6}), as planned tags before y are y up to Λ^{4D+6}. Given up: the edges inside U, for each component all edges to U but one, and the edges from Z upward: at most |U| in all. By the counting lemma

  **error ≤ K(|U| + Λ^{4D+6}), |U| counted with Z, |Z| ≤ D·Λ^{4D+6}.** ∎

*The remark on D.* r_h ≤ 1 + R r_{h−1}² doubles the exponent per layer and adds a constant; L, ρ, E are fixed powers of r and log n; so κ ≤ K^D, and the exponent κ(4D+7) ≤ K^D too.

## 6. The plan run on real trees

[`merged.py`](merged.py), `sh merged.sh` (two minutes), [output](merged.out). It does what section 4 says: several parent families per child family, nested moments, the clock set again after each family, both ends equal. Shares by a linear program; rounding by greedy choice and exchanges; the families are given with the tree. It asserts that every number occurs once and counts the error from the edges. It does not test Lemma 1. "Control": all shares ½.

| tree | nodes per group and end | n | error | control | √n |
|---|---|---|---|---|---|
| three parent families, one family of children | 40 | 1,195,507 | **233** | 284 | 1093 |
| two parent families, two child families, each fed by both | 20 | 323,285 | **118** | 115 | 569 |
| the same with one more layer | 20 | 609,873 | **119** | 122 | 781 |
| very uneven parents (20 to 1,500 children) | 20 | 507,528 | **91** | 2038 | 712 |
| the same | 20 | 559,532 | **283** | 3925 | 748 |
| the same | 20 | 2,139,759 | **184** | 1722 | 1463 |

12 runs, all pass; error 91 to 283. **The clock never moved a moment by more than 7.3 nodes of the family being placed** (proved: Λ).
* With mildly uneven parents the control is as good, sometimes better: the error is then about the size of the groups. With very uneven parents the balancing gains a factor of 9 to 22.
* **A shortcut that fails:** balancing only the number of descendants in each family, and not separately for each route down (grandchildren through k, through m, …). Then the low and the high end drift apart steadily, and at some moment there are no shares, with groups of 25 as with 60. V in section 2 has every route separately; with that, the same trees pass.

## 7. What next

* **All trees.** What is left is depth. The [6/13](../../notes/proofs/exponent_down_B_31dec.md) for all trees comes from cutting; cutting into pieces of depth D costs up to n/D nodes of U, too many here. Needed: layers that are paths, walked and not placed at one moment ([`EVERY_DEPTH.md`](EVERY_DEPTH.md), section 7). By heavy paths log₂ n + 1 such layers suffice, but the loss per layer must then be a constant factor and not a power.
* **The loss per layer** comes from V holding products V⊗V, needed so that the *children* of a group again differ enough. If balance per lane could be had without squares, r would stay near R^D, and more depth would be allowed.

## 8. Credit and prior work

Groups, shares, families: [`UNEVEN.md`](UNEVEN.md). Families through all time and one determinant: the helm's sketch in the brief. That a group's children may be treated as one collection, and that this may break the circle: [reader B](../../notes/proofs/uneven_B_31dec.md). New here: children keep their family; several parent families; the clock. Methods: choice per item, Beck and Fiala 1981. Nearest results in print: as in [`UNEVEN.md`](UNEVEN.md), section 8; no new search.

## 9. Where to attack

1. (7)(b): the clock. That "level ≥ i" is the right bookkeeping, and that S + Q contains all mass below F in I.
2. (7)(a): that errors multiply per *height* and not per step of the list; and that lengths from the time of F_i's step can be used later.
3. (3): intervals of an earlier family are never shorter than τ_F/2.
4. The last stretch of each family, and lanes whose parents' last stretch contains many stretches of F.
5. Order of the constants: ρ and E depend on r, R, L only and not on M.

## Words

| word | plain meaning | example (figure) |
|---|---|---|
| height | number of layers below a node | green: 1, blue and orange: 2 |
| family | nodes of one height among which no quantity sits on a few nodes only | orange |
| lane | all children in one family of parents in one family | green children of blue parents |
| V | the list of quantities a node brings along, for every route down | |
| leverage | the largest part of a total of squares that one node can hold | |
| moment, group | a time at which many nodes are placed at once at one end | one upright mark |
| stretch | from one moment of a family to its next | |
| draft | the time and end first given to a node | |
| share θ | the part of a node's children that goes into the stretch after it | |
| clock | the times given to the moments, so that y nodes are planned before time y | |
| level | the number of a family in the list, coarse ones first | orange 1, blue 2, green 3 |
| mass | number of nodes below a node | |
| unit | an error measured in typical nodes of a family | |
| given up | an edge not counted; costs 1 | |
