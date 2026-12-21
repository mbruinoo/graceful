# Expected before, actual after

Class A, v on slot 0, u on the last slot. U = universal line (every leaf orbit other than the spares peels last), as in `src/laststep`.

## 1. Edge-rooted view (`edge.cpp`)
Edge-rooted tree (T, v, u): u is a child of v and both stay on the ends. A same-ends step takes out one leaf y (or a true pair) other than u.
Expected, trees with j >= 2 spares (u counted if it is a leaf), to 12 dots: about 60 % of all (T, v, u) with a line have a U-line.
The same-ends E1 holds for most but fails for some (T, v, u) by 10 dots, since the best smaller line may need another far end.
For every (T, v) some u still works. The number of working (y, smaller line) pairs is mostly well above 1; exactly 1 for under 10 % of
the triples at 12, and there the tree is tight (few lines at all). So fixing u does not force the choice.
Actual (12 in 1 s, 14 in 34 s): a U-line exists for 1,596 of 1,626 triples at 12 (98 %, expected 60 %: far too low). Same-ends E1 fails first at 10,
`([(())(()()())]()())`, and for 8 of 1,596 at 12, 25 of 11,178 at 14. For (T, v) some u with a same-ends step exists for all to 12, and is missing for 2 of 1,842 at
13 and 2 of 4,766 at 14. Exactly one working pair: 21 of 1,596 at 12, 66 of 11,178 at 14. So fixing u does not force the choice, and it kills the
same-ends induction. Side remark found on the way: a spare on the far end is only a bracket over everything, so "U-line with a spare on the end, j spares" = "U-line, j - 1 spares".

## 2. The bare-dot step (`step.cpp`)
For all (T, v, y) with j >= 2, y not a spare, y the only leaf on its dot w. Case A: w is a leaf of T - y. Case B: w has other children, none a leaf. Case C: sibling.
A step = U-line of T - y (or of T - y - spare, or of T - y - another leaf) to U-line of T.
Expected: A step exists for all (T, y) but very few to 12 (laststep: Ey fails once at 11 and once at 12), and all failures are case A or B. Single inserts alone
leave 5 % of (T, y) uncovered in case A, fewer in case B; pairs with a spare cover all but the few.
Where y goes: beside w most often; the count k of brackets over the gap is small (0 to 2).
Survival rule (derived by hand from T1 before running): after y goes in at a port of w, a leaf l that peeled alone still does iff exactly one of these
holds: the gap lies under l's bracket; l lies under y's bracket. Expected 0 violations.
Actual (13 dots, 5 s): survival rule 929,892 checks, 0 bad. (T, y) without any universal step: A 0, 1, 1, 3 at 10 to 13; B none; C 2 at 13. Single inserts cover 90 % of A, 98 % of B at 13.
Pair with a spare: not enough in 5 (T, y) of A at 10, 9 at 11, 27 at 12, 54 at 13. So the partner sometimes has to be another leaf.

## 3. Rules for y (`rules.py` on the output of `step 14`)
Each rule picks a leaf y from (T, v) alone, ties all allowed; it dies if one tied choice has no universal step.
Expected: as so few (T, y) fail, most rules live to 12. "Deepest leaf", "leaf whose parent has most leaves" and "leaf on the heaviest branch" die at 11 to 13 on
the failures seen, where the bad y is the tip of a leg of length 2 beside another star; "nearest to v" dies there as well. "Smallest sibling group last" may live to 14.
Actual (`step 14`, 28 s): 14 failing (T, y) (11 A, 3 C), on 10 of 7,801 rooted trees. Case B never fails (5,407 cases on 5 to 14 dots).
But on 4 rooted trees, 2 at 13 and 2 at 14, EVERY leaf fails, so every rule for y dies there and E1 with a non-spare leaf **Fails** at 13. Not expected.
The rules that die only there: walk down the heaviest child each time; parent with most children; case B else parent with most leaves.
Rules for single inserts only die at 8, for single-or-with-a-spare at 9 or 10.

## 4. What makes a single insert keep the line universal (`rowgen 12`, `mine.py`)
Expected: success depends mostly on y sitting beside w and on few brackets over the gap.
Actual (96,556 attempts; a first version mislabelled trees, wrong spare counts, fixed): the reverse on brackets. Success is near certain when almost ALL brackets pass
over the gap: y beside w (length 1) keeps U in 96 % (A) and 97 % (B) of cases, against 44 % and 64 % otherwise.
Reason found by hand: if every bracket passes over the gap (a throat), the survival rule loses no single peel, and no pair without w.
Expected next (`throat.cpp`): 0 violations of that; the rest of the 4 % is a broken symmetry or a pair with w. Universal lines with a throat beside w exist for 30 to 40 %
of (S, v, w) at 12, falling with n.
Actual (14 s to 13 dots): 26,032 throat steps from universal lines, 0 violations; 24,902 stay universal, all 1,130 others lose only a symmetry, and w is never in a pair (argued afterwards).
Dots w with a throat beside them: 43 % of (S, v, w) at j = 2, 45 % at j >= 3, NOT falling with n (13 dots). With a universal line: 40, 37, 34, 32, 31 % for j = 2 at 9 to 13: falling slowly.

## 5. A family closed under the rule's step (`closure.cpp`)
Fix a rule for y. P+ = the largest family of universal lines with: if y is the rule's leaf of T, every P+ line of T - y extends by y to a P+ line of T. Computed backwards
from N dots. FREE = the step may bring one new spare along with y. Expected: P+ is empty for most T three steps before the horizon, for each rule; FREE gains one or two steps.
Actual (12 dots, 11 s): worse than expected. Without free spares P+ is empty on every tree of 8 dots (heavy, tall) and of 5 dots (light) at horizon 12; with a free spare it is empty at 4 or 5 dots.
So for these rules NO property P+ that implies "universal" can have "every P+ line of T - y extends to a P+ line of T", whatever its wording.

## 6. Case B at 30 and 50 dots (`bigB.cpp`, from `climbbig.cpp`)
The survivor: "y the only leaf on a dot w that keeps other children: some universal line of T comes from a universal line of T - y by y alone or with one more leaf".
Search for one line L of T with L par-universal and L - y graceful and par-universal (static peels). Expected in 40 s per tree: 30 dots, 20 of 30 random, 6 of 10 lobsters, 6 of 10 spiders; 50 dots, 0 to 2 of 8.
Actual at 15 (6 min): case B **Fails** once, `(()()(((([](((()))))))((()))))`; case A 17 failures, C 1. No tree on 15 dots has every leaf failing.
E1 with every leaf allowed, spares too (`e1 14`): **Fails** at 13 on two trees, `(()()((())(()()()()()())))` = F(2;1,6) and `(()()((((((())(()())))))))`; holds on 14. laststep had it to 12.

## 7. How far down is the nearest universal line? (`e1.cpp`, gap) And F(2; 1, b) for more b (`check.py`)
gap(T) = least number of moves from a universal line of T back to a smaller universal line. Expected: 2 on the two trees of 13; never above 2 to 14.
Expected: F(2; 1, b) has no universal step for every even b from 6 on, checked to 10.
Actual (7): gap 1 for all but the two trees at 13, where it is 2 and 4 (worse than expected); all 4,766 trees at 14 have gap 1. F(2; 1, b) has universal steps for b = 3, 4, 5, 7, 8, 9, 10, 12:
only b = 6 fails, so the failure is sporadic, not a family. `check.py`, separate code, agrees on b = 6.
Actual (6): 30 dots, 25 s per tree: random 4 of 12, lobsters 7 of 12, spiders 9 of 12, all re-checked by `chkB.py`. Fewer random ones than expected. 50 dots: 0 of 4 in 50 s. All undecided, not failures.

## 8. The one-spare exceptions (`exc.cpp`)
(Asked for by the helm session; counts 1, 0, 0, 0, 3, 1, 7, 2 at 8 to 15 were known, from laststep.) Expected: all have one branch at v, a bare stem to a dot c, and c carries exactly two unequal parts, one of them a short leg.
Expected at 15: the two trees have the same shape. As a family it is not finite, but F(1; 1, b) with b even is the only infinite strand visible.
Actual (8): shape right for all 12 to 14 dots (15 pending). Strands: star D(L; a, b) and hook H(L; a, b), and only L = 1, 5, 6, 7 seen to 18 dots. Explicit two-spare lines exist for L = 1.
Not expected at all: the hook with L = 5, a = 1, b = 4 and TWO spares, 17 dots, has no universal line. Confirmed by `allgr` + `nouniv.py` (3,497 graceful lines, 50 buildable, 0 universal).
## 9. Neighbours of that tree (`excfam.py`, `fam`), 2 spares to 21 dots and 3 spares to 20
Expected: more failures with two spares, all hooks with L = 5 and a odd, b even; none with three spares. LAST never fails.
Actual (9): 445 trees with 2 spares to 20 dots: only the 17-dot hook fails, plus b = 8 at 21 dots. NOT none for three spares: the same tree with 3 spares fails at 18 (confirmed by separate code), b = 8 at 22. With 4 to 7 spares
(19 to 22 dots) it has universal lines. b = 6 (19 dots, 2 spares) is fine. LAST never fails. If the rest only has to be graceful, not buildable, both trees have universal lines (114 and 246).
