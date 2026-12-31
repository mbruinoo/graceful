# Trees of diameter at most 6: every length is right up to a power of log n (reader B, 31 Dec 2026)

**Theorem 1.** The nodes of every tree of diameter at most 6 on n ≥ 2 nodes can be numbered 0, 1, …, n−1, each number once, so that for every k

  **the k-th shortest edge has length within 60,000·(log₂ n)⁴ + 2 of k.**

**Theorem 2.** Let U be a set of nodes of a tree on n ≥ 2 nodes such that every component of the tree without U contains a neighbour of U that is within 2 steps of all nodes of the component. Then the same holds with **2|U| + 60,000·(log₂ n)⁴**.

Theorem 1 is Theorem 2 with U = one middle node: every component then hangs at it by a node with at most two layers below. Nothing is assumed about how many children anybody has. By hand; no step rests on a program.

*Why it matters.* Diameter 6 is the first diameter for which it is open whether all trees are graceful (up to 5: Hrnčiar and Haviar 2001). The error bounds we had for these trees grow like a power of n: [n^(6/13)](exponent_down_B_31dec.md), or [√(number of non-leaves)](exact_split_B_31dec.md). The constant is large: the bound is below n only from about n = 2³⁷ on. It is a statement about growth.

**Reader B's check:** passed. [`UNEVEN.md`](../../src/blurred/UNEVEN.md) is correct as a proof with the power 7, with [referee A](../../tools/meet/referee/uneven_A.md)'s repairs (section 8). The plan is its writer's: groups of hubs at one moment, exact balance between neighbouring groups, families, border kids.
**New here: the power 4 in place of 7, explicit constants, and a shorter proof.** All hubs of a group sit at the same moment and the same end, so it does not matter *which* hub of the group a kid belongs to. Only the kids of the whole group have to be divided, class by class. So balance is needed for two quantities at a time and not for all 2·log n together, and the kids need no rounding lemma. This changed the argument, so a [fresh reader](uneven_fresh_31dec.md) checked the page alone: it stands; the six repairs of wording are written in (section 8). No status is set here.

![](../../figures/uneven_B.png)

*The step that is new here ([script](../../src/figs/uneven_B.py)): three hubs, one group; their kids in one line, cut once. A whole tree numbered by the plan is in the [writer's figure](../../figures/uneven.png).*

## 1. Setting and tools

λ = log₂ n. In each component choose one node as in Theorem 2, the **hub**; its neighbours in the component are its **kids**, all other nodes of the component are **leaves**, each joined to a kid. U is not empty.
**Class** 0: kids without leaves. Class k ≥ 1: kids with 2^(k−1) ≤ leaves < 2^k. So k ≤ c := ⌈λ⌉. For a hub let f_k be the number of its kids of class k and l_k the number of leaves on them (l₀ = 0). The **mass** of a hub is 1 + Σf_k + Σl_k.
V₀ is the space of multiples of f₀, and V_k, k ≥ 1, the space of all αf_k + βl_k, as functions on the hubs.

*Low* nodes take 0, 1, 2, …, *high* nodes n−1, n−2, …. The *time* of a node is how many were placed before it. An edge away from U has a *child* end: hub, kid or leaf. Its *tag* is the child's time, its *slot* is n−1−length. "x ± e" is a number within e of x, "x + [a, b]" one between x+a and x+b.

The five tools, each with its proof:

**Counting.** *Let g edges be given up, and for every x let the numbers of slots below x and of tags below x, over the other edges, differ by at most Δ. Then the error is at most 1 + g + Δ.* It does not matter which end of an edge is placed first. (Longer version: [layers_B](layers_B_31dec.md), section 0.)
*Proof.* The other edges have different children, none of them the first node placed. Give the g edges the remaining times as tags. Now the tags are 1, …, n−1, so for whole x from 1 to n exactly x−1 tags, and x−1 ± (g+Δ) slots, are below x. So the j-th smallest slot is j ± (g+Δ). The k-th shortest edge has the (n−k)-th smallest slot, so its length is n−1−(n−k) ± (g+Δ) = k−1 ± (g+Δ). ∎

**Filling.** *Steps 1..S; boxes, non-empty stretches J of consecutive steps, with weights w_J ≥ 0. There are z_i ≥ 1 with z_i = 1 + z_i·Σ_{J∋i} w_J/Z_J, where Z_J = Σ_{i∈J} z_i.* So if step i lasts z_i and each box is used up evenly over its length, step i holds one node of its own and z_i − 1 from the boxes; Σz = S + Σw. (From [below_half_B](below_half_B_31dec.md), Lemma 2.)
*Proof.* On z_i > 0 the function Σz_i − Σlog z_i − Σw_J log Z_J is continuous and tends to infinity when some z_i tends to 0 or to infinity. So it has a minimum; there 1 − 1/z_i − Σ_{J∋i} w_J/Z_J = 0. Multiply by z_i. ∎

**Order,** for any norm on R^D. *Vectors v of norm ≤ 1 with sum 0 can be ordered with all partial sums of norm ≤ D.* (Steinitz; Grinberg and Sevastyanov.)
*Proof.* Let there be N > D vectors. We find sets V_N ⊃ V_{N−1} ⊃ … ⊃ V_D, V_k of k vectors, with coefficients 0 ≤ α ≤ 1 on V_k, Σα = k−D, Σαv = 0. Start: all α = (N−D)/N. From V_k, k > D: scale α to sum k−1−D and go to a corner of the set of all such α. There at most D+1 of them are not 0 or 1. If none were 0, at least k−D−1 would be 1 and the others positive, and the sum too large. So one is 0; leave out its vector. Order so that V_k are the first k. Their sum is Σ(1−α)v, of norm ≤ Σ(1−α) = D. For k < D there are fewer than D terms. ∎

**Signs,** for any norm on R^D. *Vectors of norm ≤ 1 in a given order can be given signs with all partial sums of norm ≤ 2D.* (Bárány and Grinberg.)
*Proof.* Take the vectors in one after the other, each with coefficient 0 at first. Keep all coefficients in [−1, 1] and Σ(coefficient)·v = 0. When more than D coefficients are not ±1, those vectors have a linear relation: move along it until one more becomes ±1; that one is then fixed for good. The final signs differ from the coefficients of any moment in at most D places, by at most 2 each. ∎

**Choice per item.** *Each leaf has options (unit cell of time, end) with given chances; all times and slots lie in [0, n′], n′ < n. One option per leaf can be chosen so that before any cell border the numbers of all leaves, of low leaves and of high leaves, and the number of leaf edges with planned slot below any cell border, are within ρ = 8(λ+1)(λ+2) of the expected ones.* (Method of Beck and Fiala.)
*Proof.* Let q be the number of binary digits of n, q ≤ λ+1. Cut [0, 2^q) into halves, quarters, … down to unit cells; do this for the times of low leaves, for the times of high leaves, and for the slots. A cell of time and an end fix the slot up to ½; use one representative. So an option lies in at most 2(q+1) ≤ 2(λ+2) of these intervals.
Start with x = the chances. Call an option open while 0 < x < 1. Keep exact: the sum 1 of each leaf, and the expected number in each interval that has more than 4(λ+2) open options. Let f > 0 options be open. A leaf with an open one has two: at most f/2 leaves. The intervals kept are fewer than 2(λ+2)·f/(4(λ+2)) = f/2. So there are fewer conditions than unknowns, and we can move along a line until one more option is closed. At the end every leaf has one option.
An interval no longer kept changes by at most 4(λ+2) from then on. A first part [0, x) is made of at most q ≤ λ+1 intervals. So low leaves, high leaves and slots are within 4(λ+1)(λ+2), all leaves within twice that. ∎
Inside a cell the planned amounts change by at most 1, and slots move by at most ½; the constants below include this.

**Shared stretch, lone stretch** ([exact_split_B](exact_split_B_31dec.md), section 1). Suppose at time y half of y is used at each end. A low node at time p and a high one at q (either order) each spread the same amount evenly over the times between, at the end opposite to their own: slots and tags have the same law, and both ends are used equally. A node at p that spreads its amount evenly over [p, end], half to each end: the same.
*Proof.* Shared, p < q: the leaf placed at y has slot (p+y)/2 if it hangs at the low node, (q+y)/2 if at the high one. These fill [p, (p+q)/2] and [(p+q)/2, q], each with twice the density of one node's leaves: the density of all tags. Same for q < p. Lone, over [p, e] with e the end of time: at the other end slots (p+y)/2, from p to (p+e)/2; at its own end lengths (y−p)/2, so slots from (p+e)/2 to e. ∎

## 2. Families and groups of hubs

L := (16c+8)·ln n, D := 5c+3, **M := ⌈48·D·L⌉**, so M is of order (log n)³.

**Lemma 1 (families).** From any N ≥ 8c+4 hubs one can take away at most N/2 so that for the set S left, every k and every a ∈ V_k: max_S a² ≤ L·(average of a² over S).

*Proof.* While some hub i of the present S and some a in some V_k have a(i)² > (L/N)·Σ_S a², take i away. At the end max_S a² ≤ (L/N)Σ_S a² ≤ L·average. How many steps?
For a fixed k let z_i ∈ Z² be the vector (f_k, l_k) of hub i (for k = 0 the number f₀), E the span of the z_i over S, r its dimension. Write the z_i in a basis of the lattice E ∩ Z²; the coordinates are whole numbers. Let Φ_k(S) be the determinant of Σ_S z zᵀ in these coordinates (1 if r = 0). It is a whole number ≥ 1.
* *Start:* Φ_k ≤ n⁴, and Φ₀ ≤ n². As Σf_k and Σl_k are at most n, Σf_k² and Σl_k² are at most n². If r = 2 the determinant is at most their product. If r = 1, z_i = t_i·p with p whole, not 0, and Σt_i² ≤ n².
* *One step:* let h = max over a ∈ V_k of a(i)²/Σ_S a². If h < 1 the rank stays and Φ_k is multiplied by 1−h. If h = 1, some a is 0 on all hubs but i: the rank falls by one. Extend a basis of the new, smaller lattice to one of the old (possible, since the new one is all of E′ ∩ Z²): only z_i has a last coordinate t ≠ 0, and the old determinant is t² times the new one. So Φ_k does not grow.

So no Φ_k ever grows. A step either lowers some rank, at most 2c+1 times in all, or divides some Φ_k by more than e^(L/N), at most (4c+2)·ln n·N/L = N/4 times. And 2c+1 ≤ N/4. ∎

*Consequence.* For a ≥ 0 in V_k, ā its average over S: max a² ≤ L·avg(a²) ≤ L·max a·ā, so **max a ≤ Lā and avg(a²) ≤ Lā²**. (1)

**Families.** As long as at least 16M hubs are left, apply Lemma 1 to them; S is a family, go on with those taken away. This gives **R ≤ λ families**, each with at least 8M hubs. The last < 16M hubs go to a set W.

**Order.** Fix a family. In every V_k that is not 0 on it choose coordinates: vectors u_i ∈ R^r, r ≤ 2, with average of uuᵀ equal to 1, so that every a ∈ V_k is a(i) = y·u_i with |y|² = avg(a²). By Lemma 1, |u_i|² ≤ L. All these u, and uuᵀ, one block for each k, have at most 5c+2 = D−1 coordinates. As norm take the largest over all blocks of: length of the u-part, operator norm of the matrix part.
* Order the hubs by the order lemma for (u−ū)/(2√L) and (uuᵀ−1)/L.
* The first M are the group G₀. Cut what follows into Q ≥ 1 *chunks* of 4M; the last < 4M hubs go to W.
* Give signs along the chunks by the sign lemma for (1, u/√L, uuᵀ/L). In chunk q the hubs with sign − form the group G_{2q−1}, those with + the group G_{2q}. B := 2Q.

Write tot_b for sums over G_b. Put α = D√L. From the lemmas, in every block: tot₀(u) = Mū ± 2α; a chunk has Σu = 4Mū ± 4α and Σuuᵀ = 4M ± 2DL; and s_q := Σ_{j≤q}(tot_{2j} − tot_{2j−1}) has |s_q(u)| ≤ 2α, |s_q(1)| ≤ 2D, |s_q(uuᵀ)| ≤ 2DL. Hence

  Σ_{G_b} uuᵀ ≥ ½(4M − 2DL − 4DL) = 2M − 3DL for b ≥ 1. (2)

**The balance.** Define x₀ = tot₀ and x_b = tot_b − x_{b−1}. These are whole numbers for each of the entries 1, f_k, l_k. Then x_{2q} = tot₀ + s_q, and x_{2q−1} = ½(chunk q) − ½(s_q + s_{q−1}) − tot₀. So

  **x_b(u) = Mū ± 6α, x_b(1) = M ± 2D, |x_{b−1}(u) − ½tot_b(u)| = ½|x_{b−1}(u) − x_b(u)| ≤ 5α.** (3)

For a ≥ 0 in V_k, by (1): |x_b(a) − Mā| ≤ √L·ā·6α = 6DLā ≤ Mā/8. So **x_b(a) = Mā(1 ± ⅛) ≥ 0**. (4)
Used for a = f_k, l_k, and also for l_k − 2^(k−1)f_k and 2^k f_k − l_k, which are ≥ 0: so **w_b := x_b(l_k)/x_b(f_k) lies in [2^(k−1), 2^k]**. If class k occurs in the family, then max f_k ≥ 1, f̄_k ≥ 1/L and x_b(f_k) ≥ (7/8)·48D > 300. (5)

## 3. The kids of a group are divided

**Lemma 2.** Let b ≥ 1. The kids of class k ≥ 1 at the hubs of G_b can be divided into a **back part** with exactly x_{b−1}(f_k) kids and x_{b−1}(l_k) ± 2^(k−1) leaves, and a **front part** with exactly x_b(f_k) kids and x_b(l_k) ± 2^(k−1) leaves.

*Proof.* Let kid j have w_j leaves. First allow fractions: we look for 0 ≤ θ_j ≤ 1 with Σθ_j(1, w_j) = X := x_{b−1}(f_k, l_k). The points Σθ_j(1, w_j) form a compact convex set. If X is not in it, some a = αf_k + βl_k has
 a(X) > max Σθ_j(α+βw_j) = ½a(tot_b) + ½Σ_j|α+βw_j| ≥ ½a(tot_b) + ½Σ_{i∈G_b}|a(i)|.
Let A² = avg(a²) over the family; A > 0, as otherwise a = 0 on it. Then |a(i)| ≤ √L·A, so by (2) Σ_{G_b}|a(i)| ≥ Σ_{G_b}a(i)²/(√L A) ≥ (2M−3DL)A/√L ≥ MA/√L. But by (3) a(X) − ½a(tot_b) ≤ 5αA = 5DL·A/√L ≤ (M/9)·A/√L, less than half of that. Contradiction.
Now take a corner of the set of solutions θ: at most two θ_j are not 0 or 1. Their sum is whole, so there are none or two with sum 1. Replace these by 1 and 0. The number of kids stays, the leaves change by less than 2^(k−1). ∎

For G₀ all kids are front: tot₀ = x₀. In class 0 only numbers count: 0 ≤ x_{b−1}(f₀) ≤ tot_b(f₀) by (4).

**Lines of kids.** Write m = 2^(k−1); a kid has between m and 2m−1 leaves.
* *Order inside a part.* By the order lemma in one dimension: after j kids, j times the part's mean, ± m leaves.
* *Two even halves.* Form pairs of kids at random (an odd one stays over). Order the pairs so that j pairs have j times the mean, ± 2m. Then decide pair by pair who goes low, so that the two ends never differ by more than m. So after j kids each end has j·(mean of the paired kids) ± 1.5m. The odd kid is put last on the low line.

## 4. The plan

U is placed first, then W, all low; s₀ := |U| + |W|, and n′ := n − s₀. If n′ = 0, the error is below |U|+|W| and there is nothing to do. The other nodes get planned times in [0, n′]; planned number: y/2 from its end for a node of time y. (s₀ is added in section 6.)

**Hubs.** Let a family's groups have mass n_ℓ in all. By the definition of x_b, n_ℓ = 2Σ_{b<B} mass(x_b) + mass(x_B). **Stretch** b < B has length 2·mass(x_b)·n′/n_ℓ, stretch B has mass(x_B)·n′/n_ℓ; τ_b is where stretch b begins, τ_{B+1} = n′. All hubs of G_b are placed at τ_b, low for even b, high for odd b. (B is even: G_B is low.)
The kids and leaves below W form one more "family", with one stretch [0, n′] and all hubs at time 0. The masses add up to n′. So planned amounts, taken as even in each stretch, add up to y at every time y.

**Who goes where.** Kids go to the end opposite to their hub. The back part of G_b belongs to stretch b−1, the front part to stretch b. Exception: the front part of G_B, and all kids of W class by class, are split into two even halves, one for each end.
So the high line of class k is: front G₀, back G₂, front G₂, …, back G_B, high half; the low line: back G₁, front G₁, …, front G_{B−1}, low half. In stretch b < B each end has exactly x_b(f_k) kids, one end from G_b and the other from G_{b+1}; in stretch B each has half of x_B(f_k), up to ½.

**Class 0:** in each stretch and end the kids are placed evenly.

**Class k ≥ 1, lines of leaves.** Lay the leaves of the low kids in one line, in the order of the kids, and so for the high kids; every kid has an interval. Put Λ_b = Σ_{j<b} x_j(l_k), a whole number. **Leaves in [Λ_b, Λ_{b+1}] are placed in stretch b**, those beyond Λ_B in stretch B. So for b < B *the two ends have leaf lines of exactly equal length in stretch b.*
A kid whose interval has Λ_b inside is a **border kid** and sits exactly at τ_b. (An interval holds at most one Λ_b, by (5).)

*At each τ_b at most one end has a border kid, the end opposite to G_b.* At the other end, the kids before stretch b are all kids of G_{b−1}, G_{b−3}, …; their leaves are tot_{b−1} + tot_{b−3} + … = x_{b−1} + x_{b−2} + … + x₀ = Λ_b exactly. At the end opposite to G_b the cut between back and front part is at Λ_b ± m, so at most one kid is on the wrong side of Λ_b or across it.

**Matching.** In stretch b let u be the place on a line, counted from Λ_b. The kids whose interval lies in the stretch take the positions 1..S−1, both ends together, by the starting points of their intervals (ties: any order). A border kid at τ_b has position 0, one at τ_{b+1} position S. Match the leaf at u on the low line with the leaf at u on the high line. The two kids have different positions, so this is a shared stretch: a box between the two positions, weight 2 per unit of u.
In stretch B the longer line keeps a rest of less than 4m (below); it gets lone stretches, boxes from the kid's position to S. There is no kid at S.
**Filling** gives z₁..z_S; put Z_r = z₁+…+z_r and place the kid of position r at time **T = τ_b + (length of the stretch)·Z_r/Z_S**. The leaves of a box are spread evenly between its ends in time.

## 5. Kids and leaves keep to the plan

Fix a family (or W) and a class k ≥ 1. The planned number of kids at one end before time y, even in each stretch, is called pl(y).

**Lemma 3.** (a) *At each end, the r-th kid of the line has a time T_r with |pl(T_r) − r| ≤ 22.* So the number of kids with T < y is pl(y) ± 23. (b) *At each end, the amount of leaves before y is the planned amount ± 11.*

*Proof, stretch b < B.* F = x_b(f_k), w = w_b ∈ [m, 2m], the lines have length Fw.
*Starts.* The part of kids of this end begins at place β, |β| ≤ m, and ends exactly at Fw (a front part), or begins at 0 and ends within m of Fw (a back part). With the order inside the part, the kid with j kids of the part before it starts at jw ± 2m. So the number of kids of the part with start < u is in u/w + [−2, 3]. The kids with positions 1..S−1 at this end are these, with at most one more or one fewer (at the one inexact cut). So, for the kid of position r with start u_r:
 kids of its own end before it: u_r/w + [−3, 4]; r = 2u_r/w + [−5, 10]; S = 2F + [−1, 3].
*Boxes.* A match at u < u_r joins kids that start before u_r, so its box ends at or before Z_r, unless it goes to position S; that needs u > Fw − 2m. A match at u ≥ u_r + 2m joins kids that start after u_r. So Z_r − r = 2u_r ± 4m, and with 2u_r = w(r + [−10, 5]) and m ≤ w

  Z_r = r(1+w) + w·[−14, 9]; Z_S = S + 2Fw = 2F(1+w) + [−1, 3].

So 2F·Z_r/Z_S = r + [−15.5, 9.5] (as 1+w ≥ 2). This is the planned number of kids of both ends in the stretch up to T; half of it, for one end, is r/2 + [−8, 5]. The kids of its own end before it are r/2 + [−8, 6.5]. The difference is at most 14.5; one more for the inexact cut at the start, one for counting the kid itself. Border kids: at most 1. So 17 suffices here.
*Leaves.* At a border Z_r the leaf amount is Z_r − r, planned is 2Fw·Z_r/Z_S; the difference is (S − 2F)·Z_r/Z_S + 2F·Z_r/Z_S − r, between −16.5 and 12.5; between borders both are linear in time. The two ends have equal amounts: half of it, below 10.

*Stretch B, and W.* F kids in all, w = w_B, or the true mean for W. Each end has ⌊F/2⌋ or one more. The odd kid moves the mean of the paired kids so little that j ≤ F/2 kids change by at most m/2; the inexact cut costs at most m. So starts are at jw ± 3m (1.5m from the order, m/2 from the odd kid, m from the cut, which also covers the change of the mean that the cut causes, at most m/2 on the low line), and the lengths of the two lines differ by less than m + m + 2m = 4m. As before:
 kids of the own end before it: u_r/w + [−5, 5]; r = 2u_r/w + [−9, 12]; S = F + [0, 2]; Z_S = F(1+w) + [0, 2].
Lone boxes have weight 1 and all lie at u within the last 4m: Z_r − r = 2u_r ± 8m, so Z_r = r(1+w) + w·[−20, 17], and F·Z_r/Z_S = r + [−21, 17]. Half: r/2 + [−10.5, 8.5], against r/2 + [−11, 9.5] kids before it. Difference at most 20, and 2 as above: 22. Leaves: the difference is between −21 and 19; half of it is below 11.
(F may be as small as 1 here; nothing was assumed about it.)
*(a), last sentence:* along a line T does not fall. If r kids have T < y, then r ≤ pl(T_r) + 22 ≤ pl(y) + 22 and r+1 ≥ pl(T_{r+1}) − 22 ≥ pl(y) − 22. ∎

For class 0 both hold with 1 in place of 22.

**Kid edges.** *Planned slots and planned tags of the kid edges of one family (or W) and one class: below any x their numbers differ by at most 137.*
*The even model.* Let kids lie exactly evenly, as planned. In stretch b < B, those from G_b have slots (τ_b + t)/2, from τ_b to the middle of the stretch; those from G_{b+1} have (τ_{b+1} + t)/2, from the middle to τ_{b+1}; both are x_b(f_k) in number. Together: even over the stretch with density 2x_b(f_k)/length. That is the law of the tags. In stretch B, and for W, it is a lone stretch from τ_B, or from 0. Again the law of the tags.
*The real times.* Take one end, and the kids whose hub is at the other end, in the order of the line. The hub's time σ_r and T_r do not fall along the line, so neither does the slot (σ_r + T_r)/2. In the model the slot at time t is g(t) = (σ(t)+t)/2, also not falling, and kid r lies where pl(t) is between r−1 and r. By (a), slot r lies between the model's slots of the kids r−23 and r+23. So each prefix count of slots differs from the model by at most 23.
The low half in stretch B is at the same end as its hub, with slot n′ − |T − τ_B|/2, falling in T: again 23. (This half starts exactly at Λ_B, so all its kids lie in stretch B.) In all 23 (high line) + 23 + 23 (low line) for slots, and 2·23 for tags: 115. For W less. We keep the 137 of the first version, so that no later number changes. ∎

## 6. The count

**Hubs before y.** For y in stretch b the family has placed p_b = Σ_{j≤b}|G_j| = 2Σ_{j<b}x_j(1) + x_b(1) hubs. Low minus high ones: tot₀ − tot₁ + … ± tot_b = ± x_b. So at each end the number placed is Σ_{j<b}x_j(1), plus x_b(1) at one end; the plan has Σ_{j<b}x_j(1) plus a part of x_b(1). **Each end keeps to the plan up to M+2D.** (6)

**Edges from hubs to U.** In each component keep the edge from the hub to one node of U. Model: a hub at y has tag y and slot y/2 if high, n′ − y/2 if low. *Slots and tags differ by at most 2.7M per family, below any x.*
*Proof.* First, hubs come evenly over all times. For P_b = Σ_{j≤b}tot_j, in each block, P_b(u) = p_b ū ± (6α + 2D) (for even b it is a first part of the order: 2α; for odd b take off tot_{b+1} = 2Mū ± 4α, which has 2M ± 2D hubs; |ū| ≤ 1). So for a = f_k, l_k: a(P_b) = p_b ā ± √Lā(6α+2D), within 0.14M·ā, and adding up, mass(P_b) = μ(p_b ± 0.14M), μ the average mass in the family.
For y in stretch b, y·n_ℓ/n′ is between mass(P_b) − mass(x_b) and mass(P_b) + mass(x_b), and mass(x_b) ≤ 1.125Mμ. Also n_ℓ = mass(P_B) = μ(p_B ± 0.14M). So p_b = p_B·y/n′ ± 1.41M, and at each end half of this ± (0.71M + ½(M+2D)), within 1.25M.
Slots below x ≤ n′/2: the high hubs with y < 2x: p_B·x/n′ ± 1.25M. Below x > n′/2: all but the low hubs with y ≤ 2(n′−x): p_B − p_B(n′−x)/n′ ± 1.25M. Tags: p_B·x/n′ ± 1.41M. ∎

**Leaves choose.** By the lemma of section 1 each leaf takes one of the options its kid's boxes give it. Leaf edges have the same planned law for slots and tags (shared and lone stretches, with the true planned times T of the kids). After the choice they differ by at most 2ρ+4.

**Real against planned time.** Put all nodes outside U and W in the order of planned time; each takes the next free number at its end. By (6), Lemma 3 and the choice, just before a node of planned time y

  the low numbers used are s₀ + y/2 ± δ, the high ones y/2 ± δ, δ := R(M+2D) + 34(R+1)(c+1) + ρ + 2.

(Planned amounts at each end are y/2: in every stretch both ends are planned alike.) Nodes of the same planned time y, such as the other hubs of a group, may already be placed; the bounds hold for "≤ y" as well as for "< y", since the planned amounts are continuous in y. So
* real tag = planned tag + s₀ ± 2δ;
* real slot = planned slot + [−2δ−1, s₀+2δ+1]. For ends low and high: slot = low number + number from the top. For two low or two high: length = |difference|, and it moves by at most 2δ. If the parent is in U or W its number is between 0 and s₀ where 0 was planned.

**Given up.** The edges inside U, the edges from U to components beyond the one kept for each, and the kept ones of hubs in W. Contract every component to a point: a tree with |U| + (number of components) points. So the first two kinds are |U|−1 together. In all at most |U| − 1 + |W|.

**Sum.** Let Δ = 2.7RM + 137(R+1)(c+1) + 2ρ + 4 be the largest difference of planned slots and planned tags. Any stretch of time of length h holds at most h + 4δ planned tags. So real slots and real tags below x differ by at most Δ + (s₀ + 4δ + 2) + 4δ, and by the counting lemma, with |W| < 16M + 4RM,

  **error ≤ 2|U| + 2|W| + Δ + 8δ + 2 ≤ 2|U| + (18.7R + 32)M + 16RD + 409(R+1)(c+1) + 10ρ + 22.** (7)

**Numbers.** If λ ≤ 36 the theorem says nothing, as 60,000λ⁴ ≥ 2^λ = n. Let λ > 36. Then R ≤ λ, c ≤ λ+1 ≤ 1.028λ, D ≤ 5.23λ, L ≤ 16.67λ·ln n ≤ 11.56λ², M ≤ 2,903λ³ + 1, and 18.7R + 32 ≤ 19.6λ. The main term is at most 56,900λ⁴, all others together are below 100λ⁴. ∎

*(If a family does not exist because there are fewer than 16M hubs, all hubs are in W and the proof is the same.)*

## 7. Where the fourth power comes from, and what next

* **The error is R·M:** up to log n families, each with M hubs at one moment. **M = 48·D·L:** D ≈ 5·log n is the number of quantities to balance, L ≈ log² n is what Lemma 1 pays: log n classes, each with a determinant up to n⁴. The leaves alone cost only log² n, the kids too.
* *To lower it:* order and sign lemmas for vectors of ordinary length lose a factor D where √D (up to logarithms) is known or conjectured (Banaszczyk's method). Not tried.
* *Lead for four layers.* The writer's obstacle (section 7 there): the families of kids must be known before the families of hubs, and each sorting spoils the other. Here the hub's identity drops out inside a group. So only the *whole collection* of a group's kids must be divisible, not each hub's. Whether that breaks the circle was not worked out.

## 8. The five points of UNEVEN section 9, and referee A

| point | answer |
|---|---|
| 1. Powers in M | Right as printed (D² + D, L of order log³, d for the operator bound). Here: general norms save the d; whole-number coordinates that survive a drop of the rank save one factor in L; balance class by class makes D linear |
| 2. Statement (5) there | Right, given A's order of constants (M's after ρ's). Here replaced by Lemma 3, constants 22 and 23, no ρ |
| 3. "Neither do their slots" | A is right that a kid drafted in stretch B and placed earlier, or the change of formula at G_B, is not covered as printed. Here: the low line is cut at the front part of G_B, which starts exactly at Λ_B (section 5) |
| 4. Stretch B, W, few kids | Fine; Lemma 3 assumes nothing about F there |
| 5. U with several contacts | Fine; the exact number is \|U\|−1 |
| Fresh reader's six repairs | All in: proofs of the tools (section 1), equal times (section 6), the low half in stretch B (section 5), 2,903, the 3m in Lemma 3. The proof of the choice lemma is the fresh reader's |
| A's simplification (no shift by 2^k) | Right, and used: only the end opposite to G_b has a border kid at τ_b. Proved in section 4 |

## 9. Own check

[`check_uneven_B/`](check_uneven_B/run.sh) (`sh run.sh`, about 100 s; [output](check_uneven_B/run.out)), written from this page; I had read the writer's program and A's, nothing is imported. M is larger than any tree that can be run. So **the hub terms are used with their measured values for small groups, and ρ with its measured value; all other constants (22, 11, 137, 34, Lemma 1's count, the final sum (7)) are asserted as they stand.** Order and signs are the real algorithms of the lemmas. A family whose small groups cannot be divided is sent to W.

| what | result |
|---|---|
| every tree of diameter ≤ 6 with n ≤ 12, every node that can serve as U: 5,082 numberings | no failure; largest error 6 |
| every tree with n ≤ 7, every allowed U: 1,820 numberings | no failure; largest error 4 |
| Lemma 1, order, signs alone: 1,553 random instances each | no failure; order reaches 1.00 of D, signs 0.997 of 2D, Lemma 1 0.17 of its count |
| 19 larger trees, n to 95,000, eight kinds of loads, U up to 28 nodes | no failure; in 9 of them groups were used, elsewhere all hubs went to W |
| 125 trees with the worst orders and cuts the lemmas allow (38 with groups) | no failure; 2.2 where 22 is proved, 1.5 for 11, 3 for 137 |
| 9 trees with loads on a quarter of the hubs | two families each, error about 51; as one family it cannot be divided and the error is about 420 |
| control: no order, no signs | error 84 → 386 and 47 → 71 |
| control: steps of equal length instead of the filling | **does not bite** (84 → 85): with well ordered kids the two hardly differ. The filling rests on the proof, and on the equality of the laws, which is asserted |

**Not tested:** the true M; the numbers 1.41, 1.25 and 2.7 in section 6; the choice lemma at its constant. These are only proved. **Machine-only steps:** none.

## 10. Prior work

* Diameter ≤ 5 graceful: Hrnčiar and Haviar 2001. Diameter 6: families, e.g. [Superdock, arXiv:1402.6570](https://arxiv.org/abs/1402.6570) (opened by [reader B on layers](layers_B_31dec.md), abstract and introduction).
* Nearest results on the line: [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331), (1−o(1))n different lengths on every large tree; [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577). They count different lengths; here the k-th shortest is near k. Neither contains the other. No new search was made for this page.
* Methods: order, Steinitz 1913, Grinberg and Sevastyanov 1980; signs, Bárány and Grinberg 1981; choice per item, Beck and Fiala 1981. h in Lemma 1 is the *leverage* of statistics.

## Words

| word | plain meaning | example |
|---|---|---|
| hub, kid, leaf | first, second, third layer below U | the root's child, grandchild, great-grandchild |
| class k | kids with 2^(k−1) to 2^k − 1 leaves | class 2: 2 or 3 leaves |
| family | hubs among which no quantity sits on a few hubs only | |
| group | hubs placed at one moment at one end | the three hubs in the figure |
| stretch | the time from one group to the next | |
| back part, front part | the kids of a group placed before it, after it | left and right of the cut in the figure |
| x_b | what each end places in stretch b: how many hubs, kids of each class, leaves on them | |
| border kid | a kid whose leaves are divided between two stretches; it sits exactly between them | |
| time, tag, slot | how many numbers are out; when an edge's child is placed; n−1−length | |
| shared, lone stretch | leaves of a low and a high kid spread between the two; leaves of one kid spread to the end, half to each end | |
| given up | an edge not counted; costs 1 | |
