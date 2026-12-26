# Every place of every node, with one side up to two ahead (Theorem U₂)

**Theorem U₂.** *Let T be a caterpillar with n ≥ 16 nodes and at most 3 edges at every node. Walk along the path of all nodes that are not leaves and mark its nodes with exactly two neighbours, the two ends of that path aside. Suppose*

1. *no three marked nodes follow each other directly, and*
2. *the two sides of T can be named E and O so that in every stretch of that path the marked nodes on O exceed those on E by at most **2**.*

*Then for every node v and every place t of the side of v there is an α-labelling of T with v on place t, with one exception: if v is the only node of T with exactly two neighbours, v takes exactly the places 0, 2, 4, … of its side.*

**Corollary 1.** *Every node of such a tree can get the number 0 in a graceful labelling.*

**Corollary 2.** *Take two such trees and join any node of one to any node of the other by an edge. The new tree has an α-labelling.*

**Verdict: proof complete, my check passes.** Status: **Proved**, with a computer-checked base: 16 to 97 nodes by program, from 98 nodes on by hand (§§3 to 5). No case of the hand part rests on a program. Every size in the computed part is covered by two sets of programs that share no code, the writer's and referee A's (§6).

![a caterpillar with one side two ahead, and a cut](../../figures/surplus2_words.png)

This is reader B's file: the whole proof in one place, with its own check ([`check_surplus2/`](check_surplus2/)). It widens [Theorem U](wide_24dec.md) (**Proved**), where the 2 is a 1. First writer: [`SURPLUS2.md`](../../src/catpos/SURPLUS2.md). Referee A: [`surplus2_A.md`](../../tools/meet/referee/surplus2_A.md). §§1 to 3 are the text of Theorem U's file, which never uses the 1; §4 is written out again in full. What differs from the writer's text is in §8.

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word w | the spine as letters at steps 1, …, L: 1 = spine node with one leaf ("leafed"), 0 = bare spine node. n = L + number of 1s | 0 1 1: spine a – b – c, a leaf on b and one on c, 5 nodes |
| a, b | the first and the last letter | |
| interior 0 | a letter 0 at a step 2, …, L − 1 | 1 0 1 has one |
| side, place, depth | the two colour classes are the sides; a *place* is a position on the own side, 0, 1, 2, … from the outer end; depth = (size of the side) − 1 − place | |
| α-labelling | the places fill both sides, and the sums of the two places along the n − 1 edges are 0, 1, …, n − 2, once each | path a – b – c: a, c on 0, 1 and b on 0: sums 0, 1 |
| inside out | every place replaced by the depth | |
| class U₂ | words without 0 0 0 whose sides can be named E, O so that in every stretch of the steps 2, …, L − 1: (0s on O) − (0s on E) ≤ 2 | 1 0 1 0 1 1 is in U₂ (O = side of steps 2, 4); 1 0 1 0 1 0 1 1 0 1 0 1 0 1 is not: steps 2, 4, 6 are three ahead on one side, steps 9, 11, 13 on the other |
| two-node | a node with exactly two neighbours: the interior 0s, and an end spine node whose letter is 1 | |
| surplus, sur | (0s on O) − (0s on E) over a stretch, end letters of w included | |
| x, y, z, u | w = x\|y, cut after step c; z = last spine node of x (step c), u = first spine node of y (step c + 1) | |
| P, Q, R | P = side of z, Q = side of u, R = side of v. R_x = number of nodes of x on side R, and so on | |
| x is free, y is free | x has an interior 0 (z does not count); y has an interior 0 other than v (u does not count) | |
| wish | a request about an end spine node: a parity for its place, and either "not on the first 5 places" or "not on the last 5" | |
| tight | v is next to an end of a nearly all-leafed word, so that v on an extreme place forces its bare neighbours (§2) | 1 1 0 1 1 …, v = leaf of step 2 |
| miss | Q_y − P_x, the number that U2 (§3) limits | |
| kill | a reason why a cut with small miss cannot be used (§4.0) | |
| balance point | the last cut with R_x ≤ R_y | |

The usual form of an α-labelling: one side gets the numbers 0, 1, … by place, the other n − 1, n − 2, … by place. An edge with sum s has length n − 1 − s.

**Every tree of the theorem has a word in U₂.** Spell the path of all non-leaves: an end node with one leaf gives 1, one with two leaves gives 0 1 (one leaf becomes the end of the spine); an inner node gives 1 or 0. The interior 0s are the marked nodes, and 0 0 0 does not occur. **A stretch of at least two letters of a word in U₂ is in U₂**, with the same names E, O: so all pieces below are in U₂.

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
> **Claim.** *J(w, v) holds for every w in U₂ with n ≥ 31 nodes and every node v.*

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
* **U5** *(x):* x is not 1 1 … 1 0 0. *(y):* if (y, v) is tight, then u has a leaf; and x is free, or (y, v) is tight at its right end and R_y ≥ R_x + 2.

*Then J(w, v). The mirror image (v at a step ≤ c − 1, everything read backwards) holds too.*

*Proof.* Take an allowed demand. If t < R_x, turn it inside out: t becomes R_x + R_y − 1 − t ≥ R_y ≥ R_x. So let t ≥ R_x.

**Asked of y:** v on t′ = t − R_x; u "not on the last 5 places", with a parity π to be chosen; the last spine node, if it has a wish in w, the same first half and the parity that belongs to it (its place in y is smaller by a fixed number).
**Asked of x:** y puts u on some place d ≤ Q_y − 6 of parity π. Ask x for z at depth d, and for the first spine node the wish it has in w.

If d ≤ P_x − 1, the two labellings exist and join to an α-labelling of w with v on t. The first spine node keeps its place, and "not on the last 5" stays true as the side grows. The same for the last spine node with "not on the first 5". So all wishes are met. *It remains to choose π so that both demands are allowed, and d ≤ P_x − 1.*

**The bound on d.** If Q_y − P_x ≤ 5, then d ≤ Q_y − 6 ≤ P_x − 1. If it is 6, let π be the parity that Q_y − 6 does not have; then d ≤ Q_y − 7 = P_x − 1. In this case x and y are free and (y, v) is not tight, and we shall see that both parities are allowed.

**x alone.** Is (x, z) tight? z is a bare or leafed spine node at an end of x, so only shape II is possible (IV needs v at the second step from an end), and by "no 0 0 0" with r = 1: x = a 1 … 1 0 0. By U5 then a = 0, and every demand is allowed: (ii) for z on an extreme place; otherwise the bare step before z is unknown. If (x, z) is not tight:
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
3. *Some place in y is forced for π₀.* Then (y, v) is tight and t′ is extreme. x is not free, so by U5 u has a leaf, (y, v) is tight at its right end, and R_y ≥ R_x + 2.
   *t′ is the last place of y.* Then t is the last place of w. All steps 2, …, c + 1 of w are leafed, so (w, v) is tight in the same shape at the same end, with the same wish there, and the same nodes are forced to the same places. So all two-nodes of w are known, and the argument of 2 applies word for word.
   *t′ = 0.* Then t = R_x. Turn the demand on w inside out: v is now asked on R_y − 1 ≥ R_x of w, that is on t″ = R_y − 1 − R_x of y, and 1 ≤ t″ ≤ R_y − 2. Start again with this demand. Nothing is forced in y now, so case 1 or 2 applies. ∎

## 4. A cut always exists

**Lemma 2.** *Let w be in U₂ with n ≥ 65 nodes. For every node v there is a cut, or a cut of the mirror image, that meets U1 to U5, with |R_x − R_y| ≤ 8, and ≤ 6 if v is on O. If n ≥ 98, both pieces have at least 31 nodes and at least 10 on each side.*

*A sharper form by computer* (not used in the hand part): |R_x − R_y| ≤ 5 is always possible. Two separate programs find this for all sizes from 65 on: referee A's [`win.cpp`](../../tools/meet/referee/surplus2_A/win.cpp) (5,865,598,694 states, none without a cut) and the writer's [`window.cpp`](../../src/catpos/window.cpp) (window of 16 steps, 4,009,752,810 states, none without a cut, largest difference needed 5; [log](../../src/catpos/tables/wide2_window.txt)). It is a second, independent support for the existence of a cut.

### 4.0 Notation

Fix names E, O as in the class. Steps are alternately on E and O ("E-steps", "O-steps"). s = step of v. [i] = 1 if step i is bare, otherwise 0. sur(i … j) = surplus of a stretch; X = sur(1 … s − 1), Y = sur(s + 1 … L). (a), (b) stand for what the end letters add: 0 if leafed, +1 if bare on O, −1 if bare on E. What the class gives:

* **(S₂)** A stretch inside 2 … L − 1 has surplus ≤ 2; a stretch with one end letter of w has surplus ≤ 3.
* **(Z)** No three bare steps in a row, end letters included.

**Imbalance.** g(c) = R_x − R_y for the cut after step c. From c − 1 to c it grows by 2, except that it stays if step c is bare and not on R (such a step has no node on R).

**Kinds of cuts.** *Left cut:* v is right of it, s ≥ c + 2; U1 is g ≤ 0. *Right cut:* v is left of it, s ≤ c − 1; it is a left cut of the mirror image, and U1 is g ≥ 0.

**Miss.** In every piece (nodes on O) − (nodes on E) = its surplus, as each step puts one node on its own side and, if leafed, one on the other. So Q_y − P_x (*the miss*) is:

| | v on E | v on O |
|---|---|---|
| left cut, c an E-step | −g + sur(y) | −g + sur(x) |
| left cut, c an O-step | −g − sur(x) | −g − sur(y) |
| right cut, c an O-step | g + sur(x) | g + sur(y) |
| right cut, c an E-step | g − sur(y) | g − sur(x) |

Here x is the left and y the right piece, always. (First entry: P = E, Q = O, R = E: O_y − E_x = (O_y − E_y) + (E_y − E_x).)

**The four kills** of a left cut:
* **K1** (U3, U5(x)): a = 1 and x = 1 1 … 1 0 or 1 1 … 1 0 0. *Step c is bare.*
* **K2** (U4): step c + 1 is bare, no step c + 2, …, L − 1 is bare except perhaps v, and (b = 1 or v is an interior 0).
* **K3** (U5(y), v near u): s = c + 2; either v is a leaf and the bare steps among c + 2, …, L − 1 are s + 1, or s + 1 and s + 2; or v is bare and they are s and s + 1. And: step c + 1 is bare, or no step 2, …, c − 1 is bare.
* **K4** (U5(y), v near the right end): (y, v) is tight at its right end (shape I with an empty run included). And: step c + 1 is bare, or (no step 2, …, c − 1 is bare and g ≥ −1).

(In K3 only shapes III and IV can occur, as v is not at step c + 1.) A right cut has the mirrored kills K1′ to K4′.

> **When a cut is usable** (meets U1 to U5). *Left cut, g ≤ 0: miss ≤ 5 and no kill; or miss 6, x and y free, (y, v) not tight, and not K1.* Right cut: the same mirrored.

What never kills, used all the time: *x all leafed: no K1. Step c leafed: no K1. y free, or step c + 1 leafed: no K2. s ≥ c + 3: no K3. x free and step c + 1 leafed: neither K3 nor K4. v not at one of the last two steps: no K4. A bare step of y other than u and v, and not among the last four steps: no K4.* In particular, a bare step named below as making y free is far from v's end, so it also excludes K4; this is not said again each time.

**(F)** *If y is tight at its right end, the run, v (if bare) and b together have surplus ≤ 0 if v is on E, and ≥ 0 if v is on O.* For v on E, reading the shapes from the right: I: L is on O and leafed, the run is L − 1 on E, then L − 2 on O: 0, −1, 0. II: L is bare on E, L − 1 bare on O, and L − 2 not, by (Z): 0. III: L − 1 is on O; the run is L − 2 on E, then L − 3 on O: −1 or 0; b adds 0 or −1. IV: v = L − 1 on E, L − 2 on O, b = 1 by (Z): 0. For v on O all signs change.

**Balance point.** c₀ = last cut with g ≤ 0. Then g(c₀) = −σ₀ with **σ₀ ∈ {0, 1}**, and step c₀ + 1 has a node on R. *Mirroring if necessary, s ≥ c₀ + 1.* For suppose s ≤ c₀, and let c₁ be the first cut with g ≥ 0. If s ≤ c₁, the mirror image has its balance point at L − c₁ and v at step L + 1 − s ≥ L − c₁ + 1, as wanted. If c₁ < s ≤ c₀, then g(c₁) = g(c₀) = 0, so step s has no node on R; but v is on R and belongs to step s.

**Room.** In w, (nodes on O) ≤ (nodes on E) + 4 by (S₂), and (nodes on E) ≤ 2·(nodes on O) + 1 (4.6). With n ≥ 65 both sides have at least 22 nodes. At the balance point R_x and R_y differ by at most 1, so both are at least 11, and as a step has at most one node on R there are **at least 11 steps on both sides of the balance point**. All steps named below, except steps "near v's end" in K4, lie between c₀ − 5 and c₀ + 6. So none of them is step 1 or one of the last four steps, where the run of a K4 lies ("far from v's end"). (S₂) with bound 2 applies to every stretch between them, also if it starts at step 2; with bound 3 if it runs to an end of w. No right cut below meets K4′, and none of the left cuts in 4.2, 4.4, 4.5 meets K4: v is not near the end in question.

**e** = last E-step ≤ c₀, and σ = −g(e). So e = c₀ and σ = σ₀, or e = c₀ − 1 and step c₀ is on O.

### 4.1 v on E; and v is a spine node or s ≥ c₀ + 2

Then s ≥ e + 2. (If s = c₀ + 1, v is a spine node on E, so c₀ is an O-step and e = c₀ − 1.) If e = c₀ − 1, σ = σ₀ + 2 − 2[c₀]. So σ ≤ 3, and *σ ≥ 2 only if e = c₀ − 1 and step e + 1 is leafed.* Write Y_e = sur(e + 1 … L) ≤ 3. **Left cut at e:** miss σ + Y_e ≤ 6. If it is usable, done. Further left cuts:

* at e − 1: g = −σ − 2, miss σ + 2 − sur(1 … e − 1).
* at e − 2: g = −σ − 4 + 2[e − 1], miss σ + 4 − [e − 1] − [e] + Y_e.

**K1, x = 1 … 1 0** (only step e is bare in 1 … e).
* *σ ≤ 1. Cut at e − 1:* miss σ + 2 ≤ 3; x is all leafed; s ≥ c + 3, so no K3. If it is killed, it is K2 or K4 with u = step e bare, and then the bare steps after e are at most v and b with b = 1 or v an interior 0, or those of (F). In all cases Y_e ≤ 0. **Then cut at e − 2:** miss σ + 3 + Y_e ≤ 4; z and u leafed; y has the bare step e far from v's end, so it is not tight.
* *σ ≥ 2, s ≥ e + 3. Cut at e + 1:* g = −σ₀, miss σ₀ − sur(1 … e + 1) = σ₀ + 1. z is leafed and x is free by step e. If it is killed, step e + 2 is bare. **Then cut at e − 1:** miss σ + 2 ≤ 5; x all leafed; y is free by step e + 2; s ≥ c + 4.
* *σ ≥ 2, s = e + 2 = c₀ + 1. Right cut at s + 1:* g = 4 − σ₀ − 2[s + 1], sur(x) ≤ −1 + [s + 1], miss ≤ 3. The left piece is free by step e, and s − 1 is leafed: no K2′, K3′. If K1′: b = 1, step s + 2 is bare, perhaps s + 3, and no later one. **Then left cut at e − 1:** miss σ + 2 ≤ 5; x all leafed; y free by step s + 2; s = c + 3.

**K1, x = 1 … 1 0 0** (steps e − 1, e bare; e + 1 leafed by (Z); surplus 0).
* *σ ≤ 1. Cut at e − 3:* g = −σ − 4 (steps e, e − 1, e − 2 add 2, 0, 2), miss σ + 4 ≤ 5; x all leafed, u leafed; y has steps e − 1, e bare and s ≥ c + 5: not tight.
* *σ ≥ 2, s ≥ e + 3. Cut at e + 1:* g = −σ₀, miss σ₀; z leafed, x free. If it is killed, step e + 2 is bare, and Y_e ≤ 0: in K2 the rest is v and b with b = 1 or v an interior 0; in K3 it is s + 1 on E, perhaps s + 2 on O, and b (s = e + 3 is an O-step); in K4 use (F); step e + 2 itself counts −1. **Then cut at e − 2:** g = −σ − 2, miss σ + 2 + Y_e ≤ 5; x all leafed; y free by step e; s ≥ c + 5.
* *σ ≥ 2, s = e + 2. Right cut at s + 1:* g = 4 − σ₀ − 2[s + 1], sur(x) ≤ [s + 1], miss ≤ 4; no K2′, K3′ as before. If K1′: b = 1, and after s only s + 1, s + 2, s + 3 can be bare, s + 2 is, and not all three are. So Y_e = −[s] + [s + 1] − 1 + [s + 3] ≤ 0. **Then left cut at e − 2:** as in the last item, miss σ + 2 + Y_e ≤ 5; s = c + 4.

**Miss 6, not K1.** Then σ = 3 and Y_e = 3. So e = c₀ − 1, σ₀ = 1, step e + 1 is leafed, L is a bare O-step, and at least two O-steps among e + 3, …, L − 1 are bare. Hence y is free; it is not tight at the right end by (F); and it is not tight near u, as v on E at step e + 2 leaves only shape IV, with surplus at most −1 + 1 + 1. *If x is free, the cut is usable.* If not, only a and e can be bare in 1 … e.
* *s ≥ e + 3.* **Left cut at e + 1:** g = −1, miss 1 − sur(1 … e + 1) ≤ 3; z leafed; y is free by the two O-steps. No K3 (s = e + 3 is then an O-step, v its leaf, and by K3 the surplus after step e + 2 would be at most −1 + 1 + 1), no K4 by (F).
* *s = e + 2 = c₀ + 1.* **Right cut at s + 1:** g = 3 − 2[s + 1], sur(x) ≤ 1 + [s + 1], miss ≤ 4. No K1′, as b = 0. No K3′, as s − 1 is leafed. If K2′: s + 1 is bare. **Then right cut at s + 2:** g = 3, the right piece has surplus Y_e + [s] − 1 + [s + 2] ≥ 2, miss ≤ 1; the left piece is free by step s + 1; no K1′; s = c − 2, so no K3′.

*From here on: miss ≤ 5, not K1.*

**K2, or K4 with step e + 1 bare.** Step e + 1 is on O and has no node on R, so c₀ = e + 1 and σ = σ₀ ≤ 1. It counts +1, and the rest of Y_e is ≤ 0 (K2: v and b with b = 1 or v an interior 0; K4: (F)): Y_e ≤ 1. For every cut c < e, y is free by step e + 1, that step is far from v's end, and s ≥ c + 3: only K1 and the miss matter.
* *Cut at e − 2:* miss ≤ 6 − [e − 1] − [e]. Usable, unless K1, or the miss is 6 and x (the piece 1 … e − 2) is not free.
* *Otherwise cut at e − 1.* If K1 held at e − 2: sur(1 … e − 1) = −1 + [e − 3] + [e − 1] ≥ −1, miss ≤ 4. If the miss was 6 and the piece 1 … e − 2 not free: e − 1 and e are leafed, and only a and e − 2 can be bare in 1 … e − 1: miss ≤ σ + 4 ≤ 5. Usable unless K1.
* *Otherwise cut at e − 3.* K1 at e − 1 needs step e − 1 bare, so we were in the first case, step e − 2 is bare too, and x at e − 1 is 1 … 1 0 0. Step e is leafed by (Z). g = −σ − 4, miss σ + 4 ≤ 5, x all leafed.

**K3.** s = e + 2 is an E-step, so v is bare, s + 1 is bare, and no other step after e and before b. By (Z) e + 1 is leafed; so no step 2, …, e − 1 is bare.
* *s ≥ c₀ + 2.* Then e = c₀, σ ≤ 1. **Cut at e − 1:** miss ≤ σ + 2 + 1 ≤ 4 (only a can be bare in 1 … e − 1); z leafed; y free by step s + 1; s = c + 3.
* *s = c₀ + 1.* **Right cut at s + 2:** g(s) = 2 − σ₀, step s + 1 adds 0, step s + 2 adds 2: g = 4 − σ₀; the right piece can only have b bare: miss ≤ 5 − σ₀. Steps s + 2, s + 3 are leafed; s = c − 2, so no K3′.

**K4 with step e + 1 leafed.** So no step 2, …, e − 1 is bare and σ ≤ 1; Y_e ≤ 0 by (F). **Cut at e − 2:** miss ≤ σ + 4 ≤ 5; g ≤ −2, so no K4; z and u are leafed; s ≥ c + 4.

### 4.2 v on E, v the leaf of the O-step s = c₀ + 1

Steps s ± 1, s ± 3 are on E, s ± 2, s ± 4 on O; step s is leafed. g(s − 1) = −σ₀, g(s) = 2 − σ₀. The four nearest cuts (A, B left cuts; B′, A′ right cuts):

| cut after | miss |
|---|---|
| **A:** s − 3 | σ₀ + 4 − [s − 2] − [s − 1] + Y |
| **B:** s − 2 | σ₀ + 2 − [s − 1] − X |
| **B′:** s + 1 | 4 − σ₀ − [s + 1] − Y |
| **A′:** s + 2 | 6 − σ₀ − [s + 1] − [s + 2] + X |

K3 can hit only B, K3′ only B′.

**(i) B and B′ both have miss ≤ 5.** If one is not killed, done. Let both be killed.
* *K3′ (at B′).* The bare steps in 2 … s − 1 are s − 1, or s − 1 and s − 2. **A:** z = step s − 3 is leafed, y is free by step s − 1. The miss is σ₀ + 3 − [s − 2] + Y. B is killed by K2: Y = 0. By K3: Y ≤ −1 + [s + 2] + 1 ≤ 1. By K1: s − 2 is bare. So the miss is ≤ 5, unless K1 holds at B and Y = 3. *That is impossible:* Y = 3 needs two bare O-steps in s + 2, …, L − 1, so some step of s + 3, …, L − 1 is bare; then K3′ needs step s + 1 bare. It is on E, so the stretch s + 2 … L would have surplus 4, against (S₂).
* *K3 (at B), not K3′.* The bare steps in s + 1 … L − 1 are s + 1, or s + 1 and s + 2. **A′:** its first step on the right, s + 3, is leafed, the left piece is free by step s + 1. Miss 5 − σ₀ − [s + 2] + X. If K2′ holds at B′, no step 2, …, s − 1 is bare and a = 1: X = 0, usable. If K1′: s + 2 is bare and b = 1, so Y = 0 and the miss is 4 − σ₀ + X; usable if that is ≤ 5. *Otherwise X ≥ 2.* **A:** miss σ₀ + 4 − [s − 2] − [s − 1] ≤ 5; y is free by step s + 1; s = c + 3. K1 at A would mean a = 1 and, before s, bare steps s − 3, perhaps s − 4, s − 2, s − 1 only, so X = −1 + [s − 4] + [s − 2] − [s − 1] ≤ 1: no.
* *K1 and K1′.* a = b = 1; bare are s − 2 (and s − 3), s + 2 (and s + 3), perhaps s − 1, s + 1, no others.
  - s − 3 leafed: **A:** Y = 1 − [s + 3] − [s + 1] ≤ 1, miss ≤ σ₀ + 4; x all leafed, y free by step s + 2.
  - s − 3 bare, s + 3 leafed: s − 1 is leafed by (Z), X = 0. **A′:** miss ≤ 5 − σ₀; right piece all leafed, left piece free by step s − 2.
  - both bare: s − 1, s + 1 leafed. **Left cut after s − 4:** g = −σ₀ − 4, x all leafed, miss σ₀ + 4 ≤ 5; y free by step s − 2.
* *Other pairs do not occur:* K2 says that no step s + 1, …, L − 1 is bare, K1′ and K2′ need one; K2′ says that no step 2, …, s − 1 is bare, K1 needs one.

**(ii) B has miss ≥ 6.** So X + [s − 1] ≤ σ₀ − 4 ≤ −3. A step in 2 … s − 1 other than s − 1 and s − 2 is bare. **A′:** miss ≤ 6 − σ₀ + X ≤ 2; no K2′. If K1′: b = 1; bare are s + 3 (and s + 4), perhaps s + 1, s + 2, no others after s. **Then B′:** Y = −1 − [s + 1] + [s + 2] + [s + 4], miss 5 − σ₀ − [s + 2] − [s + 4] ≤ 5; no K2′; no K3′. If K1′ again: s + 2, s + 3 bare, s + 1, s + 4 leafed. **Then right cut after s + 4:** g(s + 2) = 4 − σ₀, two more steps with a node on E: g = 8 − σ₀; sur(x) = X + 1 − 1; miss 8 − σ₀ + X ≤ 4; steps s + 4, s + 5 leafed, right piece all leafed.

**(iii) B′ has miss ≥ 6.** So Y + [s + 1] ≤ −2 − σ₀, and y contains a bare E-step before b, at s + 3 or later, for every cut used here: y is free. **A:** miss ≤ 2; no K2. If K1: a = 1; bare are s − 3 (and s − 4), perhaps s − 2, s − 1, no others before s. X = −1 + [s − 4] + [s − 2] − [s − 1]. **Then B:** miss σ₀ + 3 − [s − 4] − [s − 2] ≤ 4; no K2; no K3, as K3 gives Y + [s + 1] ≥ −1 (only s + 2, on O, and b remain). If K1 again: s − 3, s − 2 bare, s − 4, s − 1 leafed. **Then left cut after s − 5:** g = −σ₀ − 6 (steps s − 1, …, s − 4 add 2, 0, 2, 2), sur(y) = Y, miss ≤ 4; x all leafed, u leafed, y free.

### 4.3 v on O, s ≥ c₀ + 2

Now g stays at bare E-steps. σ = σ₀, or e = c₀ − 1 and σ = σ₀ + 2. **Left cut at e:** miss σ + sur(1 … e) ≤ 6. If it is usable, done. Y_e = sur(e + 1 … L).

* **Miss 6.** Then σ = 3, so e = c₀ − 1, σ₀ = 1, s ≥ e + 3; and sur(1 … e) = 3: a is a 0 on O, and two O-steps of 2 … e − 1 are bare. So x is free, and K1 fails. The cut is usable unless y is not free or (y, v) is tight; by s ≥ e + 3 it is then tight at the right end. **Left cut at e + 1 = c₀:** g = −1, miss 1 − sur(e + 2 … L). If y is not free, only v and b can be bare after step e + 1: the surplus is ≥ −1. If y is tight, it is ≥ 0 by (F). So the miss is ≤ 2. a = 0: no K1. Step e + 2 is leafed and x is free: no K2, K3, K4.

*From here on: miss ≤ 5.*

* **K1.** a = 1; steps e (and e − 1) bare. **Cut at e − 2:** step e adds 0, step e − 1 adds 2: g = −σ − 2, x all leafed, miss σ + 2 ≤ 5. y is free by step e; s ≥ c + 4.
* **K2, or K4 with step e + 1 bare; not K1.** Step e + 1 is on O. In K2, Y_e = 1 + [v is an interior 0] + (b), and b = 1 or v is an interior 0, so Y_e ≥ 1. In K4, Y_e ≥ 1 by (F). **Cut at e − 1:** g = −σ − 2 + 2[e], miss σ + 2 − [e] − Y_e ≤ 4; y is free by step e + 1; s ≥ c + 3. *If K1 holds there:* a = 1, step e − 1 is bare (perhaps also e − 2), nothing else in 2 … e − 1, and e is leafed by (Z).
  - *σ ≥ 2:* then c₀ = e + 1 and s ≥ e + 3. **Left cut at e + 1:** g = −σ₀, miss σ₀ − (Y_e − 1) ≤ 1. x is free by step e − 1, and it is not 1 … 1 0 0, as e is leafed: no K1. Step e + 2 is leafed and x is free: no K2, K3, K4.
  - *σ ≤ 1, step e − 2 leafed.* **Cut at e − 2:** g = −σ − 4, x all leafed, miss σ + 4 ≤ 5; y is free by step e + 1; s ≥ c + 4.
  - *σ ≤ 1, step e − 2 bare.* **Cut at e − 3:** g = −σ − 4 (steps e, e − 1, e − 2 add 2, 2, 0), x all leafed; sur(y) = −1 + 1 + Y_e ≥ 1, miss ≤ 4; y free by step e + 1.
* **K3; not K1.** s = e + 2 is an E-step, so v is its leaf, step s is leafed; bare from s to L − 1 are s + 1 and perhaps s + 2. As s ≥ c₀ + 2, e = c₀ and σ ≤ 1. Y_e = [e + 1] + 1 − [s + 2] + (b) ≥ −1. **Cut at e − 1:** miss σ + 2 − [e] − Y_e ≤ 4; y free by step s + 1; s = c + 3. *Not K1:* if step e + 1 is leafed, K3 says that no step 2, …, e − 1 is bare. If step e + 1 is bare, K1 would need step e − 1 bare; then e is leafed by (Z), and the stretch e − 1 … e + 3 has the bare O-steps e − 1, e + 1, e + 3 and no bare E-step, against (S₂).
* **K4 with step e + 1 leafed; not K1.** So no step 2, …, e − 1 is bare, σ ≤ 1, and Y_e ≥ 0 by (F). *If e is leafed:* **cut at e − 1:** miss ≤ σ + 2 ≤ 3, g = −σ − 2 ≤ −2, z and u leafed. *If e is bare:* a = 0 as K1 fails. **Cut at e − 2:** g = −σ − 2, sur(x) ≤ 1, miss ≤ 4; z and u leafed; y has the bare step e, so it is not tight.

### 4.4 v on O, v the leaf of the E-step s = c₀ + 1

Steps s ± 1, s ± 3 are on O, s ± 2, s ± 4 on E; step s is leafed. **B, left cut after s − 2:** g = −σ₀ − 2, miss σ₀ + 2 + sur(1 … s − 2) ≤ 6. If it is usable, done. Others:

| cut after | miss |
|---|---|
| s − 4 | σ₀ + 6 − [s − 2] − [s − 3] + sur(1 … s − 2) |
| **A:** s − 3 | σ₀ + 4 − [s − 2] − [s − 1] − Y |
| **B′:** s + 1 | 4 − σ₀ − [s + 1] + Y |
| **A′:** s + 2 | 6 − σ₀ − [s + 1] − [s + 2] − X |

* **B has miss 6.** Then σ₀ = 1 and sur(1 … s − 2) = 3: a is a 0 on O, and two O-steps of 2 … s − 3 are bare. So x is free and K1 fails. *(y, v) is not tight:* it could only be shape III, with the O-step s + 1 bare; as s is leafed, the stretch 2 … s + 1 would have surplus ≥ 3, against (S₂). So y is not free: no step from s to L − 1 is bare. **B′:** miss 4 − σ₀ + Y ≤ 4; the right piece can have only b bare; step s + 1 is leafed; no K3′, as two bare O-steps lie before s − 2.

*From here on: miss ≤ 5.*

* **K1.** a = 1; bare: s − 2 (and s − 3). **Left cut after s − 4:** sur(1 … s − 2) = −1 + [s − 3], miss σ₀ + 4 ≤ 5; x all leafed; y free by step s − 2.
* **K2; not K1.** Step s − 1 is bare, no step s + 1, …, L − 1 is, b = 1, Y = 0. **B′:** miss 4 − σ₀; right piece all leafed, step s + 1 leafed. If K3′: the bare steps in 2 … s − 1 are s − 1 (and s − 2). **Then A:** miss ≤ σ₀ + 3 ≤ 4; z leafed; y free by step s − 1.
* **K3; not K1.** Bare in s + 1 … L − 1: s + 1 (and s + 2). Y = 1 − [s + 2] + (b) ≥ −1.
  - *Step s − 1 bare.* **A:** miss σ₀ + 3 − [s − 2] − Y ≤ 5; y free by step s − 1; s = c + 3. K1 would need step s − 3 bare; then s − 2 is leafed by (Z), and the stretch s − 3 … s + 1 has three bare O-steps and no bare E-step, against (S₂).
  - *Step s − 1 leafed.* So no step 2, …, s − 3 is bare. **A:** z = step s − 3 is leafed; y is free by step s + 1; miss σ₀ + 4 − [s − 2] − Y ≤ 5, unless σ₀ = 1, Y = −1 and s − 2 is leafed. In that case s + 2 is bare, and **A′:** X ≥ −1 (only a), miss 3 − X ≤ 4; step s + 3 is leafed; the left piece is free by step s + 1; s = c − 2.

### 4.5 v the spine node of the O-step s = c₀ + 1

Steps s ± 1, s ± 3 are on E, s ± 2, s ± 4 on O. V = [s].

| cut after | miss |
|---|---|
| **A:** s − 3 | σ₀ + 4 − [s − 1] − [s − 2] + X |
| **B:** s − 2 | σ₀ + 2 − [s − 1] − V − Y |
| **B′:** s + 1 | 4 − σ₀ − [s + 1] − V − X |
| **A′:** s + 2 | 6 − σ₀ − [s + 1] − [s + 2] + Y |

K3 can hit only B and means here: V = 1, s + 1 is bare and no other step after s and before b; s − 1 is leafed by (Z); so no step 2, …, s − 3 is bare. K3′: mirrored.

**(i) B and B′ both have miss ≤ 5, both killed.**
* *K3.* Y = −1 + (b) ≤ 0. **A′:** miss 5 − σ₀ + Y ≤ 5; s + 2, s + 3 leafed; s = c − 2. *K3′.* X = −1 + (a) ≤ 0. **A:** miss σ₀ + 3 + X ≤ 4; s − 3, s − 2 leafed.
* *K1 and K1′.* a = b = 1; bare are s − 2 (and s − 3), s + 2 (and s + 3), perhaps s − 1, s, s + 1, no others.
  - *s − 3 leafed:* **A:** X = 1 − [s − 1], miss ≤ σ₀ + 4; x all leafed; y free by step s + 2.
  - *s − 3 bare, s + 1 bare:* s − 1 and s + 3 are leafed by (Z), Y = 0. **A′:** miss 4 − σ₀; right piece all leafed; left piece free by step s − 2.
  - *s − 3 bare, s + 1 leafed:* s − 1 is leafed by (Z), Y = 1 − [s + 3] ≥ 0. **Left cut after s − 4:** steps s − 1, s − 2, s − 3 add 2, 2, 0, so g = −σ₀ − 4; x all leafed; sur(y) = −1 + 1 + V + Y ≥ 0, miss ≤ 5; y is free by step s − 2; s = c + 4.
* *Other pairs do not occur:* K2 says that no step s + 1, …, L − 1 is bare; K1′ and K2′ need one. Mirrored for K2′ and K1.

**(ii) B has miss ≥ 6.** So Y ≤ σ₀ − 4 − [s − 1] − V ≤ −3. **A′:** miss ≤ 6 − σ₀ + Y ≤ 2. No K1′ (it gives Y ≥ −2). If K2′: s + 2 is bare, no other step 2, …, s + 1 except perhaps s, and (a = 1 or V = 1); so V + X = V + (a) ≥ 0. **Then B′:** miss 4 − σ₀ − (V + X) ≤ 4; s + 1 leafed; no K1′ as Y ≤ −3; no K3′ as s − 1 is leafed.

**(iii) B′ has miss ≥ 6.** So X ≤ −2 − σ₀ − [s + 1] − V. **A:** miss ≤ σ₀ + 4 + X ≤ 2.
* *If K1:* a = 1; bare are s − 3 (and s − 4), perhaps s − 2, s − 1, no others before s. X = −1 + [s − 4] + [s − 2] − [s − 1] ≤ −2 − σ₀ forces s − 1 bare, s − 4 and s − 2 leafed, σ₀ = 0. **Then left cut after s − 5:** steps s − 1, …, s − 4 add 0, 2, 0, 2: g = −4, x all leafed, miss 4; u leafed; y free by step s − 3.
* *If K2:* s − 2 is bare, no step s − 1, …, L − 1 except perhaps s, and (b = 1 or V = 1); so V + Y = V + (b) ≥ 0. **Then B:** miss σ₀ + 2 − (V + Y) ≤ 3; s − 1 leafed; no K1 (it gives X ≥ 0); no K3 as s + 1 is leafed.

### 4.6 Sizes

|g| for the cuts used: at most 5 in 4.1, 8 in 4.2, 5 in 4.3 and 4.4, 6 in 4.5. In a piece (nodes on O) ≤ (nodes on E) + 3, by the surplus: it contains at most one end letter of w. (For w itself: + 4.) And (nodes on E) ≤ 2·(nodes on O) + 1: with k steps there are at most k nodes on E, and at least (k − 1)/2 on O, as only bare E-steps have no node on O. Let one piece p have at most 30 nodes, and let q be the other.

*v on E:* p has at most 20 nodes on E, q at most 28, so at most 31 on O: n ≤ 30 + 59 = 89. *v on O:* p has at most 16 nodes on O, q at most 22, so at most 45 on E: n ≤ 30 + 67 = 97.

So for n ≥ 98 both pieces have at least 31 nodes, and then at least 10 on each side. ∎

(With the sharper bound 5 the same count gives 83 and 94: both pieces have 31 nodes or more from 95 nodes on. The proof does not need this.)

## 5. The Claim and the theorem

**Claim.** For 31 ≤ n ≤ 97 by computer (§6). For n ≥ 98, induction on n: Lemma 2 gives a cut into two pieces of the class with 31 or more, but fewer than n, nodes; J holds for them, and Lemma 1 gives J(w, v). ∎

**Theorem U₂.** n ≥ 31: the Claim and §2. 16 ≤ n ≤ 30: by computer (§6). The exception: §1. ∎

**Corollary 1.** Place 0 of one side is the number 0; place 0 of the other is n − 1, and then replace every number i by n − 1 − i. Place 0 is even, so it is open to the exception too. ∎
**Corollary 2.** Put the chosen node of the first tree at depth 0 and that of the second on place 0, and use the joining rule. If a chosen node is the exception, both extreme places of its side are even (§1). ∎

## 6. The computed part: 16 to 97 nodes

Everything here is finite. Words are taken up to mirroring. "Open" = an allowed demand that no join and no search has met.

| nodes | what is shown | Writer ([`src/catpos/`](../../src/catpos/)) | Referee A ([`surplus2_A/`](../../tools/meet/referee/surplus2_A/)) | result, both |
|---|---|---|---|---|
| 16 to 30 | every node on every place | [`small2.sh`](../../src/catpos/small2.sh): search only ([log](../../src/catpos/tables/small2.txt)) | `tab.cpp`: all labellings to 18 nodes, then joins and search ([log](../../tools/meet/referee/surplus2_A/out/tab.txt)) | only the parity exception is missing |
| 31 to 33 | every demand, all words | `unify.cpp`: joins and search; two pairs at 33 by a longer search ([log](../../src/catpos/tables/wide2_unify.txt)) | `dir.cpp`: joins and search, three demands at 31 by `perm.cpp` ([log](../../tools/meet/referee/surplus2_A/out/dir_31_40.txt)) | 0 open |
| 34 to 40 | every demand | `cuts.cpp` (Lemma 1), the rest `mid.cpp` ([log](../../src/catpos/tables/wide2_mid.txt)) | `dir.cpp`, all words, without Lemma 1 | 0 open |
| 41 to 64 | every demand | `cuts.cpp`, from 44 on `fill.cpp` (Lemma 1), the rest `mid.cpp` ([log](../../src/catpos/tables/wide2_tail43.txt)) | `sweep.cpp` (Lemma 1), the rest `dir.cpp` ([log](../../tools/meet/referee/surplus2_A/out/rest_41_64.txt)) | 0 open |
| 65 | every demand | the same, with `window.cpp`; one word left, all its 32,860 demands by search | `win.cpp` and `sweep.cpp` (Lemma 1) ([log](../../tools/meet/referee/surplus2_A/out/sweep_65_97.txt)) | 0 open |
| 66 to 97 | a cut into two good pieces | `window.cpp`, `fill.cpp` to 72, `smallb.cpp` from 73 ([log](../../src/catpos/tables/wide2_tail.txt)) | `win.cpp` and `sweep.cpp` | 0 pairs without one |
| from 98 | | by hand (§4) | by hand, read line by line; `win.cpp` | |

A *good piece* has 31 nodes or more, or 18 to 30 nodes and no open demand for the node in question, and at least 7 nodes on each side. So an open demand of a small piece is never used. At 15 nodes one place is impossible (0101100110, spine node of step 8, place 3 of 0 … 6), so 16 is the right start.

**Which programs are truly separate.** I compared the sources (includes, and all stretches of 22 equal symbols).

* **Writer and referee A share no code at any size**, 16 to 97. They have in common only the text they were written from: the joining rule, the demands, the four tight shapes, U1 to U5.
* The writer's set is *not* separate from reader B's earlier programs: at 16 to 30 nodes it is my `places.cpp` with the class widened, `unify.cpp` and `mid.cpp` use the search of the same-side proof ([`check_sameside/search.h`](check_sameside/)), and from 50 nodes on `mid.cpp` searches first with my [`wide.h`](check_wide/wide.h). So the writer and reader B's old programs count as one set where a search is involved.
* So the pair that carries every size is (writer, referee A). No size has only one program.
* A mistake in the shared text could not make a wrong statement pass unseen: a missing tight shape would show as an allowed demand that nobody can meet.

**Seams.** 30 | 31: §2 carries the theorem from 31 on. 64 | 65 in referee A's set: from here on `win.cpp` gives the cut, for all sizes. 62 | 63 in the writer's set: from here on `window.cpp` does. 97 | 98: 4.6 needs n ≥ 98. **Masks:** neither set has a sum mask above 64 nodes except the one fault at 65 nodes that the writer found and corrected ([`MASK.md`](../../src/catpos/MASK.md)); referee A counts sums in arrays. The programs for 66 to 97 nodes handle words as strings or lists of letters, and no labellings.

**A third set, my earlier programs with the class widened** ([`widen.sh`](check_surplus2/widen.sh), [`run_all.sh`](check_surplus2/run_all.sh)). An extra, not needed for the two-program count, and stopped before it was complete. It shares no code with referee A; with the writer it shares the search named above.

* *14 to 31 nodes, every demand, by search only, no joins and no lemma:* at 31 nodes 0 open of 352,180,592 demands (49,020 words). This was still missing from both other sets. At 28, 29 and 30 nodes 110, 36 and 18 demands are left, all impossible (complete searches), the same numbers as for Theorem U ([counts](check_surplus2/out/base.txt)). No excluded demand was ever met. The list of unsettled demands is in the scratch store: `surplus2/reader_B_unsettled_demands_14_30.txt.gz`.
* *51 to 64 nodes:* 15,720,004 pairs of word and node have no cut by U1 to U5 into good pieces; of their demands 6,183,944 are not met through a cut, and 1,449,893 labellings found by search meet them: 0 open ([cuts](check_surplus2/out/sweep.txt), [demands](check_surplus2/out/dem.txt)).
* *85 to 97 nodes, with Lemma 2:* starting from the unsettled pieces of 18 to 30 nodes there is always another cut into good pieces, 0 pairs left ([log](check_surplus2/out/sweep_part.txt)). (By the count of 4.6 the smaller piece has at least 19 nodes and at least 8 on each side from 85 nodes on, so no smaller piece needs to be looked at.)
* *Not run in this set:* 32 to 50 and 65 to 84 nodes. There the pair (writer, referee A) stands alone.

## 7. My own check

[`follow.cpp`](check_surplus2/follow.cpp) is new and shares no code with the writer, referee A or my earlier programs. Words are strings, places and sums are kept in lists: no masks at all.

**The text of §4, literally** (`follow cuts`). For every node of a word the program goes through the case list and tests each statement on its way: the misses in the tables against the definition of the miss, every bound, every "this step is bare", every "no kill", |R_x − R_y| ≤ 8 and ≤ 6, both pieces ≥ 31 nodes from 98 on. The cut it ends with is tested against U1 to U5 by separate code written from the wording of Lemma 1.

| random words | nodes tested | failures |
|---|---|---|
| 1,000,000 words, 98 to 300 nodes, v near the balance point or an end ([log](check_surplus2/out/cuts_near.txt)) | 21,573,721 | **0** |
| 400,000 words, 65 to 97 nodes, the same ([log](check_surplus2/out/cuts_65_97.txt)) | 8,628,798 | **0** |

§4 has 68 places where a cut is named; **all 68 occur** in both runs. Largest |R_x − R_y|: 8 for v on E, 6 for v on O. *Control:* with surplus 3 allowed the program stops at false statements ([log](check_surplus2/out/control_sur3.txt)), as it should.

**The whole proof, built** (`follow build`). Random allowed demands (node, place, both wishes). From 98 nodes on the cut is the one of §4, then Lemma 1 is followed step by step (choice of the parity, turning inside out, case 3) down to small pieces that are searched. The joined labelling is tested from the definition: every place once, every sum once, v on t, both wishes.

| nodes | demands | built and right |
|---|---|---|
| 98 to 300, v near the balance point ([log](check_surplus2/out/build_near.txt)) | 19,999 | **19,999** |
| 98 to 300, v anywhere ([log](check_surplus2/out/build_any.txt)) | 15,996 | **15,996** |
| 31 to 97 (any cut by U1 to U5) ([log](check_surplus2/out/build_31_97.txt)) | 32,000 | **32,000** |

4,000 labellings of 98 to 300 nodes were read by a second program ([`test_labels.py`](check_surplus2/test_labels.py)) that knows only what a graceful labelling is: all right; the same labellings with two places exchanged were all rejected ([log](check_surplus2/out/test_labels.txt)).

These runs are tests. No case of §4 rests on them.

**A cold reading.** A helper session read §§0 to 5 without opening the sources or programs and re-derived every line. It found no gap and seven points of wording, all applied. Its own script found a cut within the stated limits for all of 113,949 random pairs of word and node (about 65 to 110 nodes), the largest difference needed being 5.

**Not checked.** I did not rerun the writer's or referee A's programs; their numbers are taken from their logs, which I read. Case 3 of Lemma 1 (turning the demand a second time) came up only 10 times in the builds. No new search in the literature.

## 8. What differs from the writer's text

* Nothing had to be repaired: every case of `SURPLUS2.md` §2 holds. All cases there marked "as in [B]" are written out here.
* **4.0:** "usable" now covers miss 6 as well, and what never kills is listed once. So in 4.1 and 4.3 the exclusion of K3 and K4 after a cut with x free and u leafed takes one line, where the writer argued from the place of a bare step.
* **4.3, 4.4, miss 6:** ordered as "free and not tight, or else"; the conclusion is the same.
* **4.5 (ii), (iii):** the writer's cases V = 0 and V = 1 are one case (V + X ≥ 0, V + Y ≥ 0).
* **4.6:** 4.4 needs only |g| ≤ 5. The sizes 89 and 97 are unchanged.
* Referee A's sharper bound 5 is stated in §4 with both programs that give it, and is not used.

## 9. Lead: words outside the class

Referee A searched all words without 0 0 0 that are *outside* U₂ and met every allowed demand at 26, 28, 30 and 31 nodes; at 24 nodes 8 demands in 4 words stayed open. **These 8 are impossible.** Two separate complete searches say so ([`base.cpp`](check_wide/base.cpp) and `follow one`, [log](check_surplus2/out/lead24_second.txt)). The words, each with v = the spine node of step 15 (of 17), on place 4 with both end spine nodes on even places not among the last 5, and the same turned inside out (place 6):

    00100101001010101   00101001010010101   00101010010100101   00101010100101001

This is no surprise: inside the class, too, demands are unsettled at sizes up to 30. I ran the sizes the referee left out: 25, 26 and 27 nodes (243, 443 and 731 words, 7,245,020 allowed demands), 0 open ([log](check_surplus2/out/lead.txt)). So, together with referee A's runs, an **Observation**: from 25 to 28 and at 30 and 31 nodes every allowed demand of every word without 0 0 0 outside the class is met. (29 nodes: my run was stopped by its time limit and says nothing.) It supports referee A's reading that the bound on the surplus belongs to the proof and not to the truth. For a base of a theorem without condition 2, 24 nodes is no obstacle: such pieces of 24 nodes would go on the list of pairs not to be used.

## 10. Credits, and what is not claimed

As for Theorem U ([`wide_24dec.md`](wide_24dec.md) §7): α-labellings and the zigzag, Rosa 1967; joining rule, Kotzig 1973, Lemma 5; the parity count, Brinkmann et al. 2012, Theorem 1.1, in another form; "universal α-graceful" for trees as in Corollary 1, Makadia, Karavadiya and Kaneria 2019. Statement, class U₂, the new branches of the cut lemma and the first set of programs: the first writer. The second set, the sharper bound 5 and the finite check for all sizes: referee A.

No claim of novelty is made. Nothing here covers three bare spine nodes in a row, a surplus of 3, or two leaves at an inner spine node. The Graceful Tree Conjecture stays open.

## 11. Commands

```sh
cd notes/proofs/check_surplus2; mkdir -p bin big out
g++ -O2 -std=c++17 -fopenmp -o bin/follow follow.cpp
NEAR=1 bin/follow cuts 1000000 11 98 300 v; NEAR=1 bin/follow cuts 400000 12 65 97 v    # section 4, about one minute
NEAR=1 bin/follow build 5000 21 98 300; bin/follow build 4000 22 98 300; bin/follow build 8000 23 31 97
DUMP=1 NEAR=1 bin/follow build 1000 7 98 300 | python3 test_labels.py
SUR=3 NEAR=1 bin/follow cuts 5000 3 98 300                                               # control, must fail
sh widen.sh && ./run_all.sh        # my earlier programs, class widened (section 6): 14 to 31 nodes in 75 minutes, then sweeps and demands; stopped after 51
python3 outside.py 25 > big/o25.txt; bin/base 25 300 3000 big/o25.txt                    # section 9
(cd ../../..; python3 src/figs/surplus2_words.py)                                         # the picture
```
