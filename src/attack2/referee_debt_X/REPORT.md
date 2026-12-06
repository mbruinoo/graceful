<!-- Helper hand-back, saved verbatim by the coordinator. -->

VERDICT: no gap found. The argument (steps 1-8 plus the new final statement) is correct for general k and D. There are small wording defects, listed at the end, and none changes the result. Code is in src/attack2/referee_debt_X/ (chk.cpp, conseq.py). Nothing else was touched and nothing was committed.

Conventions, used throughout. Step L is the placement of the bracket of length L. "After step L" there are L-1 unused labels (L=2k: 2k-1; each later step uses one). Birth debt counts used labels strictly between the feet, before the step. The new foot y is unused, so it is never counted.

STEP BY STEP

1. Correct.
- The cells strictly between p and y number L-1, and at most D of them are used.
- So at least L-1-D unused cells lie strictly inside the bracket.
- Of the L-1 unused labels after step L, at most D are therefore strictly outside.
- The first bracket is {0,2k}, with 0 outside, so it is fine too.

2. Correct.
- left(z) and right(z) count unused labels strictly below or above z. They are non-increasing because labels only become used.
- Child y = p+L: the unused labels below p and above y are outside the bracket, so left(p) <= D and right(y) <= D after step L.
- The mirror case is the same.

3. Correct.
- The centre c is a "parent" only when it is the used foot, so the mid is new.
- If c is new in some bracket (the mid is then the parent), or c is in the first bracket, that one bracket is excluded.
- At most one bracket is excluded, so c is the parent in >= k-1 brackets.
- If c is parent to the right at L1 and to the left at L2, then after step L* = min(L1,L2) we have left(c) <= D and right(c) <= D.
- c is used, so L*-1 = left(c)+right(c) <= 2D, i.e. L* <= 2D+1. This is correct.
- So all centre-parent brackets with L >= 2D+2 point the same way.
- Reflecting j -> 2k-j preserves growth placements and debts.

4. Correct.
- Centre-parent brackets have distinct lengths.
- At most 2D+1 of them have L <= 2D+1, so |A| >= (k-1)-(2D+1) = k-2D-2.
- For L in A the mid c+L is new at step L, so its tip bracket is placed strictly later, with l_L < L.
- right(x_L) <= D from step L on (step 2).

5. Correct.
- If the tip went right, then after step l we have left(x) <= D and right(x) <= D, and x is used.
- So l-1 <= 2D, i.e. l <= 2D+1.
- The l_L are distinct bracket lengths. At most 2D+1 of them are <= 2D+1, so n = |A'| >= |A|-(2D+1) >= k-4D-3.
- For l >= 2D+2 the tip is at x-l = c+L-l = c+r with r = L-l >= 1.
- The r are distinct because the tips are distinct vertices.

6. (P) Correct.
- The bracket {c+r, c+L} is placed at step l and has debt <= D.
- Take an integer L' with L-s < L' < L and L' in A.
- s <= l gives L-s >= r, so c+L' lies strictly inside (c+r, c+L). This uses the case s = l.
- s <= r gives L-s >= l, so L' > l. The mid c+L' was placed at step L' > l, which is earlier, so it is already used at step l. This uses the case s = r.
- Taking s = min(r,l) gives both conditions in either case.
- The counted mids are distinct labels from the endpoints (strict inequalities), so #(A ∩ (L-s,L)) <= D.

7. Correct.
- Suppose the intervals of L_1 < ... < L_j contain tau.
- Then tau < L_i for each i, and L_j - s_j < tau.
- So L_i lies in (L_j-s_j, L_j) for i < j, and L_i is in A' ⊂ A.
- By (P), j-1 <= D.
- Wording: "largest interval" must mean the interval with the largest right endpoint L_j, not the longest. The displayed formula is right, so this is only wording.

8. Correct.
- The interval (L-s,L) is contained in (r,L) ⊂ (0,2k), which has 2k-1 integers, and it has s-1 integers. This gives sum(s-1) <= (D+1)(2k-1).
- "At most 2x of the s-values are <= x": s <= x means r <= x or l <= x. Each of r and l is injective on positive integers, so each case gives <= x values.
- Let s_(i) be the i-th smallest and v = s_(i). Then at least i values are <= v, so i <= 2v and v >= ceil(i/2).
- Sum of ceil(i/2) for i <= n is (n/2)(n/2+1) for n even and ((n+1)/2)^2 for n odd. Both are >= n^2/4.
- So n^2/4 - n <= (D+1)(2k-1). Write n0 = k-4D-3.
- If n0 >= 2: f(n) = n^2/4-n is increasing for n >= 2, and n >= n0, so f(n0) <= f(n) <= (D+1)(2k-1).
- Since f(n0) = ((n0-2)^2-4)/4, this gives (n0-2)^2 <= 4(D+1)(2k-1)+4, hence k <= 4D+5+sqrt(4(D+1)(2k-1)+4). This is exactly the displayed inequality.
- If n0 < 2: k < 4D+5, so the inequality is trivial (the root is >= 0).
- The old report's case "n < 4" is not needed. The new final statement is right.

NUMERIC CONSEQUENCE. D integer with D < k/16 means D <= (k-1)//16.
- The inequality is monotone in D: a smaller D makes it harder to satisfy. I checked this for k < 400. It is also clear, since the left side rises and the right side falls as D falls.
- Analytic check, with real D <= (k-1)/16: k-4D-5 >= (3k-19)/4. The right-hand side satisfies sqrt(...)^2 <= (2k^2+29k+1)/4. The left square exceeds the right square iff k^2-230k+357 > 0, i.e. k >= 229.
- For k = 226..228, and as a cross-check for all k up to 2,000,000, exact integer arithmetic (conseq.py) shows the inequality fails for D = (k-1)//16. So D < k/16 is impossible for every k >= 226.
- The threshold is sharp: k = 225 with D = 14 satisfies the inequality (164 <= 164.15), while k = 226 with D = 14 violates it (165 > 164.5). The largest k not excluded is 225.
- So "D >= k/16 for every k >= 226" is correct as stated. It is not true for the 225 case, so the "226" is the best this inequality gives.

NUMERICAL TESTS. chk.cpp enumerates all growth placements of S(2^k) by depth-first search over (parent, direction), with first bracket {0,2k}. Every intermediate statement is tested with that build's own D.
- Build counts (not counting leg labels or first-bracket orientation): k=3..9 gives 6, 14, 32, 136, 520, 1734, 10184. Multiplied by k!*2 this matches the report's 72 / 672 / 7680 for k = 3, 4, 5.
- Statements tested per build:
  - (1) unused labels outside <= D at every step
  - (2) left/right bounds for parent and child
  - (3) centre same direction for L >= 2D+2; min(L1,L2) <= 2D+1 with both sides <= D and sum = L-1
  - (4) centre is parent >= k-1 times; |A| >= k-2D-2; mid born right; right(x_L) <= D; tip later
  - (5) tip right implies l <= 2D+1; l >= 2D+2 implies tip left at c+r with r > 0; distinct l and r; |A'| >= k-4D-3
  - (6) counted mids strictly inside and used before step l; (P)
  - (7) each tau in <= D+1 intervals
  - (8) intervals inside (0,2k); sum(s-1) <= (D+1)(2k-1); #(s<=x) <= 2x; sum s >= n^2/4; n^2/4-n <= (D+1)(2k-1)
  - final inequality
- Result: 0 failures for k = 3..9. The k = 10 run was stopped after about a minute and not completed, so k = 9 is the largest checked.
- Non-vacuity: at k=8, (P) was tested nontrivially 2318 times, and "tip right implies l <= 2D+1" 948 times.
- The final inequality is only a weak check at these sizes, as the report says. Steps 5-8 are mostly tested on builds with small n.

WORDING DEFECTS (not mathematical)
- Step 7 "largest interval" should read "the interval with the largest right endpoint".
- Step 4 should say explicitly that "parent" means the used foot, so the first bracket and the one bracket where the centre is born are excluded.
- Step 5 should add one line saying why r_L > 0 (l < L).
- Step 8: drop the "n < 4" case, since the 4D+3+sqrt(8k(D+2)) form is not needed. The new displayed inequality is the exact one.
