# The opening for all degrees, version 2: made to fit (1 Jan 2027 UTC)

**The opening can be made to fit Folz's §§13.4, 14 to 16. Both uncertain points of [referee A](../../tools/meet/referee/opening_A.md) are written out here and hold: the larger numbers of the feeding hubs (§6) and the regrowing of missed pieces (§7). The constants still run in one direction; nothing needs g to depend on α or on anything later (§8).** Three conditions on the kept supplies are assumed, not shown (§8). So the tower is not yet removed.

**Status: a written argument by one AI, unrefereed.** It replaces [the first version](../opening_all_degrees.md) and can be read without it. [Brief](../briefs/2027-01-01_opening_repair.md).

**Fails: "an opening of this kind can always be completed"** (version 1). Smallest example recorded: a node h with three leaves, and a fourth neighbour that has two leaves of its own (7 nodes). In a graceful labelling the numbers at the nodes of even degree have an even sum (§2), and h is the only such node. So h never has an odd number, but version 1 put the first feeder on 1. The same holds with half of all nodes as leaves at h. Found by referee A; [re-checked](../../src/no_gap/opening_v2_check.py) over all labellings of this tree.

**Method and credit.** F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§13 to 16 (read only): the frame, feeding from hubs, route C, the rule ⌊3i/4⌋, forced nodes placed at once. Referee A: the parity example, the even start, hubs put in alternately, bounded fed components, the first outline of §7.

## 1. Words

N = n−1. Left a is the number a, right b is N−b. An edge from left a to right b has **place** a+b, which is N minus its length. A place is **paid** when it has its edge.

| word | plain meaning | example |
|---|---|---|
| busy; B | degree above g; the set of these nodes | |
| F, component, distance | the tree without busy nodes, its pieces, distance inside it | |
| touching | not busy, but next to a busy node | a leaf of a hub |
| good | touching, and its component has only this one edge to busy nodes | |
| light, heavy | degree at most g^(1/3); above | |
| site | a node placed early on a low left number | every hub above D* |
| feeder | a site whose neighbours fill right numbers in order | |
| forced | made a site because two of its neighbours are sites | |
| mobile | every node that is not a site; later placed by the random rule | |
| slot | a right number, when its turn comes | |
| fresh node, fragment | a centre put into a slot with no edge to the feeder; the centre with its neighbours | |
| spare | an unplaced neighbour, kept for later, of a placed node | |
| jump | the places skipped when the feeder changes | feeder 1, then 4: three places |
| inner number | used, but outside the two filled ends | |
| filler | a node put into a slot with no edge yet | |
| offer | a member of one fixed set 𝒪 of placed nodes, each below S/5 on its side and with a spare; the set is named in each route. *Not* every placed node with a spare | route B: centres on the right |
| free; can pay | a number is free if no node has it; an offer can pay a place if the number this needs for its spare is free | |
| ball | a placed piece of the opening with its next two layers | §7 |
| missed | a mobile node that the random selection fails to place | |
| X, Y, S, M, H | filled left and right numbers; S = X+Y; M = N−S; H = M+1. *Local* number: minus X | |
| Q, δ, ω, R | offers; allowed error; Folz's small budget; width ⌈ωH⌉ of his random shift | |

## 2. The statement

*Parity.* A length has the parity of the sum of its two numbers. In a graceful labelling the lengths are 1, …, N, with the same sum as the numbers, so the sum of (degree−1)·number is even: the numbers at nodes of even degree have an even sum. Folz needs one of two things at the end: a saved node to correct the parity, or **all nodes of even degree are sites with even numbers**. The *even case* below is the second.

> **Lemma O2.** *Let 0 < η < 1/2, 0 < δ < 1, 0 < c₀ < 1. There are g₁, q > 0 and C depending on these only, and for each small enough α > 0 there is θ > 0, such that the following holds for n large. Let a tree have at least ηn leaves and at least ηn non-leaves, and let E be a set of at most θn nodes ("other sites": all nodes of degree above D\* = 2/θ', the cuts, and in the even case all nodes of even degree), where cuts avoid components of at most K₁ nodes. Then there are a set of sites containing E and closed under forcing, a set of placed nodes, and S = X+Y with αn/2 ≤ S ≤ αn, such that*
> 1. *left 0, …, X−1 and right 0, …, Y−1 are used;*
> 2. *each place 0, …, S−1 is paid once, and no other place up to N−S. Every other edge between placed nodes joins two sites; those lengths are different and below S;*
> 3. *of the r numbers next to either filled end at most δr+C are used;*
> 4. *there is a set 𝒪 of Q ≥ qS placed nodes, the offers, each with an unused spare, such that for each j ≤ S/10 at least half of the nodes of 𝒪 can pay place S+j; a spare put there makes no other edge to a placed node;*
> 5. *there are at most ωH sites, where ωH = c₀δ²Q, and their local numbers are at most **a\* ≤ δωH**;*
> 6. *the j-th node in order of decreasing degree, if its degree is above D\*, has local number at most 40jΛ′, and Λ′ depends on δ only;*
> 7. *in the even case all sites have even numbers;*
> 8. *every placed node that is not a site lies in a fed component of at most K₁ nodes, or in a ball; a ball has no busy node and no site, its nodes have degree at most g ≤ g₁, and only its outermost, unplaced, nodes have neighbours outside (a fed node also touches its feeder).*

(θ' ≤ θ is the share left for hubs: at most 2n/D\* nodes have degree above D\*.)

## 3. Constants, and the three routes

1. L ≥ max(64, 5/δ), a multiple of 4. Λ′ = 30L. Λ ≥ 2/δ.
2. g₀ so large that g ≥ g₀ gives g ≥ 2·10⁶L² and **g ≥ 5·10⁴L²/(c₀δ³)**, g^(1/3) ≥ 10⁴/η, and ρ := ηg^(2/3)/512 satisfies ρ ≥ 400Λ′/δ and **ρ ≥ 10³Λ′/(c₀δ³)**.
3. g, one of g₀, g₀³, g₀⁹, … (at most 128/η+1 values), such that nodes of degree in (g^(1/3), g] have total degree at most ηn/64. It exists, as all degrees add to less than 2n. g₁ is the largest of the values.
4. K = 128Λ+1, D₂ = 16g^(K+1)/η, ℓ even and at least 40(K·D₂+2), s′ = ηg^(−2ℓ), K₁ = 100/s′.
5. α small (after K₁, and after the bound c(g) of §7); then θ, far below α.

|B| ≤ 2n/g. R₀ = Σ(deg−1) over light good nodes.

| route | when |
|---|---|
| **C** | busy nodes have total degree below s′n |
| **A** | otherwise, if R₀ ≥ ηn/64 |
| **B** | otherwise |

**Count 1.** *At most 2|B| touching nodes, with at most 2|B| edges to B, are not good.* Shrink components to points: a tree, so Σ(a_c−1) ≤ |B|−1 for the numbers a_c of edges from component c to B, and a_c ≤ 2(a_c−1) if a_c ≥ 2. ∎ A component has at most one good node. It may be fed only if its component has at most K₁ nodes and contains no node of E; this excludes at most (1/K₁+θ)n good nodes.

**Sites.** Put in, one after another: a feeder, the next hub of E in order of decreasing degree, a feeder, the next hub, and so on, then the rest of E. (Leave out repetitions.) After each, as long as a node has two neighbours among the sites, make it a site (*forced*).

* When a node is put in by choice, it has at most one earlier neighbour. A forced node has exactly two, one older and one new: before, it had at most one, and the new sites are connected, so two new ones would close a cycle.
* Each forced node adds two edges to a forest. So fewer are forced than chosen.
* *Numbers.* Each takes the first free multiple of Λ′, as local number, whose lengths to its earlier neighbours are new and different. With i earlier sites at most 5i−3 multiples are excluded (i used; at most 4(i−1) from a repeated length; one midpoint), so it is at most 5iΛ′.
* Before the r-th feeder there are at most 4(r−1) sites. **Feed in order of increasing numbers:** the r-th feeder used has local number p_r ≤ 20(r−1)Λ′. The first is local 0. The j-th hub has at most 4j earlier sites: item 6, with room.
* No site is forced in a fed component: the first would need two neighbours among sites, but only the good node has an outside edge, and only one.
* *If one site must be local 0* (Folz: a hub that carries a fixed share of the windows), make it the only feeder. It has at least 3S neighbours of the right kind when α is small.

* *A hub or feeder forced before its turn* keeps that number and is skipped later. It had fewer earlier sites than it would have had at its turn, so the bounds on numbers stand.
* *The cuts* may be chosen after the feeders: nothing before step 4 of §4.1 uses them, except that they avoid the components that may be fed. Those are whole pieces once the feeder is a site, of at most K₁ nodes, and Folz cuts only larger pieces (K₀ > K₁).

## 4. Routes B and A

### 4.1 Route B: the pieces

Busy nodes have total degree ςn ≥ s′n, and R₀ < ηn/64. Let W be the non-leaves that are not busy and not touching, and W° the nodes of W with no touching neighbour.

**Count 2.** *|W°| ≥ 0.9ηn and |W∖W°| ≤ ηn/25.* Touching non-leaves: at most R₀ light good ones, 2n/g^(1/3) heavy ones, 2|B| others; busy nodes at most 2n/g. Nodes of W next to touching u: at most R₀ for light good u; at most ηn/64 for heavy u (choice of g); at most 2|B|g^(1/3) ≤ 4n·g^(−2/3) for the rest. ∎

Let S ≤ min(s′, ηg^(−13))·n/1000.

1. Choose 4S centres in W°, pairwise at distance at least 10, one after another in any order. Each excludes at most 2g⁹ nodes. Any two neighbours of a centre serve as its two spares; further ones stay unplaced.
2. *Usable* neighbour of a busy node: good, allowed to be fed (Count 1), no centre in its component. Not usable are at most 4|B|+(1/K₁+θ)n+4S ≤ ςn/20. Busy nodes with at least deg/2 usable neighbours have at least ςn/3 of them together.
3. Feeders: one of these with at least 3S usable neighbours, or, if there is none, several with 3S to 6S together, added in any order until 3S is reached. So k ≤ 12S/g+1. Put in the sites (§3). Chosen sites: at most 12S/g+1+θn; sites: at most twice that, **at most 27S/g** (θn ≤ S/g).
4. Discard each centre at distance at most 4 from a site that is not busy. Such a site has at most one centre that near, so at least 3S are left.
5. *The start:* a path q₁q₂q₃q₄q₅ of nodes not touching, q₂ and q₄ in W°, at distance at least 10 from the centres and from non-busy sites.

*Proof of 5.* Take away from W° the nodes within distance 12 of a centre or a non-busy site, at most 5S·2g¹² ≤ ηn/10. Call the rest W₁: |W₁| ≥ 0.8ηn, |W∖W₁| ≤ 0.14ηn. Suppose no node has two neighbours in W₁. From v ∈ W₁ walk towards a busy node, and let c be the first node outside W₁. It follows a node of W°, so it is not busy and not touching, and it is no leaf: c ∈ W∖W₁. At most two nodes come before c, since the middle one of three would have two neighbours in W₁. And c has at most one neighbour in W₁, which has at most one. So |W₁| ≤ 2|W∖W₁|, false. Let q₃ have neighbours q₂, q₄ ∈ W₁; being non-leaves they have further neighbours q₁, q₅, and nodes of W° have no touching neighbours. ∎ Drop the usable neighbour in this component, if any. Each feeder keeps at least m = g/3.

In the even case q₂, q₄ are no nodes of E, so they have odd degree, at least 3. Let q₆ be a third neighbour of q₄.

### 4.2 Route B: the placement

| start | q₁ | q₂ | q₃ | q₄ | q₅ | X | feeder | paid | v₀ and its spare |
|---|---|---|---|---|---|---|---|---|---|
| 1 (not the even case) | later | right 1 | left 0 | right 0 | left 2 | 1 | left 1 | 0, 1, 2 | right 1, q₁ |
| 2 (even case) | left 3 | right 0 | left 0 | right 1 | left 1 | 2 | left 2 | 0, 1, 2, 3 | right 1, q₆ |

Y = S−X. The first slot is right 2; it pays place 3, or 4. Each feeder gets a fixed interval of slots, one per usable neighbour. Let p(y) be the (true) number of the feeder of slot y. If it is the r-th, r ≥ 2, then y ≥ (r−1)m, so

> p(y) ≤ 2+20(r−1)Λ′ ≤ εy, ε = 2000L/g ≤ 1/(1000L).

*Ordinary slot:* a usable neighbour of the feeder; pays y+p(y). *Change before slot y:* the places y+p_old, …, y+p_new−1 are skipped, at most p(y) in all jumps so far.

*Fresh slots.* For i ≥ 1 put a centre at right vᵢ ∈ [Li, Li+L/4); v₀ = 1. Pay the place vᵢ+p(vᵢ) with a spare of the node at right v_j, j = ⌊3i/4⌋, at left xᵢ = vᵢ+p(vᵢ)−v_j. Each j ≥ 1 is used at most twice, and twice only if 3 | j; j = 0 once. So a centre with 3 ∤ j keeps a spare.

*Choice of vᵢ,* made when slot Li is reached, from the numbers used by then. If a slot v of the window has v+p(v) ≥ S, there is no fresh slot in this window or later. xᵢ is within L/4 of L⌈i/4⌉+p(vᵢ), and p does not decrease, so it is at least L/2 from earlier ones with another ⌈i/4⌉. As vᵢ runs through its L/4 ≥ 16 values, xᵢ strictly increases, in at most two runs shorter than L/4. Forbidden: 3 values with the same ⌈i/4⌉, at most 2 sites (distance Λ′), at most 2 jump numbers (distance L). ∎ The numbers 2 and 3 are below all xᵢ. A jump later in the same window avoids xᵢ by its size (next item).

*Jumps.* For a skipped place h at slot y ≥ m use the one spare left of any centre vᵢ ≤ y/2, 3 ∤ i, at left h−vᵢ, which must be no site and at distance at least L from earlier jump numbers. There are at least y/(4L) such centres. Excluded: 4 per earlier jump number, at most 4εy ≤ y/(250L), and one per site in [h/2, h], at most h/(60L)+1. The number is at least y/2, above all xᵢ so far (at most y/4+5L/4+εy+L). ∎

*End.* Only places below S are paid. From the first slot with y+p(y) ≥ S to slot Y−1 put fillers: unused centres. At most p(y) are needed, and no slot from Y on is used, as p ≥ X. ∎

**Items 1 to 8.** (1), (2) by construction. (3) Right: nothing inner. Left, among the first r: sites 1+r/Λ′, at most two start numbers, xᵢ at most 4r/L+5, jump numbers at most 2εr+5 (each is at least half its slot). Together at most 5r/L+C. (4) **𝒪 = the centres at right vᵢ < S/5 with 3 ∤ i whose spare is unused; Q ≥ S/(10L).** (The nodes put at left xᵢ, and those used for jumps, may have spares too, but they are not offers: the right end is full, so they can hardly pay.) Their numbers for place S+j lie in [0.8S, 1.1S], above all xᵢ; jump numbers and sites block at most εS+27S/g+2 of them. (5) Number: 27S/g ≤ c₀δ²S/(10L). Largest: a\* ≤ 5Λ′·27S/g = 4050LS/g ≤ c₀δ³S/(10L). (6) §3. (7) Start 2, and Λ′ is even. (8) §7.

### 4.3 Route A

R₀ ≥ ηn/64. A *rich* node is light, good, no leaf, and may be fed. Drop busy nodes with fewer than ρ rich neighbours (at most (2n/g)ρg^(1/3) = ηn/256 of R₀), and components excluded by Count 1 (at most g^(1/3)(1/K₁+θ)n). At least ηn/128 of R₀ is left, so at least ηn/(128g^(1/3)) rich nodes. Let S be at most a tenth of this. Feeders: one with at least 3S rich neighbours, or several with 3S to 6S. So k ≤ 6S/ρ+1, and at most 15S/ρ sites (θn ≤ S/(4ρ)).

X = 0, Y = S, first feeder left 0. **Only rich nodes are fed.** p(y) ≤ 20(r−1)Λ′ ≤ 20Λ′y/ρ ≤ δy/20. A skipped place h at slot y is paid by any fed rich node at right u ≤ y/2 not used for a jump before, with any of its spares, at left h−u if free: at least y/2 nodes, excluded at most p(y) (used)+p(y) (earlier jump numbers)+h/(2Λ′)+1 (sites). Fillers at the end: a further neighbour of any rich node of a feeder that gets no slot, from different components; there are at least 2S such rich nodes.

Items: (3) left sites 1+r/Λ′, jump numbers at most 40Λ′r/ρ ≤ δr/10. (4) 𝒪 = the fed rich nodes at right u < S/5 with an unused spare; Q ≥ S/10, and at most p plus the number of sites are blocked. (5) a\* ≤ 75Λ′S/ρ ≤ c₀δ³S/10. (7) Multiples of Λ′. (8) Everything placed lies in components of at most K₁ nodes, each with a single outside edge, to a feeder. ∎

## 5. Route C

F has at most s′n+1 components, all its degrees are at most g, at most s′n nodes touch B.

**Paths.** At least (η−2s′)n nodes have degree 1 in F; so F has at least ηn/(2g) branch nodes (degree minus 2 adds to −2 in each component). Root the components anywhere. Leave out a branch node a if

* fewer than ℓ+1 nodes or fewer than K branch nodes lie above it: at most (s′n+1)·4g^(ℓ+1);
* one of the K stretches a → a₁ → … → a_K between consecutive branch nodes upward is longer than D₂: at most n/D₂ long stretches, each below at most 2g^K branch nodes, so ηn/(8g);
* its next ℓ+1 nodes upward come within distance 3 of a touching node: at most s′n·4g^(ℓ+4).

At least ηn/(4g) are left. Among a₁, …, a_K, all within K·D₂ steps, at least 64Λ have the same parity of distance. Start at a or one step above, so that they have even positions, below ℓ/20. Each has a neighbour off the path. Take t such paths of ℓ nodes, pairwise at distance at least 10, and at distance at least 5 from non-busy sites (θ is small), chosen greedily in any order. Take t even, the largest with 1.1ℓt ≤ αn; by (2) below, S is then between αn/2 and αn. Distance is meant in F, as always here; path nodes do not touch B, so no edge between two paths is missed.

**Placement.** λ = ℓ/2, X = λt. The even positions, one path after another, get left 0, …, X−1. Start with x = y = 0; the place in turn is h = x+y.

* If right y is used, pay h *separately* and raise y.
* If not, the next path node goes to right y and pays x+y. If x = X−1, stop, Y = y. If the path goes on, left x+1 pays x+1+y; if left x+1 starts a new path, that place is paid separately. Raise x and y.

*Separately:* a spare of an unused branch node at left u ≤ h/4, at right h−u, at distance at least Λ from earlier such numbers.

**Count.** *At most U(h) ≤ 4h/ℓ separate payments come before h, and none before ℓ−1.* By induction y ≤ (h+U(h))/2 ≤ 0.505h. New paths: at most h/(ℓ−1). A used number y comes from an earlier h′ with y ≥ 3h′/4, so h′ ≤ 0.68h, once each. Sum: less than 1.01h/ℓ+2.72h/ℓ. *There is always a choice:* at least h/(4ℓ) paths have their 64Λ nodes below h/4, so 16Λh/ℓ nodes; excluded at most 2Λ·4h/ℓ. And h−u ≥ 3h/4 > y. ∎

**Items.** (2) Places 0, …, X−1+Y are paid. (ℓ−1)t ≤ S ≤ 1.1ℓt. (3) Right: distance Λ, at most r/Λ+2. Left: later sites only. (4) 𝒪 = the unused branch nodes at left u < S/5: 19Λt nodes, less 4.4t used; at most 4.4t are blocked; their spares go to the right. (5) Sites: only E and forced, at most 2θn, numbers at most 10θnΛ′: θ is chosen after q. (7) X is even. (8) §7. ∎

## 6. Numbers of the sites (first uncertain point)

Folz keeps them below ω²H. I show that **a\* ≤ δR, R = ⌈ωH⌉, is enough**; that is item 5.

*His rule (§14.3).* Each mobile node v has a random number z_v; then e_v−e₀ is added, with all e uniform in 0, …, R and independent. A contact (edge from v to a site) has length z_v+e_v−e₀−a, where a is the site's local number. He first takes a = 0, where the total at each length is right, and then lets a be the true number.

**Shift lemma.** *Fix e₀ and z's law, with each value having weight at most C/H. For every j, replacing 0 by a changes the chance that the contact has length j by at most 2aC/((R+1)H).*

*Proof.* The length is j when z = j+a+e₀−e_v. Averaging over e_v, the chance is 1/(R+1) times the weight of an interval of R+1 numbers, and a moves this interval by a. The old and the new one differ in at most 2a numbers. ∎

**What follows.** There are O(H) contacts. With a ≤ δR each length changes by at most O(δ) in total. Then:

| his sentence | new reading | why it is enough |
|---|---|---|
| §14.1: local site numbers below ω²H | below δωH; sites and edges between them still at most ωH | item 5 |
| Claim 14.2: the total at a length is at most β+O(ω+1/R) | **at most β+O(δ)** | used in §15 only to scale weights by 1−C₀δ, and β = 1+O(δ) anyway |
| same, equality up to length M−4R | **equality up to O(δ), for lengths from 0.79H to M−5R** | a contact at a has no length above M−a, and a ≤ R. In §15.3 this costs 5R instead of 4R missing lengths, still O(ωH), and O(δr) among the r longest |
| same, chance of a single edge at a single length O(1/H) | unchanged | |
| §14.5, Claim 14.3: contacts come out not positive with weight O(ω) | unchanged | it needs z ≤ a+R, and a ≤ R |
| §14.5: a length M−j, j < r, has both ends within r of the two ends | unchanged, also at a contact | z−a ≥ M−r gives z ≥ M−r and a ≤ r; then item 3 |
| §14.5: new choice in the middle third | unchanged | a\* is far below H/3 |
| §15.1: number and length of a contact at a listed site differ by a bounded amount | unchanged, bound 80Λ′/λ | a listed site has at least λH contacts, so it is among the first 2n/(λH) hubs; item 6 |
| §15.2: number and length determine the site | unchanged | site numbers are different |
| §15.3, §16: lists | his first list is formed from 𝒪 only; for each j it has at least Q/2 nodes before marks are tested, instead of Q−O(ωH) | item 4; missing among the first Q/100: O(δQ+ωH), ωH = c₀δ²Q; each repair costs a later list at most 2 nodes of 𝒪 (the one used, and the one that needs the same number) |

*Nothing else in §§14 to 16 uses the size of a site number,* as far as I found in reading them for this purpose: §14.2 treats sites as 0 and is corrected only through Claim 14.2; §14.4 changes the laws of window nodes but keeps every law seen from outside; the parity argument uses only that the numbers are even. ∎

*Difference from referee A.* His §1.5 (i) says the total rises by O(a\*/H) of its level. I do not think that is right as written: the exchanges of §14.2 give some laws jumps, of a relative size fixed *before* δ, and near a jump a shift by a\* matters much more. Only the random shift of width R smooths them, which gives a\*/R. So his condition a\* ≤ cδQ has to become a\* ≤ c₀δ³Q. That costs only the bold lines of §3, step 2, before g.

## 7. Regrowing missed pieces (second uncertain point)

**The danger.** In route B a mobile busy node b may be at distance 3 from very many centres. If its piece is missed, and the layers round the centres are filled first, b sees many placed nodes. Folz's third list allows three.

**Balls.** *For a centre:* all nodes at distance at most 2. *For the start:* the nodes q and their neighbours. *For a path of route C:* its nodes, and distance at most 2. The centre, its neighbours and the q's are not touching, so no neighbour of theirs is busy: **a ball has no busy node.** It has no site (4.1, steps 4 and 5; route C: distance 5). It has degrees at most g. Different balls are disjoint and no edge joins two of them. Before the finish only nodes inside are placed: a centre, its neighbours, the q's, q₆, path nodes and their spares; all have their neighbours inside the ball. *So the nodes of a ball with neighbours outside are unplaced.* Unused centres get no ball. There are at most 3S balls, with at most C(g)·S nodes together (route C: C(g, ℓ)·S; read c(g, ℓ) for c(g) below).

All ball nodes, and all fed components, are left out of the random selection. So are windows and exchange nodes next to a ball; these are at most gC(g)S. A spare is placed while all its other neighbours are unplaced, so it sees only its own node.

**The set D.** Among the missed nodes let D be the smallest set that contains every missed node with at least two neighbours in D or in balls.

> **(a) D has fewer nodes than there are balls. (b) In a suitable order each node of D, when placed, sees at most one placed node of D, at most one site, and nothing else. (c) Every missed node outside D has at most one neighbour in D and the balls together.**

*Proof.* (a) Shrink each ball to a point; the tree stays a tree, and a node has at most one edge to a ball. Add the nodes of D one by one, each with two edges to what is there. So 2|D| ≤ |D|+(number of balls)−1. (b) D spans a forest; go through each of its trees from a root. A mobile node has at most one neighbour among the sites, by closure. Its other neighbours are in its own missed piece, hence unplaced unless in D, or in balls, and there unplaced as shown. (c) Definition of D. ∎

**The order at the finish (§16).** "List" means Folz's third list: numbers in the middle fifth of both parities, marked as supplied, with marked lengths to all placed neighbours. For at most g neighbours it has at least c(g)·H entries, c(g) > 0 fixed by the supplies and g.

| step | what | sees | why there is room |
|---|---|---|---|
| 1 | the missing ones of the next Q/100 lengths, each by a node of 𝒪 not used before | its own node | item 4, §6. This is the only later use of spares; no other placed node is asked for one |
| 2 | D | at most 2 | so far no middle number and no marked short length is spent by steps 1, 2, except O(S) in step 2 |
| 3 | all unplaced ball nodes, any order | at most g | steps 2 and 3 spend at most C(g)·S numbers and gC(g)·S lengths; each blocks at most 2g+1 entries. **α is chosen after c(g)** |
| 4 | the other long lengths, inside windows | | as Folz, with the remark below |
| 5 | all other missed nodes, each piece from a root; the rest of the fed components (at most K₁S nodes) | at most 3: its predecessor, one site, one node of D or a ball | lists for 3 neighbours, fixed before δ; spent in all O(δH)+O(K₁S) |
| 6 | the saved parity node, if there is one; then the final matching | as Folz | each of A, P, D changes by O(δH) |

Sites spend fewer than ωH lengths, and their numbers are not in the middle.

**What changes in his text.** (i) §13.4: "layers round the opening paths" becomes "balls", and bounded fed components replace copies. (ii) §16, middle numbers: D is new, and comes first. (iii) **Steps 2 and 3 move before the long lengths inside windows.** Referee A does not mention this. If the windows are paths (a, x, y, b), step 4 spends up to O(δH) marked *short* lengths |a−x|, |b−y|. The lists for g neighbours cannot afford that, as g comes after δ. In Folz's text this does not arise: his layers occur only together with leaf windows.

*Remark: step 4 after steps 2, 3.* A missing length M−j, j ≥ Q/100, needs x, y near the two ends, which steps 2, 3 do not touch, and for path windows marked lengths |a−x|, |b−y| that are unspent. For each pair (a, b) his second list has at least c₁j entries x, c₁ fixed before δ. Steps 2, 3 spent at most E₁ = gC(g)S lengths. A spent length and a number x exclude at most two a, and likewise for b. So over all pairs at most 4E₁(0.2j+2) entries are lost. At least µ/2 pairs are intact, so some intact pair loses at most 8E₁(0.2j+2)/µ ≤ c₁j/4, if α is small after g and c₁ (j ≥ 1 and µ is a fixed share of H). His other losses are as before. ∎ With leaf windows nothing is lost: a = x there.

*Routes A and C.* In A there are no balls: a fed component is left out whole and touches only its feeder, so D is empty and its nodes see a predecessor and at most one site. In C the same argument applies, with t balls. ∎

## 8. Constants in one direction, and what is assumed

> η → supplies, τ, γ, ξ, list bounds for 3 neighbours, c₁, c₀ → δ → L, Λ′, Λ → g₀ → g (one of at most 128/η+1 values) → K → D₂ → ℓ → s′ → K₁ → c(g) → q → α → S, Q → ω (ωH = c₀δ²Q) → θ, D\* → ε, K₀ (Folz's piece size) → n

Every constant uses only those to its left. **g does not depend on α or anything later.**

**Assumed, not shown:**

1. *Supplies.* Windows and exchange nodes are a fixed share of n, this share and their degree bound fixed before g, for a tree with mobile nodes of every degree up to D\*. They stay a fixed share after removing what lies next to balls and fed components. (Use 1 of [the gap](../no_gap_in_degrees.md).)
2. *Contacts.* The split into listed and unlisted sites (§15.1), and one window hub or many. (Use 3.)
3. *Parity.* When nodes of even degree are not rare (more than θn), one of them can be saved; its degree bound comes after δ. (Use 4.)

**Size,** for the opening only: g^(−2ℓ) still decides; 1/α is at most about three exponentials in 1/η and two in 1/δ, unless c(g) is smaller than that, which the supplies decide.

## 9. On referee A's list

| item | view |
|---|---|
| 1.1, 1.2, 1.3 | right; used here. Even start re-checked by hand and by program |
| 1.4 | right; each node of D sees at most two placed nodes, not three. The order against step 4 was missing |
| 1.5 | the aim is right, (i) is not as written; corrected in §6 |
| centres at distance 10 | used; it also makes each non-busy site spoil at most one centre |

**Checks by program:** [`opening_v2_check.py`](../../src/no_gap/opening_v2_check.py). Both starts of route B with hubs put in alternately and step 30L (S = 1.4·10⁷, 3 feeders, 2 runs each); the shift lemma on 200 random laws; (a) of §7 on 3000 random trees; the parity example over all labellings. No failure. Not tested: the choice of pieces in a real tree, and nothing with the proof's own constants.

**Where a referee should press:** §6, the sentence "nothing else uses the size"; §7, step 3 (everything spent before it); §4.1, steps 2 to 4 (order of choices).

## 10. Changes after the second program (1 Jan 2027)

[Its report](../opening_second_program.md) is on version 1, on real trees. Only item 4 and the places it found unclear were changed here; no constant and no count moved. Version 2 itself has not been run on real trees.

**Item 4.** It was right: read as "every placed node with a spare", item 4 failed in route B, where fewer than a quarter could pay for some lengths. 𝒪 is now a named set, and the later uses draw from it alone. Changed: §1, rows "offer" and "free; can pay"; §2, item 4; item (4) in §4.2, §4.3 and §5; §6, last row of the table; §7, step 1 of the order.

| its unclear place | answer | changed line |
|---|---|---|
| 1 order in which feeders are added | any | §4.1, step 3 |
| 2 a feeder forced before its turn | keeps its number | §3, "A hub or feeder forced …" |
| 3 which centres, which neighbours | any | §4.1, step 1 |
| 4 too few usable neighbours or centres | cannot happen for S as small as in §4.1 | none |
| 5 when vᵢ is chosen; a window at the end | at slot Li; no fresh slot there | §4.2, "Choice of vᵢ", first and last sentences |
| 6 which node pays a jump, with which spare | any that fits | §4.2 "Jumps"; §4.3, "A skipped place" |
| 7 which unfed rich nodes give fillers | any of the feeders' that get no slot | §4.3, "Fillers" |
| 8 roots, starts of paths, t | any, any, the largest even t with 1.1ℓt ≤ αn | §5, "Root …", "Take t …" |
| 9 distance in F or in the tree | in F | §5, "Distance is meant …" |
| 10 "free"; edges the new node makes | unused; none but its own, by §7 (balls), and in route A because the component touches only its feeder | §1, §2 item 4 |

[`opening_v2_check.py`](../../src/no_gap/opening_v2_check.py) now also tests item 4 for 𝒪 in route B, at 200 values of j in each of the 4 runs: every offer could pay. One thing it does **not** confirm: Q ≥ S/(10L). Two thirds of the centres below S/5 are about S/(7.5L), and the proof has at most S/(1000L)+2 jumps to take off; the test, with far smaller feeders, has up to 11520 jumps, and Q came out below S/(10L) (17646 and 21486, against 21875). It does satisfy the count behind it, 2S/(15L) less the jumps.
