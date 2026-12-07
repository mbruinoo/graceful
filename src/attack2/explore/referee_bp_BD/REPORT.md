# Referee report: Theorem BP, BP3, BP4 and the leaf rule

Code: `ref_bp.py`, `ref_leaf.py` (this directory; written from scratch, no use of bp.py or common.py).

## Verdicts

| Item | Verdict |
|---|---|
| Theorem BP | NO GAP FOUND (two small WORDING fixes) |
| Corollary BP3 | NO GAP FOUND |
| Corollary BP4 | WORDING |
| Leaf rule (REMOVAL.md) | NO GAP FOUND (one WORDING fix) |

## A. Theorem BP

**tau, checked by hand.**
- u+2h is congruent to u−1 mod b, so tau is a bijection of [−h,h].
- For u = 1..h, u − tau(u) = 2u−h−1, giving −h+1, −h+3, …, h−1.
- For u = −h..0, u − tau(u) = 2u+h, giving −h, −h+2, …, h.
- The two parity classes together cover [−h,h] once. (The report only cites this as "the rotation solution of CP(h,0)". The two lines above could be added.)

**Proof, line by line.**
- Labels (step 1): correct. tau being a bijection is used but never stated. The bands P+[−h,h] are disjoint because the gaps are ≥ b = 2h+1.
- Lengths (step 2): correct. The copy at v carries (P_j−P_{j+1}) + (v−tau(v)), and v runs over all of [−h,h]. The first length is P_1+u, a band around P_1 ∈ S, so it is covered too.
- Decreasing (step 3): correct for lengths after the first, since Q−Q′ ≥ b > 2h ≥ |δ−δ′|.
  - WORDING: the first length (from the centre, equal to the first label P_1+u) is not mentioned. It is covered by the same inequality, because P_1 > Q_1 are both in S, so they differ by ≥ b. Say so.
- Leaves (step 4): correct. The label set equals the length set, so a free label is also a free length.
- Range: m+1 ≤ min S − h keeps all labels ≥ m+1. Leaf count is max S + h − m − |S|·b.

**Skeletons, symbolic, c = m+1+h.**
- (3c, c, 2c): lengths 3c, 2c, c, which is the set S, decreasing. Gaps are c, c, and c ≥ b iff m ≥ h iff b ≤ 2m+1. min S − h = m+1 exactly.
- (3c+b, c, 2c+b, c+b): lengths 3c+b, 2c+b, c+b, c, again S, decreasing. Sorted S is c, c+b, 2c+b, 3c+b with gaps b, c, c. Same condition.
- Leaves for BP3: range [m+1, 3c+h] has 2m+3+4h labels, minus 3b = 6h+3, giving 2m−2h = 2m+1−b. BP4 gives the same count.

**Program.** The program builds BP3 and BP4 for m ≤ 10 and every odd b ≤ 2m+1, with 0 and 2 extra top leaves. That is 264 blocks, checked from the definition: labels = lengths = m+1..m+N as sets, strictly decreasing outward including the first length. 0 failures. It also checks tau and u−tau(u) for all of these h.

## BP3

- Sufficiency for b ≤ 2m+1 is proved above and by the program.
- Sufficiency for b ≥ 2m+1 is Theorem 15.2, where k odd ≥ 2m+1 includes m = 0, k = 1. Extra leaves go above m+3b, where label and length are both free.
- "Only if" comes from the README coin bound (README §15, "The coin bound", Proved, referees AD and AE).
  - It applies with E = 0, N−k = 2b > 0, which gives a+b ≥ 2m+1. Leaves count as odd legs of length 1 in that proof.
  - The source is genuinely proved in README. It is not the unrefereed window bound.
- Note that b is odd and ≥ 1, so b = 0 is excluded.

**Verdict: NO GAP FOUND.**

## BP4

Sufficiency is fine (program and symbolic check above).
- WORDING: "For b = 1 and b = 3 this is the least possible, by the window bound" depends on §1.2 of the same report, which is itself "awaiting referees". It should say "(unrefereed §1.2)". The cases m = 0, b = 1 and m = 1, b = 3 are trivially minimal (0 leaves).

## B. Leaf rule

**Program.** All 21,116 (leaf, placement) pairs over every graceful tree placement with n = 2..9 vertices were enumerated (placements built directly by choosing one bracket per length). The new lengths after closing the cell v were compared with 1..m−1. 0 mismatches against the rule S = {r+1..m}. This includes v = 0, v = m (only r = m) and r = m.

**Argument.**
- The "if" direction is correct.
- The "only if" direction is correct. The step "L−1 ∈ S or = r" needs L ≥ 2, and L = 1 cannot be in S because a length-1 bracket passes over no cell. The report does not say this (WORDING).
- The final step is right. S = {r+1..r+k} with r+k < m leaves r+k missing and keeps r+k+1 ≤ m present, so the set cannot be 1..m−1. If k = 0 and r < m, the length m survives, which is too long.
- Edge cases: a leaf at 0 or m has S empty, so the rule gives r = m, matching the "0–m leaf" statement. For r = m, S empty forces v to be an end.

**Verdict: NO GAP FOUND** (add the L = 1 remark).
