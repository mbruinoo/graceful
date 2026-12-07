<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee BF: JUMP.md §1–4

The tool refused to write `REPORT.md`, so the full report is below. The check script is at `/home/user/graceful/src/attack2/explore/referee_jump_BF/check.py`; it imports nothing from `core.py` or `jumprule.py`.

**Verdicts.**
* **Diamond lemma: WORDING.** The parenthetical gives the wrong reason and a bound that is too strong.
* **Core theorem: WORDING.** The convention for the single bracket is missing.
* **Jump rule: NO GAP FOUND.**

My code found no counterexample to any of the three.

### 1. Diamond lemma
* **Both cases are correct.**
  * Case r_u > r_v: u's bracket is longer than r_v, so by Lemma LR at v it passes over v.
    * Brackets over u are longer than r_u > r_v. So they lie over v, shrink by one, and stay longer than r_u − 1.
    * Brackets not over u are shorter than r_u, so they end up at most r_u − 1. Distinctness rules out equality.
  * Case r_u < r_v: v's bracket lies over u and is deleted.
    * Every other bracket over v has length at least r_v + 1 ≥ r_u + 2, so it cannot drop to r_u. The distinctness appeal is not even needed here.
    * Brackets shorter than r_u are not over v and do not change.
* **"Passes over u" is preserved.** Closing a cell keeps the order of the surviving points. The only bracket with v as an endpoint is v's own, and it is deleted.
* **r_u = r_v cannot occur** except in K2 (m = 1). It would mean u and v share a bracket, so they are adjacent.
* **The parenthetical is wrong in two ways.** u stays a leaf because u is not adjacent to v, so u keeps its degree and its bracket. Two leaves are adjacent only in K2, so this holds for **m ≥ 2**, not only m ≥ 3. I checked m = 2 exhaustively and the lemma holds there. A shared neighbour of u and v does not matter.
  * Fix: "(u is not adjacent to v when m ≥ 2, so u keeps its degree and its bracket.)" and state the lemma for m ≥ 2.
* **The two orders give the identical placement, not just an isomorphic one.** Both delete the points {u, v} and renumber the rest by rank, with the same edges.
* The lemma states only that u is still removable after v. The reverse direction follows by symmetry; saying so would help.

### 2. Core theorem
The induction is on m. Each removal lowers m by one, so every sequence terminates.
* If P is stuck, there is nothing to show.
* Take two maximal sequences, starting with u and v.
  * If u = v, apply induction to P − u.
  * If u ≠ v, the diamond lemma gives Q = (P−u)−v = (P−v)−u. By induction P−u has a unique end. Some maximal sequence from P−u passes through Q, so that end equals the end from Q. The same holds for P−v.

Nothing is missing except the base.

* **Base (wording gap).** As Lemma LR is stated, both ends of the single bracket (m = 1) are removable leaves, because nothing passes over them. Removing one leaves the one-point placement.
  * So under the literal definitions the single bracket is not stuck, and every buildable placement would have the point as its core.
  * That contradicts "core is the single bracket" and "stuck placements are exactly the cores".
  * `core.py` silently stops at one edge (`while len(E) > 1`).
  * Fix: "removal is applied only while m ≥ 2; the single bracket counts as stuck." From m = 2 upward the two leaves are never adjacent, so the diamond lemma covers every step.
* With that fix, **"stuck = cores" is correct.** A stuck placement is its own core, and every core is stuck because the sequence was maximal.
* **"Buildable iff core is the single bracket" is correct.** Adding a leaf is exactly Lemma LR's removal read backwards, and uniqueness of the core does the rest.

### 3. Jump rule
All four claims in the parenthesis hold:
* **Lengths kept:** the bracket moves along its own rail, so it keeps length d.
* **Tree kept:** the new endpoints lie in different parts of the cut tree, so the new edge rejoins them.
* **v still a leaf:** the offending bracket is not v's own. A leaf has only one bracket, so the old endpoints are not v, and the rule requires the new endpoints to differ from v.
* **No other bracket changes side:** only one bracket moves.

The moved bracket now lies on the correct side of v. So the defect is 0, and removability follows immediately from Lemma LR.

None of the possible hidden cases causes trouble:
* a' or a'+d may equal v's neighbour or an old endpoint without harm.
* The moved bracket cannot duplicate an existing edge, because no other bracket has length d.
* a' = a is excluded by the side condition.
* The bounds 0 ≤ a' and a'+d ≤ m are implicit in "labels".

### 4. Independent test (`check.py`, about 1.3 s)
* **Placements:** all graceful tree placements with n ≤ 9 vertices number 1, 2, 4, 12, 40, 164, 752, 4020 for n = 2..9. The n = 5..9 counts (17, 40, 164, 752, 4020) match JUMP.md.
* **Removability:** tested from the definition (delete v, close the cell, check the result is a tree with lengths 1..m). It agreed with the Lemma LR criterion on every leaf.
* **Diamond lemma, m ≥ 2:** 11,824 ordered pairs of distinct removable leaves, **0 failures**. This covers both "u is still a removable leaf" and "the two orders give the identical placement".
* **Core uniqueness:** 4 removal orders per placement (smallest label first, largest label first, two random), **0 disagreements**.
* **Jump rule:** I tested every stuck placement with n ≤ 9, one size beyond the n ≤ 8 asked for.
  * Stuck placements at n = 5..9: 2, 4, 30, 166, 1110.
  * Jumps allowed by the rule: 2,390 in total, 328 of them at n ≤ 8. **0 failures**: every one gives a graceful tree with v a removable leaf.
  * Placements freed: 2, 2, 20, 106, 802, matching JUMP.md §4.
