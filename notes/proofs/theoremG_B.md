# Theorem MP: with many piles, every node that is no leaf can carry 0 (reader B, 2 January 2027 UTC)

## 1. Answer first

A *pile* is the set of leaves at one node.

> **Theorem MP.** *Let a tree have q nodes that are no leaves. If all piles but the k₀ largest have together at least C·q leaves, then every node that is no leaf can carry 0 in a graceful labelling. **k₀ = 2·10⁵² and C = 10¹⁹⁰** will do.*

There is no condition on the shape, on where the node is, or on the k₀ largest piles. *Example:* any tree with q ≥ 2k₀ nodes, with between 2C and 20C leaves added at each.

> **What is left** (§9). *For H ≥ 1 let D = (C+1)(H+1)^(k₀). If a tree has n ≥ D·q nodes and some node that is no leaf cannot carry 0, then there are between 1 and k₀ piles, each at least H times as large as all the rest of the tree together.*

*The name:* MP for "many piles". It is Theorem G in the first version and with referee A; G and W are taken in the README.

**Status.** A complete written argument; **Proved, 2 Jan 2027:** a [fresh reader](theoremMP_fresh.md) passed it; three sentences made exact after that report carry **[F]**. [Referee A](../../tools/meet/referee/theoremG_A.md) found no gap in the [first version](../zero_piles_linear.md) beyond five mends. My own check passes (§10), with seven more changes. All readers are AI. No step is machine-only.

**Method and credit.** The machine is that of F. Folz, [*The Graceful Tree Conjecture for Large Trees*](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§9 to 12, in the form of our [Theorem F](few_nonleaves_number_B.md) (**F** below; it says what is his, and that he builds on Younso, Liu, Wu and M. Hall). That every node can carry 0, with the exceptions D(a,b), is Van Bussel's conjecture (2004). The tail bound in §5.5 is Hoeffding's (1963). Ours: a start in which the pile that pays first stands anywhere in the tree (§3), helpers and conversions (§§5.5, 6), the constants.

**Prior work.** No paper was opened for this page, and no search was made.

**The idea.** F puts 0 on a pile, because the longest lengths need many leaves at the end. But only the first few lengths must touch v. After them a pile elsewhere takes over, if one number next to the end is kept free for it. The price: a few nodes stand on numbers that are not multiples of 4 (*loose* nodes), and F's repairs keep the remainder mod 4. So some further sites, the *helpers*, are put on such numbers on purpose.

![A tree with three piles, v on 0, and its linear diagram](../../figures/zero_piles_linear.png)

*Blue, the start: v on 0, its neighbour w on 21, one more neighbour of each on 1 and 19: lengths 21, 20, 19. The number 20 is kept for y, a node with a pile somewhere else; its leaves on 2, 3, … take the next lengths (orange).*

## 2. Words, constants, sites

**2.1 Words.** N is the number of edges, r = N mod 4.

| word | meaning | example |
|---|---|---|
| low i, high i; *place* | the number i; the number N−i | w on high 0 |
| deficit | N minus the length. Low i and high j: deficit i+j. Two high nodes, i < j: length j−i | |
| a, b, Q | a = 11S/2, b = N−r−a, Q = b−a. **All three are 0 mod 4** | |
| coordinate p | the number is a+p or b+p (say which) | 0 is a+(−a) |
| input, output | an unused number, an unused length | |
| depth | the number a+j is input L_j, b−j is input H_j; the length j is output L_j, Q−j is output H_j | H_j has deficit 2a+r+j |
| offset | coordinate divided by 4, where it is 0 mod 4 | |
| W₂ | the nodes of even degree in the whole tree | |
| loose | on a number that is not 0 mod 4 | |
| helper | a loose site, used to change remainders | |
| closed set | no node outside has two neighbours in it | |
| A | one of the two colour classes; chosen in 2.3 | |

*One rule for leaves* (F (4)). At a parent on a+c: input L_j → output L_(j−c), H_j → H_(j+c). At a parent on b+c: L_j → H_(j−c), H_j → L_(j+c). (Depths stay positive; true whenever j > |c|.) So **if c is 0 mod 4, the depth keeps its remainder mod 4.**

**2.2 Constants**, each chosen from earlier ones. So there is no circle.

| | value | needs | what it is |
|---|---|---|---|
| α | 2·10⁴ | – | sites per unit of S |
| β | 2·10⁹ | – | S/µ |
| γ | 10⁴β | β | leaves paid by one supplier |
| J | 2·10¹⁸ | α, β | number of heights, even |
| B | 600J | J | W = Bh |
| k₁ | 10⁵² | α, β, J | least number of sites |
| k₀ | 2k₁ | k₁ | piles set aside |
| K | 10¹¹⁹ | all above | leaves that make a node a site |
| δ | 10⁻³⁶ | α, β | share that makes a side heavy |
| C | 10¹⁹⁰ | K, δ, B | |

k is the number of sites (≥ k₁), h the size of the smaller tree (k ≤ h ≤ 120k). S is the largest power of two ≤ k/α, µ = ⌊S/β⌋, T = 4096S, **R = 6133S**, I = 8W, G = ⌊10⁻¹²µ⌋. Then k/µ ≤ 8.1·10¹³, h/µ ≤ 10¹⁶, µ > 10³⁸. N is at least (C−K)q, which is far above W, I and Z (§6).

**2.3 Sites.** Let V be the nodes with at least K leaves, and Θ the number of leaves at V outside the k₀ largest piles. Piles below K have together at most Kq leaves, so Θ ≥ (C−K)q > 0. Colour the tree in two colours. V₁ is the part of V in the colour that has at least half of V, V₂ the other. Write w_i(X) for the i-th largest pile of X.

* *Case 1: Σ_(i>100) w_i(V₁) ≥ δΘ.* The sites are V; A is the colour of V₁.
* *Case 2: not so.* Then |V₂| ≥ k₁: otherwise V₂ and the 100 largest of V₁ are fewer than k₀ piles and leave less than δΘ leaves, while any k₀ piles leave at least Θ. The sites are V₂ and the 100 largest of V₁; A is the colour of V₂. The other piles of V₁ have together less than δΘ leaves and count as part of the tree U.

So k ≥ k₁, and at least (k−100)/2 sites are in A. Put ω = Σ_(i>100) w_i over the sites in A. In case 1 ω ≥ δΘ. In case 2 leave out the 100 largest of V₁ and of V₂, at most 200 ≤ k₀ piles: ω ≥ (1−δ)Θ. U is the tree without the piles of the sites:

|U| ≤ (K+1)q in case 1, ≤ (K+1)q+δΘ in case 2. (1)

**No upper bound for a pile is used here or later.**

## 3. The start

Two facts about a tree with N edges. *N ≡ |W₂|+1 mod 2*, as N+1−|W₂| nodes have odd degree. *In a graceful labelling the numbers on W₂ add up to an even number:* N(N+1)/2 is the sum of the lengths, mod 2 the sum of deg(x)·f(x), and so the sum of all numbers outside W₂; it is also the sum of all numbers.

> **Lemma S.** *After exchanging low and high if necessary, there are a connected set of at most 8 nodes, the* start*, a* spare *s next to it, and two sites y, y′ in A, with places so that*
>
> 1. *v is on low 0 or high 0; start nodes in A are low, the others high, on places ≤ 4;*
> 2. *the start edges have the deficits 0, …, D−1, each once (in 3.3 y is itself a start node); with y they fill low 0..l−1 and high 0..h′−1;*
> 3. *y is on a place p ≤ 4, and its leaves on the free places of the other end, in order, have the deficits D, D+1, …;*
> 4. *y′ is on place m of the end opposite to y, m = 16 or 17; the edge at s has the deficit m+p, which y then cannot pay; s is opposite to its start node, and low just if it is in A;*
> 5. *if W₂ lies in the start and s, the numbers on W₂ add up to an even number. If not, there is a node o of W₂ outside, different from y and y′, with no number yet.*

*About 4.* The spare hangs at a start node on the end opposite to y, place i say, and gets place m+p−i, between 12 and 21, at y's own end.

*If low and high are exchanged,* v is on N and the labelling is reflected at the end. The sum over W₂ changes by |W₂|·N ≡ |W₂|(|W₂|+1) ≡ 0.

**3.1 The table.** Let w be a neighbour of v that is no leaf, t₁ another neighbour of v, t₂ another neighbour of w, no leaves where possible.

| | low | high | edges with deficits | spare at |
|---|---|---|---|---|
| S1 | v 0, t₂ 1 | w 0, **y 1**, t₁ 2 | vw 0, wt₂ 1, vt₁ 2 | v, t₂ |
| S2 | v 0, **y 1**, t₂ 2 | w 0, t₁ 1 | vw 0, vt₁ 1, wt₂ 2 | w, t₁ |
| S3 | v 0, b 1, **y 2**, d 3 | t₁ 0, w 1, c 2, c′ 3 | vt₁ 0, vw 1, wb 2, bc 3, bc′ 4, cd 5 | c |
| S4 | v 0, b 1, **y 2**, b′ 3 | t₁ 0, w 1, c 2 | vt₁ 0, vw 1, wb 2, bc 3, wb′ 4 | w |
| S5 | v 0, t₂ 1, d 2, d′ 3 | t₁ 0, w 1, u 2, **y 3**, e 4 | vt₁ 0, vw 1, wt₂ 2, t₂u 3, ud 4, ud′ 5, de 6 | d |
| S6 | v 0, t₂ 1, l 2 | t₁ 0, w 1, u 2, **y 3**, u′ 4 | vt₁ 0, vw 1, wt₂ 2, t₂u 3, ul 4, t₂u′ 5 | t₂ |

Points 1 to 3 are read off. *Example S5:* D = 7, y on high 3, low 0..3 are full, and 3+4 = 7. If v is not in A, exchange low and high in the table.

*(i) W₂ has a node outside {v, w, t₁, t₂}.* Take S1 or S2, whichever has a spare; one has, as the tree is connected and larger.

*(ii) W₂ lies in {v, w, t₁, t₂}.* All other nodes have odd degree: leaves, or at least three neighbours. N is odd just if |W₂| is even.

| W₂ | use | sum is even | a spare exists |
|---|---|---|---|
| contains t₁ and t₂ | exchange the names of w and t₁, and take a new t₂. The old t₂ is now outside: (i) | | |
| ∅, w, t₁, {w,t₁}, {w,t₂} | S1 | 0; N; N−2; 2N−2; N+1 | v has ≥ 3 neighbours |
| v, t₂, {v,t₁}, {v,t₂} | S2 | 0; 2; N−1; 2 | w has ≥ 3 |
| {v,w,t₁} | S1. If v and t₂ have no further neighbour, first exchange w and t₁ | 2N−2 | the new t₂ is no leaf (*), so has ≥ 3 neighbours |
| {v,w}, v has a neighbour x ≠ w that is no leaf | x is the new w, the old w the new t₁: now W₂ = {v,t₁}, S2 | N−1 | x has ≥ 3 |
| {v,w}, else | all but v and leaves lies behind w. If some neighbour b ≠ v of w has a neighbour c ≠ w that is no leaf: S3, c′ another neighbour of b, d of c | N−1 | c has ≥ 3 |
| | if not: piles only at v, w and neighbours of w. **As there are more than 4 piles,** w has neighbours b, b′, b″ that are no leaves: S4, c a leaf at b | N−1 | b″ |
| {v,w,t₂} | S2, if w or t₁ has a further neighbour | N+2 | |
| | if not, all lies behind t₂. If some neighbour u ≠ w of t₂ has a neighbour d ≠ t₂ that is no leaf: S5 | (N−1)+1 | d has ≥ 3 |
| | if not: **as there are more than 5 piles,** t₂ has neighbours u, u′, u″ that are no leaves: S6, l a leaf at u | (N−1)+1 | u″ |

(*) The old t₂ was a leaf, so all neighbours of w but v are. If the same held for t₁, the tree would be D(a,b), with two piles.

**3.2 Choice of o, y, y′, m.** If W₂ is not inside the start and s, choose o in W₂, outside the start and s **[F]**. Let y be a site in A outside the start, s and o that is next to no start node. Let y′ be any other such site (it may be next to the start), and m = 16. If W₂ lies in the start and s, and contains s: s is on place m+p−i, so m = 16 or m = 17 makes the sum even. If s is not in W₂, then W₂ lies in the start and (ii) applies.

**3.3 If no such y exists.** Then all sites in A but at most 10 are next to the start, so one start node g, not in A, has very many of them as neighbours. In the table g is at most 5 edges from v. Now use another start: the path q₀ = v, q₁, …, q_(ℓ−1) = g, q_ℓ = y, where y is a site in A next to g and off the path; ℓ ≤ 6.

*Places.* q₀ on low 0, q₁ on high 0, q₂ on low 1, …: q_i on place ⌊i/2⌋. The edge q_iq_(i+1) has deficit i. So D = ℓ, and the first leaf of y goes to place ℓ−⌊ℓ/2⌋ of the other end, the first free one. (If v is not in A, exchange low and high. y is always low then.) The spare is another neighbour of g. y′ is any site in A that is not on the path and is not t, s or o; m = 16 unless s needs 17 **[F]**.

*Parity.* If W₂ is not inside the path and s, choose o as before. If s is in W₂, choose m. Otherwise W₂ lies on the path. If the sum is odd:

> **Free shift** ([from the middle case](../zero_middle_repair.md)). *There is a k ≥ 1 such that q_(k−1) has a neighbour t off the path and the number of nodes of W₂ among q_k, q_(k+2), q_(k+4), … is odd. Give t the place of q_k, and move q_k, q_(k+2), … up by one place. Then the sum is even.*

*Proof.* The edge q_(k−1)t pays what q_k would have paid, and each later edge pays one more than before. So places and deficits stay without holes, now with D = ℓ+1. t is not in W₂, so the sum changes by the parity c_k of that number. Let q_m be the last node of W₂ on the path. Allowed are k = 1, as v is no leaf, and each 2 ≤ k ≤ m for which q_(k−1) has at least three neighbours. Suppose c_k = 0 for all allowed k. Then c₁ = 0, so an even number of nodes of W₂ have odd index, N drops out, and the sum is ≡ Σ⌊i/2⌋ over q_i in W₂. Here q_i is counted once in each of c_i, c_(i−2), … down to c₂ or c₃; so the sum is ≡ c₂+…+c_m. If k ≥ 2 and c_k = 1, then q_(k−1) has degree 2 and lies in W₂, so exactly one of c_(k−1), c_(k+1) is 1. As c₁ = c_(m+1) = 0, the ones come in pairs of neighbours, and the sum is even. Contradiction. ∎

If y itself has moved, or the other end has grown by one, the first leaf of y again goes to the first free place. The spare is chosen different from t. ∎ (Lemma S)

## 4. The smaller tree

Span the sites, the start, s and o. *Special* are these nodes and the branch nodes of the spanned tree: at most 2(k+10) nodes. On each path between consecutive special nodes keep the first and last inner node and up to eleven more, so that 12j consecutive inner nodes are left out, and join the two sides by a *shortened edge*. Its ends are not special, so **not loose and never low**; colours are kept.

*Children left out* are the neighbours of a kept node in U that are not kept and not on a shortened edge.

* At a start node, a site, s and o: if their number is odd, keep one of them, c.
* At every other kept node, and at c: if their number is odd and one of them, c₁, has height ≤ 1, keep c₁, and one leaf of c₁ if it has an odd number.

> (2) *At start nodes, sites, s and o an even number of children is left out. At every other kept node the number is even, or one child left out starts a downward path of three edges.*

Each node brings at most three more. So h ≤ 4·14·2(k+12) ≤ 120k. Let ν ≤ |U|+10 be the number of nodes still to be put back.

## 5. Numbering the smaller tree

> **Lemma 3W.** *The smaller tree and some leaves of the sites can be numbered so that:*
>
> * *the unused numbers are a+[I, Q−I], the unused lengths are [I, Q−I];*
> * *v is on 0 (or on N); all coordinates are at most 4W in size; low are only start nodes, s and sites;*
> * *loose are only start nodes, s, y, y′, o and helpers. Each loose site has an even number of leaves left;*
> * *for each |i| ≤ µ there are sites on a+4i and b+4i, the* donors. *At most K/2 leaves are used at any site;*
> * *there are G groups of eight further sites, on a+4i and b+4i with i = ±d, ±2d, with different d ≡ 1 mod 12, S/1000 ≤ d ≤ S/1000+10⁻⁶µ; no leaf of them is used;*
> * *there are G helpers on a+η for each remainder 1, 2, 3 of η mod 4, with S/5 ≤ |η| ≤ 3S/10;*
> * *the smallest piles of the groups add to at least c₀ω, c₀ = 10⁻²⁶. So do the piles of the helpers of each kind, **also if any one of them is left out**.*

**5.1 The longest lengths.** We pay all deficits j ≤ 6144S+r, that is, all outputs H_j with j ≤ R (as 2a+r+R = 6144S+r). First those of Lemma S: the start edges, s, and y up to 2¹⁰. Then, for the scales σ = 2¹⁰, 2¹¹, …, T:

* σ ≤ j < 1.5σ: a low *supplier* on place p, leaf on high j−p;
* 1.5σ ≤ j < 2σ: a high supplier on place p, leaf on low j−p.

For σ < 2³⁰γ the suppliers are y and y′, the low one and the high one. For larger σ take ⌊σ/γ⌋ low places p in [.154σ, .155σ] and as many high ones in [.096σ, .097σ]. Low ones are 0 mod 4, high ones r mod 4, so none is loose. All low ones have one fixed remainder mod 48, which differs by more than 1 from the places of all low start nodes, s, y, y′. This is possible: these are at most 7 places, each excludes at most one of the 12 remainders that are 0 mod 4. The same for the high ones. Within each half-scale j increases and p decreases, so the leaf places j−p are different; each supplier pays at most γ leaves, y and y′ at most 2³²γ each.

*All four remainders of j are served together; no grid is needed here.*

| what | where (place) | nothing else there, because |
|---|---|---|
| high leaves of scale σ | [.845σ, 1.346σ); for y, y′ [σ−17, 1.5σ) | |
| low leaves | [1.403σ, 1.904σ); for y, y′ [1.5σ−17, 2σ) | |
| low suppliers | [1.232, 1.24]·σ/8 | low leaves of σ/16 end at σ/8, those of σ/8 begin at 1.403·σ/8 |
| high suppliers | [1.536, 1.552]·σ/16 | high leaves of σ/16 end at 1.5·σ/16, those of σ/8 begin at 1.69·σ/16 |
| donors, groups | (5.5±.009)S, both ends | between the leaves of 2S, 4S, 8S; suppliers end at 4.96S and begin at 6.1S |
| helpers | low [5.2S, 5.3S] | as above |
| nodes outside A added later: places z | high [.39T, .39T+S/1000], one remainder mod 48, ≡ r mod 4 | high leaves of T/4 end at .337T, of T/2 begin at .422T |
| nodes of A added later: places z_A | high [1.40T, 1.41T], ≡ r mod 4 | above all high leaves |
| all leaves | below 1.404T+4 | R+a = 1.498T |

These leaves are *provisional*.

**5.2 Every edge has one end outside A, and that end is high:** on a place g ≤ 21 (start, s) or on a place z. The other end is in A. So the edges among placed nodes fall in six kinds:

| end in A | other end g | other end z |
|---|---|---|
| low p ≤ .155T | deficit p+g < .16T | deficit p+z in [.39T, .55T] |
| high p ≤ .097T | length \|p−g\| < .1T | length z−p in [.29T, .40T] |
| high z_A | length in [1.39T, 1.41T] | length in [1.00T, 1.02T] |

Edges of different kinds never have the same length (N is large, so a deficit is never a short length).

*Near the start.* The edges of y, y′ and s: at most one of them is a short length below 22, as only one of y, y′ is high and it has at most one neighbour in the start and s. The deficits of y′ are m+g ≥ 16 > D−1, and m+g ≠ m+p, as the high place p belongs to y when y′ is low. A deficit that is paid twice, by an edge and a provisional leaf, is corrected in 5.3, last line.

**5.3 The closed set.** *Closing* a set means adding, again and again, a node with two neighbours in it. Counting edges, a connected set and P further nodes grow by at most P nodes when closed.

*Parity first.* Which nodes are closed in steps 0 and 1, and which sites are taken there, depends on the tree only. Of the eleven sites of a cluster the three lightest are the helpers of kinds 1, 2, 3 (ties in a fixed order). Suppliers and donors, placed in step 3, are never loose. **[F]** So we know beforehand which sites will be helpers, and whether their numbers are odd. **Helpers may lie in W₂.** If there is a node o, give it the remainder mod 2 that makes the sum over W₂ of all loose nodes even. o is placed like a node added by closing, with z one larger if needed, or any z_A of the right parity. If there is no o, all of W₂ is in the start and s, no helper is in W₂, and the sum is even by Lemma S.

*Step 0.* Start, s, y, y′, o; close. *Added nodes can always be placed.* Such a node must avoid the earlier numbers, for each placed neighbour the earlier lengths, and the midpoints between two of its neighbours. In all at most 4400µ nodes will be closed (below); a node added in steps 2, 3 has at most two placed neighbours. So at most 5·4400µ+1 values are excluded, out of S/48000−1 ≥ 41000µ. In steps 0, 1 it has at most 12 placed neighbours, but there are fewer than 22G+60 entries.

*Step 1: clusters.* For j = 0, …, G−1 take the eleven heaviest sites in A not yet closed, place them, and close. Eight form a group, three are helpers of the kinds 1, 2, 3. At most 15+22j nodes are closed before. So every pile of cluster j is at least w_(22j+30), and even without the first cluster these add to

Σ_(1≤j<G) w_(22j+30) ≥ (1/22)·Σ_(i=101)^(22G+29) w_i ≥ ((22G−71)/(22k))·ω ≥ .9Gω/k ≥ c₀ω.

The eleven sites are not adjacent, and each has at most one closed neighbour. So for the eight of a group there are at most 16 numbers and lengths, linear in d; on each side the numbers have different slopes, and so have the deficits and the short lengths of each kind. Each coincidence, among them or with an earlier entry, excludes at most one d: fewer than 16(44G+80)+120 values out of 10⁻⁶µ/12−1. A helper needs one free number out of S/40−1.

*Step 2: small components.* Let m₀ be the number of suppliers and donors, m₀ ≤ 4µ+2+4T/γ ≤ 6µ. Let L = ⌊k/(18µ)⌋ ≤ 5·10¹². Root the smaller tree; while a remaining subtree has more than L nodes, remove the root of a lowest such one: at most h/(L+1) ≤ 2160µ nodes. Add them one by one, closing each time. Now each component outside has at most L nodes. In all, step 3 included, fewer than 2(20+11G+2160µ+6µ) < 4400µ nodes are closed. So at least k/3 sites in A are outside, in at least k/(3L) ≥ 6µ ≥ m₀ components.

*Step 3: suppliers and donors, one in each component.* Choose m₀ components and in each a site in A. It has at most one closed neighbour, on place e (= g or z). Give the low places by increasing e and increasing p (first those without closed neighbour), the high ones by increasing e and decreasing p. Then *among themselves:* p+e increases strictly; z−p increases strictly; p−g decreases strictly. *With earlier edges* of the same kind, on p′, e′: p−p′ = ±(e−e′).

* Both ends g: |p−p′| ≤ 21. No earlier p′ is so near a supplier or donor.
* Both z: |p−p′| ≤ S/1000+1. Clusters are farther than that from suppliers and donors (4d−4µ > S/1000+1). Left are suppliers near start nodes, s, y, y′. There equality needs p ≡ p′ or p′±1 mod 48, the latter next to o. Excluded by the choice of the remainder.

Then close. The components proceed separately.

*Last:* remove each provisional leaf whose length is also the length of a closed edge.

Now **all outputs H_j, j ≤ R, are used exactly once.** All placed numbers and lengths are in the *ends*: depth ≤ R, as 1.41T < R. Call the closed set 𝒞.

**5.4 Ends and demands.**

*Tasks.* Unused may still be inputs of depth ≤ R and outputs L_j, 0 < j ≤ R: fewer than 18410S+6. Give each to an own site outside 𝒞; there are enough, as 18410S+6+4400µ < k. If this site gets the number b−4t, it uses the entry by one leaf:

| task | other end of the leaf | remainder of its depth |
|---|---|---|
| input L_j | output H_(4t+j) | j |
| input H_j | output L_(4t−j) | **−j** |
| output L_j | input H_(4t+j) | j |

*Nodes outside 𝒞* will be at b−4t, each with at most one neighbour in 𝒞. If that neighbour has coordinate c, from a or from b, the edge is an output of depth 4t+c. An edge inside a component is the output L_(4|t−t′|).

*Odd piles.* For each loose site that is no helper of kind 1: if the number of its leaves left is odd, one leaf goes to an input of remainder 0. That is at most 2G+12 leaves.

*Demands* are all inputs and outputs that these nodes, edges, tasks and leaves need beyond the ends. **There are as many inputs as outputs.** For the smaller tree with its leaves has one number more than lengths, and so have the ends: 2a+r+2R+2 inputs, 2a+r+2R+1 outputs.

But not in each remainder mod 4. Let D_e be the number of inputs minus the number of outputs of remainder e. Unbalanced are the edges at loose nodes of 𝒞, the tasks "input H_j" with j odd, and the odd piles. ΣD_e = 0.

**5.5 Conversions.** By the rule in 2.1, a leaf at a helper of kind 1 takes an input L_j of remainder e and an output of remainder e−1, or an input H_j of remainder e and an output of remainder e+1. So one unit can be moved by one step round the four remainders, in either direction. At most Σ|D_e| such leaves make all D_e = 0. Deal them out evenly to the helpers of kind 1.

> **Parity.** *If all D_e = 0, the helpers of kind 1 have together an even number of leaves left.*

*Proof.* Count odd numbers and odd lengths among all entries used or demanded so far. Both counts agree: in all of 0..N and 1..N, in the part beyond the ends, and, as D₁+D₃ = 0, among the demands. A length is odd if exactly one end is on an odd number. So mod 2

0 ≡ Σ (1 + number of edges at x so far), over all used x on odd numbers. (3)

A leaf on an odd number counts 1+1 = 0. The other x on odd numbers are loose, and lack an even number of children (2) and the leaves they have left. So the sum of these leaves is ≡ Σ(1+deg x), the number of nodes of W₂ on odd numbers among the loose nodes. That is even by 5.3. All loose sites but those of kind 1 have an even number left. ∎

*(Nodes put back in §6 that are no leaves get even numbers. So the whole sum over W₂ is as it must be.)*

So the number of helpers of kind 1 with an odd number left is even. Take them in pairs, and give each pair two conversions that cancel: at one helper from remainder 0 to 3, at the other from 3 to 0. Now **every loose site has an even number of leaves left, and all D_e are 0.**

*Count.* Demanded inputs without conversions: at most 2h+2G+12. So Σ|D_e| ≤ 4h+4G+24, and there are at most 7h demanded inputs in all, as many outputs. A helper gives at most 5h/G+4 ≤ 10²⁹ leaves.

**5.6 Heights.** Everything in 5.4 and 5.5 is fixed now, remainders and sides included. For each component, each odd pile's leaf and each conversion choose z at random, uniform and independent, among (2i+1)/(2J), 0 ≤ i < J. In a component the nodes of one colour get the share f = z, the others f = 1−z; a single leaf gets f = z. A node gets t within W/(20J) of fW; a single leaf gets an input of depth within W/(5J) of 4fW, with its side and remainder. Since R ≤ 120h = W/(5J), every demand lies within 4W/(10J) of depth 4φW, where φ = f, or φ = |1−2z| for an edge inside a component. As φ ≥ 1/(2J) and φ ≤ 1−1/(2J), all demands have depth between 1.6W/J > R and 4W, and 4t ≥ 1.8W/J > 2R. So the formulas of 5.4, 5.5 hold.

> **Averaging.** *There is a choice of all z such that, for each remainder e and each list, the number of demands of depth ≤ ρ differs from s_e·min(1, ρ/(4W)) by at most 10h/J, for all ρ. Here s_e ≤ 7h is their number.*

*Proof.* z and 1−z are uniform on the midpoints of J cells of [0,1], |1−2z| on those of J/2 cells. So P(φ ≤ x) is within 1/J of x. The shift in depth costs another 1/(10J). So the mean is off by at most 1.1·7h/J. It remains that X(x), the number of demands with φ ≤ x, is within 2h/J of its mean for all x. X is a sum of independent terms. That of a component C′ lies between 0 and 3|C′| (each node brings at most two inputs, or three outputs), that of a single leaf between 0 and 1. The squares of these ranges add to at most 9Lh+7h ≤ 10Lh. By Hoeffding's inequality X(x) is off by more than 2h/J with chance at most 2exp(−0.8h/(J²L)). Eight lists and at most 1.5J jumps give at most 24J·exp(−0.8h/(J²L)). This is below 1, since h ≥ k₁ = 10⁵² gives 0.8h/(J²L) ≥ 400 > 46 > ln(24J). ∎

*Placing.* Take the components one by one, each node with at most one earlier neighbour inside. A new node brings at most two inputs and three outputs. Each must differ from at most 7h earlier entries (one value of t for an input, two for an output), and two outputs at one node agree for at most 3 values of t. So at most 56h+3 values are excluded, and there are at least W/(10J)−1 = 60h−1. For a single leaf the count is smaller, with the same room.

**5.7 Reverse matching.** Take one remainder e and write depths as 4x+e. Unused with depth between R and 8W are equally many inputs and outputs, as D_e = 0. Sort both by depth and cut both into blocks of ⌊µ/10⌋ by rank; in each block match in reverse order.

*Matched x differ by at most µ.* By the averaging step any ⌊µ/4⌋ consecutive x contain at least .39µ unused entries of each list: of about µ/2, at most 20h/J ≤ .1µ and 7h(µ/4+1)/W are used. And up to any depth the numbers of unused inputs and outputs differ by at most .1µ. If an input at x met an output at x′ > x+µ, their ranks would differ by more than .39µ−.1µ, which is more than a block. The same the other way round.

By F's Lemma R (§5.6 there: inside a block j increases while l decreases, so each difference occurs once for each side) the donors do this, each at most twice per block. There are at most 44W/µ+1 blocks for each e, so a donor gives at most 8(44W/µ+1) leaves. All is used now up to depth 8W = I. This proves Lemma 3W. ∎

## 6. Putting back the nodes left out

> **Lemma 4W.** *Let Z = 10⁷(ν+q+I+1). Given at most I forbidden depths, the ν missing nodes, and some leaves of helpers, two for each pair of branches, can be placed so that each has its own depth in [I, Z], not forbidden, and uses at this depth one input and one output. The helpers give only leaves that Lemma 3W has left them, each an even number. All nodes placed here that are no leaves get even numbers.*

*Proof.* As in F §6.1: a new node with coordinate p > 0 gets a+p, with p < 0 it gets b+p. Then it is enough that **the sizes of the new coordinates are different, and are as a set the sizes of the differences** along the new edges. F shows this for an edge between any two references; it uses only that old coordinates are smaller than I and new ones larger.

*Parents that are not loose.* Word for word F: pairs x, p−x; the path x, p−x, p−2x; a half p/2, with leaves below it; shortened edges. All parameters are 0 mod 4. By (2) a half occurs only at new nodes p with height ≤ 2 below; such a p is 0 mod 4. So p/2 is even and p/4, if needed, is a leaf.

*Loose parents* are old nodes, p ≠ 0, with an even number of children left out. Pair them up, first those that are no leaves with each other.

* *Two leaves, or a leaf and another child:* x and p−x, with x ≡ 0 mod 4 and a leaf on p−x.
* *Two children that are no leaves:* let η be the coordinate of a helper of the kind p mod 4, not the parent itself. The children and two leaves of the helper take

> children x and p−η−x, leaves p−x and η+x; differences p−x, η+x, p−η−x, x.

The four sizes are the same. With x ≡ 0 mod 4 both children are 0 mod 4, so below them all goes as for parents that are not loose. *The four forms are never equal in size for all x:* that would need p = 0, η = 0, p = η or p = −η. But two loose nodes have different coordinates from the same reference; helpers have −3S/10 ≤ η ≤ −S/5 and the other loose nodes coordinates of size above 5S.

*Room.* At most q/2 pairs of branches, so at most q new helper leaves. For each kind, the helpers other than the parent still have half of their piles, at least c₀ω/2 ≥ q leaves, in even numbers.

*Choice of x.* As in F: size at most Z/64, size of all forms above 4I, no ratio ±1/4, …, ±4 to another form, no forbidden depth. This excludes fewer than 120(ν+q+7I+14) values out of at least Z/256−1. ∎

**The schedule.** F §§6.2 and 6.3 hold word for word, with this Z, M₁ = Z+S, the groups of Lemma 3W, and capacity ⌊(smallest pile)/12⌋ for a group. They ask for Z+1 units of capacity. The groups have at least c₀ω/24. This is enough, by (1), I = 8Bh ≤ 960Bq:

* case 1: c₀ω/24 ≥ c₀δ(C−K)q/24 > 4·10¹²⁶q, and Z+1 < 1.1·10¹²⁶q;
* case 2: c₀ω/24 ≥ c₀(1−δ)Θ/24, that is above 4·10⁻²⁸Θ. Half of this is above 10⁷δΘ = 10⁻²⁹Θ, the other half above 1.1·10¹²⁶q.

F's term −9Λq is not needed: it came from the largest piles, and here ω leaves them out. Each depth keeps its remainder mod 4 in all these repairs, since donors and groups are not loose.

Now unused are a+[M, Q−M] and [M, Q−M], M = M₁+1, and only leaves at sites are left, one for each unused number.

## 7. Using up the loose piles

Loose sites have even numbers of leaves left, possibly giant ones. Before F's last step they are emptied, in two blocks of depths.

*First block: high loose sites,* on b+c. Two leaves at one of them can take

> L_i → H_(i−c) and H_(i−c) → L_i.

So on side L the same depth i, and on side H the same depth i−c, is used in both lists. Let there be P such pairs, with coordinates c₁, …, c_P. By M. Hall's method (F §7.2, *Pairs*; it asks nothing of the c's) there are different tails i₁, …, i_P in 0..P such that the heads i_n−c_n are different mod P+1. Shift all by M+4W. The block is [M, M+P+8W]. On each side the unused depths are the same in both lists, and all but one lie within 8W of an end of the block: one remainder mod P+1 is missing, and an index in [4W, P−4W] is the only one of its remainder in [−4W, P+4W].

Take each side and each remainder mod 4 for itself, cut it into intervals of µ+1 consecutive depths, and match each interval in reverse order by low donors. At most 4W/µ+5 intervals meet an unused depth. So a donor gives at most 8(4W/µ+5) leaves. Nothing of this needs c ≡ 0 mod 4, as the block is taken in all four remainders together.

*Second block: low loose sites.* Exchange the names L and H of the outputs: L_i → L_(i−c) and H_(i−c) → H_i. Then the same with high donors.

*The blocks fit.* They use P₁+P₂+16W+2 depths, each with two inputs. There are as many unused numbers as leaves left; 2(P₁+P₂) of them belong to the loose sites, and the donors alone have at least (4µ+2)·10⁶ϱ³ > 32W+10 more, where ϱ = ⌈W/µ⌉.

Now only parents on a+4i and b+4i are left, and unused are a+[M′, Q−M′] and [M′, Q−M′].

## 8. End of the proof

F's Lemma 6 (§7 there) asks: 4 | Q, all parents on a+4i, b+4i with |i| ≤ W, 4W < M′, and at least 10⁶ϱ³ leaves left at each donor. It allows piles of any size. It places all leaves.

*Leaves at a donor:* 8(44W/µ+1) in 5.7, fewer than 2·10¹⁰ in F §6.3, 16(4W/µ+5) in §7, and 10⁶ϱ³ kept, ϱ ≤ 2·10³⁷: together below 10¹¹⁸ < K. Sites with tasks give one leaf, suppliers at most γ, y and y′ at most 2³²γ.

v is on 0, or on N; then reflect. ∎

## 9. What is left

*Proof of the second statement in §1.* Let n ≥ Dq, and let some node that is no leaf not carry 0. By Theorem MP the piles without the k₀ largest have fewer than Cq leaves. Set the k₀ largest aside (all, if there are fewer). The rest has fewer than (C+1)q nodes. If the smallest pile set aside is less than H times the rest, give it back; the rest grows by a factor below H+1. Repeat. If all came back, n < (H+1)^(k₀)·(C+1)q = Dq. So at least one pile stays aside, and each that stays is at least H times the rest. ∎

So for Van Bussel's conjecture at nodes that are no leaves, in trees with few non-leaves, **only trees with 1 to 2·10⁵² giant piles are left**. The exceptions D(a,b) are there, with two piles. What is known about one and two giant piles: [first version, §7](../zero_piles_linear.md). Nodes v that are leaves are not treated here.

## 10. My check

**It passes.** §§3 to 7 were worked out from nothing and then compared with the first version. F's Lemma R, §§6.1 to 6.3 and §7 were read again for what they ask; they are cited, not repeated.

**Referee A's mends 1 to 5** are in: m = 16 or 17 (Lemma S); cancelling pairs (5.5); the blocks fit (§7); Z and I in the inequality (§6); ±1 in the suppliers' remainder (5.1). Also "5 edges from v" (3.3) and where S4 and S6 use many piles (3.1).

**New, for a fresh reader to press on:**

| | where | change |
|---|---|---|
| B1 | 5.3 | **Helpers can have even degree and stand on odd numbers, so they count in the sum over W₂.** The first version and the referee fix o's parity from the start alone. Now it is fixed with the helpers, whose choice does not depend on numbers. Forgetting them makes the parity fail in 5 of 8 runs of the program |
| B2 | 5.4 | **A task "input H_j" gives an output of remainder −j**, so tasks also unbalance the remainders 1 and 3. F hides this, as it treats 4z−1, 4z, 4z+1 as one. The conversions repair it; the referee's sentence that only loose edges and loose leaves unbalance is too narrow |
| B3 | 2.3, 5.3 | **100 in place of 50 piles are left out of ω**, and capacity is counted without any one helper. A helper that is itself a parent needs *another* helper of its kind; with 50 the heaviest one might have held nearly all leaves |
| B4 | 3.2 | o is chosen before y and y′, and different from them. So y, y′ may lie in W₂ or not |
| B5 | 5.1, 5.3 | original units throughout, all remainders served together at the ends; "3 mod 12" is now one remainder mod 48 |
| B6 | 5.6 | **Hoeffding in place of Chebyshev**, and S/µ, k/S and the leaves per supplier are three separate constants. This gives k₀ |
| B7 | 1, 2.2 | the constants are numbers |

**Programs** ([folder](check_theoremG_B/), [`run.sh`](check_theoremG_B/run.sh), about four minutes, one thread), written from this page before any earlier program of this theorem was opened. What they show is an **Observation**; no step rests on them.

| program | what | result |
|---|---|---|
| [`constants_B.py`](check_theoremG_B/constants_B.py) | the comparisons between constants, exact fractions | all 35 hold |
| [`start_B.py`](check_theoremG_B/start_B.py) | Lemma S from the edges. All trees with 10 to 13 nodes and at least 5 piles, every v that is no leaf, every choice of w, t₁, t₂ and the further nodes; path starts with free shift; random trees with W₂ prescribed near v; the shapes behind S4 and S6 | no failure; each of S1 to S6 and the free shift occurs |
| [`ends_B.cpp`](check_theoremG_B/ends_B.cpp) | **§5 as one piece, all four remainders:** start to reverse matching, 17 trees with 11 million nodes (4 of them in `run.sh`), every N mod 4, v in A and not in A, about 5.6 million tasks each. All numbers and lengths tested from the edges | all pass; up to 552,520 conversions; the parity of 5.5 holds each time; change of depth ≤ 27, where 81 is allowed |
| [`loose_B.py`](check_theoremG_B/loose_B.py) | §6 at loose and other parents with whole branches; §7, two blocks with piles up to 6,000 pairs | 200 cases each, all pass; 42,699 nodes put back; a donor gives at most 104 leaves |

*Scaled down in `ends_B.cpp`:* T = 64S, wider windows, remainders mod 12, two clusters, 20 hubs, components of at most 3 nodes, and the heights z dealt out evenly by type, since at this size a random choice errs by more than µ. So the averaging step itself is not tested there; it is short and by hand. Matching was tested on 160,000 blocks per tree, the worst places among them, not on all. *Not tested:* one whole tree from §3 to §8; the sizes are out of reach.

**My own lead: how small can k₀ be?** With the constants of F one gets about 10¹⁵⁰. Two changes bring it to 2·10⁵²: separate constants (B6), and Hoeffding. What fixes it now is k ≥ J²L·ln J with J about 100h/µ and L about k/(18µ), so about (k/µ)³; and k/µ is about 4·10¹³ because an added node in 5.3 needs about 20,000µ free places in a window of S/1000, one in 48. Any saving of a factor 10 there takes a factor 1000 off k₀. I see no way to a *small* k₀ on this road: the giant piles of §9 need their own argument, for any number of them at once.

## 11. Words used by F and not explained above

| word | plain meaning |
|---|---|
| site | a node with at least K leaves that takes part in §§5 to 7 |
| supplier | a site whose leaves take the longest lengths |
| donor | a site on a+4i or b+4i, \|i\| ≤ µ; changes a depth by 4i |
| group | eight sites that repair three depths at once |
| task | an entry near the ends that a site must use by one leaf |
| conversion | a leaf at a helper: its number and its length have depths with different remainders mod 4. *Example:* helper on a+1, leaf on a+4t, length 4t−1 |
