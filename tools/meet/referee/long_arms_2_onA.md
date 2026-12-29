# Referee A on the second long-arms page (29 Dec 2026)

**Verdict.** No counterexample and no gap in any of the three inductions.

| | verdict |
|---|---|
| **Theorem 1** (three long arms at one node) | stands with repairs (wording) |
| **Theorem 2** (the meeting hung further) | stands with repairs (wording) |
| **Theorem 3** (meetings inside meetings) | stands with repairs (the class was stated too widely) |

The repairs are made in [`LONG_ARMS_2.md`](../../../src/lobster/LONG_ARMS_2.md). No status word is changed by this report.
It also has a lead that appears to remove the "long arm" condition (last section but one; mine, read by nobody).

## Repairs
1. **Arms beginning 0 0.** In order II the piece U = u + start would begin 0 0 0, outside class D, so Statement D does not
   label it. "Mixed also with a 0 in front" now says so. Order I is not affected. The writer's `meet.cpp` does not refuse
   such a U (its cut test has no 000 check).
2. **"About 60 nodes or more" was not a bound.** Long is not a length condition: a run of 1s with a single 2 is mixed, of
   any length, and cannot be cut into two mixed parts. A bound that holds: 96 or more nodes, not beginning 0 0, no three
   letters in a row all 1/3 or 0 and 2 in turn (start at most 48 nodes, rest at least 48, so at least 12 letters).
3. **The two-meeting corollary** needs the middle stretch mixed with at least 32 nodes.
4. **Class M** said "a stretch" and "a stretch R", with no condition. Both must be mixed with at least 32 nodes (Statement
   D labels them). "Top stretch is a long arm" means read from that tree's root.
5. "Differ by at most about a third" (§1) and "about half" (§4): now "half" in both.

## By hand (expected weak places were written first: [`expected_weak.md`](work_long_arms_2_A/expected_weak.md))
* **Cut condition** of the Stacking Lemma: place of the upper end + (other-colour nodes of the blocks between) = depth of
  the lower end + (same-colour nodes of the blocks passed).
* **Order II** (G, U, X′, Y; levels 1, 2, 3): g–u: depth 4 = place 4. x–b: x has colour 0 (even letters), depth 1 = place 1.
  u–t: U has w + 1 nodes of colour 0, so u on place 4 is depth w − 4; X′ has o(X) − w; sum o(X) − 4, which is a place of t
  because w ≥ 6 and o(X) ≤ r(Y) + 3. The pair asked of U, both from the top: u at w − 4 ≥ 2, x at 1; min 1, one colour,
  different. Sums 0 … n − 2.
* **Order I** (G, U, Y, A; levels 1, 2, 3): g–u: depth d = place d. u–t: depth p = place p. x–a: x on depth 0 skips Y, so a
  on place r(Y); a's colour has at least o(X) − 1 ≥ r(Y) + 3 nodes of A. A is still mixed: its window contains the rest's.
* o(X) ≤ r(Y) + 3 and o(X) ≥ r(Y) + 4 cover every pair. Every piece given to D is mixed (never excluded), at least 26.
* **Class P:** D puts one end of a mixed stretch of 26 nodes on depth 0, 1 or 4 (depth 0 with the other end at depth 5 or
  more). Trees of LONG_ARMS.md have depths 0 to 4.
* **Theorem 2:** the far end at place q and the first node at depth 4 are, from the top, depth N − 1 − q and 4; q ≤ N − 6
  is depth ≥ 5. R is the lowest block, so q survives. K ≥ 5, so the tree is in P.
* **Theorem 3:** no hidden recursion. X′ keeps X's two children whole and only its top stretch loses the start; inside X′
  the start cut off is that of X's child, which has not been cut before. Each top stretch is cut once. The rest is mixed
  with at least 32 nodes, and X′'s root has K ≥ 5, so place 1 is offered. The condition of X does not involve its own top
  stretch.

## Programs ([`work_long_arms_2_A/`](work_long_arms_2_A/), `sh run.sh`)
My own builder and tester: every whole tree is turned into labels 0 … n − 1 and tested from the definition. Long pieces
come from reader B's `lib.h` (as in the writer's harness); short pieces from my own search.

| what | how much | result |
|---|---|---|
| the writer's `run.sh` | as stated, including 60 refused pairs and 1,506 joins | passes |
| Theorem 1 as written, arms very unlike (60/60/5,000; 200/64/3,000), colour-heavy letters | 30 trees | right, both orders |
| Theorem 2, every far place 0 … K | 91 trees | right |
| Theorem 3, own recursion, unlike branches, root on 0, K and between | 320 trees, height to 5, to 11,149 nodes | right |
| complete search: three stretches at one node, every such tree to 18 nodes | n = 4 … 18 | see below |

**Where three arms fail.** Trees with no α-labelling occur at 7, 8, 9, 10, 12 and 15 nodes and at no other size to 18
([`short_result.txt`](work_long_arms_2_A/short_result.txt); 7 nodes is the spider with three legs of 2 nodes; at 15 nodes
for example arms 1 | 021 | 021). All are far below the sizes of Theorem 1.

## Lead: the long start is not needed (one program, not refereed)
Take U = u + the **first 2 to 6 letters** of X instead of a long start, labelled by itself with u on a place c ∈ {1, 4}
(not by D). Order II then reads: g on depth c, x–b any depth of x (at most 8), t on place o(X) − c. It covers
o(X) ≤ r(Y) + c − 1; order I covers the rest if c is at least 1 + (colour-0 nodes of the first letter). For every word of
8 letters without 000 (60,705) some prefix of at most 6 letters has such a labelling (210 prefixes,
[`smallU_table.txt`](work_long_arms_2_A/smallU_table.txt), [`smallU.py`](work_long_arms_2_A/smallU.py), a second to run).
So Theorem 1 would read: **G, Y mixed with at least 26 nodes, X still mixed with at least 26 nodes after its first 1 to 6
letters.** No cut into two mixed parts, and 0 0 is allowed. 2,000 whole trees built by this rule and tested from the
definition, 98 to 6,010 nodes (1,258 with an X that is not long, 519 with X beginning 0 0): all right
([`t2.py`](work_long_arms_2_A/t2.py)). The same pieces should serve Theorems 2 and 3 (not tried).

## Prior work (two web searches, a few minutes; our notes)
No statement containing these theorems was found. Spiders: the three-leg spider with legs of 2 nodes has no α-labelling
(Rosa); Huang, Kotzig and Rosa 1982 treat spiders with 3 and 4 legs (not read here). Trees with more meeting nodes of
this kind: nothing seen. Luiz, Campos and Richter 2019 remains unread. Not a thorough search.

Not checked: Statement D itself; `utable.txt` beyond the passing runs.
