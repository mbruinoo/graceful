# Referee A: CORNER.md (pages at 4efe76a), 31 Dec 2026

**Verdict: stands after three small repairs (§4 two, §5 one).** No counterexample found. Proposition 2 also rests on STAGE (unrefereed), which was read only where CORNER uses it. Own program: [`work_corner/corner_ref.py`](work_corner/corner_ref.py).

## §1, moving the origin: stands
P uses lengths N, …, N−2T+2; afterwards place v is length N−2T−v and u+u′ = v. STAGE §§1–4 uses numbers and places only through x+y = z, relative ranges, and lengths kept apart from the short ones. An old number enters only as the g of an end node (place g+y, or short length |g−y|), and Typical allows negative shifts. No kept leaf, dedicated range or core number needs 0 or lies below it. The tiling sum ΣU = 1 is used for t > 0; u = 0 is taken by (b). Stages before j₀ exist only as coin labels, used up by (b). "s ≤ N/100" still separates short lengths from N−2T−v, T being a constant.

## §2, Lemma 5: stands
At most n/C₁ long stretches, so some part has at least δC₁/2 nodes of R (n ≥ C₁). A tree of that size and degrees ≤ Δ has a path of K+2 nodes. Its K inner nodes are branch nodes, and the two ends give room to fix the parity. m₀ = (K+1)(C₁+1)+1 works, for n ≥ m₀.

## §3 (a), (b): stands
(a): distinct slots have distinct depths at one end, their neighbours are distinct and non-adjacent (tree), each earlier step spoils at most two slots, and about 49s₀² are available. (b): O(s₀) spoiled values against 2s₀² choices; far edges exist for bounded Δ and n large. The bound "≤ 4s₀ elements, all ≥ s₀²−1" holds. (b) puts its edges anywhere far from B; where later parcels run does no harm in (b) itself, but see §4(i).

*Run:* s₀ = 4, 6, 8, five runs each, on combs, trees with bare paths of 9 nodes, and a path with a balanced binary tree hanging at its end: all succeed. Checked: all numbers and lengths distinct, places −1…s₀−1 and the chosen early numbers used, at most 4s₀ far elements. "One node with very many short branches" is outside the statement (degrees ≤ Δ); there (b) runs out of far edges, as expected.

## §4, the order: two small repairs
**(i) X can have many edges into ∂B.** "Every beginning of s nodes of X has at most C√s edges out" is not shown. Lemma 2 applied to B₀ counts edges inside B₀ only. B₀ can be joined, through ∂B, to every component of B, and B has about s₀ components (P with its neighbours, and each edge of (b)). So up to about s₀ nodes of X have a neighbour outside the window. By STAGE 4.1 they are end nodes, and nothing stops Lemma 2 from putting them all in stage j₀, where at most s₀^(0.61) are allowed and there are about νρ^(Δ+1)s₀ choices. In the binary-tree example the largest component of T−B−∂B has 3, 5, 7 such edges for s₀ = 4, 6, 8 (one less than the number of early numbers).

*Repair.* Let S be the smallest subtree containing B, and Z the nodes outside B with three or more neighbours in S; |Z| is less than the number of components of B. Let W be B ∪ Z together with all their neighbours, and take B₀ as a component of T−W (not T−B−∂B). Such a component has at most 2 edges to W: if it meets S, it meets it in a stretch with two S-neighbours, and it has no other neighbour in W (such a w would be next to some b in B ∪ Z and to a node of S, hence on S); if it misses S, it hangs by one edge. |W| = O(Δ|B|) is constant, so the pigeonhole for leaves is unchanged up to constants. After the repair the maximum in all runs was 2. Z and its neighbours are placed with the rest.

**(ii) The path in Lemma 2 does not enter only by its edges out.** It also sets the smallest level of the halving, and (b) of Lemma 2 is stated only for s ≥ C′m. With m = |B ∪ X|, which is about T₁, that says nothing about leaves in the first C′T₁ nodes of the rest, exactly at the change from X to the rest.

*Repair.* For the rest, halve down to levels of about √T₁ nodes. The recursion for pieces and open edges works at any size; the first √T₁ nodes, in any order, add O(√T₁) open edges; the leaf share drifts by O(T₁^(−1/4)). For X (one node as path, where "m large enough" is not met) stop at √s₀ nodes. Prefix counts are then fair up to the usual square root, so a window of s^(3/4) nodes that straddles the change, however unevenly, has share at least δ/2−o(1).

The rest of §4 stands: the leaf pigeonhole, C(√s+√T₁) ≤ 2C√s, and ∂B as end nodes at s ≥ T₁ ≫ T⁴, where y−i > s_{j+1} and y+i ≤ 4s.

## §5, the state: stands, one small repair
* Points 1–4 hold. Point 2 has room also for the at most o(s₀) repairs of stage j₀.
* Point 5: slots are needed only for left-over **places**. In STAGE 4.4 left-over numbers, and the switches, use kept leaves of the **current** stage with core parents, and these exist in stage j₀. A left-over place z gets the number z+i ≥ s₀², not due now; at least 40s₀² slots remain.
* *Add one line:* a neighbour of a slot used in (a)-type repairs in stage j₀ is taken out of the order (it is in the rest, not in X). Its other neighbours then have a placed neighbour; there are fewer than s₀ such, and they come only at s ≥ T₁.
* *Counts.* "The components of the start do not enter" is not literally right: when one of them is later joined to another, an edge is used with no new node. There are at most about s₀+2 such joins, all at s ≥ T₁, so they are far below √s and do no harm. At the two ends separately: (a) puts all its s₀+1 numbers on one end and they may fall in one stage, but that stage has s ≥ s₀²/4, so they are at most 4√s and the surplus move absorbs them. Early stages: parcels and independent coins balance as in STAGE §3.

## §6, order of the constants: stands
Δ, δ; the constants of STAGE; s₀; K, C₁, T, B; T₁; n. Nothing earlier depends on a later one. The old shifts −i, up to T, enter typicality only at s ≥ T₁. The start takes at most 4s₀ elements from dedicated sets, which are much larger at every scale that reaches them. With repair (i), Z is bounded by |B| and adds no new dependence.
