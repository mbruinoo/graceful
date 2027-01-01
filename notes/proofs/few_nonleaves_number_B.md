# Trees with few nodes that are not leaves are graceful, with a number (reader B, 1 Jan 2027 UTC)

## 1. In ten minutes

> **Theorem F.** *Let a tree have n nodes, of which q ≥ 1 are not leaves. If n ≥ D·q with **D = 10^400**, the tree is graceful.*

There is no condition on the shape or on where the leaves hang. *Example:* any tree with q nodes, to whose nodes at least 10^400·q leaves are added in any way.

**Why it matters.** Three cases cover all trees: [few leaves](long_stretches_number_B.md) (number 10^5610), [the middle](middle_case_B.md), and nearly all leaves, which is this page. With a number for each there is [one written size from which every tree is graceful](one_size.md). As 10^400 < 10^5610, this case costs the joint size nothing.

**Status.** A complete written argument. No gap was found by [referee A](../../tools/meet/referee/few_nonleaves_A.md) or by me (reader B); the status word is for the helm to set. All readers are AI; no mathematician has read it. No step is machine-only; [programs](../../tools/meet/referee/check_few_nonleaves_number_B/) only test.

**Credit.** That some D exists is a theorem of F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§9 to 12 (read only; nothing run or copied). Plan, method **and most constants are his**; he builds on Younso, Liu, Wu and M. Hall. His are: Λ, F and Δ and every window of §2; 100Λq and 3Λq (§3); λ, a₀, T, all windows of §§5.2 and 5.3, 10⁻¹²µ, 5000µ, 3·10⁶µ, 10⁷µ (§5); Z (§6); 10⁶r³, 10⁵r³, 100r²W, 110r³ (§7). **Ours** are the constants his limits leave open (J, B, K, δ, D, the bounds on k, L, W/µ and r, and the costs that follow), fixed shares in place of his sequence of counterexamples (§4), and **one averaging argument in place of his rounding for each type of component (§5.5)**: as written, that rounding made D about [10^(10^28)](../cutoff_map.md).

* B. Liu claims the same statement with n ≥ 10^1500·q, [arXiv:2612.24069](https://arxiv.org/abs/2612.24069); not checked by us.
* C. D. Long claims every tree with at least 10^550000 nodes, [hexagon 2612.09063v4](https://hexagonmath.org/2612.09063v4); not checked by us.

**The plan.** Number the nodes that are not leaves, then hang the leaves so that all numbers and all lengths are used. A leaf with number x at a node with number p has length |x−p|. At p = 0 number and length agree: **a large pile at 0 fills *any* gaps that the two lists have in common.**

![A tree of 16 nodes with a large pile of leaves at 0, and its linear diagram](../../figures/few_nonleaves.png)

*In the picture* the blue part has 8 nodes; its positive numbers and its lengths are both 1, 3, 4, 5, 6, 9, 12. The orange leaves at 0 take the missing numbers, and with them the missing lengths.

| | case | what is done | § |
|---|---|---|---|
| 1 | nearly all leaves at one node | it gets 0; the rest gets numbers up to Λ times its size, with the same set of lengths, as in the picture | 2 |
| 2 | two nodes with many leaves | they get 0 and P; pairs of leaves are exchanged by reflection at P/2 | 3 |
| 3 | many piles, none large | see below | 4 to 7 |

**Case 3 in five steps.** The nodes with large piles are called *sites*; there are at least 10¹⁵¹ of them.

1. *A small tree* joins all sites (§4). Everything else is left out for the moment.
2. *The ends* (§§5.1 to 5.4). The longest lengths are the hard ones. They are paid first, by leaves of a few sites near 0 and near N. What is left over at the ends, in either list, becomes a *task* for one leaf of some other site.
3. *Spreading* (§5.5). The rest of the small tree falls into small components. Each gets one random height, its two colours at heights z and 1−z. Then used numbers and used lengths are spread equally, so the two lists of unused entries run nearly side by side, and sites at consecutive numbers (*donors*) even out the small differences (§5.6). Now both lists are one interval.
4. *Putting back* (§6) the nodes left out, inside this interval, so that each uses one number and one length at the same depth. Groups of eight sites repair each depth, three depths at a time.
5. *Exact counts* (§7). Each site has a given number of leaves left. A closed walk on a square grid, with a given number of steps in each row and column, tells where each leaf goes.

**Verdict of reader B:** the theorem holds as stated, with all constants as printed. No argument and no constant is changed (§10).

## 2. One node with nearly all leaves

Λ = 10⁴·2¹²⁰.

> **Lemma 1.** *A rooted tree with s nodes can be given different numbers in [0, Λs], the root 0, so that the positive numbers, as a set, are the lengths, each once. So if its edges and further leaves at the root are N ≥ Λs together, the whole tree is graceful.*

The second sentence: give the leaves the unused numbers of 1..N.

**2.1 Three moves that pay for themselves.** From a node with number h:

* *Pair:* two children y, h−y have lengths h−y, y. *Half:* one child h/2 has length h/2.
* *Path of three:* x, h−x, h−2x (0 < x < h/2) has lengths h−x, h−2x, x.
* *Cut:* in that path leave out the last edge. We may go on from h−x, and another path begins at the *head* h−2x. The length x is still owed: a *debt*.

Let F = 2¹²⁰s and Δ = 2⁶⁴. Outside the "short forests" below, all numbers are multiples of Δ.

**2.2 The paths.** If the height is below 17, give the children of the root different numbers in (2F, 3F), each also the length of its edge; below them are short forests (§2.5). Otherwise *mark* the root, its children, and the first three nodes a₁, a₂, a₃ after the root on a longest downward path. Again and again choose a downward path of 14 unmarked nodes starting below a marked node, and mark it; the first one continues from a₃. When this is no longer possible, give up at most the last two paths, so that their number ℓ ≥ 1 is 1 mod 3. What is unmarked forms the short forests. A downward path in one passes at most two given-up paths and then at most 13 nodes: height ≤ 13+28 = 41 below the marked node.

The *weight* of a path is 14 plus the nodes of the short forests hanging at it. Number the paths 1..ℓ by increasing weight. All weights add to at most s, so the first i to at most si/ℓ; and s/ℓ ≥ 14. The last seven nodes of path i are its *suffix*, the first of them its head H_i. The first seven are filled in §2.4.

**2.3 Suffixes.** Put a₁ = H₀ = 10⁴F, a₂ = x₁ ∈ (2F, 3F), a₃ = H₀−x₁ and H₁ = H₀−2x₁: a cut with debt x₁ (the lengths are H₀, H₀−x₁, H₀−2x₁). For i = 1, …, (ℓ−1)/3 in this order, suffix i makes three cuts: start with h = H_i; for j = 3i−1, 3i, 3i+1 append x_j, h−x_j, set H_j = h−2x_j, and replace h by h−x_j. These j run once through 2..ℓ. Here 2G_i < x_j < 3G_i with G_i = iF/ℓ. For j ≥ 2 number the short forest below x_j at once. When all cuts are made, every other suffix gets two paths of three with parameters in (2F, 3F), **the other children of the root get numbers in (2F, 3F)**, and the remaining short forests follow (the one below a₂ = x₁ too).

*Heads stay high.* H_j ≥ H_i−12G_i, as at most x+x+2x is taken off. As j ≥ 2i, the indices on the way down to one head add to less than 2ℓ. So every head is above 10⁴F−6F−24F = 9970F. The debts are x₁, …, x_ℓ.

**2.4 Connections.** Each path pays one debt d while it joins its start, a marked node with number p, to its head H; 8 edges, 7 new nodes. *Assign the debts so that d ≠ p:* a path excludes only the debt equal to the number of its start, if the start is a node x_j; the first chosen path starts at a₃ and excludes none (all numbers are different). Serve it last. Then treat the paths in the order chosen; p is known, and p > 0.

Let ϵ = 1 if p ≤ 5000F, else −1. Choose v ∈ (1000F, 1100F) and put t = v+d, A = p+ϵt, B = A+ϵv, x = B+ϵt.

| | new nodes after p | lengths |
|---|---|---|
| ϵ = 1 | A, B, v, t, x | t, v, A, d, B |
| ϵ = −1 | t, v, A, B, x | A, d, B, v, t |

then (H+x)/2, (H−x)/2, H with lengths (H−x)/2, x, (H+x)/2. So the eight lengths are the seven new numbers and d. All of v, t, A, B exceed F, and 1600F < x < 8400F < H. Take v ≡ 0 mod Δ with x ≡ H mod 2Δ; this fixes v mod 2Δ, since v enters x with the factor ±3.

**2.5 Short forests.** Below a node h pair up the children; a pair gets y, h−y in the middle third of [0, h]; a child left over gets h/2. At depth b below the marked node use multiples of Δ/2^b. So halves are whole numbers, and numbers at depth b are at least 3^(−b) times the number of the marked node.

**2.6 There is always a choice.** Call a number *free* if it is an (affine) form in a chosen parameter, and not a half. A half is a free number divided by 2^a, a ≤ 41. So all numbers are different if no two free numbers have a ratio 2^a with |a| ≤ 64. Each such equation excludes at most one value of the parameter, unless it is an identity. There is none: in a path of three, x, h−x, h−2x have h ≠ 0; a pair has opposite slopes. In a connection the slopes are, in size, 1, 1, 1, 2, 3, 3/2, 3/2 for v, t, A, B, x, (H±x)/2. An identity needs slopes of equal sign and ratio 2^a. That leaves: v = t (d = 0), A = v or t (p+d = 0 or p = 0), B = 2v or 2A (p+d = 0), B = 2t (p = d), for ϵ = 1; B = 2A (p = d, since B−2A = d−p) for ϵ = −1; and 2·(H±x)/2 = ±x (H = 0). All are impossible (v and A have opposite slopes for ϵ = −1, and p, d > 0, p ≠ d).

*Count.* Let σ = si/ℓ and G = G_i during the cuts of suffix i and the forests below their x_j; then σ ≥ 14. At most σ+(3i+4) ≤ 1.5σ numbers exist then: on the first i paths and in their forests, a₁ to a₃, and heads up to 3i+1. Afterwards let σ = s, G = F. In both cases σΔ·2⁵⁶ = G. At most 7 forms, 129 ratios: fewer than 7·129·1.5σ+21·129 < 1600σ values are excluded (21 pairs among the new forms; for smaller trees, where σ < 14, there are at most two new forms and far more room). Outside the forests the interval has length ≥ G and the step is ≤ 2Δ: at least 2⁵⁵σ−1 values. In a forest the marked node is ≥ G, so there are at least (2/3)⁴¹G/Δ−1 > 10⁶σ values. All numbers are at most 10⁴F = Λs. ∎

## 3. Two nodes with many leaves

> **Lemma 2.** *Let a tree have q ≥ 2 nodes that are not leaves, and let two nodes u, v have at least 100Λq leaves each. Then it is graceful.*

**3.1 The core.** Keep the nodes that are not leaves and, from every pile at a node other than u, v, one leaf if the pile is odd and two if it is even and not empty. This *core* has at most 3q nodes, and the remaining piles away from u, v are even. Let E = 3Λq, N the number of edges, and P the largest even number ≤ N−E; P > 4E. We want u = 0 and v = P.

*Reduce* the core to a tree with u and v identified as the root, and take the numbers of Lemma 1 for it, all ≤ E; S is the set of positive ones, and of the lengths.

| core | reduction | numbers then given | new lengths |
|---|---|---|---|
| (a) u, v adjacent | contract uv | v = P | P |
| (b) the neighbour e ≠ v of u on the path to v has a neighbour z ≠ u, v | remove the edge ue; contract ez to a node, with number t | e = P+t, z = t | P+t (ue), P (ez) |
| (c) else the path is u, w, v, and w has degree 2; suppose u (or v; then exchange names) has a neighbour e ≠ w with a further neighbour z | remove w; contract ez, number t | e = P+t, z = t, w = P−t | P+t (ue), P (ez), P−t (uw), and wv has t |
| (d) else the core is the path u, w, v | none | see below | |

Every other node keeps its number. In (b), (c) ez does not contain u or v, so t > 0. Every other edge keeps its length i or, if just one of its ends moved up by P, gets P−i (at v) or P±i (at e). These *displaced* lengths are different, since the i are. They differ from the new lengths: a neighbour y > 0 of e that did not move gives P+t−y < P+t; in (c) the old length t belonged to the edge from the root to the contracted node, and wv supplies it, so t is not displaced. An edge between e and v (case (b)) keeps its length t.

For each displaced i hang a leaf at v whose number is the new length P±i; its length is i. Now numbers and lengths (apart from the number 0) are the same set: S, P, the displaced lengths, and in (b), (c) P+t, and in (c) P−t.

*Case (d).* All other neighbours of u and v are leaves, as any other node that is not a leaf would show in the core; w has no leaf. With j leaves at v: u = 0, v = 1, w = j+2, these leaves 2, …, j+1, and the leaves at u get j+3, …, N. The lengths are 1, …, N. Done.

**3.2 Clearing the ends.** Give all unused numbers in [1, E] and [P−E, N] to leaves at u. In all at most 3E+1 leaves of u and v are spent so far, as N−P ≤ E+1. What is unused, in both lists, is [E+1, P−E−1].

**3.3 Pairs.** Suppose [L, P−L] is unused in both lists. Let k pairs of leaves hang at nodes p₀ ≤ … ≤ p_(k−1) in [1, E]. Give pair i the numbers

L+i+p_i and P−(L+i); the lengths are L+i and P−(L+i+p_i).

They are different, as i+p_i increases. So the lengths are the reflections x → P−x of the numbers. All lie in the first k+E entries of the interval or in the last k+E. The other 2E entries of these two ends go to v = P, which reflects them too. Then [L+k+E, P−L−k−E] is unused.

*First* the pairs at e, if e = P+t has leaves: use all p_i = t. The numbers L+i+t and P−L−i at the node P+t have lengths P−L−i and L+i+t: the same set; give the other 2E entries to u. *Then* all remaining pairs away from u and v, which hang at nodes with numbers in [1, E] (w has none). The ends never meet: the interval has as many entries as leaves remain, and u and v each keep more than 100Λq−(3E+1) > 4E+1 leaves for the 4E entries needed.

**3.4 Finish.** Now only leaves at u and v remain, an odd number, for an interval symmetric about P/2. Exactly one of the two remaining counts is odd: this node takes P/2. The pairs {x, P−x} go both to u or both to v. ∎

## 4. Many piles

**4.1 Constants.**

| constant | value | what it is |
|---|---|---|
| λ | 10¹⁶ | nodes per supplier (§5.2) |
| J | 10⁴⁰ | number of depths of components (§5.5) |
| B | 10⁴³ | W = Bh |
| K | 10²⁴¹ | leaves that make a node a site |
| δ | 10⁻⁹⁵ | share of the leaves that makes a side heavy |
| D | 10⁴⁰⁰ | |

They are chosen in this order, each from earlier ones. Trees with at most two nodes are trivial, so q ≥ 1. Let N = n−1 ≥ Dq/2 be the number of edges. Let v\* be a node with the largest pile, t\* leaves.

* If N ≥ Λ(N+1−t\*), Lemma 1 with root v\* finishes.
* If a second node has at least 100Λq leaves, Lemma 2 finishes.

So from now on the other piles have together N+1−t\*−q > N/Λ−q leaves, and **each of them is below 100Λq.**

**4.2 Sites.** Let V be the nodes other than v\* with at least K leaves. Nodes with fewer than K have at most Kq leaves together, so V has at least N/Λ−(K+1)q ≥ N/(2Λ) leaves. Colour the tree in two colours; V₁ is the part of V in the colour that has at least half of the *nodes* of V, V₂ the other.

* If V₁ has at least δN leaves: the *sites* are V and v\*. A is the colour of V₁.
* Otherwise the sites are V₂ and v\*. A is the colour of V₂, which has at least N/(4Λ) leaves. The piles of V₁ are treated as part of the tree U below.

Let k be the number of sites other than v\*. At least k/2 of them are in A, and ω = their number of leaves is ≥ δN, or ≥ N/(4Λ). As each has fewer than 100Λq, k ≥ δN/(100Λq) ≥ **10¹⁵¹** with much to spare. Also k ≤ q. Let U be the tree without the piles of the sites. So

|U| ≤ (K+1)q in the first case, ≤ (K+1)q+δN in the second. (1)

**4.3 The smaller tree.** Take two sites in A and let u, w, x be the first three nodes of the path between them, u a site; it has at least two edges. Consider the subtree spanned by the sites, w and x. *Special* are the sites, u, w, x, and the branch nodes of this subtree: at most 2(k+3)−2. On each path between consecutive special nodes keep the first and the last inner node and up to eleven more, so that a block of 12m consecutive inner nodes is left out (m ≥ 0), and join its two neighbours by a *shortened edge*. This keeps the colours, and both ends of a shortened edge are not special.

Every kept node may have further children in U, outside the spanned subtree (the nodes left out of a shortened edge do not count as children). If their number is odd and one of them, c, has height ≤ 1, keep c, and one leaf of c if c has an odd number. Hence:

> (2) *at each kept node the number of children left out is even, or one of them starts a downward path of three edges.*

The smaller tree has h nodes, k ≤ h ≤ 3(2k+4+13(2k+3)) ≤ 200k. Let ν = |U|−h be the number of nodes still to be put back.

**4.4 Scales.** S is the largest power of two ≤ k/λ, and µ = ⌊S/λ⌋. So

k/(2λ) < S ≤ k/λ, k/(3λ²) ≤ µ ≤ k/λ², h/µ ≤ 600λ² = 6·10³⁴, µ > 10¹⁰⁰. (3)

W = Bh; W/µ ≤ 6·10⁷⁷.

## 5. Numbering the smaller tree

**5.1 Coordinates.** P = ⌊N/4⌋, a₀ = 11S/8, b₀ = P−a₀, Q₀ = b₀−a₀; a, b, Q are four times a₀, b₀, Q₀. I = 8W. P > 100W.

> **Lemma 3.** *The smaller tree and some leaves (at most 10⁸² at each site, leaving aside) can be numbered so that the unused numbers are a+[I, Q−I] and the unused lengths [I, Q−I]. Each node of the smaller tree has number 4(a₀+i) or 4(b₀+i), i whole, |i| ≤ W; only sites and x may have the form with a₀, or i = 0. For each |i| ≤ µ and each of a₀, b₀ there is a site with this number, called a **donor**. There are ⌊10⁻¹²µ⌋ groups of eight further sites, with numbers 4(a₀+i), 4(b₀+i), i = ±d, ±2d, with different d ≡ 1 mod 12 and S/1000 ≤ d ≤ S/1000+10⁻⁶µ. The leaves of the group sites are untouched. If the **capacity** of a group is ⌊(its smallest pile)/12⌋, the capacities add to at least ω/(5·10⁴⁵)−9Λq.*

*Two grids.* We divide all numbers by four. Leaves with numbers above 4P (at most 3) go to u, which gets 0. A whole z stands for 4z; a half-integer z (on the *half grid*) stands for the three numbers 4z−1, 4z, 4z+1, always used together by three leaves at one node. Nodes of the tree are whole. Differences from a whole number keep such triples.

*Names.* An *input* v is the number a₀+v; an *output* v is the length v. On both lists **L_j = j, H_j = Q₀−j**, *depth* j, sides L and H. A node at a₀+i is *low*, at b₀+i *high*. The *outer depth* of an input is its distance from 0 (low) or P (high); for L_j and H_j it is a₀+j. A leaf with input v has output v−i at the low node a₀+i, and Q₀+i−v at the high node b₀+i. So

> (4) *from depth j to depth l: an L-input keeps its side at the low node of offset j−l and changes it at the high node of offset j−l; an H-input keeps it at the low and changes it at the high node of offset l−j.*

In particular donors do it if |j−l| ≤ µ < j, l.

**5.2 The longest lengths.** The length P−j has *deficit* j. We pay with leaves all deficits up to 3T/2, T = 1024S; that is, all outputs H_j with j ≤ R := 3T/2−2a₀ = 1533.25·S. These leaves are *provisional*.

Deficits 0 and 1 are left to the edges uw, wx, as u = 0, w = P, x = 1. The other deficits below 2²⁰ are paid by leaves at u. Put a site at outer depth 1 on the high side. For the scales s = 2²⁰, 2²¹, …, T pay the deficits j ∈ [s, 2s), j ≤ 3T/2, on both grids:

* j < 3s/2: at a low supplier of outer depth p, leaf on the high side at outer depth j−p;
* j ≥ 3s/2: at a high supplier of outer depth p, leaf on the low side at outer depth j−p.

For s < 2³⁰λ the suppliers are u (p = 0) and the high site with p = 1. For larger s take ⌊s/λ⌋ low sites with p ∈ [.154s, .155s], p ≡ 3 mod 12, and ⌊s/λ⌋ high sites with p ∈ [.096s, .097s]. (These windows are wide enough.) On each grid and in each half-scale, j increases while the supplier's depth p decreases, each supplier serving a run of ⌈·⌉ of the mean length. So the leaf depths j−p increase strictly, and each supplier pays at most 4λ leaves, u and the site at depth 1 at most 2³⁵λ.

*Nothing collides:*

| what | where (outer depth) |
|---|---|
| high leaves of scale s | [.845s, 1.346s), or [s, 1.5s) for s < 2³⁰λ |
| low leaves of scale s | [1.403s, 1.904s), or [1.5s−1, 2s−1) |
| low suppliers of scale s | [1.232, 1.24]·s/8: between the low leaves of scales s/16 and s/8 |
| high suppliers of scale s | [1.536, 1.552]·s/16: between the high leaves of scales s/16 and s/8 |
| donors, groups | [1.371S, 1.379S]: on neither side a leaf or supplier |
| all leaves | below 1.42T < R |

For the last row: on scale T only j = 3T/2 is paid at a high supplier, at depth ≤ 1.404T.

**5.3 Placing the sites.** *Closing* a set of nodes means adding, again and again, a node with at least two neighbours in it. Counting edges, p nodes grow to fewer than 2p. Let at most eight nodes be added to a closed set X, and close again: a node then added has at most one neighbour in X, and its other earlier neighbours lie in different components of the new nodes, each of which contains one of the eight. So it has at most nine.

Start with {u, w, x}, which is closed. Sites for fixed places are always taken in A, never v\*. *Extra* nodes, added by closing or in step 2, get high numbers: in A with outer depth in [1.40T, 1.41T]; outside A with outer depth z ∈ [.39T, .39T+S/10⁵], z ≡ 0 mod 12. Both ranges are free of leaves and sites. So low nodes are in A, and every edge has an end w or an extra node of depth z outside A.

*Extra nodes can be placed.* At most 10⁷µ nodes will be closed in all (below). A new extra node must avoid the earlier numbers; for each earlier neighbour the earlier lengths (two values each); and the midpoints between two of its neighbours: fewer than 2·10⁸µ values. The narrower range offers more than 8·10⁹µ.

*Lengths by range.* Let y be a site at low depth p or high depth p, p ≤ .155T resp. ≤ .097T.

| edge | deficit, or length if short |
|---|---|
| y–w | deficit p (low), length p (high), < .16T |
| y–z | deficit z+p (low), length z−p (high), in [.29T, .55T] |
| extra in A – w, extra in A – z | length in [1.40T, 1.41T], in [T, 1.03T] |

So lengths in different rows never agree, nor a deficit with a short length (P > 100W).

**Step 1: groups.** Let G = ⌊10⁻¹²µ⌋. For j = 0, …, G−1 take the eight heaviest sites in A not yet closed and not v\*, place them, and close. Before group j at most 2(3+8j)−1 nodes are closed. Order the piles of the sites in A, without v\*: w₁ ≥ w₂ ≥ …. Then the smallest pile of group j is at least w_(16j+16). **Each group will be used up to its *own* smallest pile. So no common lower bound for the piles is needed**, and no factor log n is lost; B. Liu names this as the main difficulty. The smallest piles add to at least (1/16)·Σ_(r=16)^(16G+15) w_r ≥ (1/16)(16Gω/k−15·100Λq), and G ≥ k/(4·10⁴⁴) by (3). Dividing by 12 and rounding gives the claim on capacities.

*The value d.* The eight sites are not adjacent, and each has at most one closed neighbour. Their numbers and lengths are at most 16 forms in d with slopes ±1, ±2. On each side the slopes of the numbers are different. So are those of the deficits, and those of the short lengths, of edges y–w, and likewise of edges y–z. So each coincidence of two forms, or of a form with an earlier entry, excludes at most one d: at most 16(20G+16) < 10⁻⁶µ/13 values, while there are at least 10⁻⁶µ/12−1.

**Step 2: small components.** Let m₀ be the number of fixed places still to be filled: suppliers, the place at depth 1, donors; m₀ ≤ 2·2048·S/λ+1+2(2µ+1) ≤ 5000µ. Let L = ⌊k/(15000µ)⌋ ≤ 2·10²⁸. Root the smaller tree; while some remaining subtree has more than L nodes, remove the root of a lowest such subtree. Each removal uses up more than L nodes, so there are at most h/(L+1) ≤ 3·10⁶µ. Add the removed nodes to the closed set one by one, closing each time. Now every component outside the closed set has at most L nodes.

Counting edges as above, in all (later steps included) fewer than 2(3+8G+3·10⁶µ+m₀) < 10⁷µ nodes are closed. So at least k/3 sites in A, without v\*, are outside, in at least k/(3L) ≥ 5000µ ≥ m₀ components.

**Step 3: one place in each component.** Choose m₀ of these components and one such site y in each. It has at most one closed neighbour. Give the places first to those with none or with w, in any way. The others have a neighbour of depth z; go through them by increasing z, and give the low places by increasing p, the high ones by decreasing p. Then the deficits z+p increase strictly, and so do the lengths z−p. *No collision with earlier lengths:* at w, the depths p are different. At z, an equality z+p = z′+p′ or z−p = z′−p′ with an earlier node of depth p′ on the same side (u, x, or in a group) needs |p−p′| ≤ S/10⁵ and p ≡ p′ mod 12. Low: p′ = 0, 1 is excluded, as small low places are ≡ 3 and donors are far away; group depths are farther than S/10⁵ from every donor and supplier. High: the same, without 0 and 1. Then close: the components proceed independently, each with one new site, so each extra node has at most two earlier neighbours.

Finally remove each provisional leaf whose length is also the length of a closed edge. **All outputs H_j, j ≤ R, are used exactly once.** All closed edges have a deficit ≤ 3T/2 or a length < R. Call the closed set C.

**5.4 The remaining ends: tasks.** Unused may still be inputs of depth −a₀ ≤ j ≤ R on both sides, and outputs L_j, 0 < j ≤ R. On both grids together these are fewer than 10R. Give each, now and for good, to a different site outside C, of either colour; there are enough, as 10R+10⁷µ < k/2. If this site later gets the number b₀−t, it uses the entry by a leaf:

| task | other end of the leaf |
|---|---|
| input L_j | output H_(t+j) |
| input H_j | output L_(t−j) |
| output L_j | input H_(t+j) |

So every task uses one further entry, with depth within R of t.

**5.5 The components outside C.** They have at most L nodes, and each of their nodes has at most one neighbour in C. We place all their nodes at b₀−t, with R < t < W. The *demands* are the inputs H_t, the outputs of their edges, and the further entries of the tasks. On each grid there are as many demanded inputs as outputs: the smaller tree with its leaves has one number more than lengths, just as the whole grid {0..P} against {1..P}. The ends are used up in both lists, and they too hold one input more than outputs: 2(a₀+R+1) inputs of depth ≤ R, against 2a₀+R+1 outputs H_j and R outputs L_j. All demands lie beyond the ends, and all leaves placed so far inside. So beyond the ends equally many entries are demanded. On the half grid all these counts are equal: 2(a₀+R) and 2(a₀+R). Call this number s₀; s₀ ≤ 2h.

*Depths.* **For each component choose z at random, uniform and independent, among (2i+1)/(2J), i = 0..J−1.** Its nodes of one colour get the *share* f = z, the others f = 1−z. Each node gets t within W/(20J) of fW. The demands then lie at depths within W/(10J) of φW, where

* φ = f for the node itself, its task, and its edge to C (at b₀−p the output is L_(t−p), at a₀+p it is H_(t+p), |p| ≤ R);
* φ = |1−2z| for an edge inside the component: output L_(|t−t′|).

For this we need R ≤ W/(20J), true as R < k/10¹² and W/(20J) = 50h. As J is even, φ ≥ 1/(2J) and φ ≤ 1−1/(2J). So all demands have depth strictly between R and W, and t > 2R.

> **The averaging step.** *There is a choice of the z such that, on each grid and list, the number of demands of depth ≤ r differs from s₀·min(1, r/W) by at most 3.2h/J, for all r.*

*Proof.* The components, their tasks and their edges to C are fixed before the z are chosen. z and 1−z are uniform on the midpoints of J equal cells of [0, 1]; |1−2z| is uniform on those of J/2 cells, as J is even. So for each demand P(φ ≤ ρ) is within 1/J of ρ. With the shift 1/(10J) in depth, it is enough that the number X(ρ) of demands with φ ≤ ρ is within h/J of its mean, for all ρ: then the error is at most 1.1·s₀/J+h/J ≤ 3.2h/J. X is a sum of independent terms, one for each component C′, between 0 and 3|C′|. So its variance is at most Σ(9/4)|C′|² ≤ 2.25·Lh. By Chebyshev's inequality X(ρ) is off by more than h/J with chance at most 2.25·L·J²/h. X(ρ) changes at no more than 2J values of ρ. So with two lists and two grids the chance of any failure is at most 18·L·J³/h ≤ 3.6·10¹⁴⁹/h < 1, since h ≥ k ≥ 10¹⁵¹. ∎

(Folz spreads the copies of each *type* of component evenly. That costs a rounding error for each type, and there are about exp(10²⁸) types.)

*Placing.* Go through each component so that each node has at most one earlier neighbour inside. A new node brings at most two inputs and three outputs. Each must differ from at most 2h earlier entries of its list (one value of t for an input, at most two for an output). Two outputs at the node are equal only if its number is the midpoint of two different neighbours (the leaf of an input task counts as one): at most 3 values. The two inputs of an output task differ, as j > 0. So at most 16h+3 values of t are excluded, and there are at least W/(10J)−1 = 100h−1.

**5.6 Reverse matching.** What is unused with depth R < j < 2W we match by donors.

> **Lemma R.** *Take a block of inputs and a block of equally many outputs, each sorted by depth (at most one entry for each side and depth). Match them in reverse order. If all pairs differ in depth by at most µ, and all depths exceed µ, donors can do it, and each is used at most twice.*

*Proof.* By (4). A given donor, say low with offset i, serves L-inputs with j−l = i and H-inputs with l−j = i. Along the L-inputs j increases strictly and l does not increase, so j−l takes each value at most once. The same holds for H-inputs, and for a high donor. ∎

Sort all unused inputs of the strip by depth, and all unused outputs; the two lists are equally long on each grid. Cut both into blocks of β = ⌊µ/10⌋ by rank. *Matched depths differ by at most µ:* any ⌊µ/4⌋ consecutive depths contain at least .49µ unused entries of each list, since at most 2h(µ/4+1)/W+6.4h/J < µ/100 are used; and the numbers of unused inputs and outputs up to depth r differ by at most 6.4h/J < µ/100. So if an input of depth j and an output of depth l > j+µ were matched, their ranks would differ by more than .49µ−.01µ > β. The same with the roles exchanged.

There are at most 44W/µ+1 blocks for each grid, so each donor spends at most (2+6)(44W/µ+1) ≤ 2.2·10⁸⁰ leaves. Unused now are the inputs and outputs v ∈ [2W, Q₀−2W] on both grids. In original numbers: a+[8W, Q−8W] and [8W, Q−8W]. This proves Lemma 3. ∎

## 6. Putting back the other nodes

Original units again. Now L_j = j and H_j = Q−j for whole j, an input v is the number a+v. A node has the *coordinate* p if its number is a+p or b+p.

**6.1 Self-paying moves with signs.**

> **Lemma 4.** *Let Z = 10⁷(ν+I+1), 2Z < Q. Given at most I forbidden depths, the ν missing nodes can be put back so that each has its own depth in [I, Z], not forbidden, and uses at this depth one input and one output. Lengths of the smaller tree are kept as a set (shortened edges are replaced).*

*Proof.* *Rule.* A new node with coordinate p > 0 gets a+p = input L_p; with p < 0 it gets b+p = input H_|p|. Old coordinates are multiples of 4 of size at most 4W < I, new ones have size ≥ I. So if an edge joins coordinates p, p′, not both old, at different references, the one at a has the larger coordinate. Hence its output is L_j or H_j with j = |p−p′|. So it is enough that **the sizes of the new coordinates are different, and are as a set the sizes of the differences** along new edges.

*Moves from p ≠ 0,* for any sign of x: children x, p−x; a path x, p−x, p−2x; a single child p/2. From p = 0: any child x.

*A shortened edge* U₁U₂ with 12m nodes left out. Both ends are not special, so they are at b with coordinates ≠ 0. From U₁ make two paths of three with parameters s, 7s, ending at U₁−16s; from U₂ two with 3s, 5s, ending at U₂−16s. Twelve nodes; the two new ends have the old difference. Repeat m times between the new ends, and join the last two. This last edge has difference |U₁−U₂| ≤ 8W = I. Ends of different sign would differ by at least 2I; so they have the same sign and reference, and the edge has exactly the old length.

*Children left out,* at old and new nodes, from top to bottom. At p = 0 take any x. At p ≠ 0 make pairs x, p−x. If the number is odd, first use a downward path of three edges if there is one. If not, one child gets p/2; by (2) this happens only at a new node, and all below it has height ≤ 2. So this child has only leaves below it: pairs x, p/2−x, and perhaps one leaf p/4. We take all parameters divisible by 4. Then every p at which a half is taken is divisible by 4, and p/2, p/4 are whole.

*Choice.* Each parameter x or s is a multiple of 4, has the sign of p (of U₁ for an edge), and size at most Z/64. Then all sizes stay ≤ Z: with equal signs a subtraction of at most Z/4 cannot pass the larger of |p| and Z/4; if U₂ has the other sign, |U₂| ≤ I. We ask of each free form: size above 4I (so halves and quarters exceed I); no ratio ±1/4, ±1/2, ±1, ±2, ±4 to another; neither it nor its half or quarter at a forbidden depth. No such equation is an identity. In the edge move the forms have slopes of size 1, 1, 2, 7, 9, 16 on one arm (s, U₁−s, U₁−2s, 7s, U₁−9s, U₁−16s) and 3, 3, 6, 5, 11, 16 on the other. Slopes with such a ratio are 1, 1, 2 and 3, 3, 6, where an identity would make U₁ = 0 or U₂ = 0, and 16, 16, where it would make U₁ = U₂. For a path or a pair it would make p = 0. So at most 12 forms with 10 ratios, the small sizes and the forbidden depths exclude fewer than 120(ν+7I+14) values, and there are at least Z/256−1 > 39000(ν+I+1)−1. ∎

After this, each depth in [I, Q/2) has one or two unused inputs, and equally many unused outputs.

**6.2 Three depths at a time.** Work in each remainder e = j mod 4 separately, j = 4v+e. By (4), with offsets in units of four, a parent of offset i moves v by ±i; e is kept.

> **Lemma 5.** *A group with value d can match everything unused at the depths v, v+d, v+2d, with at most six leaves.*

*Proof.* List the unused inputs by depth, and the outputs in the same way; c₁, c₂, c₃ ∈ {1, 2} at the three depths. Shift cyclically by the largest count M. No input stays at its own depth, since M ≥ c_i and c₁+c₂+c₃−M ≥ 2 ≥ c_i. So every change of depth is ±d or ±2d. ∎

One unit of capacity pays for this, and the groups use at most half of each of their piles.

**6.3 The schedule.** Let M₁ = Z+S. We match all depths in [I, M₁]. *Before* applying Lemma 4:

1. For each e and each v ≡ 0 mod 3 with I ≤ 4v+e ≤ Z take the triple v, v+d, v+2d, and no group is used beyond its capacity. At most Z+1 units are needed. **First deal the units out to the four remainders e; then, within each e, sort its units so that d does not decrease as v grows.** (One group may serve several e.) They are there, by (1), Lemma 3 and I ≤ 1600Bk: in the first case ω/(5·10⁴⁵)−9Λq ≥ 10²⁵⁸q > 2·10²⁴⁹q > Z+1; in the second ω/(5·10⁴⁵)−9Λq ≥ 3·10⁻⁸⁷N > 2(10⁷δN+2·10²⁴⁹q), as 9Λq < 10⁴²q is far below 10⁻⁸⁸N ≥ 10³¹¹q.
2. As d ≡ 1 mod 3, the three columns have different remainders mod 3, and each increases strictly. So triples do not overlap. They reach at most Z+8(S/1000+10⁻⁶µ) < M₁. Column 1 is all of its class in [I, Z]. In columns 2 and 3 the places missed between the first and last are the extra steps divided by 3: at most 10⁻⁶µ *holes* for each e.
3. Treat the holes y that are more than 2S (in depth j) away from both ends of [I, M₁]. For each choose an own triple with first place x ∈ [y, y+µ], such that the distances x−y are different within each e. The places y to y+µ are at most 4µ apart in depth, and **4µ < S by (3)**; so the margins keep [y, y+µ] inside the range of first places: depth at most M₁−2S+4µ < Z. There are at least µ/3−1 candidates, and each earlier hole excludes at most two.
4. Forbid for Lemma 4 these holes and the three depths of their triples: at most 16·10⁻⁶µ < I depths.

Now apply Lemma 4. At forbidden depths both inputs and both outputs are unused. For each treated hole exchange the depths y and x by the two low donors with offsets ±(x−y), two leaves each; and x+d, x+2d by low members of the group, offsets ±d, two leaves each, within the unit. A donor pays at most 2 for each e, 8 in all. Match the other triples by Lemma 5.

What is unused in [I, M₁] lies within 2S of an end. Cut each of the two margins, for each e, into intervals of µ+1 consecutive v. In each, inputs and outputs have equal counts at every depth; match them by Lemma R. As S/µ is at most about λ, this is at most 2·4·(λ/2+3) blocks, two leaves each per donor.

With M = M₁+1, unused are exactly the numbers a+[M, Q−M] and the lengths [M, Q−M]; only leaves at sites are left, as many as numbers. Also 2M < Q.

## 7. The exact leaf counts

> **Lemma 6.** *Let 4 | Q, b = a+Q. Let the unused numbers be a+[M, Q−M], the unused lengths [M, Q−M], and one leaf left for each. Let all parents have numbers a+4d or b+4d, |d| ≤ W, 4W < M. Let 1 ≤ µ ≤ W, r = ⌈W/µ⌉, and let for each |d| ≤ µ both a+4d and b+4d have at least 10⁶r³ leaves left. Then all leaves can be placed.*

*Example.* With parents a and b only (µ = W = 0 in spirit): the number a+x has length x at a and Q−x at b, as in §3.4.

A low parent of offset d sends x to x−4d, a high one to Q+4d−x.

**7.1 Parity, four classes.** Use three leaves with length equal to x: for x = Q/2+2 the high donor of offset 1 if the sum of the offsets of all leaves is odd, otherwise the low donor 0; for x = Q/2 the high donor 0 if the number of high leaves is then odd, otherwise the low donor 0; for x = Q/2−2 the low donor 0. An even number of leaves is left. So now

> (5) *the number of low leaves, the number of high leaves, and the sum of all offsets are even.*

The depths M ≤ j < Q/2, without Q/2−2, split by j mod 4 into four classes. Each is a run with step 4 (Q/2−2 would have been the last of its class); number its depths 0, 1, 2, …. By (4) the low parent d sends L_i, H_j to L_(i−d), H_(j+d); the high one to H_(i−d), L_(j+d). Classes differ by at most 4 in their number of inputs, each even.

*Allotment.* Let F = 10⁵r³ (even). Give each class F leaves from each donor. Give the first class one more from each parent with an odd number of leaves. Divide the rest in pairs to fill the classes. This is possible, as each class has at least ((4µ+2)·10⁶r³−3)/4−4 > (4µ+2)F+4W+2 inputs (W ≤ rµ). All is in pairs but the single leaves, so (5) holds in each class separately.

**7.2 Parents with |d| > µ.** In one class, we use up a first *block* of consecutive depths with all pairs at high parents with |d| > µ and all single leaves at low ones, then a second block with the roles exchanged. (Exchanging the names L, H of the outputs exchanges the roles of low and high.) (If r = 1 then W = µ, there are no such parents and nothing is to be done. So let r ≥ 2.) First block:

*Pairs.* Let there be p pairs, with offsets d₁, …, d_p. We look for arrows i → i−d_m, with different tails i and different heads, modulo p+1. (This is a case of M. Hall's theorem; the following proof is his method.) Insert the arrows one by one. To insert displacement e, take two free heads u, v and try the tail x = u−e. If x already has an arrow, to w, replace it by x → u, and go on with (v, w, w−x) for (u, v, e). Here u+v−e does not change; call it c. The tail tried is always c−v. The first v was free; each later v is the head of an arrow not yet touched. So these v, and the tails tried, are all different, and the procedure ends.

Take the tails i in 0..p as whole numbers. An arrow uses two leaves at the high parent d: L_i → H_(i−d) and H_(i−d) → L_i. So on each side the same indices are used as inputs and as outputs, each once. They lie in [−W, p+W]; shift this to the start of the block. On each side just one remainder mod p+1 is missing; an index in [W, p−W] is the only one of its remainder in [−W, p+W]. So all unused indices but one are within 2W of an end.

*Single leaves.* In the next 100r²W depths, for each low single leaf with offset d make a cycle on the L side: a step by −d, then r steps of sizes ⌊|d|/r⌋ or ⌈|d|/r⌉ back (zeros omitted), which low donors make, as W/r ≤ µ. Each cycle uses the same indices as inputs and outputs. At most 2W·(r+1)² shifts hit an earlier cycle, and there are more than 99r²W−1. A donor makes a step for at most 2r+1 values of d, so at most r(2r+1) steps.

*Rest of the block.* On each side the same indices are unused in both lists. Cut the block into intervals of µ+1 depths and match in reverse order in each, one side at a time, with low donors (Lemma R; one use per side and interval). The ends and the cycles' stretch meet at most 100r³+4r+12 ≤ 110r³ of these intervals.

So a donor gives at most 220r³+3r² ≤ 223r³ leaves to a block, at most 446r³ < F−10 to both. All these leaves come from the allotment, so the blocks fit into the class. In each block every parent's use is counted so that (5) survives: the high leaves come in pairs, all leaves are twice the depths, and the sum of offsets has the parity of Σ(changes of depth) = 0.

**7.3 A walk.** In what is left of the class only donors have leaves: A_u at the low donor u, B_v at the high donor v, each at least 10, ΣA, ΣB and ΣuA_u+ΣvB_v even. Use inputs and outputs in order of depth: let i, j be the next indices of the L- and H-inputs, k, l of the L- and H-outputs. Always i+j = k+l. Put u = i−k = l−j and v = i−l = k−j.

| leaf | parent | (u, v) moves by |
|---|---|---|
| L_i → L_k | low, offset u | (0, +1) |
| H_j → H_l | low, offset u | (0, −1) |
| L_i → H_l | high, offset v | (+1, 0) |
| H_j → L_k | high, offset v | (−1, 0) |

So **a closed walk from (0, 0) in the square [−µ, µ]² with A_u vertical steps in each column u and B_v horizontal steps in each row v places all leaves:** at the end i = j = k = l, everything up to there is used, and the number of steps is right.

**7.4 The walk exists.** We look for edges with multiplicity in the square, A_u in column u, B_v in row v, such that all degrees are even and all edges are connected with (0, 0). Then an Euler tour is the walk.

*Parities.* The boundary of a unit square between columns i, i+1 and rows j, j+1 has one edge in each of these columns and rows, and even degrees. We need a number ≡ Σ_(u≤i) A_u of squares in column gap i and ≡ Σ_(v≤j) B_v in row gap j. Both prescriptions have the same total parity: the difference of the totals is Σ(µ−u)A_u−Σ(µ−v)B_v, even by the three conditions. Arrange the gaps in the path c₋µ, r₋µ, c₋µ₊₁, r₋µ₊₁, …, r_(µ−1). From one end choose edges of this path so that each gap has the right parity at its turn; the last is right by the total. An edge is a square, with column gap i and row gap j, i = j or i = j+1. Each gap has at most two, so each column and row gets at most 4 edges, of the right parity.

*Connection.* Take the staircase (−µ, −µ), (−µ+1, −µ), (−µ+1, −µ+1), …, (µ, µ), each edge twice; also twice the edge above (−µ, −µ) and the edge left of (µ, µ). This is two edges for each column and each row. The staircase meets (0, 0) and every chosen square. So far at most 6 ≤ 10 edges for each; the missing even numbers are added by repeating one of these doubled edges. ∎

## 8. End of the proof

Apply Lemma 3, then §6, then Lemma 6 with the W of §4. All sites have numbers a+4i, b+4i with |i| ≤ W. We have 4W < M, and r ≤ 10⁷⁸.

*Leaves per site.* A donor spends at most 2.2·10⁸⁰ in §5.6 and fewer than 10¹⁷ in §6.3, and must keep 10⁶r³ ≤ 10²⁴⁰. Suppliers spend at most 2³⁵λ+3+2²² each, sites with tasks at most 3. These do not include the groups. All is below K = 10²⁴¹. A group uses at most half of each pile. So all leaves are placed, and the tree is graceful. ∎

*What fixes D:* the capacity of the groups, δ/(5·10⁴⁵), against the nodes put back, 10⁷K. So D is about K·10¹⁵⁰. K is about (J·h/µ)³; the averaging step needs only J about 10⁴⁰. No attempt was made to lower it.

## 9. My check

**By hand.** Every line of §§2 to 8 was worked out again. §§5.3 to 5.5, 6 and 7 were derived from nothing and then compared with the [first version](few_nonleaves_number.md). No step rests on a computation.

**The join from §5.3 into §§5.4 and 5.5,** which no program had carried out, is where I looked hardest. What has to fit:

* *Nothing of C reaches beyond the ends.* Numbers in C and provisional leaves have outer depth below 1.42T, so depth below 1.42T−a₀ < R. Closed edges have a deficit of at most .55T or a length of at most 1.41T < R.
* *Every end entry has an owner.* Outputs H_j up to R: a leaf or a closed edge, once each. All others, and the numbers set free by cancelled leaves: one task each. So the ends are full in both lists, and the counts beyond them agree (§5.5).
* *No demand falls back into the ends.* Depths beyond the ends are at least W/(2J)−W/(10J) > R, and t > 2R, so t−j > R for every task.
* *The choice of z comes last.* Tasks and components are fixed before, so the terms for different components are independent.

**By program** ([folder](../../tools/meet/referee/check_few_nonleaves_number_B/), `run.sh`, about four minutes, one thread), written from the page. What they show is an **Observation**.

| program | what it does | result |
|---|---|---|
| `constants_B.py` | every comparison between constants, set up anew, exact fractions | 465 hold (most are the same few lines for many r or σ) |
| `join_B.cpp` | **§§5.2 to 5.6 as one piece** on 8 trees of 1.4 million nodes in four families: ends, 359 fixed places, closing, about 741,000 tasks, placing, reverse matching, both grids. Checked: every number and length once, ends full, equal counts, each donor at most twice in a block | all pass; the largest change of depth is 6 to 47, where 80 is allowed |
| `rest_B.py` | **§§6 and 7 as one piece**, from the interval of Lemma 3 to the last leaf, 30 random cases (8 of them in `run.sh`) with Q about 3.9 million: 1500 to 2100 nodes put back, 96 holes, 380 to 540 parents with \|d\| > µ | all pass: every number and length of the interval once |
| `tower_B.py` | the size in [one_size.md](one_size.md), rounded up | a tower of 19 tens |

*Scaled down in `join_B.cpp`:* S = 4096, T = 32S, µ = 80, components of at most 5 nodes, wider windows, no heavy groups (referee A's `place_A.py` has them). *Scaled down in `rest_B.py`:* Z, µ, S, the 100r²W depths for the cycles, and the leaves per donor; and the parameters of Lemma 4 may be as large as Z/20 and Z/8. With Z/64, as in §6.1, four of the first twelve cases stopped for lack of room. At that size the condition "above 4I" alone can exclude more values than there are; on the page there are 39000(ν+I+1)−1 values against fewer than 120(ν+7I+14) excluded.

**What these programs do not show.** At this size a random choice of z errs by about √h, which is more than 80; so `join_B.cpp` spreads the components evenly, type by type, as Folz does. The averaging step itself was tested apart by referee A. With pieces of up to 6 nodes there are about 610 types, and the last bound **fails**: the change of depth is 108 and 117, where 80 is allowed; all earlier checks pass. The error grew with the number of types (7, 60 to 96, about 190, about 610 types: 6, 22 to 31, 46 to 47, 108). That is the rounding for each type which the averaging step avoids. No whole tree was numbered from §4 to §7 in one run: the sizes needed are out of reach.

## 10. What differs from the first version

**Arguments changed: none. Constants changed: none.** A1 to A6 are the repairs of referee A; the seventh is about section numbers inside two old programs, which I left as they are.

| | where | now |
|---|---|---|
| A1 | §1 | the credit: most constants are Folz's |
| A2 | §2.3 | the other children of the root get numbers in (2F, 3F) |
| A3 | §5.3, step 1 | each group is used up to its own smallest pile; why this matters |
| A4 | §6.3, step 1 | units are dealt to the four remainders first, then sorted by d |
| A5 | §6.3, step 1 | the term −9Λq in the second case |
| A6 | §6.3, step 3 | 4µ < S |
| B1 | §2.3 | the short forest below a₂ = x₁ is numbered with the later ones. It belongs to no path, so the count "at most 1.5σ" did not include it |
| B2 | §5.5 | the counts of the ends are written out, for both grids; tasks are fixed before z |
| B3 | §5.6, §8 | a donor spends at most 2.2·10⁸⁰ there, ten times less than printed |
| B4 | §7.2 | the case r = 1 is set apart: 100r³+4r+12 ≤ 110r³ needs r ≥ 2 |
| B5 | §§2.6, 4.2, 4.3, 5.4 | wording: small trees; "half" counts nodes; what counts as a child; task sites may have either colour |

## 11. Words

| word | plain meaning | example |
|---|---|---|
| pile | the leaves at one node | a star is one pile |
| site | a node with at least K leaves that takes part in §§4 to 7 | |
| deficit | how much an edge is shorter than P | length P−3 has deficit 3 |
| input, output | an unused number, an unused length, counted from a, from 0 | §5.1 |
| depth; side L, H | distance from the nearer end of the list; which end | L₅ = 5, H₅ = Q−5 |
| low, high node; offset | near 0 or near N; distance from a or b in units of four | a+4·7 is low, offset 7 |
| donor | a site at a small offset; changes a depth by its offset | |
| group | eight sites at offsets ±d, ±2d from a and b | |
| closed set | no node outside has two neighbours in it | a path |
| task | an entry near the ends that a site must use by one leaf | |
| coordinate | number minus a or minus b | |
