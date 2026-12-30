# Referee A: the two small-shape rules (WRITEUP.md, part C of src/zeronode)

## Verdicts
1. **Centres 2 apart: stands.** (One optional added line, below.)
2. **Star against a node with two legs of 2: stands.** (The "free systems force N even" step is printed by `legs.py` but not checked by it; it is checked here by hand.)

No counterexample found by exhaustive search.

## Rule 1, step by step
* Ends: u = 0, m = N. The other choice (u = N, m = 0) is the image under x -> N - x, so both are covered.
* Leaf numbers equal leaf lengths; the rest C has b+1 numbers; {N-y} with {|c-y| : c in C, c != y} equals C. Correct, so z -> |z-y| is a bijection from C minus y to C minus (N-y).
* Chain: a bijection of this kind is one path from N-y to y plus cycles. No cycle goes above y; the path steps down by y there. One case is only implicit: N-y < y. The path then starts below y and stays below y, so it never reaches y: impossible. Suggested line: "Below y the path can never reach y, so N - y >= y and N - y = ky." k = 1 (N-y = y) is a path of no steps and is fine.
* R = C minus the chain lies in 1..y-1, closed under z -> y-z, size r = b+1-k. Existence: 0 <= r <= y-1 with y even or r even. Correct.
* Converse: the complement of C has N-1-(b+1) = a numbers, and v = y is in C because k >= 1. Correct.
* Prime N: y = 1, r = -a < 0. Correct.

## Rule 2, step by step
* N = a+5 is the top number; u = 0, m = N (the other choice by x -> N - x). The set equation {p,q,r,s} = {N-p, N-r, |p-q|, |r-s|} is exactly the condition; 24 matchings x 4 signs = 96 systems, and the rows in `legs.py` encode them correctly.
* Repeated numbers: solved systems are filtered for four distinct values strictly inside (0,1).
* The 7 systems with a free unknown each have a row forcing N even with integer unknowns (p = N/2, or q+s = N/2, or q = N/2 - s, or q+r = N/2 with p+r = N, or s = N/2 with p = 0). The first also has p = r, so it has no solution with distinct numbers. So none applies for N odd.
* Of the 10 solved solutions, all but (1,4,3,2)/5 and (3,2,1,4)/5 contain a denominator forcing N even. So a even needs 5 | N, that is 10 | a; (t,4t,3t,2t) checks.
* a odd: (N-2, N/2-1, 2, 1) checks for N >= 8 (distinct since N/2-1 > 2); N = 6 has {1,2,3,5} (p=1, q=2, r=3, s=5).

## What was run (own programs, `shapes_check.py` not opened; in the session scratchpad, not kept)
* `r1.cpp`: u = 0, m = N, every y, exact-cover backtracking over leaf numbers and lengths, then compared with the rule. 1 <= a, 0 <= b. All a, b <= 30: no mismatch. Then a, b <= 100 in four shards: three finished (7,575 pairs, no mismatch); the fourth was stopped by the time limit, having printed no mismatch and 12 search time-outs (first at a = 81), all where the rule says no. Those are not checked.
* `r2.cpp`: every ordered quadruple p, q, r, s, for every a from 1 to 200: no mismatch.
* `legs.py`: re-run, output as used above.
