# Referee A on FIVE_SEVENTHS.md (31 Dec 2026)

**Verdict: stands, with small wording repairs.** No gap found. Computer-assisted, and for large end trees it rests on
Rosa–Širáň Propositions 3 and 5 (their paper and its transcription not read by me).

## Attacked and held

* **Gluings (§1).** Both length arguments checked by hand; sizes added on 20,000 random pairs each.
* **Case split (§2).** By hand, and tested on every tree with 15 to 19 nodes: each has a good edge, or a centre with
  all branches ≤ 3, or all big branches are copies at one node.
* **§3.** Colouring, the four families of x+y, the set U and both overlap cases re-derived. Built from the text and
  measured for k ≤ 60, s ≤ 120: both lower bounds hold, the s = 0 exact size holds, only k = 2, 4 fall short.
  The exact size is also right by hand (count U together with Z = [0, k)).
* **§4.** The inequalities and the arithmetic of (a), (c) and the box in (d) are right; (c) scanned to k = 40.
* **Small n and lists.** All 5,443 trees; all 349 end trees (besides Y); k = 2, 4; 363 quadruples (z = 0): the counts
  match and every one has a numbering meeting ⌈3n/4⌉ in my own search.
* **α and T.** z = 0 numberings of that size found by search for q+r ≤ 16 and s ≤ 30. The writer's closed forms
  (from `recipe.py`, not from the text) pass my checker for q, r ≤ 100 (end trees without 2-node paths) and s ≤ 600.
* **Whole argument.** Run as an algorithm from the text on 1,000 trees with 15–18 nodes, 12,653 centre trees, 3,053
  random trees and 3,835 trees full of Y's; every step of the split was exercised, including the finite-list branch
  of (d). No result below ⌈3n/4⌉.
* **Controls.** Y has no bipartite numbering of size 6 (5 is found). Dropping the shift π for even k gives smaller
  sizes (29, 38, 48, 57 for k = 6, 8, 10, 12). Reversing only one colour in §3 (a slip of mine) was caught at once.

## Small repairs

1. §4(d), "the two formulas fail for 363 quadruples": 363 is with the **computed** size of §3. With the lower bounds
   23k/4 + 3s/2 − 1 and 11k/2 + 7s/4 − 1 it is 918 (all 918 also have numberings here). Say which is meant.
2. §3, the exact size at s = 0 is stated without its count, and (b) uses it. Add the line, or say that k ≥ 7 follows
   from the bound and k = 1, 3, 5, 6 are machine-checked.
3. §2 case 3, "all copies hang at one node": add that neither attaching node lies in another copy (that would join two
   middles by an edge, so n = 14).
4. §5: "349" is the number besides Y.

## Not checked

Rosa–Širáň's statements beyond the ranges above; §7 and §8; the writer's `check.py`, `check.out`, `best.cpp`.

## Programs

In `work_sevenths/` (compile `s.cpp` to `s` first): `base.py` (small trees), `split.py` (§2), `sec3.py` (§3, inequalities),
`b3.py` (the §3 builder), `prop.py` (α, T), `lists.py` (§4), `e2e.py` (whole argument), `ctl.py` (gluings, control), `theirs.py` (cross-check).
