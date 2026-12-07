# Cores, defects and the jump rule (7 Dec)

Setting: a graceful placement of a tree, labels 0..m on a line, one bracket of each length 1..m. All moves here
add or remove a single leaf (open or close one cell), or move one bracket along its rail (a *jump*).
Lemma LR (README §15): a leaf v with bracket length r is *removable* iff the brackets passing strictly over v are
exactly the brackets longer than r.

## 1. Diamond lemma (Proved; referees BF, BG)

**If u and v are two removable leaves of the same placement (m ≥ 2), then after removing v, u is still a removable leaf;
and removing u then v gives the same placement as removing v then u.**

*Argument.* Let r_u, r_v be their bracket lengths. Closing the cell v keeps the left-to-right order of all other
points, so a surviving bracket passes over u afterwards iff it did before; and it shortens by one exactly the
brackets over v, which by Lemma LR are those longer than r_v.
* Case r_u > r_v. u's bracket is longer than r_v, so it passes over v and becomes r_u − 1. Brackets over u were the
  ones longer than r_u; all are longer than r_v, so all shrink by one and stay longer than r_u − 1. A bracket not
  over u had length < r_u, so its new length is ≤ r_u − 1; it is not equal to r_u − 1 because the placement after
  removing v is graceful (all lengths distinct) and u's bracket already has that length. So the brackets over u are
  exactly those longer than u's bracket.
* Case r_u < r_v. u's bracket does not pass over v and keeps length r_u. v's own bracket (longer than r_u, hence
  over u) is deleted. Every other bracket longer than r_u stays longer than r_u (it shrinks by at most one, and only
  if it was longer than r_v > r_u; it cannot land on r_u, again by distinctness). Shorter brackets do not change.
(u stays a leaf: for m ≥ 2 two leaves are not adjacent, so u's neighbour is not v and u keeps degree 1. Ties
r_u = r_v cannot occur: different leaves have different brackets. Both orders give the placement induced on the
surviving points, relabelled in order.) ∎

## 2. Core theorem (Proved; referees BF, BG)

**Every graceful placement has a unique core: remove removable leaves in any order until none is left, stopping at a single bracket; the
placement reached does not depend on the order.** (Each step lowers the size, and by the diamond lemma any two first steps
can be completed to the same placement; so by induction on the size all maximal removal sequences end at the same
placement.) A placement is buildable from a single bracket by adding leaves iff its core is the single bracket.
The *stuck* placements (no removable leaf) are exactly the cores.

*Observation* (`core.py`, every tree placement, n = 5..9 vertices): no order-dependence and no diamond failure in
12, 40, 164, 752, 4020 placements. Core sizes at n = 9: trivial core 694; cores on 5, 6, 7, 8, 9 vertices:
404, 346, 562, 904, 1110. A context-free session found the diamond property and the order-independence
experimentally (`explore/blind/REPORT_v5.md`); the argument above is ours.

## 3. Defect

For a leaf v with bracket length r, **defect(v)** = number of other brackets on the wrong side: longer than r but
not over v, or shorter than r but over v. Removable = defect 0.

*Observation* (same range): among stuck placements, the least defect over the leaves is 1 in 2/2, 4/4, 30/30,
156/166, 1022/1110 cases (n = 5..9), and 2 in the rest. So a stuck placement is almost always ONE bracket away from
having a removable leaf.

## 4. Jump rule (Proved, a sufficient condition; referees BF, BG)

**Let v be a leaf of defect 1, with bracket length r, and let its one offending bracket have length d and sit at
[a, a+d]. Cut that bracket: the tree falls into two parts. If there are labels a', a'+d, one in each part, neither
equal to v, which straddle v when d > r (the bracket must go over v) and do NOT straddle v when d < r (it must clear v), then moving the bracket to [a', a'+d] gives a graceful placement in which v is a removable leaf.**
(The move keeps all lengths, keeps a tree because the two parts are rejoined, keeps v a leaf, and changes the side
of no other bracket relative to v.)

*Picture.* Colour the two parts of the cut tree red and blue. The offending bracket may land on any red–blue pair
of points at distance d. The rule asks for such a pair on the correct side of v.

*Observation* (`jumprule.py`, n = 5..9): the rule frees 2/2, 2/4, 20/30, 106/166, 802/1110 stuck placements
(64 to 72 % from n = 7). Any single jump at all frees 2, 4, 26, 158, 1026 (87 to 95 %); the difference is jumps that
turn an inner vertex into a new removable leaf, which the rule does not describe yet. The tree shape usually changes.

## 5. What this gives and what it does not

* Gives: a normal form (core + a word of leaf insertions), an exact, drawable test for the commonest freeing jump,
  and a number (defect) that measures how far a placement is from stepping down.
* Does not give: a jump that keeps the SAME tree. For induction on a fixed tree T one needs: some placement of T
  whose core is small. Next: the same analysis with the tree shape held fixed (which re-placements of the offending
  bracket give back T), and with two-edge legs as a second removable piece (is there still a unique core?).

## 6. How many jumps (Observation, `jumpdepth.py`, every stuck placement, n = 5..9)

Jumps needed before some leaf is removable: 1 for 2, 4, 26, 158, 1026 placements; 2 for 0, 0, 4, 8, 84; never 3.
**Conjecture J (bounded jumps).** There is a constant c such that every graceful placement can be made to have a
removable leaf by at most c bracket jumps. Evidence: c = 2 suffices for n ≤ 9 (leaf removal only); a context-free
session took a random 30-vertex placement down to a single edge with never more than 4 jumps between removals
(`explore/blind/REPORT_v2.md`, its own moves, which include one contraction). Note what this would and would not
give: jumps change the tree, so Conjecture J is about the network of all placements, not about a fixed tree.

## 7. Jumps that keep the same tree (Observation, n ≤ 9)

Join two placements of one tree when they differ in the position of one bracket (`sametree.py`), or of up to `h` brackets (`sametree_k.py`).

| n | trees | placements | stuck | pieces, h=1 | sealed stuck placements h=1 | h=2 | h=3 | h=4 |
|---|---|---|---|---|---|---|---|---|
| 6 | 6 | 40 | 4 | 24 | 0 | 0 | 0 | 0 |
| 7 | 11 | 164 | 30 | 120 | 26 | 4 | 0 | 0 |
| 8 | 23 | 752 | 166 | 491 | 94 | 14 | 0 | 0 |
| 9 | 47 | 4020 | 1110 | 2870 | 770 | 168 | 4 | 0 |

*Sealed* = no placement reachable inside the same tree has a removable leaf. No tree has a connected single-jump graph. Every tree has at least one free placement. Reading: a single bracket can rarely move without changing the tree; three brackets moving together is the natural unit inside one tree.

## 8. What the three-bracket moves are (Observation, n ≤ 9): not one manoeuvre

Expected before running: one recognisable move, such as a branch turned over or a hub stepping sideways with its brackets. Actual: no.

*Essential* pair = two placements of one tree differing in exactly `h` brackets and not already joined by moves of fewer brackets (`three_b.py`).

| n | essential, h=2 | essential, h=3 | h=3: all slide by the same amount | h=3: turned over about one centre | h=3: neither |
|---|---|---|---|---|---|
| 7 | 228 | 104 | 6 | 8 | 90 |
| 8 | 674 | 546 | 19 | 73 | 454 |
| 9 | 4148 | 3330 | 94 | 394 | 2842 |

* 85% of the essential three-bracket moves at n = 9 are three brackets moving by three different amounts, and in 2415 of those 2842 the three brackets do not even touch each other.
* The two clean group moves exist: *group slide* (e.g. a hub at 0 steps to 1 carrying brackets of lengths 3, 4, 6) and *group flip* (brackets `(a,b) → (c−b, c−a)` for one centre `c`; the whole mirror is the case `c = m`). Allowing them at every size, together with single jumps, still leaves 6, 14, 164 stuck placements sealed at n = 7, 8, 9 (`clean.py`); "any two brackets" leaves 4, 14, 168. So the clean moves are worth about as much as one extra free bracket, not more.
* The label view is no cleaner: the relabelling behind a typical three-bracket move permutes almost every label (cycle types such as one 8-cycle, or 2 + 6) (`three.py`).
* About half of the essential moves are single jumps taken one at a time through other trees: 2056 of 4148 (h=2) and 1402 of 3330 (h=3) at n = 9 (`via.py`). The other half pass through placements that are not trees (a cycle plus a detached part).

Reading: "same tree" is the wrong fence. The jump network is natural on all placements; restricted to one tree it has no simple generating move at these sizes.

## 9. Stepping through a neighbouring tree, formally

* **Two structures on the same edges.** Take the complete graph on the labels `0…m` and give the edge `ij` the length `|i−j|`. A placement picks one edge of each length (a *transversal* of the length classes); it is a tree placement when those edges form a spanning tree. So tree placements are the sets that are at once a spanning tree and a transversal: the common bases of the graphic matroid and the partition matroid of lengths. (Classical viewpoint, recalled from memory: "rainbow spanning trees" under the distance colouring.)
* **Jump = exchange.** A jump removes one edge `e` and adds one edge `e′` of the same length. For abstract trees, `T′ = T − e + e′` is the ordinary edge exchange; call `T, T′` *exchange neighbours*.
* **Shape map.** `π`: placement → tree shape. The conjecture says `π` is onto. A jump either stays in a fibre of `π` (same tree) or crosses to the fibre of an exchange neighbour.
* **Observation (`quotient.py`, all shapes, n ≤ 9).** Of the pairs of distinct shapes that are exchange neighbours, the share realised by a jump between two graceful placements is 2/2, 9/10, 27/30, 111/115, 371/378 at n = 5…9 (98% at 9). The graph of shapes under realised jumps is connected, with diameter 2, 3, 4, 5, 6 = n − 3.
* **What a theorem would look like (not proved).** *Lifting:* for a named kind of exchange (for example, moving one leaf to a neighbouring vertex), if `T` has a placement then some placement of `T` jumps to a placement of `T′`. Since every tree is reached from the star by leaf moves, lifting for leaf moves would give the conjecture. Hrnčiar and Haviar's "transfers" of leaves (2001, recalled from memory) are lifts of this kind for particular label patterns.

## 10. Leaf moves, the leaf swing, and the unjoined pairs

**Swing lemma (elementary; one-line argument below, not yet refereed).** Let `l` be a leaf hanging from `u`. The only jumps of that bracket are: keep it, or turn it over about the leaf so that `l` hangs from `w = 2l − u`. If `0 ≤ w ≤ m` the result is always a tree placement.
*Why.* Removing the bracket isolates `l`; the bracket put back has the same length `d = |l − u|` and must touch `l`, so its other end is `l − d` or `l + d`, that is `u` or `2l − u`. Re-hanging a leaf on any other vertex gives a tree. ∎
*Picture.* A door hinged at the leaf. In label terms: a leaf can hop from `u` to `w` exactly when it sits halfway between them.

**Observation (`leafmove.py`, `swing.py`, all trees, n ≤ 9).**

| n | leaf-move pairs of shapes | joined by a jump | joined by a swing | mean share of placements of T that can jump to T′ | pairs where every placement can |
|---|---|---|---|---|---|
| 6 | 9 | 8 | 8 | 0.59 | 6/18 |
| 7 | 25 | 22 | 21 | 0.54 | 7/50 |
| 8 | 85 | 82 | 82 | 0.41 | 9/170 |
| 9 | 246 | 243 | 241 | 0.34 | 6/492 |

* A leaf move between shapes almost always lifts, and almost always as a swing. It lifts from some placement, not from every placement, and the share of placements that work falls with n. A lifting theorem has to choose the placement.
* Swings alone: 7984 at n = 9, none ever leaves the trees (as the lemma says). The shapes are connected under swings as a whole, but following swings from the star reaches only 3/6, 5/11, 5/23, 8/47 shapes at n = 6…9; 114 placements at n = 9 have no swing at all.

**The unjoined pairs.** At n = 9 seven exchange-neighbour pairs have no jump; three are leaf moves. Two families recur (`unjoined.py`, n = 6…11):

1. *Spider with legs 2,2,1,…,1 ↔ spider with legs 3,1,…,1.* No jump at any n = 6…11 (8, 16, 22, 34, 40, 58 placements against 6, 8, 8, 10, 12, 12). By the swing lemma, for hub degree ≥ 4 this says: in no graceful placement of the 2,2,1,… spider does the end of one 2-leg sit halfway between its own neighbour and the end of the other 2-leg. **Observation**, n ≤ 11; no argument yet.
2. *Double stars with centre degrees (n−2, 2) ↔ (n−3, 3).* 2, 0, 2, 0, 2, 0 jumps at n = 6…11: joined exactly when n is even. Also (4,3)↔(5,2) at 7 and (7,4)↔(6,5) at 11 have none, while (6,3)↔(5,4) at 9 has 14. **Observation**; the odd-degree parity count does not explain it.

The other four unjoined pairs at n = 9 are not leaf moves (a whole branch would have to move).
