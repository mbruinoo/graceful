# The opening for every mixture of degrees (reader B, 1 Jan 2027 UTC)

*The fit (§§7 to 10) is now proved as part of [the middle case](middle_case_B.md) §§3, 7, 8, with ω fixed in advance.*

**Two statements, judged apart.**

| | says | verdict |
|---|---|---|
| **1. Lemma O2** (§§2 to 6) | in every large tree with a fixed share of leaves and of non-leaves, the S longest lengths can be placed first, S a fixed share of n, with room left for repairs; no gap in the degrees is asked for | **holds**; a complete written argument, by hand, about trees and numbers only |
| **2. The fit** (§§7 to 10) | this opening can take the place of §13.3 in Folz's proof for large trees, parity included, with constants chosen in one direction | **holds under two assumptions**, named in §7: supplies and contacts. It takes Folz's §§2, 4, 14 to 16 as given |

Why it matters: Folz chooses his hubs at a gap in the degrees, and that is where the size of "large enough" becomes a tower ([why](../no_gap_in_degrees.md)). Statement 1 removes one of the two places that ask for it. Statement 2 says what is still needed before the tower is gone. It is not gone yet.

**Status:** one AI reader wrote this after [version 2](opening_v2.md) and its [referee](../../tools/meet/referee/opening_v2_A.md). No mathematician has read it. The arguments changed here (§11) were read by a [fresh reader](../../tools/meet/referee/opening_fresh.md): no gap in §§2 to 6. **Lemma O2, with its clause on one feeder: Proved (1 Jan 2027).** The fit (§§7 to 10) is not: it needs the repairs F1 (ω fixed in advance for each g and route) and F2 of that report, which go into the joined page. No step is machine-only; the [programs](../../tools/meet/referee/check_opening_B/) only test.

**Method and credit.** F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§13 to 16 (read only): the frame, feeding from hubs, the route along long paths, the rule ⌊3i/4⌋, forced nodes placed at once, the order of the finish. Referee A ([first report](../../tools/meet/referee/opening_A.md)): the parity example, the even start, hubs put in alternately, fed pieces of bounded size. Referee of version 2: the two rounds for parity. Ours: three routes whose ranges overlap, the count of what hangs on hub neighbours, the start from five nodes, balls and the set D.

![a real tree with its opening coloured, and its linear diagram](../../figures/opening_all_degrees.png)

*A real tree with 20 nodes ([script](../../src/figs/opening_all_degrees.py)); coloured: the 13 longest lengths, by route B with start 1. Far too small for the lemma; it shows the moves.*

## 1. Words

N = n−1. **Left a** is the number a, **right b** is N−b. An edge from left a to right b has **place** a+b: its length is N−(a+b). A place is **paid** when it has its edge. All O(·) in §§2 to 6 are written out.

| word | plain meaning | example |
|---|---|---|
| busy; B | degree above g; the set of busy nodes | |
| F, component, distance | the tree without busy nodes, its pieces, distance inside them | |
| touching | not busy, next to a busy node | a leaf at a hub |
| good | touching, and its component has only this one edge to busy nodes | |
| light, heavy | degree at most g^(1/3); above | |
| E | nodes that must become sites, given in advance | every hub |
| site | a node placed early on a low left number | |
| forced | made a site because two of its neighbours are sites | |
| feeder | a busy site whose neighbours fill right numbers in order | |
| slot | a right number, when its turn comes | |
| centre, fresh slot | a node of F placed in a slot without an edge to the feeder; that slot | node 16 in the picture |
| spare | an unplaced neighbour, kept for later, of a placed node | |
| jump | the places skipped when the feeder changes | feeder 1, then 4: three places |
| filler | a node put into a slot with no edge yet | |
| X, Y, S, M, H | filled left and right numbers; S = X+Y; M = N−S; H = M+1 | |
| local number | the number minus X | |
| inner number | used, local number from 0 to M | |
| offer; can pay | a member of one named set 𝒪 of placed nodes with a spare; it can pay a place if the number this needs for its spare is unused | |
| fed component | a component that got a node by feeding or as filler in route A | |
| ball | the nodes placed on one path or round one centre, with all nodes up to two steps further | §3 |
| unplaced piece | §8: what the random selection left out | |

## 2. Lemma O2

> **Lemma O2.** *Let 0 < η < 1/2, 0 < δ < 1, 0 < c₀ < 1. There are numbers g₁, K₁, V, C and q > 0, depending on these only; for each small enough α > 0 there is θ > 0; and for these the following holds when n is large.*
> *Let a tree have at least ηn leaves and at least ηn non-leaves, and let E be any non-empty set of at most θn nodes. Then there are a set of sites that contains E, a set of placed nodes that contains the sites, with different numbers, and S = X+Y with αn/2 ≤ S ≤ αn, such that*
> 1. *left 0, …, X−1 and right 0, …, Y−1 are used;*
> 2. *each place 0, …, S−1 is paid exactly once. Every other edge between placed nodes joins two sites; those lengths are different and below S;*
> 3. *for r ≤ H/2, of the r local numbers next to either end (0, …, r−1, or M−r+1, …, M) at most δr+C are used;*
> 4. *there is a set 𝒪 of Q ≥ qS placed nodes, each with its own unplaced spare. For each j ≤ S/10 at least half of them can pay place S+j, and a spare put there has no other placed neighbour;*
> 5. *there are at most c₀δ²Q sites, with local numbers from 0 to at most c₀δ³Q; local number 0 is used; a node that is no site has at most one site as neighbour;*
> 6. *the j-th node of E in order of decreasing degree has local number at most 20jΛ′, where Λ′ depends on δ only;*
> 7. *if E contains all nodes of even degree, then every site has an even number;*
> 8. *every placed node that is no site lies in a fed component or in a ball. A fed component has at most K₁ nodes, no busy node, no site, and one edge to the outside, which goes to a feeder. There are at most S balls, of at most V nodes each; a ball is connected, has no busy node and no site, and its nodes have degree at most g ≤ g₁. Different balls are disjoint, and no edge joins two of them. All neighbours of a placed node of a ball lie in the ball.*
>
> ***One feeder on local 0.*** *Let σ > 0 be given too, and let the constants depend on it. If a node h has at least σn neighbours that are no leaves and have degree at most 320/η, then h can be the only feeder, with local number 0.*

*Why E is not empty:* only so is local number 0 used in route C.

## 3. Constants, routes, sites, balls

1. L ≥ max(64, 5/δ), a multiple of 4. Λ′ = 30L. Λ ≥ 2/δ, whole.
2. g₀ so large that every g ≥ g₀ satisfies: g ≥ 2·10⁶L², g ≥ 5·10⁴L²/(c₀δ³), g^(1/3) ≥ 10⁴/η, and ρ := ηg^(2/3)/512 is at least 400Λ′/δ and at least 10³Λ′/(c₀δ³). With σ: also g₀ ≥ (320/η)³ and g₀ ≥ 100/σ.
3. g is one of g₀, g₀³, g₀⁹, … (at most 128/η+1 of them) for which the nodes of degree in (g^(1/3), g] have total degree at most ηn/64. It exists: these ranges are disjoint, and all degrees add to less than 2n.
4. K = 128Λ+1, D₂ = ⌈16g^(K+1)/η⌉, ℓ = 40(K·D₂+2), s′ = ηg^(−2ℓ), K₁ = 100/s′, V = 3ℓg².
5. α small after all these (and σ); θ small after α.

g depends on the tree but takes finitely many values, fixed in advance. In the lemma take the largest g₁, K₁, V, C and the smallest q, α, θ over them.

Every busy node has degree above g, so |B| ≤ 2n/g. Let R₀ = Σ(degree−1) over the light good nodes.

| route | when |
|---|---|
| **C** | busy nodes have total degree below s′n |
| **A** | otherwise, if R₀ ≥ ηn/64 |
| **B** | otherwise |

**Count 1.** *At most 2|B| touching nodes, with at most 2|B| edges to B, are not good.* Shrink each component to a point. The result is a tree, so the numbers a_c of edges from component c to B satisfy Σ(a_c−1) ≤ |B|−1. Touching nodes that are not good lie in components with a_c ≥ 2, and then a_c ≤ 2(a_c−1). ∎

A component has at most one good node. That node **may be fed** if its component has at most K₁ nodes and none of E. This excludes at most (1/K₁+θ)n good nodes.

**Sites.** List the feeders (routes A, B; in any order) and the nodes of E by decreasing degree. Put in a feeder, a node of E, a feeder, a node of E, and so on, leaving out repetitions. After each, as long as a node has two neighbours among the sites, make it a site (*forced*).

* *A node put in by choice has at most one earlier neighbour; a forced node has exactly two, one from before the last choice and one from after.* Before the last choice it had at most one. The sites added since are connected, so two neighbours among them would close a cycle.
* *Fewer are forced than chosen.* The sites span a forest, and each forced node adds two edges.
* *Numbers.* Each site takes the first multiple of Λ′, as local number, that is unused and gives new and different lengths to its earlier neighbours. With i ≥ 1 earlier sites at most 5i−3 multiples are excluded: i used; at most 4(i−1) that repeat one of the at most i−1 lengths; one midpoint. So the number is at most 5iΛ′. The first site gets 0.
* *Order.* Before the r-th feeder at most 2(r−1) nodes were chosen, so at most 4(r−1) sites are there. **Feeding is done in order of increasing numbers**; sorting does not raise the r-th number. So the r-th feeder used has local number at most 20(r−1)Λ′. Before the j-th node of E at most 2j−1 were chosen: this is item 6. A node forced before its turn keeps its number and is skipped later; it had fewer earlier sites, so the bounds stand.
* *No site lies in a component of a node that may be fed,* if the node's one busy neighbour is all it touches: none is chosen there, and the first forced one would need two edges to sites, while the whole component has one edge to the outside.

After closure a node that is no site has at most one site as neighbour (item 5).

**Balls.** For a placed centre c: all nodes at distance at most 2. For the start of route B: the nodes q₁, …, q₅ (in start 2 also q₆) and all their neighbours. For a path of route C: all nodes at distance at most 2 from it. In each case the nodes that may be placed (c and its neighbours; the q's; the path and its neighbours) are not touching, so their neighbours are not busy and lie in the ball.

## 4. Route B

Busy nodes have total degree ςn ≥ s′n, so |B| ≤ ςn/g; and R₀ < ηn/64.

### 4.1 Choosing the pieces

Let W be the non-leaves that are neither busy nor touching, and W° the nodes of W with no touching neighbour.

**Count 2.** *|W°| ≥ 0.9ηn and |W∖W°| ≤ ηn/25.* Touching non-leaves: fewer than ηn/64 light good ones (each counts at least 1 in R₀), at most 2n/g^(1/3) heavy ones, at most 4n/g others. Busy nodes: at most 2n/g. So |W| ≥ 0.98ηn. Nodes of W next to a touching node u: at most R₀ < ηn/64 for light good u, at most ηn/64 for heavy u (choice of g), at most 2|B|g^(1/3) ≤ 4n·g^(−2/3) for the rest. ∎

Let S = ⌊αn⌋, α ≤ min(s′, ηg^(−13))/1000, and θ ≤ α/(4g).

1. **Centres.** Choose 4S nodes of W°, pairwise at distance at least 10, one after another. Each excludes at most 2g⁹ nodes. A centre has at least two neighbours; fix two as its spares.
2. **Usable neighbours** of a busy node: good, may be fed, no centre in the component. Edges from busy nodes to other nodes number at most 2|B| (to busy nodes, counted at both ends) +2|B| (Count 1) +(1/K₁+θ)n+4S ≤ ςn/20. Busy nodes with fewer than half their neighbours usable have total degree at most ςn/10. So those with at least half usable have together at least 0.85ςn ≥ ςn/3 usable neighbours, far more than 3S.
3. **Feeders:** one of these nodes with at least 3S usable neighbours; or, if there is none, several with 3S to 6S together. Each has more than g/2 usable neighbours, so k ≤ 12S/g+1. Put in the sites (§3). Chosen: at most k+θn ≤ 13S/g+1. So there are **at most 27S/g sites**.
4. **Discard** each centre at distance at most 4 from a site that is not busy. Each such site has at most one centre that near. At least 3S centres are left.
5. **The start:** a path q₁q₂q₃q₄q₅ of nodes that are neither busy nor touching, with q₂, q₄ ∈ W°, all at distance at least 10 from the centres left and from the sites that are not busy.

*Proof of 5.* Take from W° the nodes within distance 12 of such a centre or site: at most 5S·2g¹² ≤ ηn/10. Call the rest W₁. So |W₁| ≥ 0.8ηn and |W∖W₁| ≤ 0.14ηn. Suppose no node has two neighbours in W₁. From v ∈ W₁ walk in the tree to a busy node, and let c be the first node outside W₁. The node before c is in W°, so c is neither busy nor touching; and c is no leaf, as the walk goes on. So c ∈ W∖W₁. At most two nodes come before c, since the middle one of three would have two neighbours in W₁. Now c has at most one neighbour in W₁, and that one has at most one. So each c belongs to at most two v, and |W₁| ≤ 2|W∖W₁| ≤ 0.28ηn, false. Let q₃ have neighbours q₂, q₄ ∈ W₁. They are no leaves, so they have further neighbours q₁, q₅. As q₂, q₄ ∈ W°, none of the five is touching, and none is busy. ∎

Drop the usable neighbour in this component, if there is one. Every feeder keeps at least m = g/3 usable neighbours, and all together keep more than S.

*If E contains all nodes of even degree:* q₄ is no site, so its degree is odd and at least 3. Let q₆ be a third neighbour of q₄. It is neither busy nor touching.

*The balls of §3 are as in item 8.* No site is in a ball or next to one, unless it is busy and next to an outermost node: centres have distance at least 5 from sites that are not busy, the q's at least 10. Two centres are at distance at least 10, and the q's at least 10 from centres; so balls are disjoint, and an edge between two would give a shorter way.

### 4.2 The placement

| start | q₁ | q₂ | q₃ | q₄ | q₅ | X | first feeder | places paid | node on right 1, its spare |
|---|---|---|---|---|---|---|---|---|---|
| 1 (usual) | later | right 1 | left 0 | right 0 | left 2 | 1 | left 1 | 1, 0, 2 | q₂, q₁ |
| 2 (E has all even nodes) | left 3 | right 0 | left 0 | right 1 | left 1 | 2 | left 2 | 3, 0, 1, 2 | q₄, q₆ |

Y = S−X. Each feeder gets an interval of slots, from right 2 on, one slot per usable neighbour. Let p(y) be the number (not local) of the feeder of slot y; it never decreases. For the r-th feeder, r ≥ 2, we have y ≥ (r−1)m, so

> p(y) ≤ 2+20(r−1)Λ′ ≤ εy, with ε = 2000L/g ≤ 1/(1000L).

* **Ordinary slot y:** a usable neighbour of the feeder; it pays y+p(y). The first slot pays place 3, or 4, the first one open.
* **Jump:** if the feeder changes before slot y, the places y+p_old, …, y+p_new−1 are skipped. All jumps up to slot y have at most p(y)−X places.
* **Fresh slots.** For i ≥ 1 put a centre on right vᵢ ∈ [Li, Li+L/4); let v₀ = 1. Pay its slot's place vᵢ+p(vᵢ) with a spare of the node on right v_j, **j = ⌊3i/4⌋**, put on left xᵢ = vᵢ+p(vᵢ)−v_j. Here j < i. Each j ≥ 1 is used at most twice, and twice only if 3 | j; j = 0 is used once. So a centre with 3 ∤ i keeps one spare from this rule.

*Choice of vᵢ,* made when slot Li is reached. If some slot v of the window has v+p(v) ≥ S, or lies beyond Y−1, there is no fresh slot here or later. Since i−⌊3i/4⌋ = ⌈i/4⌉, xᵢ is within L/4 of L⌈i/4⌉+p(vᵢ). So it is at least L/2 from earlier ones with another ⌈i/4⌉, and above 3. As vᵢ runs through its L/4 ≥ 16 values, xᵢ strictly increases, in at most two runs of consecutive numbers, each shorter than L/4 (m > L: at most one change of feeder). Excluded: at most 3 values with the same ⌈i/4⌉; at most 2 sites (distance Λ′); at most 2 numbers of earlier jumps (distance L). That leaves a choice. ∎

*Jumps.* A skipped place h < S at slot y ≥ m is paid by the kept spare of a centre vᵢ ≤ y/2 with i ≥ 1, 3 ∤ i, not used for a jump before. The spare goes on left h−vᵢ, which must be no site and at distance at least L from the earlier jump numbers. There are at least (2/3)(y/(2L)−5/4) ≥ y/(4L) such i. Excluded: per earlier jump number one i as used and at most three for distance, in all at most 4εy ≤ y/(250L); and one per site in [h/2, h], at most h/(60L)+1. Together this is less. The number is at least y/2. All xᵢ chosen so far are at most y/4+5L/4+ε(y+L) < y/2, so they do not meet it; later xᵢ avoid it by their choice. ∎

*End.* Only places below S are paid. From the first slot with y+p(y) ≥ S up to slot Y−1 put fillers: unused centres. Since p ≥ X, every place below S is paid at a slot below Y; and at most p−X ≤ εS fillers are needed. Fewer than S/L+εS+2 ≤ S centres are used in all. ∎

*Edges.* A fed node has one edge out of its component, to its feeder. A spare is placed while all its other neighbours are unplaced. By §3 there is no edge between two balls, or from a placed node of a ball to a site. So there is no edge but those named.

### 4.3 Items 1 to 8

(1), (2) by construction. (3) Right: all used numbers are in the filled end. Left, among the first r: at most 1+r/Λ′ sites, one of left 2, 3, at most 4r/L+1 numbers xᵢ, and at most 2εr+2 jump numbers (each is at least half its slot). Together at most 5r/L+C ≤ δr+C. (4) **𝒪 = the centres on right vᵢ < S/5 with 3 ∤ i whose kept spare was not used for a jump.** They are at least 2S/(15L)−1−εS ≥ S/(10L). For place S+j the spare needs a left number in [0.8S, 1.1S]. All xᵢ are below that. Jump numbers and sites block one offer each: at most εS+27S/g ≤ Q/2. (5) 27S/g ≤ c₀δ²S/(10L), and 5·(27S/g)·30L = 4050LS/g ≤ c₀δ³S/(10L), by g ≥ 5·10⁴L²/(c₀δ³). (6) §3. (7) Start 2 has X = 2, and Λ′ is even. (8) §4.1. ∎

## 5. Route A

Here R₀ ≥ ηn/64. A node is **rich** if it is light, good, no leaf, and may be fed. Leave out the nodes that may not be fed: at most g^(1/3)(1/K₁+θ)n of R₀. Leave out the busy nodes with fewer than ρ rich neighbours: at most (2n/g)·ρ·g^(1/3) = ηn/256 of R₀. At least ηn/128 is left, so at least ηn/(128g^(1/3)) rich nodes. Let S = ⌊αn⌋ be at most a tenth of this, and θ ≤ α/(8ρ). Feeders: one busy node with at least 3S rich neighbours, or several with 3S to 6S together. So k ≤ 6S/ρ+1, and there are at most 2(k+θn) ≤ 15S/ρ sites.

**X = 0, Y = S; the first feeder is on left 0; only rich nodes are fed,** from right 0 on. The feeder of slot y has number p(y) ≤ 20(r−1)Λ′ ≤ 20Λ′y/ρ ≤ δy/20. Slot y pays y+p(y).

*Jumps.* A skipped place h < S at slot y is paid by a fed rich node on right u ≤ y/2, not used for a jump before, with one of its spares on left h−u, if this is unused. There are at least y/2 such u. Excluded: at most p(y) as used, p(y) by earlier jump numbers, h/(2Λ′)+1 by sites. *End:* from the first slot with y+p(y) ≥ S to slot S−1 at most p fillers are needed. A filler is a further neighbour of a rich node of a feeder that gets no slot, each from another component; there are at least 2S such rich nodes.

*Items.* (1), (2) by construction; every component used has one edge out, and no two placed nodes in it are joined but by the paid edges. (3) Left: at most 1+r/Λ′ sites and 40Λ′r/ρ+1 ≤ δr/10+1 jump numbers. (4) 𝒪 = the fed rich nodes on right u < S/5 not used for a jump: at least S/5−δS/20 ≥ S/10. Blocked: at most p plus the number of sites, less than half. (5) 15S/ρ ≤ c₀δ²S/10, and 75Λ′S/ρ ≤ c₀δ³S/10. (6), (7) §3; Λ′ is even. (8) The components of fed nodes and of fillers' parents are the fed components; there are no balls. ∎

*One feeder on local 0* (routes A, B). h is busy, since σn > g, and busy nodes have total degree at least σn > s′n; so route C does not occur. Of its σn neighbours in question at most 4n/g are not good and at most (1/K₁+θ)n may not be fed. None is busy, all are light and no leaves. In route B at most 4S+1 more are lost to centres and start. So at least σn/2 > 3S+1 are usable, or rich, if α is small against σ. Take h alone as feeder and put it in first. There are no jumps and no fillers, and every count above holds with k = 1. ∎

## 6. Route C

F has at most s′n+1 components, all its degrees are at most g, and at most s′n nodes are touching. There is no feeder; the sites are E and the forced nodes, at most 2θn.

**Paths.** A leaf of the tree has degree 1 in F unless it is touching. So F has at least (η−s′)n nodes of degree 1. In each component with an edge the sum of (degree−2) is −2. So F has at least ηn/(2g) *branch nodes* (degree 3 or more in F). Root each component. Leave out a branch node a if

* fewer than ℓ+1 nodes, or fewer than K branch nodes, lie above it: at most (s′n+1)·4g^(ℓ+1);
* one of the K stretches a → a₁ → … → a_K between consecutive branch nodes upward has more than D₂ edges: at most n/D₂ stretches are that long, each below at most 2g^K branch nodes, so at most ηn/(8g);
* a or one of the next ℓ+1 nodes upward is within distance 3 of a touching node: at most s′n·4g^(ℓ+4); or within distance 4 of a site that is not busy: at most 2θn·4g^(ℓ+5).

At least ηn/(4g) are left. The nodes a₁, …, a_K lie within K·D₂ ≤ ℓ/40 steps of a, and at least 64Λ of them have distances of one parity. Start the path at a or one step above, so that these are on even positions (from 0), and take ℓ nodes upward. So 64Λ branch nodes are on even positions below ℓ/20, each with a neighbour off the path: its spare. Take t such paths, pairwise at distance at least 10, one after another; each excludes at most 4ℓg^(ℓ+10) starts. Let t be the largest even number with 1.1ℓt ≤ αn; α is small enough for all these choices.

**Placement.** λ = ℓ/2, X = λt. The even positions, one path after another, get left 0, …, X−1. Start with the first node on left 0 and x = y = 0. The place in turn is h = x+y.

* If right y is used, pay h *separately* and raise y.
* If not, the next path node goes on right y and pays x+y. If x = X−1, stop, with Y = y. If the path goes on, its next node, left x+1, pays x+1+y. If left x+1 starts a new path, that place is paid separately. Raise x and y.

*Separately:* by the spare of a branch node on left u ≤ h/4, one of the 64Λ of its path and not used before, put on right h−u, at distance at least Λ from earlier such numbers.

**Count.** *At most U(h) ≤ 4h/ℓ separate payments come before place h, and none before place ℓ−1.* The first path pays 0, …, ℓ−2. Let h ≥ ℓ, and let the bound hold below h. Each new path comes after ℓ−1 more edges of a path: at most h/(ℓ−1) ≤ 1.01h/ℓ. The other payments happen because right y was used. At that moment y−x is the number of such payments so far, so y ≤ (1+4/ℓ)h/2 ≤ 0.505h. The number y came from an earlier separate payment at a place h′ with y = h′−u ≥ 3h′/4, so h′ ≤ 0.674h, and each y is met once. So U(h) ≤ 1.01h/ℓ+4·0.68h/ℓ < 4h/ℓ. ∎

*There is always a choice.* At least h/(2ℓ)−1/20 ≥ h/(4ℓ) paths have their 64Λ nodes at or below h/4, which is at most x. That is 16Λh/ℓ nodes. Each earlier payment excludes at most 2Λ of them: 8Λh/ℓ in all. And h−u ≥ 3h/4 > y, so the number is unused and still ahead. ∎

*Items.* (1), (2) At the stop places 0, …, X−1+Y are paid, which is S places: (ℓ−1)t by paths and U(S) separately. So (ℓ−1)t ≤ S ≤ 1.1ℓt ≤ αn, and S ≥ αn/2. Spares have all other neighbours unplaced; sites are at distance at least 5 from paths. (3) Right: right Y, and numbers at distance Λ: at most r/Λ+2. Left: 1+r/Λ′ sites. (4) 𝒪 = the unused ones among the 64Λ nodes of each path, on left u < S/5. At least 0.39t paths lie there, so at least 19Λt−4.4t nodes. Their spares go on the right, into [0.8S, 1.1S], where at most 4.4t numbers are used: less than half of Q. And q = 14Λ/(1.1ℓ) serves. (5) At most 2θn sites, numbers at most 10θnΛ′; θ is chosen after q and α. The first node of E has local number 0. (6) §3. (7) X = λt is even. (8) The balls are at distance at least 6 from each other and have at most 3ℓg² nodes; by the third exclusion they have no touching node, no busy node and no site. ∎

**This proves Lemma O2.** ∎

---

# Statement 2: the fit

## 7. What is claimed and what is assumed

> **Statement 2.** *Assume (S) and (K). Then Lemma O2, with E as below, can take the place of §13.3 in Folz's proof of his middle case (at least ηn leaves and ηn non-leaves); §§14 to 16 go through with the changes of §§8 to 10, parity included. All constants depend on η only and are chosen in one direction, in at most four lists.*

**(S) Supplies.** *For any sites and removed nodes with losses (number of sites, plus the degrees of the removed nodes) at most ηn/200:* windows are a fixed share of n, with no removed node as neighbour; this share and their degree bound are fixed before g. The exchange nodes together have a fixed share of n as the *sum of their mobile degrees*, their leaves are a fixed share of n, and the degrees may have any bound D\* chosen later. Exchange nodes may be next to a ball. A fixed share of the nodes is mobile without an edge to a site. The exchange makes the average use of lengths and numbers even to the accuracy of §14.3. *Where it stands:* [supplies](supplies.md), passed by [one referee with repairs](../../tools/meet/referee/supplies_A.md). The sites are named, as the referee of version 2 asked: the count there bounds how many sites there are, not how many nodes they touch.

**(K) Contacts.** The selection of §15 can be made with constants in one direction when hubs hold any shares of the edges to sites. *Where it stands:* [Lemma C](contacts.md), passed by [one referee with repairs](../../tools/meet/referee/contacts_A.md). It runs the constants in two passes, "many hubs" (this pass defines a number β) and "one hub" (one node holds a share β of the window parents; it uses the clause *one feeder on local 0* with σ = β).

Nothing else is assumed, apart from Folz's own §§2, 4 and 14 to 16.

**The set E,** chosen before the opening: all nodes of degree above D\* = 6/θ (at most θn/3); *cuts*, so that the other pieces have at most K₀ ≥ 3/θ nodes (root each piece, and as long as one has more than K₀ nodes, make a deepest node with more than K₀ nodes at or below it a cut; at most n/K₀ ≤ θn/3 cuts); and in the *even case* (§10) all nodes of even degree, at most θn/3. Add one node if this is empty. More sites only make pieces smaller. No relation between K₀ and K₁ is needed: a component with a cut is simply not fed.

**Budget.** Put ω with **ωH = c₀δ²Q** and R = ⌈ωH⌉, the width of his random shift. Item 5 says: at most ωH sites, and local numbers at most **a\* ≤ δR**.

## 8. Numbers of the sites

Folz keeps the local numbers of sites below ω²H. That holds no more. Here is why a\* ≤ δR is enough.

*His rule (§14.3).* Each mobile node v has a random number z_v, and e_v−e₀ is added, all e uniform in 0, …, R and independent. An edge from v to a site with local number a has length z_v+e_v−e₀−a. He treats a as 0 first.

**Shift lemma.** *Fix e₀, and let z take each value with chance at most C/H. Replacing 0 by a changes the chance of each single length j by at most 2aC/((R+1)H).* *Proof.* The chance is 1/(R+1) times the weight of z in the R+1 numbers from j+a+e₀−R to j+a+e₀. Changing 0 to a moves this interval by a; at most 2a numbers differ. ∎ It holds for every law of z.

There are O(H) edges to sites, so each length changes by O(a\*/R) = O(δ) in total. *(The laws of §14.2 are in fact continuous inside 0, …, M, and then the change is even smaller, O((a\*+R)/H). We do not need this: the bound a\*/R asks nothing of the laws.)*

| place in Folz | now | why it is enough |
|---|---|---|
| 14.1: number of sites and of edges between them | at most ωH | item 5 |
| Claim 14.2: total at a length at most β+O(ω+1/R) | at most β+O(δ) | used in §15 only to scale by 1−C₀δ; and β = 1+O(δ) |
| same, equality up to M−4R | up to O(δ), for lengths from 0.79H to M−5R | at a site on a only lengths above M−R−a are lost. Missing among the r longest: O(δr+ωH), as before |
| same, chance of one edge at one length O(1/H) | the same | |
| 14.4: parents of windows at one hub on local 0 | the same | clause *one feeder on local 0* |
| 14.5: edges to sites that come out not positive have weight O(ω) | the same | needs z ≤ R+a\* ≤ 2R |
| 14.5: a length M−j, j < r, has both ends within r of the two ends, also at a site | the same | the mobile end is M−j+a ≤ M, so a ≤ j; then item 3, which counts sites |
| 14.5: new choice in the middle third | the same | a\* and 1.1S are far below H/3 |
| 15.1: at a listed site number and length differ by a bounded amount | the same | for n large such a site has degree above D\* and is among the first 2n/(λH) nodes of E; item 6 |
| 15.2: number and length determine the site | the same | different numbers |
| 15.3, first list: Q−O(ωH) offers | at least Q/2, for each length | item 4; the list is formed from 𝒪 only |
| 15.3 third list, 16: numbers of neighbours within 0.1H of the range | the same | α small |
| 16, last count: every unused number is in range | the same | local number 0 is used (item 5) |
| 16, parity | §10 | item 7 |

I found no other use of the size of a site number.

## 9. Missed pieces and the order of the finish

**The danger.** In route B a node b that is no site may be at distance 3 from very many centres. If its piece is missed by the random selection and the balls are filled first, b sees many placed nodes. Folz's lists allow three.

**What is left out of the random selection:** all balls, all fed components, the piece of the saved node s (§10). The other pieces between sites and these are *regular*: each is placed as a whole (but for its open windows) or not at all.

* *Windows* are chosen among the places with no neighbour in a ball. Nodes next to a ball that could have been windows stay ordinary nodes of their piece.
* *Exchange nodes next to a ball stay exchange nodes.* To drop them could remove all of them (referee on the supplies, R1). It does no harm: the edge to the ball is not counted in the mobile degree; the ball node is unplaced when x is placed; and later it sees x as one of its at most g neighbours.
* All this omits at most (V+K₁)S+K₀ nodes and (g+1)(V+K₁)S+2K₀ edges; α is chosen after g, V, K₁, so this is below δ²H and the losses are below ηn/200.

**The set D.** Let U be the set of all unplaced nodes outside balls and fed components, except s and the inside of open windows. U consists of missed pieces, pieces given up for any reason, and the rest of the piece of s. So *a neighbour of a node of U is in U, a site, in a ball, or s.* Let D be the smallest subset of U that contains each node of U with two or more neighbours in D or in balls.

> **(a)** D is empty or has fewer nodes than there are balls. **(b)** In a suitable order each node of D sees, when placed, at most one node of D and one site, and no other placed node. **(c)** Each node of U∖D has at most one neighbour in D and the balls together.

*Proof.* (a) Shrink each ball to a point; the tree stays a tree, and a node outside has at most one edge to a ball. Add the nodes of D one by one, each with two edges to what is there. A forest on |D|+b points has at most |D|+b−1 edges, so 2|D| ≤ |D|+b−1. (b) D spans a forest; go through each of its trees from a root. A node that is no site has at most one site as neighbour. Neighbours in U∖D, and s, are unplaced. Neighbours in a ball are unplaced too: a placed node of a ball has all its neighbours in the ball. (c) is the definition. ∎

**Order.** "List(k)" means Folz's third list: numbers of one parity in the middle fifth, marked as supplied, with marked and different lengths to k given numbers. It has at least c(k)·H entries, where c(k) > 0 depends on the supplies and k only. A used number excludes one entry of a list, a used length at most 2k.

| step | what is placed | placed neighbours | why there is room |
|---|---|---|---|
| 1 | the missing ones of the next Q/100 lengths: each by an offer of 𝒪 not used before | one | item 4, §8. O(δQ+ωH) are missing, and each repair blocks at most two offers. No middle number and no marked short length is used |
| 2 | D | at most 2 | used so far among marked short lengths: at most the sites' own, fewer than ωH ≤ c₀δ²αn. **α comes after c(g₁)**, so this is far below c(2)H and c(g₁)H/g₁. D itself uses at most S numbers and 2S lengths |
| 3 | all unplaced nodes of balls, in any order | at most g | steps 2, 3 use at most (V+1)S numbers and (gV+2)S lengths; α comes after c(g₁), g₁, V |
| 4 | the other missing long lengths, inside open windows | | as Folz, with the remark below |
| 5 | U∖D, each piece from a root; the rest of each fed component, from the node next to its feeder | at most 3: the one before it, a site, and one node of D or a ball (in a fed component: one placed spare or filler) | List(3); used in all O(δH)+O(K₁S) |
| 6 | s; then the final matching | all its d neighbours | §10; then as Folz: the marked sets have changed by O(δH) |

*Why steps 2 and 3 come before step 4.* If windows are paths (a, x, y, b), step 4 uses up to O(δH) marked short lengths |a−x|, |b−y|. List(g) cannot pay for that, since g comes after δ.

*Remark: step 4 still works after steps 2, 3.* A missing length M−j, j ≥ Q/100, needs numbers x, y near the two ends, which steps 2, 3 do not touch, and for path windows unused marked lengths |a−x|, |b−y|. For each open pair (a, b) his second list has at least c₁j entries x, c₁ fixed before δ. Let E₁ ≤ (gV+2)S be the lengths used in steps 2, 3. One of them and one of the at most 0.2j+2 numbers x exclude at most two a, and likewise for b. So over all pairs at most 4E₁(0.2j+2) entries are lost. At least µ/2 pairs are intact, µ a fixed share of H; so some intact pair loses at most 8E₁(0.2j+2)/µ ≤ c₁j/4 if α is small after g₁, V, c₁. His other losses, O(δj+ωH), are as before. With leaf windows nothing is lost here. ∎

*Changes in his text:* §13.4: "layers" become balls, and fed components take the place of copies. §16: D is new; balls move before the long lengths; the lists are cleared of the sites' lengths first.

## 10. Parity: one choice, made first

*What has to be right.* An edge's length has the parity of the sum of its two numbers. Modulo 2, in a graceful labelling:

> **(E)** the numbers at the nodes of **even** degree have an even sum; equivalently **(O)** the numbers at the nodes of **odd** degree have the sum of 1, …, N.

(All lengths together have the sum of all numbers, which gives (E); the sum of the lengths is the sum of degree·number, which gives (O).) *Example:* a node h with three leaves and a fourth neighbour that has two leaves of its own (7 nodes). h is the only node of even degree, so its number is always even. That is why start 2 is needed.

Folz's final matching works if (E), or (O), holds when only the inside of the open windows is missing. Inside a leaf window there is a leaf: degree 1, so use (E). Inside a path window there are two nodes of degree 2: use (O). So one of these is enough:

* **even case:** the windows are leaf windows, and all nodes of even degree are sites with even numbers;
* **saved node:** a node s is placed last, on a number of the parity that is wanted. For leaf windows s has even degree d; for path windows s is a leaf.

*The difficulty.* s is placed in step 6, when O(δH) marked numbers and lengths are used. So δ must be small against c(d)/d: **d must be known before δ.** But "nodes of even degree are rare" is measured by θ, which comes after δ. This looks like a circle. It is opened by running the lists for the even case first and never coming back to them.

**First: lists for the even case.** Compute all constants with no saved node. Do this for both passes of (K): first "many hubs", which gives β, then "one hub", which uses β. Each pass gives a θ for every value of g, every route and every kind of window: finitely many. Let

> **θ\* = the smallest of them, d = ⌊12/θ\*⌋.**

Both depend on η only.

**Then look at the tree.**

* **At most θ\*n/3 nodes have even degree.** This is the even case, and E may contain them all, whichever pass applies, because θ\* is at most the θ of either pass. Now decide between the passes with the β found above. The windows are leaf windows: path windows would give a fixed share of n of nodes of degree 2. By item 7 all sites have even numbers; all other nodes have odd degree. So (E) holds.
* **More than θ\*n/3 nodes have even degree.** Fewer than 2n/(12/θ\*) = θ\*n/6 nodes have degree above 12/θ\*, since all degrees add to less than 2n. So **at least θ\*n/6 nodes have even degree at most d.** Now run the lists again from the start, for both passes, with one more demand: **δ is small also against c(d)/d**, where c(d) belongs to the pass being run; and α, θ are small also against θ\*. This gives a new β, and with it the pass. Nodes of even degree are not put into E as such. In either pass:
  * *Leaf windows.* The sites, balls and fed components have together at most (1+V+K₁)S < θ\*n/6 nodes. So a node s of even degree at most d is outside all of them. Leave its piece (at most K₀ nodes) out of the selection. At the end s sees all its neighbours, at most d, and List(d) has c(d)H entries of each parity; the earlier steps have excluded O(d·δH)+O(d(V+K₁)gS), which is less. Choose the parity that (E) wants.
  * *Path windows.* The same with a leaf s, which exists since there are at least ηn leaves, and with (O).

**No circle.** The order is

> η → even lists (many hubs → β → one hub) → θ\*, d → saved-node lists (many hubs → β′ → one hub) → n.

The first two lists know nothing of d. The last two use θ\* and d as given numbers, and nothing they produce (new θ, new β′, new D\*) is sent back. A tree with more than θ\*n/3 even nodes never uses the even case again, even if its even nodes are fewer than the *new* θ allows; and a tree with at most θ\*n/3 never needs a saved node.

*Attacks I tried.* (1) The choice between the passes before the choice of parity: then θ would differ by pass and β by parity, and a tree on a border could fall between; with parity first, each choice has one fixed bound. (2) θ\* depends on g, which depends on the tree: g takes finitely many values, hence the minimum. (3) The kind of window depends on β (one hub may hold few leaf parents by the measure of the supplies): this is why the saved-node lists serve both kinds, and s is picked only when the kind is known. (4) s next to a ball, a site or a node of D: harmless, as nothing else needs s, and it counts all its neighbours. (5) s takes a window or an exchange node with its piece: at most K₀ nodes, fixed before n. (6) Start 1 puts sites on odd numbers in the saved-node lists: harmless, as s corrects the sum. I found no gap.

**One list, written out.**

> η (and β, in a one-hub pass; and d, θ\*, in a saved-node list) → supplies, τ, γ, ξ, the marks, c(1), c(2), c(3), c(d), c₁, c₀ → δ → L, Λ′, Λ → g₀ → g (finitely many) → K → D₂ → ℓ → s′ → K₁, V → c(g) → q → α → S, Q → ω → θ, D\* → K₀ → the ladder of (K) → β (many hubs)

Each uses only what is to its left. In particular **g needs nothing of α or later**, and c(g) is fixed by the supplies and g.

**What may be said if (S) and (K) stand:** the middle case of Folz's theorem holds with constants in at most four lists, each of fixed length, and no gap in degrees. I give no size.

## 11. My check

**Verdicts.** *Lemma O2:* **holds**; I found no gap. *The fit:* **holds under (S) and (K)**, as far as I can see; it rests on my reading of Folz's §§14 to 16, above all on the table of §8 being complete.

**Arguments changed** from version 2. A fresh reader should press those in bold.

| | change |
|---|---|
| **1** | E is any set of at most θn nodes, given first. Version 2 wanted cuts that avoid the small components and allowed them to be chosen after the feeders. Not needed: a component with a node of E is not fed. D\* and K₀ leave the lemma |
| 2 | E is not empty; item 5 says that local 0 is used |
| **3** | the ball of the start: q₆ and its neighbours belong to it. In version 2 the neighbours of q₆ were outside, against its own item 8 |
| 4 | route A: components of fillers count as fed components. Route C: the node a itself must be clear of touching nodes |
| 5 | item 6 for all of E, with 20j for 40j |
| **6** | "one feeder on local 0" is a clause of the lemma, with a proof |
| 7 | D is taken over all unplaced nodes, s apart; the remark on what their neighbours can be is new (referee, §2.2) |
| 8 | windows next to balls are ordinary nodes; exchange nodes next to balls stay (R1); supplies restated (R2) |
| 9 | §8: the reason for a\*/R; rows for local 0, the single hub, the last count |
| 10 | step 2: what is used before it |
| **11** | §10, the whole parity argument: even or not first, θ\* over both passes, path windows with a saved leaf |

**Programs** ([folder](../../tools/meet/referee/check_opening_B/), `run.sh`, under a minute). Status of what they show: **Observation**.

* `constants.py`: every numerical inequality of §§3 to 6 with the proof's own constants, at 54 choices of η, δ, c₀, g. All hold.
* `opening.py`: 12 real trees of 249 000 to 556 000 nodes: route B with both starts, A, C, three each. L = 32, step 8, feeders smaller than the proof's and fewer usable neighbours (1.2S for 3S), no thresholds between routes tested. The result is checked from the tree's edges: items 1 to 8 hold. Then a random half of the pieces is missed: up to 17 ball nodes lay next to one missed node; D had 38 to 42 nodes in route B; D saw at most 1 placed node, ball nodes at most 4, the other unplaced nodes at most 2.
* `fit.py`: the shift lemma exactly on 300 laws; (E) and (O) in all 17 746 graceful labellings of the trees with 2 to 8 nodes, and h always even in the 7-node example; the count of even nodes; the remark on step 4.

*Not tested:* the random selection, marks, and anything of Folz's §§14, 15.
