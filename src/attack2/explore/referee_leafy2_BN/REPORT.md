<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE BN: report on src/attack2/explore/leafy2/REPORT.md

VERDICT
- Lemma C (the conveyor): no gap in the usability claim. Two wording fixes are needed in the receiver bookkeeping, and both are real errors in the statement as written.
  (1) The "other receiver" identification fails for r = 1. After a left feed with r = 1, the new right receiver is the new point itself, not "the vertex at old label g+r−2" (that label is a itself). The mirror statement fails the same way for right feeds. This happened in all 15,190 r = 1 feeds checked.
  (2) The third bullet, "End insertions keep any usable gap usable, with the same r and the same receiving vertices", is wrong when a receiver does not exist. If b = g+r−1 = m+1, a top insertion creates a right receiver, and it is the new top point. If a = g−r = −1, a bottom insertion creates a left receiver, the new bottom point. This happened in 22,934 + 22,934 cases for n ≤ 11, and every exception was of exactly this kind. Receivers that already exist are kept, with the same identity.
  Proposed wording: "Let 1 ≤ g ≤ m. After feeding a receiver, the new gap (g for a left feed, g+1 for a right feed) is usable with length r. The fed vertex is again a receiver. For r ≥ 2 the other receiver, when it exists, is the vertex at old label g+r−2 (left feed) or g−r+1 (right feed), and it exists iff that old label is in 0..m. For r = 1 the other receiver is the new point. An end insertion keeps every usable interior gap usable with the same r (index +1 after a gap-0 insertion). Receivers that exist stay the same vertices, and a missing receiver on the inserted side becomes the new end point." Receivers should be read "whichever exist" throughout; for g = 1, r ≥ 2, for example, there is no left receiver.
  The written proof covers only the crossing set. It never does the relabelling that identifies the receivers, which is exactly where exception (1) sits; one line should be added. Neither fix affects Lemma E or Theorem D: D needs r = 1 only when k ≤ 1, and then uses only b-letters, whose receiver is constant for every r.
- Lemma E (ends first): NO GAP FOUND. The swap gives literally the same placement, not just the same tree. The end-gap opener remark is fine.
- Theorem D (diameter 4): NO GAP FOUND. This covers the definition of M, the inequality b+k ≥ 2M+1 (no off-by-one), the claim that c is never fed, the claim that only original star leaves are fed, the cases k = 0, 1, 2 and b = 0, the extra arm, both corollaries, the worked example and the coverage table.
  Wording fixes:
  (a) M = 0 when k = 0 (the maximum of an empty set).
  (b) "The first tree not covered is at n = 11: b = 1, arms 2,2,2" is true only for "Theorem D with one appended arm". By Theorem D alone the first uncovered tree is at n = 10: b = 1, arms 2,2,1.
  (c) Optionally note that the hypothesis is exactly the construction's limit (see the checks below), not a limit of buildability with c at 0.
- Reduction R1–R3 (§5): NO GAP FOUND. One wording fix: name the base case. In R1 with T = P3, R2 with deg_T(y) = 2, and R3 with T = P3, the smaller tree is K2, and its vertex is a leaf, so it is not a Z* target. Every vertex of K2 is at 0 in its one placement, so the step still works. Every other smaller tree is leafy, and its root is non-leaf there. The flip step is sound because the insertion rule is symmetric (gap g ↔ gap m+1−g) and the one-edge seed is its own flip.

HAND RECONSTRUCTION (main points)
- Lemma C. Old crossing brackets [x,y] with x < g ≤ y become [x,y+1]. Brackets wholly on the left keep their labels. Brackets wholly on the right shift to x+1 ≥ g+1 and cross neither gap g nor gap g+1. The new bracket [g−r,g] crosses new gap g, and [g,g+r] crosses new gap g+1. So the crossing set is {r..m+1}, for any r ≥ 1.
  Receivers of new gap g are new labels g−r and g+r−1. New label g−r < g is unchanged, so it is a. New label g+r−1 equals old g+r−2 only when g+r−1 > g, that is r ≥ 2; for r = 1 it is the new point. The right feed is the same with gap g+1. Gaps g = 1 and g = m are covered by the same computation, with only receiver existence differing. r = m+1 cannot occur at an interior gap, because a tree is connected.
- Lemma E. A feed at g ≥ 1 fixes label 0, so a later top insertion hangs on the same vertex. A feed at g ≤ m keeps the top vertex on top, so a later bottom insertion hangs on the same vertex. Both orders give the same label → vertex map.
- Theorem D. The star has crossing set {g..K} at gap g, so gap r is usable with length r, with receivers 0 and 2r−1 (this needs K ≥ 2r−1).
  Write left index i ↔ label i and right index i ↔ label 2r−1−i, for 0 ≤ i ≤ r−1. After B b-letters and A a-letters, the receivers are left index B and right index A, as long as these are ≤ r−1; beyond r−1 they would be new points.
  The j-th right arm comes after a-letters totalling L_1+…+L_{j−1}. The j-th left arm comes after b-letters totalling R_1+…+R_j ≥ 1. So every fed index is ≤ r−1 = M, the left side is never at index 0 (c is never fed), and the left labels 1..r−1 and right labels r..2r−1 are disjoint star leaves. The partial-sum ranges in M are right: the last left arm's push is excluded when |L| = |R|−1, and so on.
  Minimal r is M+1, and the first right receiver needs 2r−1 ≤ K, so the condition is exactly K ≥ 2M+1.
- Corollaries. When all s_i = 1, M = max(⌈k/2⌉−1, ⌊k/2⌋) = ⌊k/2⌋. Corona (b = 1): k+1 ≥ 2⌊k/2⌋+1 always holds. Spider with legs of length 2 (b = 0): k ≥ 2⌊k/2⌋+1 iff k is odd. Both are correct.
- Extra arm. Top-insert w (on c at 0), then s bottom insertions (each on the top vertex, w). This is valid, and it is Theorem G's caterpillar graft.
- Reduction. All three cases, the leafiness of the smaller trees, and case exhaustiveness were checked by hand. If z is non-leaf with exactly one leaf and no non-leaf neighbour, then deg z = 1, which is impossible. So R1/R2/hard/R3 cover every Z* target.

CHECKS RUN
All code is new and independent of the helper's code, in /home/user/graceful/src/attack2/explore/referee_leafy2_BN/. Nothing was committed.

1. Command: g++ -O2 -o lemmac lemmac.cpp && ./lemmac 11 (output in lemmac.out).
   Scope: every graceful placement of every tree with n ≤ 11, generated directly by choosing one edge per length with union-find: 184,203 placements, matching 4,020 at n = 9.
   - Every interior usable gap and every existing receiver: 869,760 feeds. New gap usable with the same r: 0 failures. Fed vertex again a receiver: 0 failures. Other-receiver identity and existence for r ≥ 2: 0 failures.
   - r = 1: 15,190 feeds; in all of them the other receiver is the new point.
   - End insertions: 1,203,494. Usability with the same r: 0 failures. The only failures, 45,868, are the missing receiver becoming the new end point.
   - Lemma E swap, feed then end versus end then feed: 1,739,520 checks, identical placements every time.
   - Interior usable gaps with no receiver at all: 0.
2. Command: python3 thmd.py 20 (output in thmd.out).
   Scope: every parameter set (b ≥ 0, arm multiset) with n ≤ 20: 2,086 sets and 17,709 distinct arm orders. Each construction was executed literally. Every letter was re-checked directly with Lemma IC (crossing set computed from scratch), and every step's gracefulness was checked. Fed vertices were compared with the predicted labels, c stays at label 0, and the final tree was compared with the target by rooted canonical form.
   - Hypothesis holds: 2,141 orders, all succeed.
   - Hypothesis fails: 15,568 orders, each tried with every r = 1..K. None produces the target. So the hypothesis is sharp for this construction.
3. Command: python3 extras.py (output in extras.out).
   - Worked example: M = 2. The edges equal the report's `0-1 0-2 5-8 2-6 4-9 3-9 0-7 0-8 0-9`.
   - Coronas K_{1,k}, k ≤ 40: M = ⌊k/2⌋, all built.
   - Spiders with legs of length 2: the hypothesis holds exactly for odd k ≤ 40, and the construction succeeds for all of them.
   - Extra arm: 2,560 cases, 0 failures.
   - Coverage table reproduced: n = 15 gives 36 / 49 / 58, n = 18 gives 87 / 129 / 166. First uncovered: by D alone, n = 10 (b = 1, arms 2,2,1); by D plus an appended arm, n = 11 (b = 1, arms 2,2,2).
4. Command: python3 bsearch.py 13 (output in bsearch.out).
   - Breadth-first search of all buildable placements reproduces 1, 2, 4, 10, 26, 76, 224, 694, 2148, 6826, 21580, 69270 (n = 2..13).
   - Every D-covered (b, arms) has a buildable placement with c at 0 (consistency).
   - D is far from necessary for c at 0: 24 such trees at n = 13 are not D-covered; the smallest is b = 1, arms 2,2 at n = 8.
   - Spiders with 2, 4 or 6 legs of length 2 have no buildable placement with the centre at 0. So the odd-legs corollary cannot be extended to even k with the centre at 0, up to n = 13 (Observation).
5. Command: python3 reduction.py 12 (output in reduction.out).
   - The buildable set is closed under flip for n ≤ 12.
   - 1,521 non-hard Z* targets in leafy trees on n ≤ 12: for each, the smaller pair named by R1/R2/R3 is leafy (or K2), has a non-leaf root, and carries label 0 in a buildable placement; the target does too. 134 hard targets were skipped.
   - The literal R2/R3 placement operations (top, bottom, flip) land in the buildable set for all 3,185 source placements.
   - The closure of (K2, v) under R1–R3 has 2,047 rooted pairs up to n = 12, all caterpillars. This supports the remark "R1–R3 alone only ever produce caterpillars".
6. Command: python3 corona.py (output in corona.out). Coronas K_{1,k} with the centre at 0 have 3, 1, 1 buildable placements for k = 3, 4, 5, with no restriction on gap 0, and Theorem D's placement is among them. This agrees with starcorona.out.
