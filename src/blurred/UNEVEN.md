# Three layers with any loads: an error of a power of log n (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_uneven_layers.md); continues [`LAYERS.md`](LAYERS.md), whose section 5 named the obstacle.

**Theorem (unrefereed).** There is a constant K with the following property. Let a tree on n ≥ 2 nodes have a set U of nodes so that in every component of the tree without U, some neighbour of U is within 2 steps of all nodes of the component. Then the tree can be numbered 0..n−1, each number once, with

  **the k-th shortest edge of length within K·(|U| + (log₂ n)⁷) of k, for every k.**

**With U = one node: every tree of diameter at most 6 has error at most K(log₂ n)⁷.** A root, its children (*hubs*), their children (*kids*), and leaves; nothing is assumed about how many children anybody has, no factor 2, no even classes. By hand; the only fact used without proof is the one in the filling lemma's source (a strictly concave function has one maximum).

*Why it matters.* Diameter 6 is the first diameter for which it is open whether all trees are graceful (up to 5: Hrnčiar and Haviar 2001). The bounds we had for these trees grow like a power of n: [n^(6/13)](../../notes/proofs/exponent_down_B_31dec.md), or [√(non-leaves)](EXACT_SPLIT.md). It also answers the brief: two independent loads at once *can* be paired, once whole groups of hubs are paired and not single hubs.

![](../../figures/uneven.png)

*Top left: the one new step. Top right and below: a real tree numbered by the program of section 6 ([script](../figs/uneven.py) re-checks it).*

## 1. The idea

In [`LAYERS.md`](LAYERS.md) a low hub at time s and a high hub at time t share the stretch between them. With unequal hubs this fails: their children, and the leaves of those children, use the two ends unequally.
**Replace each hub by a group of M hubs, M a power of log n, all placed at one moment.** Low group, high group, low group, … Every hub i divides its children between the stretch after it (share θ_i) and the stretch before it (share 1−θ_i). There are about 2 log₂ n quantities to balance in a stretch (for each size class of kids: how many kids, how many leaves on them), and M free shares. If M is larger, and the hubs of a group differ enough, the shares can be chosen so that **every quantity is exactly equal at the two ends in every stretch.** That is a small linear system.
Placing M hubs at one moment costs M in the error. Nothing else is lost.
"Differ enough" is what can fail: a quantity may live on a few hubs only. Lemma 1 sorts the hubs into at most log₂ n + 1 *families* in which this does not happen; each family runs at its own constant speed over the whole time.

**The helm's sketch.** Its first idea, many overlapping hubs in place of pairs, is kept. Two points do not work as written, and are not needed now.
* *Steps 1 and 4:* smooth windows make a sum over evenly placed hubs very even when all terms are equal. The numbers of children m_i are not, and Σ m_i φ(…) has no signs, so vanishing moments do not help it. An order evens it out only up to one hub's worth, m_i kids, which may be n^(1/3).
* *Step 2:* the pigeonhole gives signs −1, 0, 1 and no lower bound on how many are not 0; a hub with sign 0 has no end.

Exact shares inside a group do the work of both. Smooth windows, vanishing moments, and so the literature on them (Prouhet–Tarry–Escott) are not used.

## 2. Tools

K is a constant that may change; log = log₂. *Low* nodes take 0, 1, 2, …, *high* nodes n−1, n−2, …. *Time* = numbers given out. Every node but one has an edge up to its parent; its *tag* is the time the child is placed, its *slot* is n−1−length.

* **Counting** ([below_half_B](../../notes/proofs/below_half_B_31dec.md), Lemma 1, with nothing in its set G). Error ≤ 1 + max_x |#slots < x − #tags < x|. It does not matter whether the parent or the child is placed first. An edge may be given up at cost 1.
* **Filling, order, signs** (there, Lemmas 2–4). Order: vectors with entries ≤ 1 and sum 0 can be ordered with partial sums ≤ D, the dimension. Signs: partial sums ≤ 2D.
* **Choice per item** ([even_branches_B](../../notes/proofs/even_branches_B_31dec.md), section 3; Beck and Fiala's method). Items with options of given chances; a fixed number of families of prefix counts (weights ≤ 1) along lines of at most 2n+2 cells. One option per item can be chosen so that every prefix count is within ρ = K(log n)² of its expected value.
* **Shared stretch, lone stretch** ([EXACT_SPLIT](EXACT_SPLIT.md), section 2). A low node at p and a high one at q (either order) each spread the same amount evenly over the times between, at the end opposite to their own: slots and tags have the same law, and both ends are used equally. A node at p that spreads evenly over [p, end], half to each end: the same.

**Size classes.** Class 0: kids without leaves. Class k ≥ 1: kids with 2^(k−1) ≤ leaves < 2^k. Hub i has the vector v_i = (1; f_k; l_k): 1, the number of its kids in class k, the number of leaves on these. d ≤ 2 log n + 5 whole entries, each < n. The *mass* 1 + Σf + Σl is a linear function of it.

## 3. Families and groups

**Lemma 1 (families).** Put L = 12 d² ln n. From any N ≥ 4d hubs one can take away at most N/2 so that for the set S left and **every** linear function a: max_S a² ≤ L · (average over S of a²).
*Proof.* While some hub i of the present S and some a have a(v_i)² > θ·Σ_S a(v)², θ = L/N, take i away. Let r be the rank of S; take r entries that separate the span of S. The Gram matrix Σ vvᵀ of these entries has a whole-number determinant between 1 and (Nn²)^r ≤ n^(3r). Let h = max_a a(v_i)²/Σ_S a(v)² ≤ 1. Taking i away multiplies the determinant by 1−h; so h = 1 means that the rank drops, and otherwise the determinant shrinks by a factor below 1−θ. So at most 3r ln n/θ + 1 steps at rank r, at most 3d² ln n/θ + d = N/4 + d ≤ N/2 in all. At the end max_S a² ≤ (L/N)Σ_S a² ≤ L·average. ∎

Repeat with the hubs taken away, until fewer than 16M are left. **R ≤ log n + 1 families**, each of m ≥ 8M hubs; the rest goes to a set W.

*Consequence* for an entry a ≥ 0 (or the mass), average ā over the family: max a² ≤ L·max a·ā, so **max a ≤ Lā** and average of a² ≤ Lā². (1)

**Order.** In one family change coordinates linearly on the span: u_i with average of uuᵀ the identity. Then |u_i|² ≤ L, and for an entry a = y·u, |y|² = average of a² ≤ Lā². Put D = d + d² and

  **M = ⌈K D L d⌉ ≤ K(log n)⁶.**

Order the hubs by the order lemma for (u − ū)/(2√L) and (uuᵀ − 1)/L. Call the first M the group G₀. Cut what follows into Q ≥ 1 *chunks* of 4M; the last < 4M hubs go to W. Give signs along the chunks by the sign lemma for (u/√L, uuᵀ/L); each chunk is split by sign into two groups. So the groups are G₀, G₁, …, G_B with B = 2Q, and we let the ends alternate: G₀ low, G₁ high, G₂ low, ….
Write tot_b for the sum of u over G_b. The two lemmas give, in each coordinate,

  tot₀ = Mū ± K D√L; chunk sums 4Mū ± K D√L; |Σ_{j≤q}(tot_{2j} − tot_{2j−1})| ≤ K D√L for every q; and Σ_{G_b} uuᵀ ≥ M·1 for b ≥ 1 (2)

(half a chunk: 2M·1 up to K D L in each of the ≤ d² entries, so up to K D L d as an operator).

**Lemma 2 (shares).** There are shares 0 ≤ θ_i ≤ 1, θ_i = 1 on G₀, so that x_b := Σ_{G_b} θ_i v_i satisfies **Σ_{G_b} (1−θ_i) v_i = x_{b−1}** for b = 1..B. For every entry a (and the mass), x_b(a) = Mā(1 ± 1/8).
*Proof.* In u-coordinates the x_b are forced: x₀ = tot₀, x_b = tot_b − x_{b−1}. So x_{2q} = tot₀ + Σ_{j≤q}(tot_{2j} − tot_{2j−1}), and by (2) all x_b = Mū ± K D√L. It remains to find θ_i = ½ + η_i with Σ_{G_b} η_i u_i = x_b − ½tot_b =: r, where |r| ≤ K D√L·√d. Take η_i = u_i·Γ⁻¹r with Γ = Σ_{G_b} uuᵀ. Then |η_i| ≤ √L·|r|/M ≤ K D L√d/M ≤ ¼.
For a = y·u: |x_b(a) − Mā| ≤ |y|·K D√L·√d ≤ K D L√d·ā ≤ Mā/8. ∎

**So in the stretch between G_b and G_{b+1} the kids that G_b sends forward and those that G_{b+1} sends back agree in every entry: as many of each class, with as many leaves.**

If a class occurs in the family, then max f_k ≥ 1, so by (1) x_b(f_k) ≥ M/(2L), and x_b(l_k) ≥ 2^(k−1)·M/(2L). With M large this is far more than ρ kids, or ρ·2^k leaves:

  x_b(f_k) ≥ Kρ, x_b(l_k) ≥ Kρ·2^k. (3)

## 4. The plan

U is placed first, all low; then W, all low. Let n′ be the number of the other nodes. They get times in [0, n′]; the shift |U|+|W| is added at the end. A family with mass n_ℓ (its kept hubs, kids and leaves) runs at the constant rate n_ℓ/n′; the kids and leaves below W form one more "family", see the end of this section. The rates add up to 1.

**Hubs.** Put τ₀ = 0; stretch b < B has length 2·mass(x_b), the last one, after G_B, mass(x_B), all times n′/n_ℓ. All hubs of G_b are placed at the beginning τ_b of stretch b. The end is τ_{B+1} = n′. Since 2Σ_{j≤b} x_j = Σ_{j≤b} tot_j + x_b, the order gives: *the number of hubs placed before y is proportional to y, up to KM; half of them low, up to KM.* (4)

**Kids: first draft.** Each kid of class k of a hub in G_b gets a time t: with chance θ_i evenly in stretch b, with chance 1−θ_i evenly in stretch b−1; at the end opposite to its hub. (Stretch B: either end, chance ½ each.) So in stretch b < B both ends expect x_b(f_k) kids with x_b(l_k) leaves, evenly in time.
Choose by the lemma, for each family and class, with the prefix counts in time of: low kids, high kids, leaves of low kids over 2^k, leaves of high kids over 2^k (cells: unit cells, cut at the τ_b as well). All these are within ρ of the plan. Kids of class 0 are done.

**Kids: second draft.** Now k ≥ 1. Order the low kids by t and lay their leaves in a line; so each low kid has an interval of the line [0, all leaves of low kids]. The same for the high kids. Let Λ_b be the planned number of leaves of low kids before τ_b; it is the same for the high ones. A kid whose interval has Λ_b inside is a *border kid* and is placed **exactly at τ_b**. By (3) an interval contains at most one Λ_b, and both lines reach beyond Λ_B. All other kids go into the stretch to which their interval belongs. Leaves in [Λ_b, Λ_{b+1}] are placed in stretch b.
So in stretch b < B **the leaf lines of the two ends are of equal length λ_b = x_b(l_k), exactly**, and every kid owning a piece of them is in the closed stretch.

*Matching.* The kids inside stretch b, both ends together, in the order of the starting points of their intervals, are steps' borders 1..S−1; border kids sit at 0 and S. Match the u-th leaf of the low line with the (u + 2^k)-th of the high line, going round at the end. Every match joins two different kids at different places: the only danger is two border kids at 0, or two at S, and the shift by 2^k separates them, since each has fewer than 2^k leaves and λ_b ≥ 3·2^k. Each match is a shared stretch.
In stretch B the two lines differ by at most 2ρ·2^k; the excess, taken from the end of the longer line, gets lone stretches, the rest is matched as before.
*Filling.* The filling lemma with these boxes and g = 1 gives lengths z₁..z_S; scale them to the stretch. So a kid gets its final time T, and the leaves of this class, together with one kid per step, run at constant rate.

**Kids stay where the draft put them, up to Kρ.** Let the r-th kid start at u_r. The boxes wholly before it hold 2(u_r − Λ_b) leaves up to K·2^k, so z₁+…+z_r = r + 2(u_r − Λ_b) ± K·2^k. By the prefix counts both lines have, up to u, (u − Λ_b)·x_b(f_k)/x_b(l_k) kids up to Kρ (as x_b(l_k)/x_b(f_k) ≥ 2^(k−1)). So r is twice that up to Kρ, all three quantities r, u_r, T_r are proportional up to Kρ kids, and

  at each end, the number of kids of the class with T < y is the planned number, up to Kρ, for every y. (5)

(Stretch B: the same without the factor 2, and with Kρ·2^k in place of K·2^k.)

**W.** Its hubs have planned time 0. All kids of W together: each class gets times evenly in [0, n′], each end with chance ½; then as in stretch B, with no border kids. For a class with few kids all of this is still true up to Kρ.

**Leaves.** Each leaf of a kid takes one of the kid's boxes with the chance given by its weight, an even time in it, and the end the box says. Choose by the lemma, all leaves together: prefix counts of leaves by time, of low leaves by time, of leaf edges by planned slot, all within ρ.

## 5. The count

**Real against planned time.** Let δ = K(RM + |W| + Rdρ) ≤ **K(log n)⁷**. At the end of a stretch each class has used what was planned, up to Kρ kids and no error in leaves (before the choice), and inside a stretch it runs at constant rate; with (4), (5) the number of nodes with planned time < y is y ± δ. Low and high: leaves equally by the two kinds of stretches, kids by (5), hubs by (4): each y/2 ± δ. Now go through all nodes in the order of planned time, each takes the next free number at its end. So, up to δ and the shift |U| + |W|, a low node planned at y has number y/2, a high one n − y/2, and the real time is y. (6)

**Slots against tags, as planned,** for x in [0, n′]:
* *Leaf edges:* same law, by the two stretches with the true planned times T of the kids. Up to ρ after the choice.
* *Kid edges, stretches b < B.* A kid at time T with its hub at τ has slot (τ+T)/2. If it were at its first draft: forward ones have slots from τ_b to the middle of stretch b, backward ones from there to τ_{b+1}; both are x_b(f_k) in number and even, so together they have the law of the tags, which are 2x_b(f_k), even. This is what is expected; and it is exact.
 The kids of one end and one class, in order: their T do not decrease, nor do their hubs' times (this end is served by G_b, G_{b+2}, … or by G_{b+1}, G_{b+3}, …, in this order). So neither do their slots. By (5), T of the r-th kid lies between the drafts of the kids r ± Kρ of an ideal even row, so the same holds for the slots, and *each prefix count of slots changes by at most Kρ*. Tags: (5).
* *Kid edges in stretch B and below W.* Hub at τ (0 for W), kids even on [τ, n′], half at each end: a lone stretch. Up to Kρ by (5), used for each end by itself (for a kid at its hub's own end the slots fall with T; the argument is the same). A kid drafted in stretch B and placed before τ_B: at most Kρ, given up.
* *Edges from hubs to U.* The parent's number is < |U|; planned 0. Hubs of a family: by (4) even in time, half at each end: a lone stretch from 0, up to KM.
* *Given up:* edges inside U; edges of W to U; edges between U and a component other than the one from its hub. Together at most 2|U| + |W|, as the tree has no circle.

Sum over at most R+1 families and d classes: planned slots and planned tags below any x differ by at most δ + 2|U|. By (6) real slots and real tags differ from the planned ones by at most K(δ + |U|) each. The planned tags below x are x ± δ, so moving them, or the slots, by that much changes the counts by at most K(δ + |U|). By the counting lemma the error is at most K(|U| + (log n)⁷). ∎

(If n is so small that a family does not exist, all hubs are in W and the proof is the same. The exponent 7 is R·M; nobody has tried to lower it.)

## 6. The plan run on real trees

[`uneven.py`](uneven.py) builds the numbering, `sh uneven.sh`, under a minute, [output](uneven.out). It has one family, small groups chosen by hand, the best shares from a linear program, a greedy order, greedy signs, quantiles in place of the choice lemma. So it tests the plan and not the constant or Lemma 1. It asserts: the shares, equal leaf lines, the filling, no match of length zero, every number once. The error is counted from the edges.
The family is the one [`LAYERS.md`](LAYERS.md) had no plan for: each hub has its own a in 4..8 and b in 16..32, independently, m to 2m children with about a leaves, m to 2m with about b, and some with none.

| hubs | children per hub | n | groups of about | error | √(non-leaves) | n^(1/3) |
|---|---|---|---|---|---|---|
| 400 | 6 | 31,492 | 40 | **36** | 49 | 32 |
| 400 | 17 | 88,720 | 40 | **36** | 78 | 45 |
| 400 | 41 | 219,413 | 40 | **35** | 120 | 60 |
| 400 | 140 | 748,178 | 40 | **36** | 219 | 91 |
| 1200 | 41 | 658,812 | 40 | **31** | 208 | 87 |
| 3000 | 16 | 660,409 | 40 | **31** | 212 | 87 |
| 3000 | 16 | 660,409 | 80 | **52** | 212 | 87 |
| 600, three loads | 8 | 192,247 | 60 | **53** | 71 | 58 |
| 600, three loads | 124 | 2,859,864 | 60 | **54** | 260 | 142 |

26 runs, no failure. **The error follows the size of the groups and not n**, as the proof says.
* On the five trees with fewer than 2,500 non-leaves the older one-layer plan was also run; it does *better* there: 11 to 19 against 30 to 36. Its proved bound is √(non-leaves). It was not run on the large trees, so there is no measured comparison.
* Groups of about 20 were too small for the shares in one trial with 400 hubs.
* The true M of the proof is far larger than any tree here. The theorem is about growth.

[`uneven_lanes.py`](uneven_lanes.py) ([output](uneven_lanes.out)) runs the step of Lemma 1 on 60 very uneven random families: the number of hubs taken away stays under the bound every time, and (1) holds for what is left.

## 7. Four layers and more

**Not proved.** The step repeats in form: kids in groups inside each stretch, with their own shares, and the hub's vector then holds, for every family of kids, the sums of the kids' vectors (and of their products, so that (2) holds for the kids' groups). The number of entries stays a power of log n for each fixed depth.
*What is missing:* the kids must be sorted into families **inside each family of hubs**, but the hubs' vectors, which decide their families, are written in terms of the kids' families. Each sorting may spoil the other. A Lemma 1 for both at once, or an order of doing them that ends, is the next step. With it the error would be a power of log n for every fixed depth, the power growing with the depth.

## 8. Prior work

* Trees of diameter ≤ 5 are graceful: Hrnčiar and Haviar 2001. Diameter 6: families only, e.g. every inner node with an odd number of children ([Superdock, arXiv:1402.6570](https://arxiv.org/abs/1402.6570); search summary).
* All large trees have a numbering with (1−o(1))n different lengths: Letzter, Pokrovskiy, Williams, [arXiv:2511.11331](https://arxiv.org/abs/2511.11331); with maximum degree up to a constant times n/log n: Adamaszek, Allen, Grosu, Hladký, [arXiv:1608.01577](https://arxiv.org/abs/1608.01577) (both: search summaries here). That counts different lengths; here the k-th shortest is within a power of log n of k. Neither statement contains the other.
* Two web searches (diameter 6; almost graceful, bounded depth): no error bound of this kind.
* Method: shared stretch, counting, filling, order (Steinitz; Grinberg and Sevastyanov), signs (Bárány and Grinberg), choice per item (Beck and Fiala): as in [below_half_B](../../notes/proofs/below_half_B_31dec.md) and [even_branches_B](../../notes/proofs/even_branches_B_31dec.md). The number h in Lemma 1 is the *leverage* of statistics; taking such rows away and watching the determinant is a standard argument. Many hubs in place of pairs: the helm's sketch. New here: groups with exact shares, families, border kids.

## 9. Where to attack

1. (2) and Lemma 2: the powers of D, L, d in M, above all the operator bound.
2. (5): that r, u_r and T_r are proportional up to Kρ *kids*, for classes with 2^k large.
3. "Neither do their slots" at the places where a kid's draft and its final stretch differ: its hub's time stays that of the draft.
4. Stretch B and W: classes with fewer than ρ kids.
5. The set U with several contacts in one component.

## Words

| word | plain meaning | example (figure) |
|---|---|---|
| hub, kid | child of the root (or of a node of U); child of a hub | blue; green |
| low, high; time, tag, slot | numbered from the bottom, from the top; how many numbers are out; when an edge's child is placed; n−1−length | |
| entry, load | one of the quantities to balance: hubs, kids of a size class, leaves on them | 2 kids with 1 leaf: entries 2 and 2 |
| size class k | kids with 2^(k−1) to 2^k − 1 leaves | 2 and 3 leaves: class 2 |
| family | hubs among which no quantity sits on a few hubs only | |
| group | hubs placed at one moment, all at the same end | the three blue squares on one side |
| stretch | the time between one group and the next | the whole left picture |
| share θ | the part of a hub's kids that goes to the stretch after it | |
| draft | a kid's time before the leaves are counted | |
| border kid | a kid whose leaves are divided between two stretches; it sits exactly between them | |
| lone, shared stretch | leaves of one node spread to the end of time, half to each end; leaves of a low and a high node spread between them | |
| given up | an edge not counted; costs 1 | |
