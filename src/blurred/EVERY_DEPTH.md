# Every fixed depth: an error smaller than any power of n (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_every_depth.md). This page builds on [`UNEVEN.md`](UNEVEN.md) (three layers), which referee A has passed and reader B is reading.

**Later the same day:** [`DEPTH_LOG.md`](DEPTH_LOG.md) (unrefereed) has a power of log n in place of n^ε, by a different sorting. A referee should read that page first.

**Theorem (unrefereed).** For every D and every ε > 0 there is a constant K = K(D, ε) with the following property. Let a tree on n ≥ 2 nodes have a set U of nodes so that in every component of the tree without U, some neighbour of U is within D−1 steps of all nodes of the component. Then the tree can be numbered 0..n−1, each number once, with

  **the k-th shortest edge of length within K·(|U| + n^ε) of k, for every k.**

**With U = one node: for every fixed depth D, all trees whose nodes are within D steps of one node (so all trees of diameter at most 2D) have an error below every power of n.** Nothing is assumed about degrees. By hand.

*Why it matters.* For a general tree the best exponent we have is [6/13](../../notes/proofs/exponent_down_B_31dec.md). Here the exponent is 0 at every fixed depth. So trees on which the exponent cannot be brought to 0 by these means must get deeper and deeper with n.

**Less than the brief asked in one point:** it hoped for a power of log n. Section 4 is the whole construction and costs only powers of log n; the n^ε comes from one place, the sorting into families (section 3). Section 5 states exactly what is missing. For three layers it is not missing, and [`UNEVEN.md`](UNEVEN.md) has (log n)⁷.

![](../../figures/every_depth.png)

*Left: when groups of nodes are placed, layer by layer. Right and below: a real tree numbered by the program of section 6 ([script](../figs/every_depth.py) re-checks it).*

## 1. The idea

In [`UNEVEN.md`](UNEVEN.md) hubs are placed in groups, low, high, low, …, and each hub shares its children between the stretch after it and the stretch before it so that every quantity agrees at the two ends. **Do the same in every layer, and let every moment at which a group is placed also be a moment for the next layer.** Then every shared stretch of the next layer lies inside one stretch of the layer above, and all is exact inside it. This replaces the filling lemma and the border kids of the three-layer proof: the length of a stretch is simply *defined* as the number of nodes that the plan puts there, from the bottom layer up.
A group needs nodes that "differ enough". That is what families are for.

**The helm's sketch.**
* *Step 1 (families run through the whole time of their parents) is right* and is used.
* *Step 2 does not work as written:* a kid enters a family only when its leverage there is at most θ/8, one kid at a time. Into an empty family nobody can enter: the first has leverage 1. More generally the number of kids passed on without entering is not bounded by the budget. Letting them in all at once repairs this, but then each batch refills the budget of the next family.
* *Step 3 is right for one family* and is the heart of section 3. For a chain of families the refills multiply: with B halvings per filling and R families, up to B^R repairs. For B and R powers of log n this is too much. If "spoiled" means a loss by a factor n^β instead of 2, B and R are constants, and so is B^R. That is where n^ε comes from.

## 2. Words and tools

As in [`UNEVEN.md`](UNEVEN.md), section 2: low and high nodes, time, tag, slot = n−1−length; counting (error ≤ 1 + max |#slots < x − #tags < x|, edges may be given up at cost 1); shared and lone stretch; choice per item, with ρ = K(log n)².
D and ε are fixed. K is a constant depending on them only, and may change. β > 0 is small, chosen at the end; **Λ = n^{3β}**. n is large (else take K large).

**Families.** Nodes are sorted into families so that all parents of the nodes of a family G lie in *one* other family F ("G is a child family of F"), or all in U ("top family"). A node v of F gets a vector V(v) of whole numbers: the number 1, and for every child family G of F the sums over the children c of v in G of all products V(c)_i·V(c)_j. As V(c) contains 1, this includes the number of these children, and the sums of the V(c)_i. The *mass* of v, the number of nodes below it in families, itself included, is a linear function of V(v). With a bounded number of families, V has at most r ≤ K entries, all at most n^K.

F is **regular** if for every linear function a: max_F a(V)² ≤ Λ·(average over F of a(V)²). As in UNEVEN (1): if a(V) ≥ 0 on F then max a ≤ Λ·average a and average a² ≤ Λ²(average a)². (1)

## 3. The families lemma

**Lemma 1.** The nodes outside U can be sorted into at most K families and a rest Z with |Z| ≤ K·n^{Kβ}, so that every family is regular, and every top family with children has at least n^{ε₀/2} nodes. Here ε₀ = K₀β with K₀ as large as we like, depending on D. A child family may have its parents in F; a family whose parents were in Z counts as a top family.

*Leverage and cores.* For a set F with vectors V the leverage of v is max_a a(V(v))²/Σ_F a(V)². *Coring* a set P: while a node has leverage above n^{2β}/|P|, throw one such node out. By the determinant argument of UNEVEN, Lemma 1 (Gram determinants are whole numbers at most n^K, and the rank is at most r), **at most K·log n·|P|·n^{−2β} nodes are thrown out.**

*The list.* Start with P₁ = the hubs (children of U). For a set P₁ of nodes, all with at most h layers below them, run the *series*:
> For i = 1, 2, …: if |P_i| < n^{ε₀}, put P_i into Z and stop. Otherwise first run the series for the set of all children of P_i. Now V is defined on P_i. Core P_i; the result is the family F_i. The nodes thrown out take everything below them along and form P_{i+1}.

This makes a list of families, child families before their parents' family. As |P_{i+1}| ≤ |P_i|·n^{−β}, a series has at most 1/β + 1 rounds, and the list has at most Q ≤ K places.

*Spoiling.* When a node is thrown out, families below it lose nodes. Call a family *spoiled* if since it was last cored Σ_F a(V)² has dropped by a factor above n^β for some linear a. After every coring, look for spoiled families. If there is one, take the **first** spoiled one in the list; core it again (if fewer than n^{ε₀/2} nodes are left, put them into Z); then run everything after it in the list afresh. What was thrown out of a set P_i stays out, in P_{i+1}.

*This ends after K steps.* Watch one family F_k while no family before it in the list is cored again. Its V does not change, because the children of its nodes change only when a child family is cored or when the node itself leaves. It only loses nodes. Each spoiling lowers the determinant of its Gram matrix by a factor n^β or lowers the rank; so it is spoiled at most C = K/β + K times. Put c_k for the number of spoilings F_k has left. When F_k is the first spoiled one, c_k drops by one, only later ones are reset to C, and earlier ones stay. So (c₁, …, c_Q) drops in the order of a dictionary, which can happen at most (C+1)^Q times. In all there are at most K cores. In particular all nodes thrown out of one P_i number at most K log n·|P_i|n^{−2β} ≤ |P_i|·n^{−β}, as used above.

*At the end* no family is spoiled. For F, last cored as a set F₀ ⊃ F: a(V(v))² ≤ (n^{2β}/|F₀|)·Σ_{F₀} a² ≤ (n^{3β}/|F₀|)·Σ_F a² ≤ Λ·average. So F is regular. (For a = 1: |F| ≥ |F₀|n^{−β}, which gives the size of top families.)

*Z.* It gets at most n^{ε₀} nodes at each of at most K places. Treat Z like U: remove from all families what hangs at nodes of Z that still hangs there; those nodes were never children of a node in a family's count, as a node of Z leaves V of its parent. The children of Z start a new series, with fewer layers below them. After at most D rounds nothing is left. ∎

(A family put into Z after its child families were made: these child families are dropped and their nodes run again with the children of Z.)

**From now on Z is added to U:** |U| grows by at most K n^{ε₀}. All top families have their parents in U.

## 4. The plan

M = Λ^κ with a different large exponent κ for each layer: **M_F ≥ Λ^{K}·M_G if G is a child family of F**, and K₀ in Lemma 1 is so large that n^{ε₀/2} ≥ Λ^K·M_F for the top families. ζ stands for numbers that are at most Λ^{−K}, with K as large as needed. n′ is the number of nodes in families. U is placed first, all low.

In a family F use coordinates u for V in which the average of uuᵀ is the identity. So |u|² ≤ rΛ, and "an error of E units" means: each coordinate of a sum of u's, and of uuᵀ's, is off by at most E. **For a linear a this is an error of at most K·E·√(average a²).**

**Drafts.** From the top down every node of a family gets an end and a *draft*: a stretch of its parents' family and a place in it, a fraction between 0 and 1. For a top family there is one stretch, all of time; place even, each end with chance ½. Write P_low(t), P_high(t) for the sum of u (and of uuᵀ) over the low and the high nodes of F with draft before t. By the choice lemma we can have

  P_low(t) = Π(t) ± E, P_high(t) = Π(t) ± E, **the same Π for both ends**, E = KΛρ, (2)

where Π, the expected value, is linear inside every stretch of the parents, and its slope, per node, is (ū, 1)(1 + error ζ in each coordinate). (3)
For top families (3) holds with ζ = 0. For child families (2), (3) are shown below.

**Groups.** Let F be a family with child families. Cut every stretch of the parents into equal intervals so that each expects between M and M(1+ζ) nodes at each end; possible as every stretch expects at least MΛ^K nodes (shown below). All intervals together: (t_j, t_{j+1}), j = 0..J−1. The *group* g_j consists of the nodes of F drafted in (t_{j−1}, t_{j+1}) at the low end if j is even, at the high end if j is odd (for j = 0: in (t₀, t₁)). **All of g_j is placed at the moment t_j.** So the beginnings of the parents' stretches are among the moments. The nodes of the other end drafted in the last interval, the *extra* ones, are placed at t_{J−1} too.

**Shares.** x_j := Σ_{g_j} θ_v V(v), θ = 1 on g₀, and we want Σ_{g_j}(1−θ_v)V(v) = x_{j−1}. In sums of V this forces, with s the end of g_j and s′ the other,

  **x_j = P_s(t_{j+1}) − P_{s′}(t_j)** = Π(t_{j+1}) − Π(t_j) ± 2E. (4)

*Shares between 0 and 1 exist.* Put θ = ½ + η, η_v = u_v·Γ⁻¹r, Γ = Σ_{g_j} uuᵀ, r = x_j − ½·(sum over g_j). By (2), (3) Γ ≥ M·1, and r = ½[(Π(t_{j+1})−Π(t_j)) − (Π(t_j)−Π(t_{j−1}))] ± 4E is at most K(ζM + E) in size: two neighbouring intervals expect the same number of nodes up to ζM, with the same average up to ζ. So |η| ≤ K√Λ(ζ + E/M) ≤ ¼. ∎

**Children.** Stretch j of F runs from t_j to t_{j+1}. A child of v ∈ g_j is drafted in stretch j with chance θ_v and in stretch j−1 with chance 1−θ_v, evenly, at the end opposite to v. In the last stretch, j = J−1, which begins with the last moment: each end with chance ½ (children of g_{J−1} with their share θ, those of the extra nodes with chance 1). So in every stretch j < J−1 both ends expect the same, x_j; in the last one both expect half of the rest. That is "the same Π for both ends".
For each child family G choose by the lemma, with prefix sums of u/√(rΛ) and uuᵀ/(rΛ) for low and high children (at most K families of rows; cells: each stretch cut into cells expecting at most one node). This is (2) for G.

*(3) and the size, for G.* Let a be linear on G with average a² equal to 1. A(v) = Σ of a(V(c)) over the children c of v in G is linear in V(v), and so are f(v), their number, and Σ a(V(c))². By (1) for F, with f̄ the average of f: f ≤ Λf̄ and Σ_c a² ≤ Λf̄, so |A| ≤ Λf̄. By (4), (3) for F: x_j(A) = M(average A ± KζΛf̄), x_j(f) = Mf̄(1 ± KζΛ), and the same for Σa². So per child the average of a is the average over G up to KζΛ, and likewise for a². That is (3) for G, with ζ worse by a factor KΛ, once per layer.
As f is somewhere ≥ 1, f̄ ≥ 1/Λ, so each stretch expects at least M_F/(2Λ) ≥ M_GΛ^K children at each end. ∎

**Times.** Now from the bottom up. The *length* of stretch j of F is the number of nodes the plan puts there: 2x_j(1) (nodes of F itself, counted by shares; in the last stretch x_{J−1}(1) + the extra ones), plus, for every child family G of F, the sum of the lengths of those stretches of G that lie in it, or, if G has no child families, the expected number of nodes of G in it. All stretches of a top family together get the time from 0 to n′, scaled; the stretches of G inside a stretch of F fill it completely, scaled. A node of a family without child families stands at its drafted place.
*So every family uses its share of every stretch at a constant rate, and all rates together are 1:* **the plan's amount before time y is exactly y**, for every y. (5)

## 5. The count

**(6) Drafts and moments agree.** *At each end, the number of nodes of G placed before y differs by at most Λ^K·M_G from the number that would be there if the nodes of G expected in each stretch of F were spread evenly over that stretch in time.*
*Proof.* A node moves to a moment at most one interval away: K·M_G nodes. It remains to compare, in a stretch of F, the times of the moments t_q of G with their drafted places. The time is the fraction of the plan's amount of G and everything below G that comes before t_q. Take a family H below G, reached through the chain G = G₀, G₁, …, G_m = H. By x_p + x_{p−1} = Σ_{g_p}V and (4), sums of 2x_p up to a moment equal P_low + P_high there up to KE units, *without adding up*; and the moments of G are moments of all G_i. So for a ≥ 0 linear on G_i the sum of 2x_p(a) over the stretches of G_i before t_q is twice the expected amount Π(a), up to KE·√(average a²) ≤ Λ^K·average a, and Π(a) for G_i is the sum of x(A) for G_{i−1}, A = the sum of a over children. Going up the chain, the plan's amount of H before t_q is 2Σ_{q′<q} x_{q′}(number of nodes of H below), up to Λ^K times the average number below a node of some G_i, and by f̄ ≥ 1/Λ this is at most Λ^K times the average number below a node of G. Add over the at most K families H: the amount before t_q is 2Σ_{q′<q}x_{q′}(mass), up to Λ^K average masses. By (4), (2) this is 2Π(mass) up to as much, and Π is linear in the stretch of F. So times and drafts differ by the time in which Λ^K nodes of G are expected. ∎

**Real against planned time.** Nodes in families with child families come in groups of at most KM; by (4) and (6) the number of them before y differs from the plan's amount by at most Λ^K M; for families without children by ρ. Each end gets half. With (5): before the planned time y there are y ± δ nodes, y/2 ± δ at each end, **δ = Λ^K**, the largest M included. Then number the nodes in the order of planned time. With U in front, all numbers and all times are the planned ones up to K(δ + |U|).

**Slots against tags,** for a child family G of F. A child with its parent at t_j and its own place at T, at the opposite end, has planned slot (t_j + T)/2.
* *If the children were spread evenly over their stretches:* in stretch j the children of g_j have slots from t_j to the middle, those of g_{j+1} from the middle to t_{j+1}, x_j(f) each, even; the tags are 2x_j(f), even over the stretch. **The same law.** In the last stretch: lone stretches, the same law.
* *Really:* by (2) and (6) each child's place is off by the time of at most Λ^K M_G children, its slot by half of that. The even slots have, up to a factor 2, the same density as the even tags here and in the next stretches (rates of G in neighbouring stretches agree up to ζ). So each prefix count of slots and of tags changes by at most Λ^K M_G. (A child may be placed before its parent, and in the last stretch a child at its parent's end may come up to Λ^K M_G children too early; both are harmless, the latter are given up.)
* *Top families:* parents at 0 up to |U|, children even over all time, half at each end: a lone stretch.
* *Given up:* edges inside U; for each component all edges to U but one. At most |U|.

Sum over at most K families: planned slots and tags below any x differ by at most K(δ + |U|). Planned tags below x are x ± δ, so moving slots and tags by K(δ+|U|) changes the counts by as much. By the counting lemma the error is at most K(|U| + Λ^K), where |U| now includes Z: at most K(|U| + n^{Kβ}). K in the exponent depends on D only. Choose β with Kβ ≤ ε. ∎

**What is missing for a power of log n.** Sections 4 and 5 use only: at most R families, each regular with Λ, and |Z| small. The error is then at most K(|U| + |Z|) plus a power of Λ·R·log n, for fixed D. So it would be enough to prove

> **Families question.** Can the families of Lemma 1 always be found with Λ, their number and |Z| all at most a power of log n?

For D ≤ 3 yes: UNEVEN. The first open case is hubs, kids and grandkids with leaves. The repair process above gives (power of log n)^{number of families}. I tried, without success: one potential for all families together; nested cores (they do shrink monotonically, but the difference of two cores need not be regular); splitting the hubs instead of throwing them out (the families then number a power of log n, but hubs of different sparseness have to be placed in groups at the same moment). I have no example against it.

## 6. The plan run on real trees

[`every_depth.py`](every_depth.py), `sh every_depth.sh` (two minutes), [output](every_depth.out). One family per layer; the same number of nodes in a group in all or nearly all layers, chosen by hand; shares from a linear program; rounding and order by balanced halving. The loads of sibling nodes go together, so that parents differ much. It asserts the shares and that every number occurs once; the error is counted from the edges. It does not test Lemma 1. "Control": all shares ½, no balancing.

| layers below the root | children per node, layer by layer | n | error | control | √n |
|---|---|---|---|---|---|
| 4 | 4–8, 4–8, 4–8 | 82,337 | **54** | 56 | 287 |
| 4 | 4–8, 8–16, 40–80 | 1,405,900 | **68** | 85 | 1186 |
| 5 | 3–6, 3–6, 3–6, 3–6 | 170,430 | **79** | 69 | 413 |
| 5 | 3–6, 3–6, 3–6, 30–60 | 1,370,884 | **74** | 92 | 1171 |
| 6 | 2–4, five times | 119,055 | **82** | 92 | 345 |
| 4 | 250–2000, 1–4, 1–3 | 1,067,594 | **151** | 395 | 1033 |
| 4 | 500–4000, 1–3, 1–2 | 2,294,391 | **157** | 1293 | 1515 |

15 runs, no failure in the final batch. **With 15 nodes per group and end the error stays between 53 and 92 for n from 81,000 to 1.4 million; it grows with the group size** (30 in place of 15: 98 in place of 54).
* *Where nodes have few children the control is as good:* an unbalanced group is then off by less than the group size. The balancing shows only in the last two rows, and there it is a factor 2.6 and 8.
* In earlier trials the linear program found no shares with groups of 10, and, before the order was improved, with large hubs. The proof needs far larger groups than any run here.

## 7. A lead, not attacked: deeper trees

* K(D, ε) is finite for all D, so D may grow with n, very slowly, and the error stays below n^ε. How slowly was not computed.
* *Paths.* A tree of any depth whose layers are paths, or trees with few edges open at a time, should fit: such a piece is walked, as in [`even_branches_B`](../../notes/proofs/even_branches_B_31dec.md), and need not be spread. A "layer" would be a set of such pieces, all hanging at pieces of the layer above. By heavy paths every tree has at most log₂ n + 1 layers of paths.
* *What stands in the way:* (a) K(D, ε) at D = log₂ n: M must grow by a factor Λ^K per layer, so the error is at least Λ^{KD}; even with Λ = (log n)^K this is n^{K log log n}, useless. The loss per layer would have to be a constant factor, or additive. (b) A path in a layer is not placed at one moment: its nodes, and what hangs there, stretch over time, so shares would have to balance pieces that overlap. (c) The families question.
* For depth D with (log n)^{K_D} and a cut into parts of small depth, one would trade |U| against depth, as in [`every_tree_B`](../../notes/proofs/every_tree_B_31dec.md); I did not work this out.

## 8. Prior work

As in [`UNEVEN.md`](UNEVEN.md), section 8; no new search. Families that run through all time and repairs paid for by a determinant: the helm's sketch in the brief. New here: moments that are shared by all layers, lengths of stretches defined from the bottom up, the dictionary-order count of the repairs.

## 9. Where to attack

1. Lemma 1: that V of a family does not change while no earlier family is cored again; and that sets P_i keep what was thrown out when a later part of the list is run afresh.
2. (4) with the parents' stretches: the slope of Π changes at a moment, and r there.
3. (6): the errors along the chain G₀, …, G_m, and that they do not add up over moments.
4. (3): ζ gets worse by KΛ per layer; the order in which the exponents of M are chosen.
5. The last stretch, in every layer: it lies in the last stretch of the layer above.

## Words

| word | plain meaning | example (figure) |
|---|---|---|
| layer | all nodes at the same distance from the root | one colour |
| family | nodes of a layer among which no quantity sits on a few nodes only | here: a whole layer |
| V, mass | the list of quantities a node brings along; the number of nodes below it, itself included | hub 1 in the tree: 2 children, 2 grandchildren, 4 leaves |
| leverage | the largest part of a total (of squares) that one node can hold | |
| core, coring | throwing out nodes of too large leverage | |
| spoiled | a total has dropped by a factor above n^β because nodes left | |
| moment, group | a time at which many nodes are placed at once, all at one end | one upright mark on the left |
| stretch | from one moment of a family to its next | |
| share θ | the part of a node's children that goes into the stretch after it | |
| draft | the place first given to a node, before it moves to a moment | |
| unit | an error measured in typical nodes of the family | |
| lone, shared stretch; given up | as in UNEVEN | |
