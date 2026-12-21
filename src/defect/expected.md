# Expectations written before each run (compare in WRITEUP)

1. `dlines m 99` (all lines): totals must be Cayley m^(m-2); graceful counts 4, 12, 40, 164, 752, 4020, 23576 (README §4).
   Guess: defect-1 lines outnumber graceful ones by a factor about m; most defect-1 lines (over 80%) are repaired by one
   swap or one shift; lines with defect >= 1 and no improving swap/shift exist from about m = 6, rare (< 1%).
   Result m <= 9: totals and graceful counts match. Defect-1 lines are 6 to 44 times the graceful ones (m = 5..9; not about m).
   One-move repair share falls with m (97, 78, 60, 46, 35 % for m = 5..9): the guess "over 80%" was wrong from m = 6.
   Lines with no improving swap/shift exist at defect 1 from m = 5 and at defect 2 from m = 8.
2. `dlines m 99 two`: guess that every defect-1 line is within two swap/shift moves of a graceful line for m <= 9.
   Result: holds to m = 7, fails at m = 8 (290 lines).
3. `basins m` (components of the defect <= 1 set under swap/shift): guess that for every tree the defect <= 1 lines
   form one component (so a walk that never goes above defect 1 can always reach a graceful line), m <= 10.
4. `bigrepair N 20 seed 2 STEPS` (random trees, graceful line of T - leaf plus the leaf on top, then repair):
   guess at N = 30: distance <= 2 for about a third, a walk capped at defect 2 succeeds for nearly all others within
   10^7 proposals; at N = 50 the walk succeeds for about half.
   Result: basins m 1 -- the guess fails at m = 8 (one tree, the spider with legs 1, 3, 3: two isolated defect-1 lines).
   Added after that result: guess that with defect <= 2 allowed the set is connected for every tree. Result: holds m <= 10.
4b. `lf m`: guess that d grows roughly like j/2 along a build and that the bound d <= j is never attained beyond j = 2.
   Result: d is at most min(j, max(1, k-1)); d = j occurs up to j = 4 (m = 10, 11). The guess was too pessimistic in
   the middle and too optimistic at the end.
5. `chaindef` on class-N dead lines: guess that best completions have defect 1 or 2, growing with r.
   Result: defect <= 1 for all but 3 lines (n <= 12); with r >= 2 about half or more have defect 0.
   bigrepair result: N = 30, distance <= 2 for 3 of 20 (guess: a third -- too high); the capped walk succeeded on all 17
   others (as guessed) but moved almost every dot; N = 50, 5 of 7 (13 trees without a line of T - l from the annealer).
