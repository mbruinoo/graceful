# Every place of every node, for all caterpillars of one simple class

**Theorem.** *Let T be a [caterpillar](../../GLOSSARY.md#caterpillar) with n ≥ 15 nodes and at most 3 edges per node. Suppose all nodes with exactly two neighbours lie on the same side of T, not counting the two end nodes of the inner path (the path of all nodes that are not leaves). Then in
[α-labellings](../../GLOSSARY.md#alpha-labelling) of T every node v takes every place of its side, with one exception: if v is the only node of T with exactly two neighbours, v takes exactly the places 0, 2, 4, … of its side.*

![in the class and not in the class](../../figures/catpos_sameside.png)

"Same side" means: any two of them are at even distance. There is no other condition, and no bound on the size.

**Corollary 1.** *Every node of T can get the number 0 in a graceful labelling (T is 0-rotatable).* Place 0 is allowed for every v. This is a case of the conjecture of Luiz, Campos and Richter (Graphs Combin. 36, 2020, Conjecture 2) that every caterpillar of diameter at least 5 has this property.

**Corollary 2.** *Take two trees of this kind and join any node of one to any node of the other by an edge. The new tree has an α-labelling.* Both nodes can stand next to the gap: v's side has an odd number of places when v is the exception (§1). In general the new tree is not a caterpillar.

*Correction by the helm, 25 Dec 2026 (literature search, `notes/literature_inner_25dec.md`):* the paragraph below has a slip. Luiz, Campos and Richter's Thm 16 covers every caterpillar of the class with a perfect matching (for example one leaf at every spine node), not one tree per size; the tree with two leaves at each end has no perfect matching and is Chung and Hwang's only.

**Known before.** Luiz, Campos and Richter 2020 ([doi:10.1007/s00373-020-02226-0](https://doi.org/10.1007/s00373-020-02226-0); read in full on 17 Dec, [`notes/papers_read_4.md`](../../notes/papers_read_4.md), not reopened here), Conjecture 2: "All caterpillars with diameter at least five are 0-rotatable." They settle place 0 for diameter 5 and 6 (Thms 9, 12), for an even number of leaves at
every inner node (Thm 14, larger diameter), for perfect matchings (Thm 16) and for a star joined to a path (Thm 21). From 15 nodes on only Thm 16 meets the class above, in one tree at each even size: one leaf at every inner node, two at the ends of the inner path. That tree is also in Chung and Hwang 1981 (the same number of leaves everywhere).
Also known: place 0 for the ends of the longest paths and their neighbours (Rosa; Hrnčiar and Haviar 2001), and paths (Cattell 2007). Van Bussel 2004 conjectures which trees have a node that cannot get 0; the caterpillars among them have diameter 4 (our reading, in the same notes). Five searches on 23 Dec 2026 found no statement on *every* place, or on this class. A check against the 22 works in the author's library found it in none of them ([`notes/library_check_23dec.md`](../../notes/library_check_23dec.md)). Van Bussel asks in print for this kind of result (2004, p. 217). Cahit, *On zero-rotatable small graceful trees: Caterpillars* (2002): read 24 Dec by the helm (text layer; ledger row 237): diameter less than 5 only, no overlap. Nearest known result: Chung and Hwang, *Rotatable graceful graphs*, Ars Combin. 11 (1981) 239–250 (**Classical**; read in full, ledger row 241): if every inner spine node has the same number t ≥ 1 of leaves beyond the longest path, every node can get 0 in a graceful labelling. For t = 1 that is the tree just named, one per even size, so Corollary 1 for it is theirs, and their labellings are in fact α-labellings in every case tried (up to 60 spine nodes; [notes](../../notes/pdf_batch5_24dec.md)), which they do not remark; other places are not treated there. Makadia, Karavadiya and Kaneria 2019 (read by the helm; row 238) call a graph *universal α-graceful* if every node gets 0 or the largest number in some α-labelling; in that word, every tree of the theorem is universal α-graceful; they prove it for no class of caterpillars. Barrientos and Minion 2017 and 2018 (read by the helm; rows 239, 240): existence only, no overlap. **Not opened** (hosts blocked here): Barrientos and Minion 2019, 2020. No claim that the theorem is new.

**Against the older theorem** ([evenly leafed](../../GLOSSARY.md#evenly-leafed-caterpillar), Proved). Neither contains the other. In words (1 = spine node with a leaf, 0 = bare), both with 16 nodes:
* 1101010101 is only in the new class: the bare nodes are all on one side, so they pile up there (difference 4, the old class allows 2).
* 11001001001 is only in the old class: its bare nodes lie on both sides.

**From 21 nodes on no tree is in both classes.** In a common tree at most 2 bare nodes can be on one side apart from the two next to the ends, and the old class allows at most 3 leafed nodes in a row. That leaves at most 36 nodes, and [`overlap.py`](overlap.py) lists them all: the largest has 20 nodes.

**Status.** **Proved**, with a computer-checked base (24 Dec 2026): referee A found no gap that affects the result ([report](../../tools/meet/referee/sameside_A.md)); reader B wrote the clean proof and its own check passes ([`notes/proofs/sameside_24dec.md`](../../notes/proofs/sameside_24dec.md)), with an unseeded base program and a new, shorter case analysis for Lemma 2. Reader B's file is the proof of record; this page is the writer's account. Not a claim that the result is new.

## 1. Words and the balance rule

| Handle | Plain meaning |
|---|---|
| word w | the spine as letters 1 … L: 1 = spine node with one leaf, 0 = bare spine node. First and last letter may be 0 (then that node is a leaf of T) |
| side, place, depth | place = position on the own side, from the outer end, from 0; depth = size of side − 1 − place. α-labelling = the places fill both sides and the sums of the two places along the edges are 0, 1, …, n − 2 once each |
| E, O | E = the side of the interior bare spine nodes, O = the other side |
| class S | words whose interior 0s all stand at steps of one parity. A stretch of a word in S is in S |
| inside out | place ↔ depth for all nodes; again an α-labelling |
| x, y | w = x\\|y, cut after letter c. z = last node of x, u = first node of y |
| P, Q | P = side of z, Q = side of u. P_x, Q_y, R_x … = number of nodes of the piece on that side of T |

Every T of the theorem has a word in S: start and end the word with 1 where the end node of the inner path has one leaf, and with 0 1 where it has two.

**Balance rule mod 2.** Adding all edge sums, and using that inner nodes have 2 or 3 neighbours, gives: the sum of the places of the nodes with exactly two neighbours has a parity that depends only on the sizes of the two sides. If v is the only such node, n is odd, that parity is even, and v's side is odd (otherwise
turning inside out would change the parity of v's place). So v takes only even places, and places 0 and last are among them.

## 2. The statement for the induction

**Demand** for (w, v): a place t for v; and at each end of the word, unless v belongs to that end letter, for the end spine node: (i) "not on the first 5 places" or "not on the last 5 places" of its side, and (ii) the parity of its place.

**Forced places.** Let v be a leaf on place 0 (for the last place, turn inside out). Its neighbour must be on place 0, for the sum 0. We use this in three *tight* shapes (or their mirror images), where at most one interior 0 exists:
* **C:** w = a 1 0 1…1 b, v = the leaf at step 2. The sum 1 needs a neighbour of v's neighbour on place 1. If the demand keeps the first spine node away from place 1 (by its parity or by "not on the first 5"), the bare node is there.
* **D:** w = 0 0 1…1 b with v the first node, or w = 1 1…1 b with v the leaf at step 1. The neighbour has two neighbours itself and is on place 0.
* **E:** w = 1 0 1…1 b, v the leaf at step 1. The neighbour is on place 0, the bare node on place 1.

A demand is **excluded** if the parity of the places of *all* nodes with exactly two neighbours is known from it (v on t; end letters 1; forced places) and the balance rule fails. Otherwise it is **allowed**.

**Jp(w, v):** *every allowed demand is met by an α-labelling.* **Claim: Jp(w, v) holds for every w in S with n ≥ 31 nodes and every v.**

**The Claim gives the theorem for n ≥ 31.** Each (v, t) other than the stated exception has an allowed demand: if some node with two neighbours has no known parity, any demand; if an end letter 1 carries a demand, choose its parity. Else v is the only node with two neighbours, or (w, v) is tight with t first or last; in shape C let the first node be on place 1; in D and E v is an end of
a longest path, and the zigzag labelling of a caterpillar has v on the first place (Classical, Rosa), so the parity is right. For 15 ≤ n ≤ 30 the theorem is in the table (§5).

## 3. One cut

**Lemma 1.** *Let v be at a step > c + 1 (so v lies in y, not at u). Jp(w, v) follows from Jp(y, v) and Jp(x, z) if each piece has at least 7 nodes on each side and:* (5 are enough for the join, but with fewer than 7 a demand can leave no place at all; pieces of 20 or more nodes always have 7)
* **U1** R_x ≤ R_y, *R the side of v.*
* **U2** Q_y − P_x ≤ 5.
* **U3** *if z is bare: x has an interior 0, or the first letter is 0.*
* **U4** *if u is bare: y has an interior 0 other than v, or the last letter is 0 and v is not an interior 0.*
* **U5** *if (y, v) is tight: u has a leaf; and x has an interior 0, or: v is at the far end of y and R_y ≥ R_x + 2.*

*Proof.* Take an allowed demand. Let t ≥ R_x; else turn inside out, which replaces t by R_x + R_y − 1 − t ≥ R_y ≥ R_x and keeps "allowed". Ask of y: v on t′ = t − R_x; u not on the last 5 places, with a parity π chosen below; at the last node what w asks (the same wish and the parity that belongs to it; "not on the first 5" holds in w anyway). Then u is on a place
d < Q_y − 5 ≤ P_x. Ask of x: z on depth d; at the first node what w asks ("not on the last 5" holds anyway). Put x outside and y inside (joining rule: Kotzig 1973, Lemma 5): places in x stay, places in y grow by the part of x on the same side, the cut edge gets the missing sum. All demands of w hold. It remains to choose π so that both demands are allowed.

*y.* If u is bare, y is not tight (U5) and by U4 y has a node of unknown parity or no node with two neighbours at all: every π is allowed. If u has a leaf, u has two neighbours in y, and at least one π is allowed. (In shape C next to the cut with t′ = 0, π odd is allowed.)

*x.* (x, z) is not tight: z is a spine node, so only shape D is possible, and there z and the letter before it are both 0. They would be interior 0s of w at neighbouring steps, which S forbids. By U3, if x has no interior 0 and z is bare, no node of x has two neighbours: allowed. If x has an interior 0: allowed. In these cases take any π allowed in y. There remains: x has no interior 0 and z has a leaf. Then the balance rule in x turns the parity asked at the first node (if any; x starts with 1 or 0) into a parity of z,
so into one value π₀ of π.
 * If y has a node of unknown parity, or u is bare, π₀ is allowed in y.
 * Otherwise all parities in y are known. If no forced place is used, then all parities in w are known too. Take π allowed in y. We only count mod 2; no labelling of x is assumed. For any filling of the places of a tree (sums may repeat) let D be the sum of all its edge sums minus (0 + 1 + … + (n − 2)), mod 2. D depends only on the sizes of the sides and the parities of the places of the nodes with two neighbours, and a demand with all these parities known is allowed exactly when D = 0.
   When the depth of z is the place of u, the cut edge gets exactly the missing sum, so D(w) = D(x) + D(y). The demand of w is allowed, so D(w) = 0; π is allowed in y, so D(y) = 0. Hence D(x) = 0: the demand of x is allowed, that is π = π₀.
 * If a forced place is used, (y, v) is tight, v at the far end (U5), t′ first or last. If t′ is the last place of y, t is the last place of w, (w, v) is tight in the same way and the last argument applies. If t′ = 0: if R_y ≥ R_x + 2, use the other choice (inside out or not) for t: t = R_x gives R_y − 1 − t = R_y − R_x − 1 ≥ 1, and it is not the last place as R_x ≥ 1. Then no place is forced and
   y has a node of unknown parity. ∎

Reading w backwards gives the same for v in x.

## 4. A cut always exists

**Lemma 2.** *Let w be in S, with n ≥ 96. For every v there is a cut as in Lemma 1 (or its mirror image) into two pieces with at least 31 nodes each.*

Notation: s = step of v, from 1 to L. z_x, z_y = number of 0s of x, of y on side E (end letters included). ε₁ = 1 if the first letter is a 0 on side O, else 0; ε₂ the same for the last letter. If w has no interior 0 we may name the sides as we like, and do it so that not ε₁ = ε₂ = 1. **Each letter adds exactly one node to side E, except an end letter counted by ε; and** O_x = c − z_x, O_y = L − c − z_y.
So the conditions read, for v in y (c ≤ s − 2):

* U1 for R = E: 2c ≤ L + ε₁ − ε₂. For R = O: g(c) ≤ 0, where g(c) = O_x − O_y = 2c − L − z_x + z_y. When c grows by one letter, g grows by 2 (letter 1) or 0 (letter 0 on E).
* U2 if P = E: 2c ≥ L − 5 + ε₁ − z_y, that is g(c) ≥ −5 + ε₁ − z_x. If P = O: 2c ≥ L − 5 + z_x − ε₂, that is g(c) ≥ −5 − ε₂ + z_y.
* If P = E, u is on O, so u has a leaf and U4 holds; the shape C next to the cut cannot occur (there v's step is on O and u on E). So **a cut with P = E needs only U1, U2, U3, and U5 when x has no interior 0.** If P = O, z has a leaf and U3 holds.

*Tight w.* If (w, v) is tight and x has no interior 0, say v at the right end: all letters are 1 except the first, the last and one next to v's end. Take c = ⌊(L − 1)/2⌋ − k with k = 0, 1 (L odd) and c = L/2 − 1, L/2 − 2 (L even). In all shapes R_y ≥ L − c − 1 and R_x ≤ c, and Q_y − P_x ≤ L − 2c + 1 ≤ 5. z and u have leaves. The second cut has R_y ≥ R_x + 2.
From now on (w, v) is not tight. If (y, v) is tight at the far end, x has an interior 0, or z is bare and is the only interior 0 of w in x. In the second case U5 also asks R_y ≥ R_x + 2 (*). Otherwise U5 only asks that u has a leaf and, for shape C next to the cut, that x has an interior 0.

**R = E.** Here (*) holds by itself for P = E: the shapes are C and E, the bare node next to v's end is on E, so ε₂ = 0, and E_y − E_x = L − 2c + ε₁ ≥ 2 when 2c ≤ L − 2. (z is bare only if P = E.) Reading backwards if necessary, s ≥ (L + 1)/2; so s ≥ L/2 + 1 if L is even.

*(1) L even.* c = L/2 − 1 and L/2 − 2 satisfy c ≤ s − 2, U1, and U2 if P = E. One of them has P = E.
*(1′) L odd.* The same with c = (L − 3)/2 and (L − 5)/2, except if P = E at c = (L − 5)/2, ε₁ = 1 and z_y = 0. In that case: if s ≥ (L + 3)/2, c = (L − 1)/2 has P = E, U1, U2, and U3 because the first letter is 0. If s = (L + 1)/2 and z_x ≤ 2 for c = (L − 3)/2: this cut has P = O, U2, and u = 1 as z_y = 0. If s = (L + 1)/2 and z_x ≥ 3: cut from the right after (L − 5)/2 letters; there the
last letter is on E, it is a 1, U2 holds because the part with v has z ≥ 3.

*(2) U3 fails for the cut c of (1).* Then w = 1…1 0 …, the 0 at step c, ε₁ = 0.
 * *Upper c: 2c = L − 2 or L − 3.* Cut at c − 2 (P = E, letter 1): 2c − 4 ≥ L − 7, enough for U2 if there are two 0s after step c − 2, or if L is even. Else L is odd and step c is the only 0 on E. If s ≥ (L + 3)/2, cut at c + 1: P = O, 2c + 2 = L − 1, U1, U2 hold, u = 1, x has an interior 0. If s = (L + 1)/2, cut from the right after (L − 3)/2 or (L − 5)/2 letters, whichever ends on E: its letter is 1,
   U2 holds as the part with v contains the 0, and that part is not tight (the 0 is 2 steps from v).
 * *Lower c: 2c = L − 4 or L − 5.* Cut at c + 1 (P = O): c + 1 ≤ s − 2, U1, U2 hold, x has an interior 0. Usable if letter c + 2 is 1. Let it be 0.
   - *s ≥ c + 4.* Cut at c + 2 (P = E; x has two 0s): U2 holds; U1 holds unless L is even and ε₂ = 1. Then: if there is no further 0 on E, the cut c + 1 is usable after all (y = 0 1…1 0, v no interior 0). If there is one, cut at c − 2: 2c − 4 = L − 8 ≥ L − 5 − 3, letter 1.
   - *s = c + 3.* v's step is on O. Cut from the right with the right part starting at step c + 6 (on E): it has (L − 6)/2 or (L − 5)/2 letters; U2 holds as the left part has the 0s at c and c + 2 (≥ 2). If U3 fails there (the letter at c + 6 is the only 0 on the right and w ends in 1), start the right part at step c + 5 (on O, letter 1): U2 needs (L − 4 or L − 3) ≥ L − 5 + 1; if the letter at c + 4 is 0, U4 holds,
     as the left part has two interior 0s; for the same reason it is not tight.

**R = O.** Let c₁ be the largest c with g(c) ≤ 0, g₁ = g(c₁) ∈ {0, −1}. Letter c₁ + 1 is a 1. Tight shapes with v on O are D only, so v is at the far end of y, and then U5 asks only for u = 1.

*(a) s ≥ c₁ + 2.* Take c = c₁ or c₁ − 1, whichever has P = E: g(c) ≥ −3, U2 holds. If U3 fails, take c − 2: g ≥ −5, ε₁ = 0, letter 1. For (*): R_y − R_x = −g(c). If z is bare, x has no interior 0 and g(c) ≥ −1, also take c − 2: letter 1, −g between 2 and 3.
*(b) s ≤ c₁.* Cut from the right; mirrored, U1 is −g(c) ≤ 0 and U2 is −g(c) ≥ −5 + ε₂ − z_y if letter c + 1 is on E, and −g(c) ≥ −5 − ε₁ + z_x if it is on O. Let c₂ = c₁ + 1; −g(c₂) ∈ {−2, −1}.
 * *Letter c₂ + 1 on E:* cut at c₂. If U3 fails, cut at c₂ + 2: −g ≥ −4, letter 1. The same if u is bare, y has no interior 0 and g(c₂) = 1, for (*).
 * *Letter c₂ + 1 on O:* cut at c₂ + 1: −g ≥ −4, U2 holds. If U3 fails (letter c₂ + 2 is the only 0 on E after c₂, ε₂ = 0): cut at c₂ + 3 if g₁ = −1 (−g ≥ −5). If g₁ = 0 and s ≤ c₁ − 1, cut at c₁: letter c₁ + 1 is on E and is a 1, −g = 0. If g₁ = 0 and s = c₁: v in y with c = c₁ − 2, P = O. Letter c₁ is on O, so a 1. If letter c₁ − 1 is 1, g(c) = −4 and z_y = 1; if it is 0, g(c) = −2 and z_y = 2: U2 holds;
   U4 holds since y has the interior 0 at c₂ + 2, and v is not bare.
*(c) s = c₁ + 1.*
 * *Step s on E (v is a leaf).* Cut at c = c₁ − 1: P = E, g(c) = g₁ − 2 ≥ −3. If U3 fails, c₁ − 3: g ≥ −5.
 * *Step s on O.* Steps c₁, c₁ − 2, c₁ + 2, c₁ + 4 are on E.
   - *Letter c₁ is 0.* Cut at c₁ − 2: g = g₁ − 2. If U3 fails, c₁ − 4: g ≥ −5.
   - *Letter c₁ is 1.* Cut at c₁ − 2: g = g₁ − 4 ≥ −5, so U2 holds unless g₁ = −1, ε₁ = 1, z_x = 0.
     If U2 holds but U3 fails (ε₁ = 0, one 0 in x): cut at c₁ − 1, P = O, u = 1; U2 there: z_y ≤ 3 + ε₂ + g₁. If z_y is larger, cut from the right at c₁ + 3: −g ≥ −6 if g₁ = 0 and −5 if g₁ = −1; the right part has at least z_y − 1 ≥ 3 + ε₂ + g₁ of the 0s, so U2 and U3 hold; letter c₁ + 3 is on O, a 1.
     If g₁ = −1, ε₁ = 1, z_x = 0: cut from the right at c₁ + 3: −g = −3 if letter c₁ + 2 is 0, else −5; U2 holds unless letter c₁ + 2 is 1, ε₂ = 1 and there is no 0 on E at all, which was ruled out. If U3 fails there, cut from the right at c₁ + 2: the right part starts on O, letter 1; −g ≥ −3 ≥ −6 + z_x with z_x ≤ 1; if letter c₁ + 2 is 0, the left part is 0 1…1 0 with v not bare, U4 holds.

*Sizes.* For R = E all cuts have L − 8 ≤ 2c ≤ L (or mirrored). At most (c + 1)/2 letters of x are 0 on E, so |x| ≥ (3c − 3)/2, and n ≤ |x| + 2(L − c) ≤ |x| + 2c + 16 ≤ (7/3)|x| + 18; for y it is better, as y is not shorter. For R = O, |g(c)| ≤ 6; E_y ≤ 2·O_y + 1 and O_x ≤ (|x| + 1)/2, so n ≤ |x| + 3·O_y + 1 ≤ |x| + 3(O_x + 6) + 1 ≤ (5/2)|x| + 20.5; the same for y. So n ≥ 96 gives pieces with at least 31 nodes,
and these have at least 7 nodes on each side. ∎

The Claim for n ≥ 96 follows by induction from the Claim for 31 ≤ n ≤ 95.

## 5. The base

| What | How | Result |
|---|---|---|
| Jp for 20 to 61 nodes | [`base.cpp`](base.cpp): exact lists to 18 nodes, joining along every spine edge, direct search for what joining misses, found labellings back into the lists; pairs with a usable cut into two pieces already known to satisfy Jp are skipped ([log](tables/theorem_base.txt)) | **all allowed demands met for 31 to 61 nodes.** At 20 to 30 nodes some stay open; those pairs are not used as pieces |
| the searched labellings | [`vcert.py`](vcert.py), written from the definition | 334,337 checked, 0 wrong |
| 40 to 98 nodes: a usable cut into good pieces of ≥ 20 nodes? | [`sweep.cpp`](sweep.cpp), separate code ([log](tables/theorem_sweep.txt)) | same counts as `base.cpp` at 40 to 61; **every pair has one from 61 nodes on** |
| second program for the base | [`cover.cpp`](cover.cpp): no joining, only direct search; each labelling checked from the definition before it counts; own code for demands and cuts ([log](tables/theorem_cover.txt)) | **20 to 34 nodes done, then stopped:** reader B's own unseeded search covers 31 to 61 nodes ([§6 there](../../notes/proofs/sameside_24dec.md)). One pair at 31 nodes (001010101010101010101, node 10) was left open by its search limit; a longer search of the same kind finds all 176 demands of that pair, checked by `vcert.py` |
| 15 to 30 nodes: every place (without demands) | [`full.py`](full.py), one explicit labelling per word, node and place, checked by `vcert.py` | all found: 537,472 labellings at 15 to 30 nodes, 0 wrong. (At 14 nodes two requests were not found) |
| referee A's own programs | [`work_sameside_A`](../../tools/meet/referee/work_sameside_A/): a second base program (started from the labellings above, each checked first), Lemma 1 literally on 165,011,684 demands, Lemma 2 for all sizes as a finite list | base 31 to 61: 0 open; 0 failures; a usable cut every time |
| the cuts named in §4 | [`casecheck.py`](casecheck.py): the cut chosen as in the text, tested against U1–U5, all words with 18 to 24 letters, all v | 2,005,896 pairs, 0 failures |

So 31 to 95 nodes: direct to 60, then by usable cuts; from 96 on by Lemma 2.

```sh
cd src/catpos; for p in base sweep cover request; do g++ -O3 -march=native -std=c++17 -fopenmp -o out/$p $p.cpp; done
CERT=out/base.cert out/base 18 61 5 20 27 61 34           # about 1.5 hours; then: sort -u out/base.cert | python3 vcert.py
out/sweep 40 98 20 5 < out/base.cert                      # about 45 minutes
out/cover 20 34 5 4000 1                                  # some hours
python3 full.py 14 30 | out/request 3000 4000 > out/full.cert; python3 vcert.py < out/full.cert
python3 casecheck.py 18 24
```

## 6. How it was found

The earlier class ([`WRITEUP.md`](WRITEUP.md), "evenly leafed") asked that the two sides differ by a bounded number in every stretch. The condition Q_y − P_x ≤ 5 is the same as |x| ≥ (nodes on side Q) − 5. So only one direction of the difference matters, and if all interior bare nodes are on one side it never goes the wrong way.
Then parity: the only real obstruction left was the balance rule, so the parity at the cut was put into the statement. Guesses and results in order: [`expected.md`](expected.md).
