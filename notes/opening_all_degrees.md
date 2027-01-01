> **Replaced by [version 2](proofs/opening_v2.md)** (1 Jan 2027). **Fails** as a claim that the opening can always be completed: a node with three leaves and a fourth neighbour that has two leaves of its own (7 nodes) never gets an odd number, but route B here puts the first feeder on 1. Found by [referee A](../tools/meet/referee/opening_A.md).

# An opening for every tree, whatever its degrees are (1 Jan 2027 UTC)

> **After [referee A](../tools/meet/referee/opening_A.md), 1 Jan:** no gap found in Lemma O as a statement about openings. As stated it does not fit the rest of Folz's proof (route B puts a feeder on an odd number, which some trees forbid), so "replaces the opening's part of the tower" waits for [the repair](briefs/2027-01-01_opening_repair.md).

**Every large tree with a fixed share of leaves and a fixed share of non-leaves has an opening: the S longest lengths, S a fixed share of n, can be placed first, leaving few numbers used elsewhere and many nodes ready to repair later gaps. All constants are chosen in one direction, and no gap in the degrees is asked for.** The brief's first test (hubs with almost only leaves, at every scale of degree) passes, by route B.

Why it matters: in Folz's proof for large trees this was the place where hubs are "too few to feed and too many to avoid", one of the two sources of the tower in [the size](no_gap_in_degrees.md). The other uses of the gap are untouched, so no size for the whole theorem follows yet.

**Status: a complete argument by hand, written by one AI, unrefereed.** [`opening_check.py`](../src/no_gap/opening_check.py) runs the three routes on numbers, with constants much smaller than the proof's, and checks the result from the definition; it does not test the choice of pieces in a tree (§§3, 4). Brief: [opening for all degrees](briefs/2027-01-01_opening_all_degrees.md).

**Method and credit.** F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§13.2, 13.3 (read only): feeding from hubs, the route along long branching paths (route C here), the rule ⌊3i/4⌋, and placing forced nodes at once. Ours: the three-way split with overlapping ranges, counting hub neighbours by what hangs on them, the start from 5 nodes, and no numbers beyond the S-th length.

![a real tree with its opening coloured, and its linear diagram](../figures/opening_all_degrees.png)

*A real tree with 20 nodes (labelling re-checked by [the script](../src/figs/opening_all_degrees.py)); coloured: the 13 longest lengths, built by route B. The tree is far too small for the lemma; it shows the moves. When feeding changes from node 1 to node 4, lengths 11, 10, 9 are skipped, and the fresh node 16 supplies them.*

## 1. Words

| word | plain meaning | in the picture (N = 19) |
|---|---|---|
| left a, right b | the numbers a and N−b | right 3 is 16 |
| place | N minus the length; left a to right b has place a+b | 1 to 17: place 3 |
| paid | the place has its edge | |
| busy | degree above g | nodes 1 and 4 |
| F, component | the tree without its busy nodes, and its pieces | |
| touching | not busy, but next to a busy node; U is the set of these | 17, 15, 11 |
| good | touching, and its component has only this one edge to busy nodes | |
| light, heavy | degree at most g^(1/3); above | |
| feeder | a busy node whose neighbours fill right numbers in order | 1, then 4 |
| slot | a right number, when its turn comes | |
| fresh node | a node put into a slot without an edge to the feeder | 16 |
| spare | a neighbour, not yet placed, of a placed node | 3, for node 18 |
| jump | the places skipped when the feeder changes | places 8, 9, 10 |
| site | a feeder, or a node forced in because two neighbours are sites | |
| inner number | a used number outside the two filled ends | |
| filler | a node put into a slot with no edge yet | |
| offer | a placed node, number below S/5 on its side, with a spare; it can still pay one of the next places | |

## 2. The statement

> **Lemma O.** *Let 0 < η < 1/2 and 0 < δ < 1. There are α, q > 0 and C, depending on η and δ only, such that every tree with n nodes, n large, at least ηn leaves and at least ηn non-leaves has a set of placed nodes, with different numbers, and X, Y, S = X+Y ≥ αn, such that*
> 1. *left 0, …, X−1 and right 0, …, Y−1 are all used;*
> 2. *each place 0, …, S−1 is paid exactly once. Every other edge between placed nodes joins two sites on the left; these lengths are different and below S;*
> 3. *for every r, at most δr+C of the r numbers next to either filled end are used;*
> 4. *there are at least qS offers; for each j ≤ S/10, at least half of them could pay place S+j with a free number.*

**One fact first, which shaped the start.** *A hub at 0 with leaves only can never hand over.* Let right b be the first right number not held by one of its leaves, and suppose no other left number is used by its star. Place b needs left x and right b−x. If x = 0 this is the missing edge; if x > 0, right b−x is a leaf of the star, and left x is not in it. So another hub, or any other piece, cannot come second. The opening must begin with a piece that has edges to spare: in route A hub neighbours with more behind them, in route B a path of 5 nodes.

## 3. The constants, in order, and the split

1. L, a multiple of 4, L ≥ 64 and L ≥ 5/δ. Step Λ′ = 30L. Λ ≥ 2/δ, a whole number.
2. g₀, so large that for every g ≥ g₀: g ≥ 2·10⁶L², g^(1/3) ≥ 10⁴/η, and ρ := ηg^(2/3)/512 ≥ 400Λ′/δ.
3. **g:** among g₀, g₀³, g₀⁹, … (at most 128/η+1 of them) one for which the nodes of degree in (g^(1/3), g] have total degree at most ηn/64. It exists: these ranges are disjoint and all degrees add to less than 2n.
4. K = 128Λ+1, D₂ = 16g^(K+1)/η, ℓ = an even number ≥ 40(K·D₂+2), **s′ = η·g^(−2ℓ)**.
5. α, smaller than all shares of n that occur below; then n.

*No arrow goes back.* g may depend on the tree, but it is one of finitely many values fixed beforehand.

B is the set of busy nodes, so |B| ≤ 2n/g. Let R = Σ(deg−1) over all light good nodes: the nodes hanging behind light good neighbours of hubs.

| route | when | what feeds |
|---|---|---|
| **C** | busy nodes have total degree < s′n | long branching paths, clear of busy nodes |
| **A** | otherwise, and R ≥ ηn/64 | hubs, with neighbours that have more behind them |
| **B** | otherwise | hubs, with any good neighbours, and fresh nodes from elsewhere |

**Count 1.** *At most 2|B| touching nodes are not good.* Shrink each component to a point. With a_c edges from component c to B this is a tree, so Σ(a_c−1) ≤ |B|−1, and a_c ≤ 2(a_c−1) when a_c ≥ 2. ∎ Each component has at most one good node.

**Sites.** Choose the k feeders, list them, and give them left numbers one after another. After each, as long as some unplaced node has two placed neighbours among the sites, make it a site at once (*forced*).

* A forced node has exactly two earlier neighbours, one older and one new: before the last feeder came it had at most one, and the new sites are connected, so two new neighbours would close a cycle. A feeder has at most one earlier neighbour.
* Each forced node adds 2 edges to a forest, so there are fewer forced nodes than feeders.
* Each site takes the first multiple of Λ′ (in route B: plus 1) that is free and gives new, different lengths to its earlier neighbours. With i earlier sites at most 5i multiples are forbidden: i used ones, 4i from repeating a length (there are fewer than i, two neighbours, two signs), and one midpoint is covered by the slack in these counts. So it is at most 5iΛ′ (plus 1).
* *Feed in the order of increasing numbers.* Let p_r be the number of the r-th. The first r feeders in the list had at most 2r−2 earlier sites, so p_r ≤ 10rΛ′ (plus 1), and p_1 = 0 (or 1).
* A forced node that is not busy touches two sites. It is never in a component with a good node c: the first one forced there would need two busy neighbours.

## 4. What route B needs from the tree

Here the busy nodes have total degree ςn ≥ s′n and R < ηn/64. Let W be the non-leaves that are neither busy nor touching, and **W° those nodes of W with no touching neighbour**.

**Count 2.** *|W°| ≥ 0.9ηn, and |W∖W°| ≤ ηn/25.* Touching non-leaves: light good ones at most R, heavy ones at most 2n/g^(1/3), others at most 2|B|; busy ones at most 2n/g. Nodes of W next to a touching node u: at most R if u is light and good; at most ηn/64 if u is heavy (choice of g); otherwise at most 2|B|·g^(1/3) ≤ 4n·g^(−2/3). Add up. ∎

**Choices.** S is a small share of n, S ≤ min(s′, ηg^(−5))·n/1000.

1. *Fragments:* 15S nodes of W°, at distance at least 4 from each other in F. Each choice excludes at most 2g³ others. A fragment is such a centre with two of its neighbours. None of the three is touching.
2. *Usable* neighbours of a busy node: good, in a component without a fragment. At most 4|B|+15S neighbours of busy nodes are not usable (Count 1; edges inside B, counted twice; each fragment spoils at most one good node). With |B| ≤ ςn/g this is at most ςn/20. Keep the busy nodes with at least deg/2 usable neighbours: the kept ones have at least ςn/3 ≥ 4S usable neighbours in all.
3. *Feeders:* one kept node with at least 3S usable neighbours, if there is one. Otherwise add kept nodes until they have 3S together; then they have less than 6S. So k ≤ 12S/g+1.
4. Forced nodes that are not busy: at most 12S/g, each with at most g neighbours. Throw away the fragments containing one of these neighbours, or the node itself. At least 2S fragments are left.
5. *The start:* a path q₁q₂q₃q₄q₅ with no touching node, far from fragments and forced nodes.

*Proof that the path exists.* Let W₁ be W° without the nodes within distance 5 (in F) of a fragment centre or a non-busy forced node; at most 32S·g⁵ ≤ ηn/10 nodes are lost. So |W₁| ≥ 0.8ηn and |W∖W₁| ≤ 0.14ηn. Suppose no node has two neighbours in W₁. Go from v ∈ W₁ towards a busy node; let c be the first node outside W₁. It follows a node of W°, so it is neither busy nor touching, and it is a non-leaf: c ∈ W∖W₁. At most two nodes of W₁ come before c, as the middle one of three would have two neighbours in W₁. By assumption c has at most one neighbour in W₁, and that one has at most one. So each c serves at most two v, and |W₁| ≤ 2·0.14ηn, false. Hence some q₃ has neighbours q₂, q₄ in W₁, and these have further neighbours q₁, q₅. None of the five is touching, as q₂, q₄ ∈ W°. ∎ Drop the at most one usable neighbour in this component. Every feeder then still has at least m = g/3 usable neighbours.

*No unwanted edge:* fragments and the path touch no site, and not each other; a usable neighbour touches only its own feeder.

## 5. Route B: the placement

Start: **q₂ = right 1, q₃ = left 0, q₄ = right 0, q₅ = left 2.** Places 1, 0, 2 are paid. X = 1, Y = S−1. The first feeder is left 1. Fix in advance which slots from 2 on belong to which feeder: one slot per usable neighbour, in order. Write p(y) for the feeder of slot y. For r ≥ 2, slot y ≥ (r−1)m, so

> p(y) ≤ 1+20(r−1)Λ′ ≤ εy, with ε = 2000L/g ≤ 1/(1000L).

*Ordinary slot y:* a usable neighbour of p(y); it pays y+p(y). At a change before slot y the places y+p_old, …, y+p_new−1 are skipped: a jump. All jumps up to slot y have at most p(y) places.

*Fresh slots.* For i ≥ 1 choose vᵢ in [Li, Li+L/4) and put the centre of an unused fragment there; v₀ = 1 (node q₂, spare q₁). Place vᵢ+p(vᵢ) is then unpaid. Pay it with a spare of the node at right v_j, **j = ⌊3i/4⌋**, put at left

> xᵢ = vᵢ+p(vᵢ)−v_j.

Each j is used at most twice, and twice only if j is divisible by 3; j = 0 is used once (i = 1). So q₂ needs one spare and a centre two, and **a centre with 3 ∤ j keeps one spare**.

*The choice of vᵢ.* As i−⌊3i/4⌋ = ⌈i/4⌉, xᵢ lies within L/4 of L⌈i/4⌉+p(vᵢ). Since p never decreases, xᵢ differs by at least L/2 from the earlier ones with another ⌈i/4⌉. As vᵢ runs through its L/4 values xᵢ strictly increases, in at most two runs shorter than L/4 (at most one change of feeder, as m > L). Forbidden values: 3 from the same ⌈i/4⌉; at most 2 sites (distance Λ′ or more); at most 2 numbers used for jumps (distance L or more, next item). 7 < L/4. ∎

*Jumps.* Let h be a skipped place at slot y ≥ m. Use an unused spare of a centre vᵢ ≤ y/2 with 3 ∤ i, put at left h−vᵢ, a number that is no site and has distance at least L from all earlier jump numbers.

* There are at least y/(4L) such centres, used or not.
* Excluded: one per earlier jump number for use, at most three for distance, so at most 4εy ≤ y/(250L); and one per site in [h/2, h], at most h/(60L)+1. Together less than y/(4L).
* The number is at least y/2, and all xᵢ so far are at most y/4+5L/4+εy+L < y/2. So they do not meet; later xᵢ avoid it by their choice.

*The end.* Pay places below S only. From the first slot with y+p(y) ≥ S on, put fillers up to slot S−2: centres of unused fragments, no edges. At most p ≤ εS+1 are needed. ∎

**Check of the lemma.** (1) and (2): by construction S places are paid once each, and X+Y = S. (3) Nothing inner on the right. On the left, among the first r inner numbers: at most 1+r/Λ′ sites, left 2, at most 4r/L+1 numbers xᵢ, and jump numbers: each is at least half its slot, so its slot is at most about 2r, and there are at most 2εr+1. Together at most 5r/L+4. (4) Centres with 3 ∤ i below S/5 and with a spare left: at least S/(10L). For place S+j the number is between 0.8S and 1.1S; there are no xᵢ there, and the jump numbers and sites are at most εS+1+24S/g+2, each blocking one offer. ∎

## 6. Route A

Here R ≥ ηn/64. Call a light good node *rich* if it is not a leaf. It has a spare, which touches nothing else.

* Drop the busy nodes with fewer than ρ rich neighbours. They carry at most (2n/g)·ρ·g^(1/3) = ηn/256 of R.
* Drop those b whose part of R is below η·deg(b)/1024: at most ηn/512 in all.
* The rest carry at least ηn/128 of R, so they have at least ηn/(128g^(1/3)) rich neighbours. Let S be at most a tenth of this. Choose feeders as in §4: one with at least 3S rich neighbours, or several with 3S to 6S together.

**X = 0, Y = S. Only rich neighbours are fed,** the first feeder being left 0. As before p(y) ≤ 20(r−1)Λ′ ≤ 20Λ′y/ρ ≤ δy/20. *Jumps:* for a skipped place h at slot y use any rich node at right u ≤ y/2 with an unused spare, at left h−u, if this is free. There are at least y/2 such u. At most p(y) are used up, at most p(y) blocked by earlier jump numbers, and at most h/Λ′+1 by sites: fewer than y/2. *End:* fillers as before, each a neighbour of an unfed rich node, from different components.

**Check.** No edge meets another component. (3) Jump numbers are at least half their slot, so at most 20Λ′·2r/ρ ≤ δr/10 of the first r; sites at most 1+r/Λ′. (4) At least S/5−1−p ≥ S/10 offers; blocked at most p plus the number of sites. ∎

## 7. Route C

Busy nodes have total degree < s′n, so F has at most s′n+1 components, all degrees are at most g, and |U| ≤ s′n.

**Paths.** At least (η−2s′)n nodes have degree 1 in F. Adding degree minus 2 over each component gives −2, so the branch nodes of F number at least ηn/(2g). Root each component. Take a branch node a and its way up. Bad a:

* fewer than ℓ+1 nodes above, or fewer than K branch nodes above: at most (s′n+1)·4g^(ℓ+1);
* among its next K branch nodes upward two neighbouring ones more than D₂ apart: at most n/D₂ such stretches, each below at most 2g^K branch nodes: ηn/(8g);
* its next ℓ+1 nodes upward come within distance 3 of U: at most s′n·4g^(ℓ+4).

At least ηn/(4g) are left. From such an a the next K·D₂ steps contain K = 128Λ+1 branch nodes; at least 64Λ have the same parity of distance. Start the path at a or one step above, so that they sit at even positions, counted from 0, and below ℓ/20. Each has a neighbour off the path. Take t such paths of ℓ nodes, at distance at least 4 from each other; t may be any number up to a fixed share of n.

**Placement** (λ = ℓ/2, X = λt). The even positions of the paths, one path after another, get left 0, 1, …, X−1. Start at left x = 0, right y = 0. The place in turn is always h = x+y.

* Right y is used already: pay h *separately*; y goes up by 1.
* Otherwise the next path node goes to right y and pays x+y. If x = X−1, stop, with Y = y. If the path goes on, its next node is left x+1 and pays x+1+y; if not, left x+1 starts a new path, and place x+1+y is paid separately. Both x and y go up by 1.

*Separately:* use a spare of an unused branch node at left u ≤ h/4, at right h−u, at distance at least Λ from all earlier such numbers.

**Count.** Let U(h) be the number of separate payments before place h. Then **U(h) ≤ 4h/ℓ**, and U(h) = 0 for h < ℓ. By induction: y−x is the number of used right numbers passed, so y ≤ (h+U(h))/2 ≤ 0.505h. New paths need at most h/(ℓ−1) payments. A passed number y was set by an earlier payment at some h′ with y ≥ 3h′/4, so h′ ≤ 0.68h, and each is passed once. So U(h) ≤ 1.01h/ℓ+4·0.68h/ℓ < 4h/ℓ.

*There is always a choice.* On each path the 64Λ branch nodes lie in the first ℓ/40 left numbers, so at least h/(4ℓ) paths have them all below h/4: at least 16Λh/ℓ nodes. Excluded: at most 2Λ per earlier payment, 8Λh/ℓ in all. And h−u ≥ 3h/4 > y, so the number is still ahead. ∎

**Check.** (1) and (2): at the stop, places 0, …, X−1+Y are paid, which is S of them; the last path node, at right Y, is inner. (ℓ−1)t ≤ S ≤ 1.1ℓt. (3) Nothing inner on the left; on the right distance Λ, so at most r/Λ+2. (4) Branch nodes below S/5 lie on at least 0.3t paths: 19Λt, less U(S) ≤ 4.4t used and as many blocked. ∎

## 8. The first test, and the size

*Test.* J scales of degree, each with an equal share of the leaves, all hub neighbours leaves, and the ηn non-leaves elsewhere. Then R is small, and route B applies at the one cutoff g, which depends on η and δ but not on the scales. Hubs just below g are simply not feeders and are never in the way. If there are no non-leaves besides o(n), the tree is outside the lemma (Folz's other case, few non-leaves).

*Size.* g is a power of 1/(ηδ) with exponent at most about 3^(128/η); ℓ is g to a power of order 1/δ; 1/α is g to a power of order ℓ. So 1/α is **at most about three exponentials in 1/η and two in 1/δ**, at a height that does not grow with the later constants. Route C makes the last two. This replaces the opening's part of the tower.

## 9. What a referee should press

1. *Fit with Folz's §§14 to 16, which I read but did not rework.* His text speaks of inner numbers in any interval. I prove the count only for intervals next to the two ends, the only ones I saw used. In route C the offers are on the left where his are on the right.
2. *Sites used as feeders have left numbers up to about a (Λ′/g)- or (Λ′/ρ)-share of S,* not below his bound ω²n. By a rough count the cost is still small, because few other edges remain at these nodes, and g^(1/3) instead of a constant times g was chosen for this reason. Not written out.
3. Step 5 of §4, and that fragments, start and fed nodes have no edges between them.
4. Our own starts (README §49) were not needed: they take fixed shapes or bounded degrees, and the 5-node start with borrowed spares is enough.
