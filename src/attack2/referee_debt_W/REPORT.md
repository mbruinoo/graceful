<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Verdict: gap found (repairable).** Steps 1–7 hold as written for every k and D. Step 8's counting holds too. The gap is in the last line: the stated final inequality does not give the stated number. From k ≤ 4D+3+√(8k(D+2)) you only get D ≥ k/16 for k ≥ 306, not k ≥ 226. That inequality also gives D ≥ 0 at k = 18, not the D ≥ 1 the report says. Both of the report's numbers come from a sharper inequality that step 8 does prove. The fix is to state that sharper inequality. The lower bound itself, "debt grows linearly, constant ≈ 0.067k", stands.

**Step by step** (D = largest birth debt; "parent" = the foot already used; the first bracket {0, m} has no parent)
1. **Correct.** After step L there are exactly L−1 unused labels. A bracket has L−1 cells strictly inside and at most D of them are used, so the unused labels outside the closed bracket number exactly its birth debt, which is ≤ D. "Outside" has to be read *after* the step. Before the step, the new foot y is itself unused and outside.
2. **Correct.** left(z) and right(z) only fall because the set of unused labels only shrinks. Parent p with child p+L: the unused labels below p are outside the bracket, so left(p) ≤ D. The unused labels above y are outside, so right(y) ≤ D. The mirror case is the same.
3. **Correct.** Only brackets where the centre is the parent are used. If the centre is the new foot (child of a mid) or an end of the first bracket, that bracket simply isn't counted, so nothing is lost. After step L = min(L₁, L₂), left(c)+right(c) = L−1 ≤ 2D because c is used.
4. **Correct, one line missing.** The centre is born exactly once: either in the first bracket (if that is a centre–mid bracket) or as the child of a mid. So exactly one of its k brackets has the centre not as parent, and "at least k−1" holds (it is exactly k−1). At most 2D+1 of those have length ≤ 2D+1, so |A| ≥ k−2D−2. Missing line: the mid x_L is new at step L, so its tip bracket was not placed earlier. The tip is a leaf and has no other bracket, so at step ℓ_L < L the mid is the parent and the tip is the child.
5. **Correct.** If the tip went right, after step ℓ we have left(x) ≤ D, and right(x) ≤ D since step L, so ℓ−1 ≤ 2D. The ℓ's are distinct, so at most 2D+1 members of A have ℓ ≤ 2D+1, which gives n ≥ k−4D−3. Then r = L−ℓ > 0, the r's are distinct (distinct tips) and the ℓ's are distinct (distinct steps).
6. **Correct.** The key identity is L − s_L = max(r_L, ℓ_L). So L′ ∈ (L−s_L, L) gives both of the following, in either case s = r or s = ℓ:
   - L′ > ℓ_L, so the mid c+L′ is already used at step ℓ_L.
   - r_L < L′ < L, so that mid lies strictly inside {c+r_L, c+L}.

   All mids of A are to the right of c (after the reflection in step 3). This range is the tight one.
7. **Correct.** "Largest interval" must mean the one with the largest L, not the longest. For i < j, τ < L_i < L_j and τ > L_j − s_j, so each L_i lies in (L_j − s_j, L_j).
8. **Counting correct; final algebra not.**
   - The intervals lie inside (0, 2k) because L−s = max(r, ℓ) > 0.
   - "At most 2x of the s-values are ≤ x" is correct: s ≤ x forces r ≤ x or ℓ ≤ x. So the i-th smallest s is ≥ ⌈i/2⌉ and Σs ≥ n²/4.
   - n²/4 − n ≤ (D+1)(2k−1) is correct.
   - The stated weakening k ≤ 4D+3+√(8k(D+2)) is *valid*. It needs no monotonicity: n ≤ k gives n² ≤ 4k + 8k(D+1) − 4(D+1) ≤ 8k(D+2), and k−4D−3 ≤ n. The "n < 4" case split is unnecessary.
   - But this weakening loses the numbers. Example: k = 305, D = 19 satisfies it, since 4·19+3+√(8·305·21) ≈ 305.36, yet 19 < 305/16. The last k where it allows D < k/16 is **305**.
   - The asymptotic constant α = (2−√3)/4 ≈ 0.06699 (from 1 = 4α + √(8α)) is right.

**Repair.** Let t = k−4D−3.
- If t < 2, then k ≤ 4D+4.
- Otherwise use that x²/4 − x is increasing for x ≥ 2, so (t−2)² ≤ (n−2)² ≤ 4(D+1)(2k−1)+4.

Corrected final inequality:
**k ≤ 4D + 5 + √(4(D+1)(2k−1) + 4)**

It gives:
- D ≥ k/16 for all k ≥ 226 (the last k allowing D < k/16 is 225);
- D ≥ 1 at k = 18;
- the same constant (2−√3)/4 ≈ 0.067.

The alternative is to keep the stated inequality and change "k ≥ 226" to "k ≥ 306" (or k ≥ 328 by the real-variable algebra). Side remark: in A′ every ℓ is ≥ 2D+2, so the "2x" count can be sharpened. That is not needed for the repair.

**Numerical checks.** My own label-level enumerator lists every growth placement once, as an edge set. It tests each intermediate statement with the build's own D:
- S0: unused = L−1.
- S1: unused outside = birth debt ≤ D.
- S2: the far side of the parent and the side beyond the child stay ≤ D at all later times.
- S3: both directions, and a single direction above 2D+1.
- S4: the centre is parent ≥ k−1 times; |A| ≥ k−2D−2; ℓ < L; right(x_L) ≤ D.
- S5: tip right ⇒ ℓ ≤ 2D+1; r = L−ℓ > 0; r and ℓ distinct; n ≥ k−4D−3.
- S6: (P), plus a direct check that each counted mid is used and strictly inside.
- S7: coverage ≤ D+1.
- S8: intervals inside (0, 2k), Σ(s−1), the 2x count, Σs ≥ n²/4, n²/4−n, and both final inequalities.

| k | builds | failures |
|---|---|---|
| 3 | 6 | 0 |
| 4 | 14 | 0 |
| 5 | 32 | 0 |
| 6 | 136 | 0 |
| 7 | 520 | 0 |
| 8 | 1,734 | 0 |
| 9 | 10,184 | 0 |
| 10 | 59,216 | 0 |
| 11 | 316,602 | 0 |

- The k = 3, 4, 5 counts match `lemmas.py`'s 72 / 672 / 7,680. That script counts each labelling 2·k! times.
- The least D found is ⌊k/3⌋ for k = 3..11, which agrees with the report's table.
- (P) is attained with equality in some builds for every k ≥ 4, so step 6 cannot be tightened in general.
- At these sizes k−4D−3 ≤ 0 in every build, so steps 5–8 are tested for consistency, not for strength. Nothing small can test the large-k numbers; those rest on the algebra above, checked by `thresholds.py`.

Files are in /home/user/graceful/src/attack2/referee_debt_W/:
- refcheck.cpp — build with `g++ -O2 -o refcheck refcheck.cpp && ./refcheck k`
- thresholds.py

Nothing was committed and nothing else was edited.
