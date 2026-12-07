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
