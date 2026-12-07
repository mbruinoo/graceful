<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE REPORT: src/attack2/explore/topblock2/REPORT.md (top blocks of k legs of length 2 at offset m)

RESULT FIRST
No gap found in anything checked. All five families are valid for every m tested. The compositions (C1, ladder wrapper, C2) behave exactly as stated. Lemma N, the zigzag necessity, the k = 2m+1 structure and the hole obstruction D all agree with exhaustive and CP-SAT checks. Lemma N, C1 and C4 follow line by line. There are a few places where the text is imprecise as written, but none changes a result (listed at the end).

All code is my own, in src/attack2/referee_topblock_YY/. I did not read or reuse the helper's code. No binaries or __pycache__ are left there. The C++ enumerator was compiled to /tmp/claude-0/enum.
- tb.py: the definition checker, B1..B5, split test, insert_hole and cap.
- t1.py, t2.py: the family and composition tests.
- enum.cpp: exhaustive enumeration.
- hole_cpsat.py, lemmaN_cpsat.py: CP-SAT checks.
- zz_table.py: the zigzag divisibility table.

The validity check is from the definition: the 2k labels u, v are exactly m+1..m+2k, the 2k numbers u and |u−v| are exactly m+1..m+2k, and |u−v| < u on every leg. The checker also rejects u = v and requires k ≥ 1.

(1) EXPLICIT FAMILIES. No gap found.
- Every family was checked from the definition for every m = 1..200 (B3 for odd m only). That is 200 blocks each for B1, B2, B4 and B5, and 100 for B3. The leg count matched 2m+1, 2m+2, 3m+2, 4m+1 and 4m+2 in every case. There were 0 failures.
- I read "X points to Y" as v = X, x = Y, u = v + x for a sum leg, and as v = u + x for a difference leg. That reading is consistent throughout.
- B3: I tried both rotation amounts r = (m+1)/2 (REPORT body) and r = (m−1)/2 (addendum), with sigma(c) = ((c−1+r) mod m)+1. Both are valid for all odd m ≤ 199. The two are inverse rotations, so they give the same set of sums. This is not a discrepancy. For m = 1 the "rotation" is the identity, so z_1 is a loop (v = x). That is allowed by the definition and the block is valid.
- B4 has a loop at 3m+1. B2 (the closing edge) and B3 (difference legs) use difference legs with x < u, as stated.
- Ambiguous as written, but only by omission:
  - The index ranges are not stated for the Y_j → X_{j+1} legs of B2 (j = 1..m), for B3's X_i legs (i = 1..m+1) and B4's legs (i = 1..m), or for the domain of π in B5 (1..2m+1). Each natural reading works.
  - B3 for even m is not claimed.
  - The addendum says r = (m−1)/2 while the body says (m+1)/2. Both work (see above).
- Which splits the families have (a split T has [a>T]+[b>T] = [c>T] for every leg equation a+b = c), computed over all T in [m, m+2k], for m = 1..40:
  - B1, B3 and B4 have only the trivial top split T = m+2k.
  - B2 (ladder) has exactly T = 2m+1 plus the top. This matches the claim.
  - B5 has exactly T = 3m+1 plus the top. This matches the claim.

(2) COMPOSITION RULES. No gap found. I implemented C1, the ladder wrapper and C2 from their statements only.
- C1, hole insertion (S block at offset m, T a split of S, H any block at offset T; add 2j above T and put H on [T+1, T+2j]):
  - 7506 inputs, taking S from all my enumerated blocks for m = 1..3, k = 2m+1..9 plus the families, every split T of S, and H from the families plus enumerated blocks at offset T ≤ 3 (all j ≤ 40). All results valid, and the claimed new split T+2j is present in every case.
  - 397 family × family compositions for m ≤ 20, all valid.
  - 108 iterated compositions, all valid.
- Ladder wrapper (ladder with H at offset 2m+1, k ≥ 6m+5):
  - 75 cases for m = 1..15, with H from every family at offset 2m+1.
  - Every H available had j ≥ 4m+3, so the wrapper never saw an H it could not accept.
  - The ladder has split 2m+1, as claimed.
- C2, ladder cap (S block with split T; shift labels above T by T+1, add ladder X = [T+1, 2T+1], d = m+2k+T+2, Y = [d+1, d+T+1], sums [d+T+2, d+3T+2]):
  - 4415 inputs: all enumerated blocks (m = 1..3) at every split, and families for m ≤ 15 at every split. All valid.
  - Every result has k+2T+2 legs and the claimed split 2T+1.
  - The closing difference edge needs inner label d, with v = d+T+1 and x = T+1. The report never says this explicitly; I inferred it, since d is otherwise an unaccounted label.
- Negative controls: with T not a split, C2 was valid in 0 of 60374 tries.
- Not tested: C3 (anchor/triomino) was not required, so I did not test it.

(3) EXHAUSTIVE ENUMERATION. No gap found.
- My enumerator scans labels upward. Each label is outer or inner. An inner label u makes a sum leg v+x = u, or a difference leg v = u+x with x < u. It enforces that each outer label is used once as v and once as x. For every block it also checks for a hole.
- Block counts for m=1: 0 for k ≤ 2; 2, 2, 4, 22, 75, 260, 1808, 8941, 56132 for k = 3..11. For m=2: 6, 18, 20, 200, 1051, 3130, 30859 for k = 5..11. For m=3: 28, 42, 368, 1902, 8342, 79216 for k = 7..12.
- m = 3 for k = 13 and 14 did not finish. Machine CPU was shared. I killed those runs.
- Lemma N: no blocks for k < 2m+1, with m = 1..3 for every k up to 2m and m = 4..6 for k ≤ 2m. CP-SAT with no hole constraint gives UNSAT for k = 2m−1 and 2m, m = 1..8.
- At k = 2m+1 every block has O = [m+1, 3m+1] and every leg has v < u. That is the full counts 2, 6, 28, 244, 2544 and 35600 for m = 1..6, with no exceptions.
- Zigzag-only (all legs sum legs), exhaustive for m = 1..5 (k up to 10 for m = 1, 2 and k up to 11 for m = 3, 4, 5):
  - Necessity: every zigzag-only block has 3 | k(2m+2k+1). No violations.
  - Sufficiency in that range: whenever 3 | k(2m+2k+1) and k ≥ 2m+1, a zigzag-only block exists. For example m=1: k = 3, 6, 9 have 2, 12, 588 and k = 5 has 0 (65 is not divisible). So divisibility is sufficient in the tested range. The report says necessity only, which is correct. It also notes sufficiency is an Observation.
- Hole obstruction D (no block with k ≤ 4m+2 contains, on a sub-interval of labels, a top block at a higher offset):
  - Exhaustive enumeration found no hole in any block for m=1, k ≤ 10 (4m+2 = 6), m=2, k ≤ 11 (4m+2 = 10), and m=3, k ≤ 12 (4m+2 = 14, so m=3 is not fully covered by enumeration).
  - CP-SAT (hole_cpsat.py) covers the whole range. A hole is a pairing of the labels on [h+1, h+2j] among themselves with all numbers > h, and j ≥ 2h+1. For m = 1..8 and every k in [2m+1, 4m+2], every (h, j) is UNSAT: 1, 7, 21, 46, 86, 143, 221, 323 cases, no unknowns. The m = 9 run was not finished.
  - Sanity: the same code finds the hole at m=1, k=11, (h, j) = (3, 7).
  - Extra: no hole exists for 4m+3 ≤ k ≤ 6m+4 in the cases checked (m=1, k = 7..10; m=2, k = 11..16; m=3, k = 15..20). The first hole at m=1 is k = 11 = 6m+5, exactly the wrapper threshold. The bound 4m+3 in D may not be tight. This is an Observation only.

(4) PROOFS LINE BY LINE
Lemma N (A1). No gap found. Every step follows.
- Pair each leg as a < b. The differences b−a are the x's, and the x's form exactly O. This follows because the numbers u and x partition the labels and the u's are the inner labels; the report says it only implicitly.
- ΣO = Σb − Σa ≤ k² (take b from the top k labels and a from the bottom k). This follows.
- ΣO ≥ the sum of the k smallest labels = km + k(k+1)/2. This follows.
- k² ≥ km + k(k+1)/2 gives k ≥ 2m+1. The algebra is correct. The argument does not use x < u.
- Equality case: both inequalities are tight. So O = the bottom k labels [m+1, 3m+1] and the b's are the top half. Every leg joins a bottom label to a top label and each outer label is the lower one, so v < u. Exactly as claimed.

C1 (hole insertion). No gap found.
- Equation a+b = c cases: all three below ≤ T, unchanged. One summand above T and c above T, both sides gain 2j. Two summands above T is excluded since then [a>T]+[b>T] = 2 > 1. Summands both ≤ T with c > T is excluded since the left side is 0 and the right side is 1. All steps follow.
- The label and number tiling follows from the same relabeling applied to the three roles (u, v, x) together. H lives on [T+1, T+2j] and is disjoint from the shifted part.
- x < u survives. This is the report's remark that x > T forces u > T.
- The new split T+2j is stated without proof. It follows at once from the same equations.
- Hidden hypothesis, not stated: T ∈ [m, m+2k].

C4 (reduction theorem). No gap found. The induction follows.
- Strong induction on k over all m. For k ≥ 6m+5, take the ladder with split 2m+1 plus H at offset 2m+1 with j = k−2m−2. Then j ≥ 4m+3 = 2(2m+1)+1, so (2m+1, j) is within Lemma N's range, and j < k, so it is covered by the hypothesis. The window must hold for the offset 2m+1 too, which is covered by "window for every m". Verified numerically as the ladder wrapper above.
- The base cases k = 2m+1 and 2m+2 are B1 and B2, which are proved. They are not named in C4's proof but are needed. The reverse direction (full statement implies window) is trivial.

MINOR PRESENTATION ISSUES (none changes a result)
1. C2 never names the closing inner label d.
2. B3's rotation amount differs between the body and the addendum, but both are valid.
3. Index ranges in B2, B3, B4 and B5 are implicit.
4. C4's proof omits its base cases.
5. A1 uses "O = the set of x's" without a sentence of justification.
