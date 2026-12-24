# Every place of every node: caterpillars with bare spine nodes on both sides (Theorem U)

**Theorem U.** *Let T be a caterpillar with n ≥ 16 nodes and at most 3 edges at every node. Walk along the path of all nodes that are not leaves and mark its nodes with exactly two neighbours, the two ends of that path aside. Suppose*

1. *no three marked nodes follow each other directly, and*
2. *the two sides of T can be named E and O so that in every stretch of that path the marked nodes on O exceed those on E by at most 1.*

*Then for every node v and every place t of the side of v there is an α-labelling of T with v on place t, with one exception: if v is the only node of T with exactly two neighbours, v takes exactly the places 0, 2, 4, … of its side.*

**Corollary 1.** *Every node of such a tree can get the number 0 in a graceful labelling.* In the word of Makadia, Karavadiya and Kaneria 2019, these trees are *universal α-graceful*.

**Corollary 2.** *Take two such trees and join any node of one to any node of the other by an edge. The new tree has an α-labelling.*

**Verdict: proof complete, my check passes.** Status: **Proved**, with a computer-checked base: 16 to 97 nodes by program, from 98 nodes on by hand (§§3 to 5). No case of the hand part rests on a program. For every size in the computed part there are three separate programs, by the writer, referee A and me (table in §6); I ran only mine. Not a claim that the result is new.

![where the tree is cut](../../figures/wide_cuts.png)

This is reader B's file: the proof written again from the start, with its own programs ([`check_wide/`](check_wide/)). First writer: [`WIDE.md`](../../src/catpos/WIDE.md), [`LEMMA2.md`](../../src/catpos/LEMMA2.md). Referee A: [`wide_A.md`](../../tools/meet/referee/wide_A.md). It contains the [same-side theorem](sameside_24dec.md) (no marked node on O) for n ≥ 16. What differs from the sources is in §8.

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word w | the spine as letters at steps 1, …, L: 1 = spine node with one leaf ("leafed"), 0 = bare spine node. n = L + number of 1s | 0 1 1: spine a – b – c, a leaf on b and one on c, 5 nodes |
| a, b | the first and the last letter | |
| interior 0 | a letter 0 at a step 2, …, L − 1 | 1 0 1 has one |
| side, place, depth | the two colour classes are the sides; a *place* is a position on the own side, 0, 1, 2, … from the outer end; depth = (size of the side) − 1 − place | |
| α-labelling | the places fill both sides, and the sums of the two places along the n − 1 edges are 0, 1, …, n − 2, once each | path a – b – c: a, c on 0, 1 and b on 0: sums 0, 1 |
| inside out | every place replaced by the depth | |
| class U | words without 0 0 0 whose sides can be named E, O so that in every stretch of the steps 2, …, L − 1: (0s on O) − (0s on E) ≤ 1 | 1 0 1 0 1 is in U; 1 0 1 1 0 1 1 0 1 too |
| two-node | a node with exactly two neighbours: the interior 0s, and an end spine node whose letter is 1 | |
| surplus | (0s on O) − (0s on E) over a stretch, end letters of w included | |
| x, y, z, u | w = x\|y, cut after step c; z = last spine node of x (step c), u = first spine node of y (step c + 1) | |
| P, Q, R | P = side of z, Q = side of u, R = side of v. R_x = number of nodes of x on side R, and so on | |
| x is free, y is free | x has an interior 0 (z does not count); y has an interior 0 other than v (u does not count) | |
| wish | a request about an end spine node: a parity for its place, and either "not on the first 5 places" or "not on the last 5" | |
| tight | v is next to an end of a nearly all-leafed word, so that v on an extreme place forces its bare neighbours (§2) | 1 1 0 1 1 …, v = leaf of step 2 |

The usual form of an α-labelling: one side gets the numbers 0, 1, … by place, the other n − 1, n − 2, … by place. An edge with sum s has length n − 1 − s.

**Every tree of the theorem has a word in U.** Spell the path of all non-leaves: an end node with one leaf gives 1, one with two leaves gives 0 1 (one leaf becomes the end of the spine); an inner node gives 1 or 0. The interior 0s are the marked nodes, and 0 0 0 does not occur. **A stretch of at least two letters of a word in U is in U**, with the same names E, O: so all pieces below are in U.

## 1. Four facts

**Inside out** (Classical). *An α-labelling turned inside out is an α-labelling*: a sum s becomes n − 2 − s.

**Joining rule** (Classical: Kotzig 1973, Lemma 5, p. 273). *Let x and y have α-labellings, and join a node z of x and a node u of y by an edge. Put x outside and y inside: places in x stay, a place in y grows by the number of nodes of x on the same side of the new tree. If the place of u in y equals the depth of z in x, this is an α-labelling.* The sums in x are 0, …, |x| − 2, those in y become |x|, …, n − 2, and with d the common number the new edge has the sum (P_x − 1 − d) + (Q_x + d) = |x| − 1.

**Counting mod 2.** A *filling* puts the nodes of a tree with degrees 1, 2, 3 on the places of their sides, one each; sums may repeat. Let D = (sum of all edge sums) − (0 + 1 + … + (n − 2)), mod 2. Then, with sides of A and B nodes,

> D = (number of two-nodes on odd places) + (A − 1)(B − 1), mod 2.

(Each place is counted as often as its node has neighbours; mod 2 the two-nodes drop out of the sum A(A − 1)/2 + B(B − 1)/2 of all places; the rest is arithmetic, written out in [`sameside_24dec.md`](sameside_24dec.md) §1.) So: (a) an α-labelling has D = 0. (b) D depends only on the sizes of the sides and the parities of the places of the two-nodes. (c) Turning inside out keeps D. (d) In the joining rule, for any two fillings with place of u = depth of z, D(w) = D(x) + D(y).

**Zigzag** (Classical, Rosa 1967). *A caterpillar has an α-labelling with a given end of a longest path on place 0*, so also one with that end on the last place.

**The exception.** If v is the only two-node, the number of nodes with 1 or 3 neighbours is even, so n is odd, one side has odd size, (A − 1)(B − 1) is even, and v is on an even place in every α-labelling. Turned inside out it is again on an even place, so its side has odd size: both extreme places are even.

## 2. The statement that is carried along

**Demand** for (w, v): a place t for v, and a wish for the first and for the last spine node. A wish is always present, also at a letter 0, except at v's own step: there is none.

**Tight.** (w, v) is tight *at the left end* in these shapes. "Run" = r letters 0 next to each other; all steps after the run and before b are leafed.

| shape | word | v | if v is on place 0 | exception |
|---|---|---|---|---|
| I | 1 0^r 1 … 1 b, r = 0, 1, 2 | leaf of step 1 | step 1 on 0, the run on 1, 1 | |
| II | 0 0^r 1 … 1 b, r = 1, 2 | node of step 1 | the run on 0, 1 | |
| III | a 1 0^r 1 … 1 b, r = 1, 2 | leaf of step 2 | the run on 1, 1 | the wish for step 1 is: r = 1: "odd, not on the last 5"; r = 2: "not on the last 5" |
| IV | a 0 0 1 … 1 b | node of step 2 | step 3 on 0 | the wish for step 1 is "even, not on the last 5" |

(The places of the run are given in the order of the steps.) If v is on place 0 and the exception does not hold, we say the places in the table are *forced*. For v on the last place turn everything inside out, wishes included. At the right end: mirror. Place 0 and the last place are the *extreme* places.

*Where the table comes from* (the proof does not need this paragraph). The sum 0 needs an edge with both ends on place 0, the sum 1 an edge from place 0 to place 1. I: v's only neighbour is on 0, then the next step must be on 1; for r = 2 the sum 2 can only come from the step after that. II: the neighbour is on 0, the next step on 1. III: step 2 is on 0, and step 1 or step 3 is on 1; the exception is the wish that lets step 1 take the sum 1 (r = 1), or the sum 1 or 2 (r = 2). IV: step 1 or step 3 is on 0.

**Allowed.** Given a demand, the parity of the place of a two-node is *known* if the node is v, or an end spine node with a wish, or forced. The demand is **excluded** if the parities of all two-nodes are known and give D = 1; otherwise it is **allowed**. By (c), turning a demand inside out keeps "allowed".

> **J(w, v):** every allowed demand for (w, v) is met by an α-labelling of w.
>
> **Claim.** *J(w, v) holds for every w in U with n ≥ 31 nodes and every node v.*

*(i)* If w has no two-node, every demand is allowed (D has one value, and it is 0 by the zigzag). *(ii)* In shape II with b = 0 every demand with v on an extreme place is allowed: the two-nodes are the run; the zigzag puts v there, the same places are forced in it, and D = 0. The same for shape I with b = 0 (the two-nodes are step 1 and the run). In both v is an end of a longest path.

**The Claim gives the theorem for n ≥ 31.** Let (v, t) be given, not the exception. We need one allowed demand with v on t.

* *v is the only two-node:* t is even, and D = 0. *No two-node at all:* (i).
* *For some choice of wishes a two-node other than v is neither forced nor under a wish:* it is unknown; take that demand. This covers shapes III and IV: near the left end, choose for step 1 the wish of the last column (turned inside out if t is the last place). Then nothing is forced and the run is unknown.
* *Some end spine node other than v has a wish and letter 1,* and the last item does not apply: choose its parity. All two-nodes are known, the forced places are the same for both parities, so one parity gives D = 0.
* *Left over:* all two-nodes other than v are forced, by shape I or II, and the letter at the far end is 0. Use (ii). ∎

## 3. One cut

**Lemma 1.** *Let w = x|y be cut after step c, let v belong to a step s ≥ c + 2, let each piece have at least 7 nodes on each side, and let J(x, z) and J(y, v) hold. Suppose:*

* **U1** R_x ≤ R_y.
* **U2** Q_y − P_x ≤ 5; or = 6, if x and y are both free and (y, v) is not tight.
* **U3** z has a leaf, or x is free, or a = 0.
* **U4** u has a leaf, or y is free, or b = 0 and v is not an interior 0.
* **U5** *(x):* x is not 1 1 … 1 0 0. *(y):* if (y, v) is tight, then u has a leaf; and x is free, or v is near the right end and R_y ≥ R_x + 2.

*Then J(w, v). The mirror image (v at a step ≤ c − 1, everything read backwards) holds too.*

*Proof.* Take an allowed demand. If t < R_x, turn it inside out: t becomes R_x + R_y − 1 − t ≥ R_y ≥ R_x. So let t ≥ R_x.

**Asked of y:** v on t′ = t − R_x; u "not on the last 5 places", with a parity π to be chosen; the last spine node, if it has a wish in w, the same first half and the parity that belongs to it (its place in y is smaller by a fixed number).
**Asked of x:** y puts u on some place d ≤ Q_y − 6 of parity π. Ask x for z at depth d, and for the first spine node the wish it has in w.

If d ≤ P_x − 1, the two labellings exist and join to an α-labelling of w with v on t. The first spine node keeps its place, and "not on the last 5" stays true as the side grows. The same for the last spine node with "not on the first 5". So all wishes are met. *It remains to choose π so that both demands are allowed, and d ≤ P_x − 1.*

**The bound on d.** If Q_y − P_x ≤ 5, then d ≤ Q_y − 6 ≤ P_x − 1. If it is 6, let π be the parity that Q_y − 6 does not have; then d ≤ Q_y − 7 = P_x − 1. In this case x and y are free and (y, v) is not tight, and we shall see that both parities are allowed.

**x alone.** Is (x, z) tight? z is a bare or leafed spine node at an end of x, so only shape II is possible, and by "no 0 0 0" with r = 1: x = a 1 … 1 0 0. By U5 then a = 0, and every demand is allowed: (ii) for z on an extreme place; otherwise the bare step before z is unknown. If (x, z) is not tight:
* *x is free:* an interior 0 is unknown. Every demand is allowed.
* *x is not free and z is bare:* a = 0 by U3, so x = 0 1 … 1 0 has no two-node. Every demand is allowed, by (i).
* *x is not free and z has a leaf:* z is a two-node, and all two-nodes of x are known: z by π, the first spine node, if a = 1, by its wish. So exactly one parity π₀ is allowed in x.

**y alone.** *At least one π is allowed in y; if (y, v) is not tight and y is free, both are; if u is bare, both are.*
* *y free, (y, v) not tight:* an interior 0 is unknown.
* *u bare:* (y, v) is not tight by U5. If y is not free, then b = 0 and v is not an interior 0 (U4), so y = 0 1 … 1 0 has no two-node: (i).
* *u has a leaf:* u is a two-node of y. If for one π some two-node is unknown, that π is allowed. If not, all are known for both. The forced places, if any, are then forced for both, and they are the same. So the two sums D differ, and one π gives D = 0.

**Together.** If every demand is allowed in x, take a π allowed in y (with margin 6: the π fixed above; both are allowed). There remains: x is not free, z has a leaf, exactly π₀ is allowed in x. We show that π₀ is allowed in y, or exchange t.
1. *u is bare, or y has an unknown two-node for π = π₀.* Then π₀ is allowed in y.
2. *u has a leaf, all two-nodes of y are known for π₀, none is forced for π₀.* Then y has no interior 0 other than v, and all two-nodes of w are known: they are the first spine node (if a = 1) and those of y other than u. The demand on w is allowed, so D(w) = 0 with these parities. Take any fillings of x and y with the parities asked for π₀, u on a place d and z at depth d. π₀ is allowed in x and all is known there, so D(x) = 0. By (d) D(y) = 0: π₀ is allowed in y. (Only fillings are used here, no labellings.)
3. *Some place in y is forced for π₀.* Then (y, v) is tight and t′ is extreme. x is not free, so by U5 u has a leaf, v is near the right end, and R_y ≥ R_x + 2.
   *t′ is the last place of y.* Then t is the last place of w. All steps 2, …, c + 1 of w are leafed, so (w, v) is tight in the same shape at the same end, with the same wish there, and the same nodes are forced to the same places. So all two-nodes of w are known, and the argument of 2 applies word for word.
   *t′ = 0.* Then t = R_x. Turn the demand on w inside out: v is now asked on R_y − 1 ≥ R_x of w, that is on t″ = R_y − 1 − R_x of y, and 1 ≤ t″ ≤ R_y − 2. Start again with this demand. Nothing is forced in y now, so case 1 or 2 applies. ∎

## 4. A cut always exists

**Lemma 2.** *Let w be in U with n ≥ 65 nodes. For every node v there is a cut, or a cut of the mirror image, that meets U1 to U5, with |R_x − R_y| ≤ 8, and ≤ 6 if v is on O. If n ≥ 98, both pieces have at least 31 nodes.*

For n ≥ 98 the condition "at least 7 nodes on each side" is met too (4.6).

### 4.0 Notation

Fix names E, O as in the class. Steps are alternately on E and O ("E-steps", "O-steps"). s = step of v. [i] = 1 if step i is bare, otherwise 0. sur(…) = surplus of a stretch; X = sur(1 … s − 1), Y = sur(s + 1 … L). What the class gives:
* **(S)** In a stretch inside 2 … L − 1 the surplus is ≤ 1. So *between two bare O-steps (inside 2 … L − 1) there is a bare E-step.* A stretch with one end letter of w has surplus ≤ 2.
* **(Z)** No three bare steps in a row, end letters included.

**Imbalance.** g(c) = R_x − R_y for the cut after step c. From c − 1 to c it grows by 2, except that it stays if step c is bare and not on R (such a step has no node on R).

**Kinds of cuts.** *Left cut:* v is right of it, s ≥ c + 2; U1 is g ≤ 0. *Right cut:* v is left of it, s ≤ c − 1; it is a left cut of the mirror image, and U1 is g ≥ 0.

**Miss.** In every piece (nodes on O) − (nodes on E) = its surplus, as each step puts one node on its own side and, if leafed, one on the other. So for the difference in U2 (*the miss*):

| | v on E | v on O |
|---|---|---|
| left cut, c an E-step | −g + sur(y) | −g + sur(x) |
| left cut, c an O-step | −g − sur(x) | −g − sur(y) |
| right cut, c an O-step | g + sur(x) | g + sur(y) |
| right cut, c an E-step | g − sur(y) | g − sur(x) |

Here x is the left and y the right piece, always. (First entry: P = E, Q = O, R = E: O_y − E_x = (O_y − E_y) + (E_y − E_x).)

**The four kills.** *A left cut with g ≤ 0 and miss ≤ 5 is usable unless one of these holds:*
* **K1** (U3, U5(x)): a = 1 and x = 1 1 … 1 0 or 1 1 … 1 0 0. *Step c is bare.*
* **K2** (U4): step c + 1 is bare, no step c + 2, …, L − 1 is bare except perhaps v, and (b = 1 or v is an interior 0).
* **K3** (U5(y), v near u): s = c + 2; either v is a leaf and the bare steps among c + 2, …, L − 1 are s + 1, or s + 1 and s + 2; or v is bare and they are s and s + 1. And: step c + 1 is bare, or no step 2, …, c − 1 is bare.
* **K4** (U5(y), v near the right end): (y, v) is tight at its right end (shape I with an empty run included). And: step c + 1 is bare, or (no step 2, …, c − 1 is bare and g ≥ −1).

(In K3 only shapes III and IV can occur, as v is not at step c + 1.) A right cut has the mirrored kills K1′ to K4′. Note what never kills: *if x is all leafed, K1 is impossible; if y is free, K2 is impossible.*

**(F)** *If y is tight at its right end, the run, v (if bare) and b together have surplus ≤ 0 if v is on E, and ≥ 0 if v is on O.* For v on E, reading the shapes from the right: I: L is on O and leafed, the run is L − 1 on E, then L − 2 on O: 0, −1, 0. II: L is bare on E, L − 1 bare on O, and L − 2 not, by (Z): 0. III: L − 1 is on O; the run is L − 2 on E, then L − 3 on O: −1 or 0; b adds 0 or −1. IV: v = L − 1 on E, L − 2 on O, b = 1 by (Z): 0. For v on O all signs change.

**Balance point.** c₀ = last cut with g ≤ 0. Then g(c₀) = −σ₀ with **σ₀ ∈ {0, 1}**, and step c₀ + 1 has a node on R. *Mirroring if necessary, s ≥ c₀ + 1.* For suppose s ≤ c₀, and let c₁ be the first cut with g ≥ 0. If s ≤ c₁, the mirror image has its balance point at L − c₁ and v at step L + 1 − s ≥ L − c₁ + 1, as wanted. If c₁ < s ≤ c₀, then g(c₁) = g(c₀) = 0, so step s has no node on R; but v is on R and belongs to step s.

**Room.** By 4.6, in w (nodes on O) ≤ (nodes on E) + 3 and (nodes on E) ≤ 2·(nodes on O) + 1. With n ≥ 65 both sides have at least 22 nodes. At the balance point R_x and R_y differ by at most 1, so both are at least 11, and as a step has at most one node on R there are **at least 11 steps on both sides of the balance point**. All steps named below, except steps "near v's end" in K4, lie between c₀ − 5 and c₀ + 6. So none of them is step 1 or one of the last four steps, where the run of a K4 lies ("far from v's end").

**e** = last E-step ≤ c₀, and σ = −g(e). So e = c₀ and σ = σ₀, or e = c₀ − 1 and step c₀ is on O.

### 4.1 v on E; and v is a spine node or s ≥ c₀ + 2

Then s ≥ e + 2. (If s = c₀ + 1, v is a spine node on E, so c₀ is an O-step and e = c₀ − 1.) If e = c₀ − 1, σ = σ₀ + 2 − 2[c₀]. So σ ≤ 3, and *σ ≥ 2 only if e = c₀ − 1 and step e + 1 is leafed.* Write Y_e = sur(e + 1 … L) ≤ 2. **Left cut at e:** miss σ + Y_e ≤ 5. If it is not killed, done. Further left cuts:

* at e − 1: g = −σ − 2, miss σ + 2 − sur(1 … e − 1).
* at e − 2: g = −σ − 4 + 2[e − 1], miss σ + 4 − [e − 1] − [e] + Y_e.

**K1, x = 1 … 1 0** (only step e is bare in 1 … e).
* *σ ≤ 1. Cut at e − 1:* miss σ + 2 ≤ 3; x is all leafed; s ≥ c + 3, so no K3. If it is killed, it is K2 or K4 with u = step e bare, and then the bare steps after e are at most v and b with b = 1 or v bare, or those of (F). In all cases Y_e ≤ 0. **Then cut at e − 2:** miss σ + 3 + Y_e ≤ 5; z and u leafed; y has the bare step e far from v's end, so it is not tight.
* *σ ≥ 2, s ≥ e + 3. Cut at e + 1:* g = −σ₀, miss σ₀ − sur(1 … e + 1) = σ₀ + 1. z is leafed and x is free by step e. If it is killed, step e + 2 is bare. **Then cut at e − 1:** miss σ + 2 ≤ 5; x all leafed; y is free by step e + 2; s ≥ c + 4.
* *σ ≥ 2, s = e + 2 = c₀ + 1. Right cut at s + 1:* g = 4 − σ₀ − 2[s + 1], sur(x) ≤ −1 + [s + 1], miss ≤ 3. The left piece is free by step e, and s − 1 is leafed: no K2′, K3′. If K1′: b = 1, step s + 2 is bare, perhaps s + 3, and no later one. **Then left cut at e − 1:** miss σ + 2 ≤ 5; x all leafed; y free by step s + 2; s = c + 3.

**K1, x = 1 … 1 0 0** (steps e − 1, e bare; e + 1 leafed by (Z); surplus 0).
* *σ ≤ 1. Cut at e − 3:* g = −σ − 4 (steps e, e − 1, e − 2 add 2, 0, 2), miss σ + 4 ≤ 5; x all leafed, u leafed; y has steps e − 1, e bare and s ≥ c + 5: not tight.
* *σ ≥ 2, s ≥ e + 3. Cut at e + 1:* g = −σ₀, miss σ₀; z leafed, x free. If it is killed, step e + 2 is bare, and Y_e ≤ 0: in K2 the rest is v and b with b = 1 or v bare; in K3 it is s + 1 on E, perhaps s + 2 on O, and b (s = e + 3 is an O-step); in K4 use (F); step e + 2 itself counts −1. **Then cut at e − 2:** g = −σ − 2, miss σ + 2 + Y_e ≤ 5; x all leafed; y free by step e; s ≥ c + 5.
* *σ ≥ 2, s = e + 2. Right cut at s + 1:* g = 4 − σ₀ − 2[s + 1], sur(x) ≤ [s + 1], miss ≤ 4; no K2′, K3′ as before. If K1′: b = 1, and after s only s + 1, s + 2, s + 3 can be bare, s + 2 is, and not all three are. So Y_e = −[s] + [s + 1] − 1 + [s + 3] ≤ 0. **Then left cut at e − 2:** as in the last item, miss σ + 2 + Y_e ≤ 5.

**K2, or K4 with step e + 1 bare; not K1.** Step e + 1 is on O and has no node on R, so c₀ = e + 1 and σ = σ₀ ≤ 1. It counts +1, and the rest of Y_e is ≤ 0 as above: Y_e ≤ 1. For every cut c < e, y is free by step e + 1, that step is far from v's end, and s ≥ c + 3: only K1 and the miss matter.
* *Cut at e − 2:* miss ≤ 6 − [e − 1] − [e]. Usable, unless K1, or the miss is 6 and x (the piece 1 … e − 2) is not free; if x is free, U2 allows 6.
* *Otherwise cut at e − 1.* If K1 held at e − 2: sur(1 … e − 1) = −1 + [e − 3] + [e − 1] ≥ −1, miss ≤ 4. If the miss was 6 and the piece 1 … e − 2 not free: e − 1 and e are leafed, and only a and e − 2 can be bare in 1 … e − 1: miss ≤ σ + 4 ≤ 5. Usable unless K1.
* *Otherwise cut at e − 3.* K1 at e − 1 needs step e − 1 bare, so we were in the first case, step e − 2 is bare too, and x at e − 1 is 1 … 1 0 0. Step e is leafed by (Z). g = −σ − 4, miss σ + 4 ≤ 5, x all leafed.

**K3; not K1.** s = e + 2 is an E-step, so v is bare, s + 1 is bare, and no other step after e and before b. By (Z) e + 1 is leafed; so no step 2, …, e − 1 is bare.
* *s ≥ c₀ + 2.* Then e = c₀, σ ≤ 1. **Cut at e − 1:** miss ≤ σ + 2 + 1 ≤ 4 (only a can be bare in 1 … e − 1); z leafed; y free by step s + 1; s = c + 3.
* *s = c₀ + 1.* **Right cut at s + 2:** g(s) = 2 − σ₀, step s + 1 adds 0, step s + 2 adds 2: g = 4 − σ₀; the right piece can only have b bare: miss ≤ 5 − σ₀. Steps s + 2, s + 3 are leafed; s = c − 2, so no K3′.

**K4 with step e + 1 leafed; not K1.** So no step 2, …, e − 1 is bare and σ ≤ 1; Y_e ≤ 0 by (F). **Cut at e − 2:** miss ≤ σ + 4 ≤ 5; g ≤ −2, so no K4; z and u are leafed; s ≥ c + 4.

### 4.2 v on E, v the leaf of the O-step s = c₀ + 1

Steps s ± 1, s ± 3 are on E, s ± 2, s ± 4 on O. g(s − 1) = −σ₀, g(s) = 2 − σ₀. No K4, K4′. The four nearest cuts (A, B left cuts; B′, A′ right cuts):

| cut after | miss |
|---|---|
| **A:** s − 3 | σ₀ + 4 − [s − 2] − [s − 1] + Y |
| **B:** s − 2 | σ₀ + 2 − [s − 1] − X |
| **B′:** s + 1 | 4 − σ₀ − [s + 1] − Y |
| **A′:** s + 2 | 6 − σ₀ − [s + 1] − [s + 2] + X |

K3 can hit only B, K3′ only B′.

**(i) B and B′ both have miss ≤ 5.** If one is not killed, done. Let both be killed.
* *K3′ (at B′).* The bare steps in 2 … s − 1 are s − 1, or s − 1 and s − 2. **A:** z = step s − 3 is leafed, y is free by step s − 1. Miss σ₀ + 3 − [s − 2] + Y ≤ 5: B is killed by K1 (then s − 2 is bare, and Y ≤ 2), or K2 (then b = 1, Y = 0), or K3 (then Y ≤ −1 + [s + 2] + 1 ≤ 1).
* *K3 (at B), not K3′.* The bare steps in s + 1 … L − 1 are s + 1, or s + 1 and s + 2. **A′:** its first step on the right, s + 3, is leafed, the left piece is free by step s + 1. Miss 5 − σ₀ − [s + 2] + X. If K2′ holds at B′, no step 2, …, s − 1 is bare and a = 1: X = 0, miss ≤ 5 − σ₀. If K1′: s + 2 is bare and b = 1, so the miss is 4 − σ₀ + X ≤ 5 unless X = 2, σ₀ = 0. In that case Y = 0 and a = 0 (X ≤ 1 without the end letter), and **A** is usable: miss ≤ 4, U3 holds by a = 0, y is free by step s + 1.
* *K1 and K1′.* a = b = 1; bare are s − 2 (and s − 3), s + 2 (and s + 3), perhaps s − 1, s + 1, no others.
  - s − 3 leafed: **A:** Y = 1 − [s + 3] − [s + 1] ≤ 1, miss ≤ σ₀ + 4; x all leafed, y free by step s + 2.
  - s − 3 bare, s + 3 leafed: s − 1 is leafed by (Z), X = 0. **A′:** miss ≤ 5 − σ₀; right piece all leafed, left piece free by step s − 2.
  - both bare: s − 1, s + 1 leafed. **Left cut after s − 4:** g = −σ₀ − 4, x all leafed, miss σ₀ + 4 ≤ 5; y free by step s − 2.
* *Other pairs do not occur:* K2 says that no step s + 1, …, L − 1 is bare, K1′ needs one; K2′ says that no step 2, …, s − 1 is bare, K1 and K2 need one.

**(ii) B has miss ≥ 6.** So X + [s − 1] ≤ σ₀ − 4 ≤ −3. A step in 2 … s − 1 other than s − 1 and s − 2 is bare. **A′:** miss ≤ 6 − σ₀ + X ≤ 2; no K2′. If K1′: b = 1; bare are s + 3 (and s + 4), perhaps s + 1, s + 2, no others after s. **Then B′:** Y = −1 − [s + 1] + [s + 2] + [s + 4], miss 5 − σ₀ − [s + 2] − [s + 4] ≤ 5; no K2′; no K3′. If K1′ again: s + 2, s + 3 bare, s + 1, s + 4 leafed. **Then right cut after s + 4:** g(s + 2) = 4 − σ₀, two more steps with a node on E: g = 8 − σ₀; sur(x) = X + 1 − 1; miss 8 − σ₀ + X ≤ 4; steps s + 4, s + 5 leafed, right piece all leafed.

**(iii) B′ has miss ≥ 6.** So Y + [s + 1] ≤ −2 − σ₀, and y contains a bare step before b, for every cut used here. **A:** miss ≤ 2; no K2. If K1: a = 1; bare are s − 3 (and s − 4), perhaps s − 2, s − 1, no others before s. X = −1 + [s − 4] + [s − 2] − [s − 1]. **Then B:** miss σ₀ + 3 − [s − 4] − [s − 2] ≤ 4; no K2; no K3, as K3 gives Y + [s + 1] ≥ −1. If K1 again: s − 3, s − 2 bare, s − 4, s − 1 leafed. **Then left cut after s − 5:** g = −σ₀ − 6 (steps s − 1, …, s − 4 add 2, 0, 2, 2), sur(y) = Y, miss ≤ 4; x all leafed, u leafed, y free.

### 4.3 v on O, s ≥ c₀ + 2

Now g stays at bare E-steps. σ = σ₀, or e = c₀ − 1 and σ = σ₀ + 2. **Left cut at e:** miss σ + sur(1 … e) ≤ 5. If it is not killed, done. Y_e = sur(e + 1 … L).

* **K1.** a = 1; steps e (and e − 1) bare. **Cut at e − 2:** step e adds 0, step e − 1 adds 2: g = −σ − 2, x all leafed, miss σ + 2 ≤ 5. y is free by step e; s ≥ c + 4.
* **K2, or K4 with step e + 1 bare; not K1.** Step e + 1 is on O. In K2, v is not an interior 0, since two bare O-steps would have no bare E-step between them (S). So b = 1 and Y_e = 1. In K4 Y_e ≥ 1 by (F). **Cut at e − 1:** miss σ + 2 − [e] − Y_e ≤ σ + 1 ≤ 4. y is free by step e + 1; s ≥ c + 3. K1 would need step e − 1 bare; by (S) with e + 1 also step e: three in a row, against (Z).
* **K3; not K1.** s = e + 2 is an E-step, so v is the leaf, step s is leafed; s + 1 is bare (and perhaps s + 2), no other step from s to L − 1. Step e + 1 is leafed by (S). So no step 2, …, e − 1 is bare. As s ≥ c₀ + 2, e = c₀ and σ ≤ 1. Y_e = 1 − [s + 2] + (b) ≥ −1. **Cut at e − 1:** miss σ + 2 − [e] − Y_e ≤ 4; z leafed; y free by step s + 1; s = c + 3.
* **K4 with step e + 1 leafed; not K1.** So no step 2, …, e − 1 is bare, σ ≤ 1, and Y_e ≥ 0 by (F). *If e is leafed:* **cut at e − 1:** miss ≤ σ + 2 ≤ 3, g = −σ − 2 ≤ −2, z and u leafed. *If e is bare:* a = 0 as K1 fails. **Cut at e − 2:** g = −σ − 2, sur(x) ≤ 1, miss ≤ 4; z and u leafed; y has the bare step e, so it is not tight.

### 4.4 v on O, v the leaf of the E-step s = c₀ + 1

Steps s ± 1, s ± 3 are on O, s ± 2, s ± 4 on E. No K4, K4′. **B, left cut after s − 2:** g = −σ₀ − 2, miss σ₀ + 2 + sur(1 … s − 2) ≤ 5. If it is not killed, done. Others:

| cut after | miss |
|---|---|
| s − 4 | σ₀ + 6 − [s − 2] − [s − 3] + sur(1 … s − 2) |
| **A:** s − 3 | σ₀ + 4 − [s − 2] − [s − 1] − Y |
| **B′:** s + 1 | 4 − σ₀ − [s + 1] + Y |
| **A′:** s + 2 | 6 − σ₀ − [s + 1] − [s + 2] − X |

* **K1.** a = 1; bare: s − 2 (and s − 3). **Left cut after s − 4:** sur(1 … s − 2) = −1 + [s − 3], miss σ₀ + 4 ≤ 5; x all leafed; y free by step s − 2.
* **K2; not K1.** Step s − 1 is bare, no step s + 1, …, L − 1 is, b = 1, Y = 0. **B′:** miss 4 − σ₀; right piece all leafed, step s + 1 leafed. If K3′: the bare steps in 2 … s − 1 are s − 1 (and s − 2). **Then A:** miss ≤ σ₀ + 3 ≤ 4; z leafed; y free by step s − 1.
* **K3; not K1.** Bare in s + 1 … L − 1: s + 1 (and s + 2). Step s − 1 is leafed by (S). So no step 2, …, s − 3 is bare. Y = 1 − [s + 2] + (b) ≥ −1. **A:** z = step s − 3 is leafed; y is free by step s + 1; miss σ₀ + 4 − [s − 2] − Y ≤ 5, unless σ₀ = 1, Y = −1 and s − 2 is leafed. In that case s + 2 is bare, and **A′:** X ≥ −1 (only a), miss 3 − X ≤ 4; step s + 3 is leafed; the left piece is free by step s + 1; s = c − 2.

### 4.5 v the spine node of the O-step s = c₀ + 1

Steps s ± 1, s ± 3 are on E, s ± 2, s ± 4 on O. V = [s]. No K4, K4′.

| cut after | miss |
|---|---|
| **A:** s − 3 | σ₀ + 4 − [s − 1] − [s − 2] + X |
| **B:** s − 2 | σ₀ + 2 − [s − 1] − V − Y |
| **B′:** s + 1 | 4 − σ₀ − [s + 1] − V − X |
| **A′:** s + 2 | 6 − σ₀ − [s + 1] − [s + 2] + Y |

K3 can hit only B and means here: V = 1, s + 1 is bare and no other step after s and before b; s − 1 is leafed by (Z); so no step 2, …, s − 3 is bare; and s − 2 is leafed by (S). K3′: mirrored.

**(i) B and B′ both have miss ≤ 5, both killed.**
* *K3.* Y = −1 + (b) ≤ 0. **A′:** miss 5 − σ₀ + Y ≤ 5; s + 2, s + 3 leafed; s = c − 2. *K3′.* X ≤ 0. **A:** miss σ₀ + 3 + X ≤ 4; s − 3, s − 2 leafed.
* *K1 and K1′.* a = b = 1; bare are s − 2 (and s − 3), s + 2 (and s + 3), perhaps s − 1, s, s + 1, no others. *s − 3 leafed:* **A:** X = 1 − [s − 1], miss ≤ σ₀ + 4; x all leafed; y free by step s + 2. *s − 3 bare:* s − 1 is leafed by (Z). By (S) there is a bare E-step between s − 2 and s + 2: it is s + 1. So s + 3 is leafed by (Z), Y = 0. **A′:** miss 4 − σ₀; right piece all leafed; left piece free by step s − 2.
* *Other pairs do not occur:* K2 says that s − 1 is bare and no step s + 1, …, L − 1 is; K1′ and K2′ need one. Mirrored for K2′ and K1.

**(ii) B has miss ≥ 6.** So Y ≤ σ₀ − 4 − [s − 1] − V ≤ −3. **A′:** miss ≤ 6 − σ₀ + Y ≤ 2. No K1′ (it gives Y ≥ −2). If K2′: s + 2 is bare, no other step 2, …, s + 1 except perhaps s, and (a = 1 or V = 1). By (S) V = 0, as s + 1 is leafed. So a = 1, X = 0. **Then B′:** miss 4 − σ₀; s + 1 leafed; no K1′ as Y ≤ −3; no K3′ as V = 0.

**(iii) B′ has miss ≥ 6.** So X ≤ −2 − σ₀ − [s + 1] − V. **A:** miss ≤ σ₀ + 4 + X ≤ 2.
* *If K1:* a = 1; bare are s − 3 (and s − 4), perhaps s − 2, s − 1, no others before s. X = −1 + [s − 4] + [s − 2] − [s − 1] ≤ −2 − σ₀ forces s − 1 bare, s − 4 and s − 2 leafed, σ₀ = 0. **Then left cut after s − 5:** steps s − 1, …, s − 4 add 0, 2, 0, 2: g = −4, x all leafed, miss 4; u leafed; y free by step s − 3.
* *If K2:* s − 2 is bare, no step s − 1, …, L − 1 except perhaps s, and (b = 1 or V = 1). By (S) V = 0. So b = 1, Y = 0. **Then B:** miss σ₀ + 2; s − 1 leafed; no K1 (it gives X ≥ 0); no K3 as V = 0.

### 4.6 Sizes

|g| for the cuts used: at most 5 in 4.1, 8 in 4.2, 5 in 4.3, 6 in 4.4 and 4.5. In a piece (nodes on O) ≤ (nodes on E) + 2, by the surplus: it contains at most one end letter of w. (For w itself: + 3.) And (nodes on E) ≤ 2·(nodes on O) + 1: with k steps there are at most k nodes on E, and at least (k − 1)/2 on O, as only bare E-steps have no node on O. Let one piece p have at most 30 nodes, and let q be the other.
*v on E:* p has at most 20 nodes on E, q at most 28, so at most 30 on O: n ≤ 30 + 58 = 88. *v on O:* p has at most 16 nodes on O, q at most 22, so at most 45 on E: n ≤ 30 + 67 = 97.
So for n ≥ 98 both pieces have at least 31 nodes, and then at least 10 on each side. ∎

*For 85 ≤ n ≤ 97* the same count gives: a piece with at most 30 nodes has at least 26 (at least 30 from 94 nodes on), and the other piece then has at least 55. This is used in §6. For n ≤ 84 Lemma 2 is not used in the proof.

## 5. The Claim and the theorem

**Claim.** For 31 ≤ n ≤ 97 by computer (§6; from 85 nodes on together with Lemma 2). For n ≥ 98, induction on n: Lemma 2 gives a cut into two pieces of the class with 31 or more, but fewer than n, nodes; J holds for them, and Lemma 1 gives J(w, v). ∎

**Theorem U.** n ≥ 31: the Claim and §2. 16 ≤ n ≤ 30: by computer (§6). The exception: §1. ∎

**Corollary 1.** Place 0 of one side is the number 0; place 0 of the other is n − 1, and then replace every number i by n − 1 − i. Place 0 is even, so it is open to the exception too. ∎
**Corollary 2.** Put the chosen node of the first tree at depth 0 and that of the second on place 0, and use the joining rule. If a chosen node is the exception, both extreme places of its side are even (§1). ∎

## 6. The computed part: 16 to 97 nodes

Everything here is finite and was run by my own programs, written from the text above. Words are taken up to mirroring. "Search" is a plain randomised search with backtracking for one labelling with v on t and the wishes; every labelling found is tested from the definition before it counts.

**16 to 30 nodes: the theorem itself.** [`places.cpp`](check_wide/places.cpp) asks for every node on every place, by search alone. Nothing is missing except the parity exception (14,474 words and 6,570,524 pairs of node and place at 30 nodes; [log](check_wide/out/places_b.txt)). At 15 nodes one place is impossible (0101100110, spine node of step 8, place 3 of 0 … 6), at 14 nodes 9 places in 6 words: so 16 is the right start.

**31 to 97 nodes: the Claim.**
* *Small pieces.* [`base.cpp`](check_wide/base.cpp) decides J for all words of 14 to 30 nodes, search only. A demand that is not met is "unsettled"; such a demand is never used below. Their number falls from 81,604 at 15 nodes to 110, 36 and 18 at 28, 29 and 30 nodes ([counts](check_wide/out/base.txt)).
* *31 and 32 nodes, search only, no joining, no lemma:* 0 unsettled of 143,412,320 and 211,311,952 allowed demands.
* *32 to 40 nodes, all words* ([`dem.cpp`](check_wide/dem.cpp)): each demand of w is tried through every cut, with the joining rule and the settled demands of the two pieces; what is left goes to the search. Lemma 1 and Lemma 2 are not used. 0 open.
* *41 to 64 nodes:* [`sweep.cpp`](check_wide/sweep.cpp) finds all pairs (w, v) *without* a cut that meets U1 to U5 and has two good pieces (good: 31 or more nodes, or 18 to 30 nodes with nothing unsettled). For all other pairs J holds by Lemma 1. The remaining pairs go through `dem.cpp`. 0 open.
* *65 to 84 nodes:* `sweep.cpp` finds no pair without such a cut. (It searches for any cut, and does not use Lemma 2.)
* *85 to 97 nodes, with Lemma 2:* the full sweep became too slow (35 minutes at 84 nodes, and growing), so here the hand part does most of the work. Take the cut of Lemma 2. If both its pieces are good, Lemma 1 gives J(w, v). If not, the piece that is not good has 26 to 30 nodes (4.6) and is one of the few unsettled ones: with v on its unsettled node, or with its unsettled last spine node at the cut and v in the other piece. And on v's side the two pieces differ by at most 8. The short mode of `sweep.cpp` starts from each unsettled piece, reads on through all words of n nodes that begin with it (either way round), and looks for another cut into good pieces. It always finds one, even when started from all unsettled pieces of 18 nodes or more ([log](check_wide/out/sweep_part.txt)). *Control:* at 52, 56 and 60 nodes, where pairs without a cut exist, the short mode gives exactly those pairs of the full list that it should, for pieces from 18 and from 24 nodes ([`part_check.py`](check_wide/part_check.py), [log](check_wide/out/part_check.txt)): for example 407,658 of 418,648 pairs at 52 nodes, no difference. The short mode also gives 0 at 65 to 84 nodes, as the full sweep does.

| nodes | pairs without a cut by U1–U5 into good pieces | demands not met through a cut | labellings by search | open |
|---|---|---|---|---|
| 32 | (all 879,040 pairs) | 52,141,132 | 3,934,587 | 0 |
| 33 | (all 1,246,509 pairs) | 41,564,636 | 3,795,329 | 0 |
| 34 | (all 1,769,938 pairs) | 31,388,382 | 3,395,203 | 0 |
| 35 | (all 2,504,530 pairs) | 22,847,644 | 2,855,284 | 0 |
| 36 | (all 3,546,108 pairs) | 16,288,692 | 2,355,646 | 0 |
| 37 | (all 5,009,208 pairs) | 11,580,704 | 1,867,678 | 0 |
| 38 | (all 7,076,322 pairs) | 8,382,162 | 1,510,112 | 0 |
| 39 | (all 9,977,253 pairs) | 6,099,456 | 1,176,168 | 0 |
| 40 | (all 14,067,760 pairs) | 4,578,290 | 974,720 | 0 |
| 41 | 2,109,129 | 3,514,410 | 770,606 | 0 |
| 42 | 1,796,632 | 2,617,348 | 599,772 | 0 |
| 43 | 1,530,137 | 1,844,040 | 425,976 | 0 |
| 44 | 1,413,409 | 1,396,264 | 351,571 | 0 |
| 45 | 1,363,087 | 1,217,610 | 296,064 | 0 |
| 46 | 1,242,119 | 1,246,962 | 320,888 | 0 |
| 47 | 1,100,122 | 1,327,782 | 297,799 | 0 |
| 48 | 953,873 | 1,293,084 | 308,928 | 0 |
| 49 | 800,085 | 1,084,088 | 234,534 | 0 |
| 50 | 618,928 | 756,556 | 188,782 | 0 |
| 51 | 486,744 | 423,232 | 92,695 | 0 |
| 52 | 418,648 | 162,148 | 43,698 | 0 |
| 53 | 391,366 | 31,576 | 6,297 | 0 |
| 54 | 383,902 | 184 | 41 | 0 |
| 55 | 358,097 | 0 | 0 | 0 |
| 56 | 300,062 | 80 | 21 | 0 |
| 57 | 223,425 | 0 | 0 | 0 |
| 58 | 153,619 | 0 | 0 | 0 |
| 59 | 87,805 | 0 | 0 | 0 |
| 60 | 33,203 | 0 | 0 | 0 |
| 61 | 5,972 | 0 | 0 | 0 |
| 62 | 27 | 0 | 0 | 0 |
| 63 | 20 | 0 | 0 | 0 |
| 64 | 13 | 0 | 0 | 0 |
| 65 to 84, each | 0 | | | 0 |
| 85 to 97, each | 0 (short mode) | | | 0 |

**The seams.** 30 | 31: §2 carries the theorem from 31 on, `places.cpp` to 30. 31 | 32: pieces of 31 nodes are used from 45 nodes on, so their base is needed and done. 64 | 65: the same program on both sides. 84 | 85: from here on Lemma 2 is used; the short mode was also run at 65 to 84. 97 | 98: 4.6 needs n ≥ 98, the short mode reaches 97.

**Which programs cover which size.** Writer = the first writer's programs ([`src/catpos/`](../../src/catpos/)), A = referee A's ([`work_wide_A/`](../../tools/meet/referee/work_wide_A/)), B = mine. The first two columns are taken from their reports; I did not run or read those programs.

| nodes | Writer | A | B (this file) |
|---|---|---|---|
| 16 to 30, every place | `places.cpp`: search | `lead.cpp`, `inclass.cpp`: search | `places.cpp`: search |
| 31 | `unify.cpp`: joins and search | `base.cpp`: **search only** | `base.cpp`: **search only** |
| 32 | `unify.cpp` | `tab.cpp`/`jn.cpp`: joins and search | `base.cpp`: **search only**; and `dem.cpp` |
| 33, 34 | `unify.cpp` | `tab.cpp`/`jn.cpp` | `dem.cpp`: joins and search |
| 35 to 40 | `cuts.cpp` (Lemma 1), rest `mid.cpp` | `tab.cpp`/`jn.cpp`: joins and search | `dem.cpp`: joins and search |
| 41 | `cuts.cpp` (Lemma 1), rest `mid.cpp` | `jn.cpp`: joins and search | `sweep.cpp` (Lemma 1), rest `dem.cpp` |
| 42 to 64 | `cuts.cpp` (Lemma 1), rest `mid.cpp` | `sweep.cpp` (Lemma 1), rest `jn.cpp`, `jn64.cpp` | `sweep.cpp` (Lemma 1), rest `dem.cpp` |
| 65 to 84 | `window.cpp`, `small.cpp`, `cuts.cpp` (Lemma 1) | `win.cpp`, `pre.cpp` (Lemma 1) | `sweep.cpp` (Lemma 1) |
| 85 to 97 | the same | the same | `sweep.cpp`, short mode (Lemmas 1 and 2) |
| from 98 | by hand | (`win.cpp`; hand proof read from 104) | by hand (§4) |

So every size from 16 to 97 has three separate programs. *What they share.* No code between A and B, or between B and the writer. The text they were written from is common to all: the joining rule, the demands, the four tight shapes, the conditions U1 to U5. A mistake in the list of tight shapes could not make a wrong statement pass: a missing shape would show as an allowed demand that nobody can meet, and at 31 and 32 nodes, search only, there is none. The writer's `mid.cpp` uses the search routine of the earlier reader B ([`check_sameside/search.h`](check_sameside/)); mine ([`wide.h`](check_wide/wide.h)) is new.

**The piece 1010101010101010** (24 nodes). A's first run at 65 to 67 nodes hung on two demands of this word: its last spine node on 0 with the first spine node odd, and on the last place with the first spine node even. My base settles both without help. A's labellings, checked again from the definition ([`two.py`](check_wide/two.py)); places of the spine nodes 1 to 16, then of the leaves at steps 1, 3, …, 15:

    1 3 3 7 5 11 7 14 6 9 4 5 2 1 0 0     | 4 8 12 15 13 10 6 2
    6 12 4 8 2 4 0 1 1 6 3 10 5 14 7 15   | 11 7 3 0 2 5 9 13

**What I checked, and what I did not.**
* *The base again.* [`verify.py`](check_wide/verify.py) shares no code with the C++ programs and spells out demands and shapes anew. With complete lists of labellings ([`lists.cpp`](check_wide/lists.cpp)) it gives the same unsettled demands at 14, 15 and 16 nodes, one by one. At 31 nodes it read 1,053,865 labellings of 3,951 words (all 3,263 words with at most 5 bare steps and 688 others at random; all 5,460 excluded demands of this size are among them): all right, every allowed demand met, no excluded one met. The other 15,960 words of 31 nodes were not read a second time.
* *Lemma 1, from its wording* ([`lem1.cpp`](check_wide/lem1.cpp)): random words of 30, 34, 41 and 46 nodes, every node, every cut that meets U1 to U5, every allowed demand: 12,789,844 demands, 0 failures. With U3, U4 or U5(y) dropped, or 7 in place of 5 in U2, it fails, as it should.
* *Lemma 2, the cut the text names* ([`lemma2.cpp`](check_wide/lemma2.cpp)): all words of 14 to 22 letters (13,368,609 pairs) and random words of 44 to 60 and 100 to 130 letters (5,241,084 pairs): U1 to U5 hold, 0 failures. In short words some pieces have fewer than 7 nodes on a side; that is counted apart and does not occur in the long ones. The largest |R_x − R_y| was 8. This is an extra test; no case of §4 rests on it.
* *A cold reading.* A helper session read §§0 to 5 without opening the sources or programs. It found no error and no gap in the argument and eight points of wording, all applied. With its own script it tried 985,906 random pairs with n ≥ 65: always a usable cut.
* *Not checked:* the programs and logs of the writer and of A; the literature paragraphs (I take the credits below from the ledger and the sources); no new search in the literature.

## 7. Credits, and what is not claimed

α-labellings and the zigzag: Rosa 1967. Joining rule: Kotzig 1973, Lemma 5. The caterpillar with exactly one leaf on every inner node of a longest path, node on 0: Chung and Hwang 1981 (**Classical**; ledger rows 241 to 243). It is contained in Corollary 1. "Universal α-graceful": Makadia, Karavadiya and Kaneria 2019. The parity count: Brinkmann et al. 2012, Theorem 1.1, in another form. Statement, demands, U1 to U5, the idea of the balance point: the first writer. The repair in Lemma 1 (x = 0 1 … 1 0 has no two-node): referee A. The way of naming the four nearest cuts: the [same-side proof](sameside_24dec.md).

No claim of novelty is made. Nothing here covers three bare spine nodes in a row, a surplus of 2, or two leaves at an inner spine node. The Graceful Tree Conjecture stays open.

## 8. What differs from the sources

* **Lemma 1, U5(y).** The writer forbids every cut with (y, v) tight and v near u. It is allowed here if u has a leaf and x is free. The proof gets one more case (3, "t′ = 0" and "t′ last").
* **Lemma 1** otherwise has A's repair written in: a word without a two-node allows every demand (i). No case rests on a program.
* **Lemma 2** is a new, shorter case list with the four kills K1 to K4. As a statement about cuts it holds from 65 nodes on. With both pieces of 31 nodes or more it holds from 98 (writer: 104). A's correction in the writer's §4 (c + 3, not c + 4) has no counterpart here.
* **Shapes** are called I to IV (A to D in the sources), because A and B are names of cuts here.
* **Base:** own programs; 31 and 32 nodes without any joining.

## 9. Lead: a demand that carries the exact sum

Outside the class, on long bare stretches, a count mod 2 is not enough: the path of 17 nodes cannot have an end on the middle place 4. What should a demand carry there?

*The exact sum passes through a cut.* Let Δ = (sum of all edge sums of a filling) − (0 + 1 + … + (n − 2)), now as a whole number, not mod 2. For two fillings joined with place of u = depth of z: **Δ(w) = Δ(x) + Δ(y)**. (The |y| − 1 edges inside y gain |x| each and the new edge has the sum |x| − 1. The target sum grows by exactly the same: the sums of y become |x|, …, n − 2, and |x| − 1 fills the hole.) As inner edges count each place once per neighbour, Δ = 0 says

> (sum of the places of the nodes with 3 neighbours) − (sum of the places of the leaves) = (n − 1)(n − 2)/2 − A(A − 1) − B(B − 1).

*A candidate for "allowed":* exclude a demand if no filling that meets it has Δ = 0. This contains the parity rule. For the path of 4k + 1 nodes it is the classical count: the two ends add up to 2k (Cattell 2007).

*How much does it explain?* ([`lead.py`](check_wide/lead.py), words outside class U. The first six rows are all words that contain 0 0 0 and have at most 2 leafed steps. "Not met" includes searches that gave up.)

| nodes | words | not met, not explained by parity | of these excluded by the exact sum |
|---|---|---|---|
| 21 | the bare path | 2,464 | 2,456 |
| 21 | 1 leafed step | 1,165 | 272 |
| 21 | 2 leafed steps | 6,450 | 808 |
| 22 | the bare path | 2,308 | 2,304 |
| 22 | 1 leafed step | 1,569 | 342 |
| 22 | 2 leafed steps | 755 | 0 |
| 24 | 120 random words | 508 | 88, all in words with 1 leafed step |

**Observation** (these sizes only): the exact sum is nearly the whole story for the bare path and fades quickly as leaves appear. This suggests that a proof that drops condition 1 needs it only for pieces that are bare paths or nearly so. For bare paths Cattell's theorem already settles which places occur. For the other pieces what is missing is local, not a sum: in class U the last unsettled demands at 28 to 30 nodes sit at an end of the word (1 0 1 0 … 1 0 1, 0 0 1 0 1 0 … 0 1 0 0), in chains of forced places like those of the tight shapes, only longer. I would try next: Cattell's theorem for the bare pieces, the exact sum for pieces with one or two leaves, and parity demands for the rest.

## 10. Commands

```sh
cd notes/proofs/check_wide; mkdir -p bin big out
for p in base dem sweep places lem1 lemma2 lists; do g++ -O3 -march=native -std=c++17 -fopenmp -o bin/$p $p.cpp; done
for n in $(seq 14 32); do bin/base $n > out/b$n.txt; done             # about 60 minutes on 4 cores, most of it at 31 and 32
cat out/b1[4-9].txt out/b2?.txt out/b30.txt | grep ^BAD > big.bad     # 433,036 unsettled demands
python3 mkbad.py                                                      # out/bad.txt: 16,256 unsettled pairs at 18 to 30 nodes
./run_cuts.sh                                                         # 32 to 97 nodes, about two and a half hours
for n in $(seq 14 30); do bin/places $n; done
bin/lemma2 14 20; bin/lemma2 21 22; bin/lemma2 44 60 random 1500; bin/lemma2 100 130 random 150
bin/lem1 30 1500; bin/lem1 34 1000; bin/lem1 41 30; bin/lem1 46 60    # controls: a third number 1 to 4
python3 wordlist.py 16 | bin/lists | python3 verify.py lists out/b16.txt
DUMP=1 bin/base 31 300 400 PAIRS | grep LAB | python3 verify.py dump  # PAIRS: lines "word node"
python3 two.py; python3 ../../../src/figs/wide_cuts.py
```

The unsettled demands (`big.bad`) are in the scratch store as `wide/reader_B_unsettled_demands_14_30.txt.gz`. Outputs: [`out/`](check_wide/out/). Expectations written beforehand: [`expected.md`](check_wide/expected.md).

