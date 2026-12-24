# Every place of every node: caterpillars whose bare spine nodes all lie on one side

**Theorem.** *Let T be a caterpillar with n ≥ 15 nodes and at most 3 edges at every node. Take the path of all nodes that are not leaves, and suppose that its nodes with exactly two neighbours, its two end nodes aside, all lie on the same side of T. Then for every node v and every place t of the side of v there is an α-labelling of T with v on place t, with one exception: if v is the only node of T with exactly two neighbours, v takes exactly the places 0, 2, 4, … of its side.*

**Corollary 1.** *Every node of such a tree can get the number 0 in a graceful labelling.*

**Corollary 2.** *Take two such trees and join any node of one to any node of the other by an edge. The new tree has an α-labelling.* In general it is not a caterpillar.

**Verdict: proof complete, my check passes.** Status: **Proved**, with a computer-checked base: 15 to 95 nodes by program, from 96 nodes on by hand (§§3 to 5). No case of the hand part rests on a program. For every size in the computed part there are two or more separate programs (table in §6). Not a claim that the result is new.

![where the tree is cut](../../figures/sameside_cuts.png)

This is reader B's file: the proof written again from the start, with its own programs ([`check_sameside/`](check_sameside/)). First written in [`src/catpos/THEOREM.md`](../../src/catpos/THEOREM.md); referee A: [`sameside_A.md`](../../tools/meet/referee/sameside_A.md). What differs from both is in §8.

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| word w | the spine as letters at steps 1, …, L: 1 = spine node with one leaf, 0 = bare spine node. n = L + number of 1s | 0 1 1: spine a – b – c, a leaf on b and one on c, 5 nodes |
| interior 0 | a letter 0 at a step 2, …, L − 1 | 1 0 1 has one |
| side | the two colour classes; every edge joins the two sides | in 0 1 1: {a, c, leaf of b} and {b, leaf of c} |
| place | position on the own side, counted from the outer end, from 0 | — |
| depth | size of the side − 1 − place | the highest place has depth 0 |
| α-labelling | places on both sides, no two alike on one side, such that the *sums* (place + place, one per edge) are 0, 1, …, n − 2, once each | path a – b – c: b on 0, a on 0, c on 1: sums 0, 1 |
| inside out | every place replaced by the depth | — |
| class S | words without two neighbouring 0s in which all interior 0s stand at steps of the same parity | 0 1 1 0 1 0 1 is in S; 1 0 1 1 0 1 is not |
| E, O | the two sides: E holds the spine nodes at the steps of one parity ("E-steps"), O those at the others ("O-steps"). All interior 0s stand at E-steps. The leaf of a spine node on E is on O, and the other way round | — |
| two-node | a node with exactly two neighbours: the interior 0s, and the first and last spine node if their letter is 1 | — |
| x, y, z, u | w = x\|y, cut after step c. z = last spine node of x (step c), u = first spine node of y (step c + 1). P = side of z, Q = side of u | — |
| R; R_x, P_x, Q_y … | R = side of v. R_x = number of nodes of x on that side of T, and so on | — |
| usable cut | a cut that meets U1 to U5 of §3 | — |

The usual form of an α-labelling: one side gets the numbers 0, 1, … by place, the other n − 1, n − 2, … by place. An edge with sum s has length n − 1 − s, and all arcs pass above the gap between the two sides.

**Every tree of the theorem has a word in S.** Spell the path of all non-leaves: an end node with one leaf gives 1, one with two leaves gives 0 1 (one leaf becomes the end of the spine); an inner node gives 1 or 0. The interior 0s are the inner nodes with two neighbours. They are on one side, so at steps of one parity and never neighbours.

**A stretch of at least two letters of a word in S is in S.** So all pieces below are in S.

## 1. Three facts

**Inside out** (Classical). *An α-labelling turned inside out is an α-labelling*: with a and b nodes on the sides, a sum s becomes (a − 1) + (b − 1) − s = n − 2 − s.

**Joining rule** (Classical: Kotzig 1973, Lemma 5, p. 273). *Let x and y have α-labellings, z a node of x and u a node of y, and join z and u by an edge. Put x outside and y inside: places in x stay, a place in y grows by the number of nodes of x on the same side of the new tree. If the place of u in y equals the depth of z in x, this is an α-labelling.*

*Proof.* The places fill both sides. The sums in x are 0, …, |x| − 2; the sums in y grow by |x| and become |x|, …, n − 2. With d the common number, z is on P_x − 1 − d and u on Q_x + d, with sum P_x + Q_x − 1 = |x| − 1, the missing one. ∎

**Counting mod 2** (the [balance rule](../../GLOSSARY.md#balance-rule), README §41, taken mod 2). A *filling* puts the nodes of a tree with degrees 1, 2, 3 on the places of their sides, one each; sums may repeat. Let D = (sum of all edge sums) − (0 + 1 + … + (n − 2)), mod 2. Then

> D = (number of two-nodes on odd places) + (a − 1)(b − 1), mod 2, where a, b are the sizes of the sides.

*Proof.* The sum of all edge sums counts each place as often as its node has neighbours; mod 2 the two-nodes drop out. So it is a(a − 1)/2 + b(b − 1)/2 minus the places of the two-nodes. Subtract (a + b − 1)(a + b − 2)/2: the terms without two-nodes give a² + b² + ab − 2a − 2b + 1 up to even numbers (add instead of subtract), which is (a − 1)(b − 1) mod 2. ∎

Consequences. (a) An α-labelling has D = 0. (b) D depends only on the sizes of the sides and on the parities of the places of the two-nodes. (c) Turning inside out does not change D (all sums s become n − 2 − s). (d) In the situation of the joining rule, for any two fillings with place of u = depth of z: D(w) = D(x) + D(y), because the new edge gets exactly the sum |x| − 1.

**Zigzag** (Classical, Rosa 1967). *A caterpillar has an α-labelling with a given end of a longest path on place 0*: walk along the path and give each node, then its leaves, the next free place of their side; each new edge raises the sum by 1.

**The exception.** If v is the only two-node, the number of nodes with 1 or 3 neighbours is even, so n is odd, one side has odd size, (a − 1)(b − 1) is even, and v is on an even place in every α-labelling. Turned inside out it is again on an even place, so its side has odd size: the first and the last place are both even.

## 2. The statement that is carried along

**Demands.** A demand for (w, v) consists of a place t for v and, at each end of the word except where v is the end spine node or its leaf, two wishes about the end spine node: (i) "not on the first 5 places" or "not on the last 5 places" of its side; (ii) the parity of its place. Both wishes are always made at such an end, also if its letter is 0; its parity then does not enter D.

**Forced places.** Suppose v is a leaf on place 0 with neighbour q. The sum 0 forces q onto place 0. The sum 1 needs place 1 on one side joined to place 0 on the other; v has no neighbour but q, so *a neighbour of q is on place 1*. We use this in three shapes, or their mirror images. (w, v) is then called **tight**:

* **C:** w = a 1 0 1 … 1 b and v is the leaf at step 2. Place 1 is taken by the node at step 1 or by the bare node. If its wishes keep step 1 off place 1 ("not on the first 5", or even parity), the bare node is on place 1.
* **D:** w = 1 1 … 1 b and v is the leaf at step 1. Step 1 is a two-node, on place 0.
* **E:** w = 1 0 1 … 1 b and v is the leaf at step 1. Step 1 is on place 0 and the bare node on place 1.

Here a and b may be 0 or 1. For v on the last place turn everything inside out, wishes included. We call place 0 and the last place the *extreme* places.

**Allowed.** Given a demand, the parity of the place of a two-node is *known* if the node is v, or an end spine node with a wish, or forced as above. Otherwise it is *unknown*. The demand is **excluded** if all these parities are known and give D = 1, otherwise **allowed**. An excluded demand cannot be met. Turning a demand inside out keeps "allowed", by (c).

> **Jp(w, v):** every allowed demand for (w, v) is met by an α-labelling of w.
>
> **Claim.** *Jp(w, v) holds for every w in S with n ≥ 31 nodes and every node v.*

**The Claim gives the theorem for n ≥ 31.** Let (v, t) be given, not the exception. We need one allowed demand with v on t.

* *(w, v) not tight, or t not extreme.* Suppose there is a two-node other than v. If it is an interior 0 its parity is unknown. If it is an end spine node without a wish (v is its leaf), unknown too. If it has a wish, choose the parity that gives D = 0. If v is the only two-node, t is even, and D = 0 (§1). If there is no two-node, D has the same value in all fillings, and it is 0 by the zigzag.
* *(w, v) tight and t extreme*, say t = 0 with v near the left end. Shape C: ask step 1 to be on an odd place and "not on the last 5"; then the bare node is unknown. Shapes D and E: if b = 1, choose its parity. If b = 0, all two-nodes are forced; v is an end of a longest path, so the zigzag puts v on place 0, the same places are forced in it, and D = 0. ∎

## 3. One cut

**Lemma 1.** *Let w = x|y be cut after step c ≥ 2, and let v belong to a step s ≥ c + 2. Suppose each piece has at least 7 nodes on each side, Jp(y, v) and Jp(x, z) hold, and:*

* **U1** R_x ≤ R_y.
* **U2** Q_y − P_x ≤ 5.
* **U3** *If z is bare: x has an interior 0, or the first letter is 0.*
* **U4** *If u is bare: y has an interior 0 other than v; or the last letter is 0 and v is not an interior 0.*
* **U5** *If (y, v) is tight: u has a leaf; and x has an interior 0, or v is near the right end of y and R_y ≥ R_x + 2.*

*Then Jp(w, v) holds. The mirror image (v in x) holds too.*

*Proof.* Take an allowed demand. If t < R_x, turn it inside out: t becomes R_x + R_y − 1 − t ≥ R_y ≥ R_x. So let t ≥ R_x.

**What is asked of y.** v on t′ = t − R_x. The node u: "not on the last 5 places", and a parity π to be chosen. The last spine node, if it has wishes in w: the same first wish, and the parity that belongs to the one in w (places in y are smaller by a fixed number).

**What is asked of x.** y returns u on some place d ≤ Q_y − 6 ≤ P_x − 1 of parity π. Ask x for z at depth d, and for the first spine node what w asks of it.

**Joining** gives an α-labelling of w with v on t. The first spine node keeps its place; "not on the last 5" holds even without asking, since y has at least 7 more nodes on that side. For the last spine node the same with "not on the first 5". So all wishes are met. *It remains to choose π so that both demands are allowed.*

**y alone.** *At least one π is allowed in y, and if u is bare, both are.* If u is bare, (y, v) is not tight by U5, and by U4 y either has an interior 0 other than v, which is unknown, or is 0 1 … 1 0 without two-nodes, where D = 0 by the zigzag. If u has a leaf, u is a two-node of y. Either some parity is unknown for some π, and that π is allowed; or all are known for both. Then the known parities other than that of u are the same for both, and exactly one π gives D = 0.

**x alone.** (x, z) is not tight, as z is a spine node.

* *x has an interior 0:* it is unknown, so every demand is allowed. Take a π allowed in y. Done.
* *x has no interior 0 and z is bare:* by U3 the first letter is 0, so x has no two-node, D = 0, every demand is allowed. Done.
* *x has no interior 0 and z has a leaf:* z is a two-node of x, and all parities in x are known: z from π, and the first spine node, if its letter is 1, from its wish. So exactly one value π₀ is allowed in x. We show that π₀ is allowed in y or that t can be exchanged.
  1. *u is bare, or y has an unknown parity for every π.* Then π₀ is allowed in y.
  2. *Otherwise, no place is forced for either π.* Then all parities in y are known for every π. The two-nodes of w are the first spine node (if 1) and those of y other than u; so all parities in w are known too, and D(w) = 0 as the demand is allowed. Take the π allowed in y: D(y) = 0. Take any fillings of x and y with the parities asked, u on a place d and z at depth d. By (d) D(x) = D(w) − D(y) = 0. So this π is allowed in x, that is, π = π₀. (No labelling of x is assumed, only fillings.)
  3. *Otherwise, a place is forced for some π.* Then (y, v) is tight and t′ is extreme in y. By U5, u has a leaf, v is near the right end, and R_y ≥ R_x + 2. If t′ is the last place of y, t is the last place of w. All letters of x but perhaps the first are 1, so (w, v) is tight in the same shape at the same end, with the same wishes there, and the same places are forced. The forcing is at the right end, so it does not depend on π, and all parities in y are known for both π. Hence all parities in w are known, and the argument of 2 applies word for word. If t′ = 0, then t = R_x; turn the demand of w inside out. Now v is asked on R_y − 1 ≥ R_x, that is on t″ = R_y − 1 − R_x of y, with 1 ≤ t″ ≤ R_y − 2, not extreme. Nothing is forced, and the bare node (shape C) or the end node that carries v (shapes D, E; it has no wish) is unknown for every π: case 1. ∎

## 4. A cut always exists

**Lemma 2.** *Let w be in S with n ≥ 96 nodes. For every node v there is a usable cut, or a usable cut of the mirror image, into two pieces with at least 31 nodes each.*

**Naming.** If w has an interior 0, E is its side. If not, we are free: let E = R, unless both end letters are 0 on the other side; then let E be that other side. Let ε₁ = 1 if the first letter is a 0 on O, otherwise 0; ε₂ the same for the last letter. Then

* (N1) if ε₁ = ε₂ = 1, there is a 0 on E;
* (N2) if R = O and there is no interior 0, both end letters are 0.

**Counting.** Each letter puts exactly one node on E, except an end letter counted by ε. Each letter puts one node on O, except a 0 on E. So E_x = c − ε₁, E_y = L − c − ε₂; O_x = c − (0s on E in x), O_y = L − c − (0s on E in y).

**Four kinds of cuts.** Let e be an E-step and s the step of v.

| Cut | Between | Needs | v is in |
|---|---|---|---|
| left cut at e | e \| e + 1 | e ≤ s − 2 | the right part |
| right cut at e | e − 1 \| e | e ≥ s + 2 | the left part |
| weak left cut at e | e − 1 \| e | e ≤ s − 1 | the right part |
| weak right cut at e | e \| e + 1 | e ≥ s + 1 | the left part |

Right cuts are the mirror images of left cuts, and we state conditions for left ones. *In a left cut z is on E and u on O. So u has a leaf, and U4 holds.* *In a weak left cut z is on O, so it has a leaf, and U3 holds; u = letter e.*
Every cut considered below, usable or not, leaves at least 31 nodes, so at least 16 letters, on both sides (§4c); in particular the steps named are not end letters. (§4c uses only the bounds on δ, λ, ρ and the counting, not this remark.) Among O-steps only end letters can be 0.

When does **U3** fail in a left cut at e? Exactly if letter e is 0, no interior 0 stands before it, and the first letter is 1. Then ε₁ = 0, there is no 0 on E before e, and letter e − 2 is 1. We say: *e is the first 0*. Mirrored: *e is the last 0*.

**U5** matters only if (y, v) is tight. If x has an interior 0, U5 asks only that u has a leaf. Since v is not near both ends, tight means near the right end, except shape C at the left end of y: there u is step 1 of y, v the leaf at the next step, and the bare node after it is on E, so u is on E and v is on E. This occurs only for R = E and a weak left cut at e = s − 1.

### 4a. v on side E

Let M = L + 1 + ε₁ − ε₂ and δ(e) = 2e − M. Mirroring changes δ into −δ. From the counting, with k = number of 0s on E *after* step e and k′ = number *before* step e:

* left cut at e: U1 ⇔ δ(e) ≤ −1; U2 ⇔ −δ(e) ≤ 6 − ε₂ + k; and R_y − R_x = −δ(e) − 1.
* right cut at e: U1 ⇔ δ(e) ≥ 1; U2 ⇔ δ(e) ≤ 6 − ε₁ + k′.
* weak left cut at e (c = e − 1): U1 ⇔ δ(e) ≤ 1; U2 ⇔ δ(e) ≥ −4 − ε₁ + k′.

(For the first: E_x ≤ E_y is 2e ≤ L + ε₁ − ε₂, and O_y − E_x ≤ 5 is L − e − k − e + ε₁ ≤ 5. For the last: E_y − O_x ≤ 5 is L − c − ε₂ − c + k′ ≤ 5 with c = e − 1.)

Write δ_s = 2s − M. Mirroring if necessary, δ_s ≥ 0. Let e₀ be the largest E-step with δ(e₀) < 0. As E-steps are 2 apart, δ(e₀) = −m with m ∈ {1, 2, 3, 4}. If s is an E-step, e₀ ≤ s − 2. If s is an O-step, e₀ ≤ s − 3, except when δ_s ∈ {0, 1}; then e₀ = s − 1.

**Case 1: e₀ ≤ s − 2.** Left cut at e₀: U1 and U2 hold (m ≤ 4). If it is usable, done. If not, U3 or U5 fails, and both imply that x has no interior 0; so letter e₀ − 2 is 1. Now try the left cut at e₀ − 2. U1 and U3 hold. R_y − R_x = m + 3 ≥ 4, so U5 holds. U2 asks m + 4 ≤ 6 − ε₂ + (0s on E after e₀ − 2).
* *(1a) U5 failed at e₀.* Then m − 1 < 2, so m ≤ 2, and (y, v) is tight at the right end with v on E. In shapes D and E the last letter is 1. In shape C the bare node is on E and so is the last step. So ε₂ = 0, and U2 holds: m + 4 ≤ 6.
* *(1b) U3 failed at e₀.* So e₀ is the first 0 and ε₁ = 0. Let k be the number of 0s on E after e₀. U2 asks m ≤ 3 − ε₂ + k. It holds unless **m = 3, ε₂ = 1, k = 0** or **m = 4, k ≤ ε₂**. In these two remaining cases:
  - *s ≥ e₀ + 3.* Weak left cut at e₀ + 2: δ = 4 − m ∈ {1, 0}, k′ = 1, so U1 (δ ≤ 1) and U2 (δ ≥ −3) hold. x has the interior 0 at e₀. If letter e₀ + 2 is 1, U4 and U5 hold. If it is 0, then k = 1, so m = 4 and ε₂ = 1: y = 0 1 … 1 0 with its last letter on O. v is not an interior 0, so U4 holds; y is in none of the shapes C, D, E (y has no interior 0, and shape D at either end needs a letter 1 there), so U5 is void.
  - *s = e₀ + 2.* Right cut at e₀ + 4: δ = 8 − m ∈ {5, 4} ≤ 6 − ε₁, so U1, U2 hold. If m = 3, letter e₀ + 4 is 1 as k = 0. If m = 4 and ε₂ = 0, the same. If m = 4 and ε₂ = 1, the last letter is 0. So (mirrored) U3 holds. s is an E-step and v is on E, so v is a spine node and nothing is tight: U5 is void.

**Case 2: s is an O-step, δ_s ∈ {0, 1}, e₀ = s − 1.** v is on E, so v is the leaf at step s. δ(s − 3) = δ_s − 6 and δ(s + 3) = δ_s + 6.

*We may assume that the left cut at s − 3 satisfies U2.* For δ_s = 1 it does: 5 ≤ 6 − ε₂ + k. For δ_s = 0 it fails only if ε₂ = 1 and there is no 0 on E after s − 3. The mirrored statement fails only if ε₁ = 1 and there is no 0 on E before s + 3. If both fail there is no 0 on E at all, against (N1). So one of the two holds; mirror if necessary (δ_s = 0 stays 0).

U1 holds. U5 is void: v is not near the right end, and it is at step c + 3. If U3 holds, done. Otherwise s − 3 is the first 0, and ε₁ = 0.
* *Letter s − 1 is 1.* Weak left cut at s − 1: δ = δ_s − 2 ∈ {−2, −1}, k′ = 1: U1, U2 hold (−2 ≥ −3). u has a leaf, x has the interior 0 at s − 3: U4, U5 hold.
* *Letter s − 1 is 0.* Right cut at s + 3: δ = δ_s + 6 ≤ 7 and k′ ≥ 2: U1, U2 hold. The part with v has the interior 0s s − 3 and s − 1, so it is not tight. If U3 holds, done. Otherwise s + 3 is the last 0, and ε₂ = 0.
  - *Letter s + 1 is 1.* Weak right cut at s + 1. Mirrored, δ becomes −(δ_s + 2) ∈ {−2, −3} and k′ = 1: U1, U2 hold (−3 ≥ −4 − ε₂ + 1). Step s + 1 has a leaf, and the right part has the interior 0 at s + 3.
  - *Letter s + 1 is 0.* Left cut at s − 5: −δ = 10 − δ_s ≤ 10, and k ≥ 4 (the 0s at s − 3, s − 1, s + 1, s + 3), ε₂ = 0: U2 holds, 10 ≤ 6 + 4. Letter s − 5 is 1. y has more than one interior 0, so it is not tight.

### 4b. v on side O

For an E-step e let λ(e) = O_y − O_x for the cut e | e + 1, and ρ(e) = O_x − O_y for the cut e − 1 | e. With [e] = 0 or 1 the letter at e, k = number of 0s on E at steps ≤ e, k″ = number at steps ≥ e:

* left cut at e: U1 ⇔ λ(e) ≥ 0; U2 ⇔ λ(e) ≤ 5 − ε₁ + k. (E_x = c − ε₁ = O_x + k − ε₁.)
* right cut at e: U1 ⇔ ρ(e) ≥ 0; U2 ⇔ ρ(e) ≤ 5 − ε₂ + k″.
* weak left cut at e: its value is O_y − O_x = −ρ(e). U1 ⇔ −ρ(e) ≥ 0; U2 ⇔ −ρ(e) ≤ 5 + ε₂ − k″. (E_y = L − c − ε₂ = O_y + k″ − ε₂.)
* λ(e) = λ(e + 2) + 2 + 2[e + 2]; ρ(e + 2) = ρ(e) + 2 + 2[e]; **λ(e) + ρ(e + 2) = 2**; −ρ(e) = λ(e) + 2[e].

Which tight pairs have v on O? In shapes C and E v is on the side of the bare node, so on E. *Only shape D remains.* If moreover, in a left cut (where u has a leaf), x has no interior 0 and (y, v) is tight, then by (N2) w has an interior 0 (its last letter is 1), and it can only be z.

Let a be the largest E-step with λ(a) ≥ 0, and p = λ(a). From λ(a + 2) < 0 we get p ≤ 3. If p ≤ 2 put b = a + 2; then ρ(b) = 2 − p. If p = 3 put b = a + 4; then ρ(a + 2) = −1 and [a + 2] = 1 (else λ(a + 2) = 1), so ρ(b) = 3. In all cases 0 ≤ ρ(b) ≤ 3. Below we use of a only that λ(a) = p lies between 0 and 3, not that a is the largest such step. So everything said for a and λ(a) may be said, mirrored, for b and ρ(b).

**Case 1: s ≥ a + 2.** Left cut at a: U1 and U2 hold (p ≤ 3 ≤ 5 − ε₁). If it is not usable, U3 or U5 fails, and in both cases a is a 0 with no interior 0 before it (for U5 by the remark above). Left cut at a − 2: letter 1, λ = p + 2.
* *U3 failed:* ε₁ = 0 and p + 2 ≤ 5: U2 holds.
* *U5 failed:* p ≤ 1, so p + 2 ≤ 3: U2 holds.

U3 holds as letter a − 2 is 1. U5 holds: y now has the interior 0 at a, so it is not of shape D.

**Case 2: s ≤ b − 2.** The mirror image of case 1, with b and ρ(b) for a and p.

**Case 3: neither.** Then b − 1 ≤ s ≤ a + 1. So p = 3 is impossible, b = a + 2, p ≤ 2 and s = a + 1, an O-step. v is on O, so v is the spine node at s. *So nothing is tight and U5 is void in this case; and v is not an interior 0.* Mirroring exchanges a and b and turns p into 2 − p, so we may assume **p ≤ 1**.

Left cut at a − 2: λ = p + 2 + 2[a]. U1 holds.
* *(3a) U2 holds.* If U3 holds, done. Otherwise a − 2 is the first 0, and ε₁ = 0.
  - *[a] = 0.* Left cut at a − 4: λ = (p + 2) + 2 ≤ 5, letter 1. Usable.
  - *[a] = 1.* Weak left cut at a (v is at step c + 2): its value is p + 2 ≥ 0. u has a leaf. Let k″ be the number of 0s on E from step a on. U2 asks p + 2 ≤ 5 + ε₂ − k″. If k″ ≤ 3 − p + ε₂, done. If k″ ≥ 4 − p + ε₂: right cut at a + 4, with ρ = (2 − p) + 2 + 2[a + 2]. If [a + 2] = 0, ρ ≤ 4 and U2 holds. If [a + 2] = 1, all k″ of the 0s are at steps ≥ a + 4, and 6 − p ≤ 5 − ε₂ + 4 − p + ε₂: U2 holds. In both cases at least k″ − 1 ≥ 2 of the 0s are at steps ≥ a + 4, so besides letter a + 4 there is another one further right: U3 holds.
* *(3b) U2 fails.* p + 2 + 2[a] > 5 − ε₁ + k forces p = 1, [a] = 1, ε₁ = 1 and no 0 on E at steps ≤ a − 2; so none at steps ≤ a. Right cut at a + 4: ρ = 1 + 2 + 2[a + 2]. U2 fails only if [a + 2] = 1, ε₂ = 1 and there is no 0 at steps ≥ a + 4. Then there is no 0 on E at all, against (N1). So U2 holds. If U3 holds, done. Otherwise a + 4 is the last 0, and ε₂ = 0.
  - *[a + 2] = 0.* Right cut at a + 6: ρ = 3 + 2 = 5, letter 1. Usable.
  - *[a + 2] = 1.* Weak right cut at a + 2: its value is λ(a + 2) turned around, −λ(a + 2) = −(1 − 2 − 2) = 3. Mirrored U2 asks 3 ≤ 5 + ε₁ − (0s on E at steps ≤ a + 2) = 6. Step a + 2 has a leaf. Usable.

### 4c. Sizes

An E-step 0 has no 0 next to it, so in a piece with c letters at most (c + 1)/2 letters are 0 on E.

*v on E.* All cuts, mirrored ones read from their own end, have 2c ≥ M − 10 ≥ L − 10. The part x without v has c letters and |x| ≥ 2c − c/2 − 1 nodes if its first letter is on O, and |x| ≥ 2c − (c + 1)/2 otherwise; so c ≤ (2/3)(|x| + 1). Then n ≤ |x| + 2(L − c) ≤ |x| + 2c + 20 ≤ (7/3)|x| + 21⅓. With |x| ≤ 30 this gives n ≤ 91. By U1 the part y has c ≤ (L − c) + 1, so |x| ≤ 2(L − c) + 2 ≤ (4/3)(|y| + 1) + 2, and |y| ≤ 30 would give n ≤ 73.

*v on O.* All cuts have |O_x − O_y| ≤ 6. In any piece the number of nodes on E is at most the number of letters, and this is at most 2·O + 1; so a piece has at most 3·O + 1 nodes. Also O ≤ E + 1, so O ≤ (|piece| + 1)/2. Hence n ≤ |x| + 3(O_x + 6) + 1 ≤ (5/2)|x| + 20½, and the same for y. A piece with at most 30 nodes gives n ≤ 95.

So for n ≥ 96 both pieces have at least 31 nodes. A piece with at least 20 nodes has at least 7 on each side: 3·O + 1 ≥ 20, and E ≥ O − 1 together with E + O ≥ 20 gives E ≥ 10. ∎

## 5. The Claim

*Proof.* For 31 ≤ n ≤ 95 by computer (§6). For n ≥ 96, induction on n: Lemma 2 gives a usable cut into pieces with 31 or more, but fewer than n, nodes. They are in S, so Jp holds for them, and Lemma 1 (or its mirror image) gives Jp(w, v). ∎

**Theorem.** n ≥ 31: Claim and §2. 15 ≤ n ≤ 30: by computer (§6). The exception: §1. ∎

**Corollary 1.** Place 0 of one side is the number 0. Place 0 of the other is n − 1; replace every number i by n − 1 − i. Place 0 is even, so it is open to the exception too. ∎

**Corollary 2.** Put the chosen node of the first tree at depth 0 and the chosen node of the second on place 0, and use the joining rule. If a chosen node is the exception, its side has odd size (§1), so both extreme places are even and open to it. ∎

## 6. The computed part: 15 to 95 nodes

I knew the first write-up and A's report, but opened no program and no labelling of the first writer or of referee A. **None of my base labellings comes from joining or from anyone else.** They come from a plain search that always decides next the node, place or sum with the fewest options left ([`search.h`](check_sameside/search.h)); each is tested from the definition before it counts.

| Nodes | What is shown | My program | Result |
|---|---|---|---|
| 15 to 18 | every place of every node | [`check.cpp`](check_sameside/check.cpp) `lists`: complete lists of all α-labellings | nothing missing but the exception; no excluded demand is ever met |
| 15 to 30 | every place of every node | `check base`: search only | nothing missing but the exception |
| 31 to 61 | Jp for every word and node | `check base`: search only; from 40 nodes on, pairs with a usable cut into good pieces are skipped | **every allowed demand met, 0 open** |
| 59 to 95 | a usable cut into good pieces for every word and node | [`sweep.cpp`](check_sameside/sweep.cpp) | **no pair without one** |

A *good piece* is a pair (word, node) for which Jp has been shown: all pairs with 31 nodes or more (induction), and those of 20 to 30 nodes for which the search met every allowed demand. At 28 and 30 nodes these are all pairs. From 90 nodes on both pieces have at least 31 nodes.

**The seams.** 30 | 31: the theorem directly to 30, the Claim from 31. 58 | 59: the search handles every pair without a usable cut to 58 nodes (8 pairs are left there); from 59 on there is no such pair. 95 | 96: the sweep goes to 95 (from 90 on it passes with pieces of 31 nodes or more alone), Lemma 2 starts at 96. No size is left to neither.

**Two separate programs for every size?** Yes:

| Nodes | First writer | Referee A | Reader B (here) |
|---|---|---|---|
| 15 to 26, places | labellings by `full.py` and a search, tested by `vcert.py` | `direct.cpp`, search only | complete lists (15 to 18) and search only |
| 27 to 30, places | the same | tested the writer's labellings with an own program | search only |
| 31 to 61, Jp | `base.cpp`, joining and search; `cover.cpp`, search only, finished to 33 nodes | `base.cpp`, joining and search, *started from the writer's labellings* | search only, nothing seeded, and usable cuts |
| 59 to 95, cuts | `sweep.cpp` | `sweep.cpp` | `sweep.cpp` |

For 31 to 58 nodes the two programs that do not depend on each other are the writer's and mine. They also use different means: his joins labellings, mine only searches. The writer's class is a little larger (it lets a word begin or end with 0 0), so its counts are larger than mine.

*Further checks.*
* At 28 and 31 nodes [`verify.py`](check_sameside/verify.py), which shares no code with the program, reads the labellings (70,493 and 126,818), tests each from the definition, writes out the allowed demands from the shapes C, D, E of §2, and finds all 1,458,300 and 3,203,440 of them met, and none of the excluded ones.
* Joining rule: every triple (first spine node, v, last spine node) that joining predicts at 4 to 17 nodes is in the complete lists (143,610 at 17 nodes).
* Lemma 2: [`lemma2.cpp`](check_sameside/lemma2.cpp) makes the choice exactly as the text of §4 and tests U1 to U5 from their wording. No failure for all words with 24 to 32 letters (33,601,604 pairs of word and node; every branch of the text occurs), nor for random words with 60 to 62 and 100 to 160 letters (28,062,861 pairs). The proof does not need this check.
* At 14 nodes the theorem **Fails**: 0 1 0 1 1 1 0 1 0, step 5, places 2 and 6, and 0 1 1 1 1 1 0 1, step 3, places 3 and 4 (complete lists; the same four as the writer and A).

## 7. What is not claimed

Nothing here covers interior bare spine nodes on both sides (but see §9), or two leaves on a spine node. The Graceful Tree Conjecture stays open. *Credit:* α-labellings, the zigzag: Rosa 1967. Joining rule: Kotzig 1973. The parity count: Brinkmann et al. 2012, Theorem 1.1, in another form. Statement, demands with a parity, and Lemma 1: the first writer. The repair in Lemma 1: referee A. Literature: [`THEOREM.md`](../../src/catpos/THEOREM.md).

## 8. What differs from the first write-up

* **Class.** Words with 0 0 at an end are dropped. No tree of the theorem needs them, and cutting never creates them. Shape D loses one half.
* **Lemma 1.** The same conditions U1 to U5. The case "x has no interior 0 and z has a leaf" uses A's count mod 2.
* **Lemma 2 is a new, shorter argument.** One number per cut (δ, or λ and ρ) measures how far the cut is from the middle, and the conditions become bounds on it that are symmetric under mirroring. All cases are above. I did not go through the case list of the first write-up; it is no longer needed.
* **Base** without joining.
* **A cold reading.** A helper session read §§1 to 5 by hand without opening anything else. It found a missing subcase in §4b (b was defined as the smallest step with ρ ≥ 0, which can be a itself) and a wrong value of δ in case 1b. Both are corrected above, and I checked both corrections. It found the rest right.

## 9. Lead: one bare spine node on the wrong side

Take words with exactly one interior 0 on the other side (and at least one on the first), no two neighbouring 0s at the ends of the word. **Observation:** *every node takes every place at 16 to 26 nodes* (all such words, 1,201 at 26 nodes up to mirroring; [`lead.cpp`](check_sameside/lead.cpp), search only). Referee A had 16 to 20. At 15 nodes one request stays open, the one A found.

*Does the proof extend?* Not done; it looks likely. Lemma 1 hardly uses the class: only "z and the letter before it are not both bare" and the list of tight shapes. In Lemma 2 the wrong 0 shifts δ, λ, ρ by at most 1, so 6 in place of 5 in U2 may do. Two things are missing:
* new forced places. With 0 0 or 0 0 0 inside the word the chain of forced places next to an end gets longer, and u can be bare in a left cut. The list of tight shapes and the cases for U4 must be redone.
* a base. With the demands as they are (5 places, the present list of forced places) 4,684 demands are open at 22 nodes and 2,302 at 24, so the number falls. There are about 6 times as many words as in the main class at 24 nodes, so the same base would take a good part of a day on 4 cores.

## 10. Commands

```sh
cd notes/proofs/check_sameside; mkdir -p bin; for p in check sweep lemma2; do g++ -O3 -march=native -std=c++17 -fopenmp -o bin/$p $p.cpp; done
bin/check lists 18                                          # 15 seconds
GOODOUT=bin/good.txt bin/check base 14 31                   # about 1 minute
GOOD=bin/good.txt bin/check base 32 58                      # about 75 minutes on 4 cores; the last pairs are at 58
for n in $(seq 57 95); do bin/sweep $n bin/good.txt; done   # about 6 minutes
bin/check base 31 31 bin/c31.txt; python3 verify.py bin/c31.txt 31
bin/lemma2 24 32; bin/lemma2 60 62 random 20000; bin/lemma2 100 160 random 1500
```

Outputs: [`out/`](check_sameside/out/). Expectations written beforehand: [`expected.md`](check_sameside/expected.md).
