<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee LL: why44/PROOF.md (Theorem W for spiders (L,2,1))

**Verdict: I found no gap.** Every lemma, case and sub-case in §1–§4 follows, and I re-derived each one by hand. Each claim that can be tested on actual deals held for every deal with 3 ≤ L ≤ 200, which is more than the 120 asked for. My own computations reproduce the candidate count, the 44 alive classes and the period comparison. I found only minor wording and completeness points (listed at the end); none of them affects the argument.

Code is in `/home/user/graceful/src/attack2/referee_why44_LL/`: `enum.cpp`, `spiralall.cpp`, `stabcheck.py` and `rows_ll.py`. I edited no other file, and left no binaries or `__pycache__`. I read no other referee report.

### §1 Window lemma: follows
- **(a) and (b) follow.** The gap decomposition of (D, m] is exact. "Outside holes" means exactly the members of U that are never visited. U also contains the labels visited later (the free labels), so Correction 4's wording is the right one. Every member of U lies in exactly one enclosing interval, and (D,m] ∖ {d_1..d_{k−1}} = S ∩ (D,m].
- **(c) follows.** I recounted it for k even and k odd.
- **(d) and (d′) follow.** I re-derived δ = 1 + B − A and δ = A′ − B′, with ranges [−1,3] and [−2,2]; the two counted sets are disjoint and exclude u.
- **(1) and (2) follow.** (1) holds at every alternating prefix, including k = L.

### §2 Alternation for m ≥ 479: follows
- **(F1), (F2), (F3) follow.**
- **§2.2 (turn at lo) follows, steps 1–8.** I recomputed y, y ± d_{k+4} and the bound u_3 > u_1. One step is tacit: step 7 needs p_2 > 1. It is true: if k = 2 then p_2 = D ≥ 12, and if k ≥ 4 then p_2 ≠ 1 because 1 is unvisited.
- **§2.3 (turn at hi) follows.** U = {q, r} and m = lo + hi + 2. δ(q) = 0, so σ(q) = 3D − 4. Then 3D − 4 < hi ≤ 2D gives D < 4.
- **Every way the walk can continue after the first turn is covered.**
  - D ≥ 12: by (1) the walk has at least 9 more steps. Each branch is ruled out: r below or above q, y on either side of W, step k+4 up or down.
  - D ≤ 11: F1 and f = 1 force the walk to end at q.
  - D = 1 cannot occur, because there is no length below 1 for step k+1.
- **§2.4 (D ≤ 11) follows.**
  - (i) gives lo ≥ (m−14)/2 and hi ≤ (m+15)/2.
  - (ii), the shadow bound 5D+2, is correct. The true distance bound for the second free label is 2D−3, so the stated 2D−2 is safe.
  - **Claim K, recomputed:**
    - The conditions are m > 2K+14, m > 3K+1, m > 4K+17 = 245 (so that b > hi) and m > 5K+4 = 289.
    - The binding one is 4K+4 = 232 < (m−14)/2, which gives m ≥ 479 (at m = 479, lo ≥ 233).
    - The step "b + e > m" in case σ(a) = b is not derived in the text. It needs m > 6K+5 = 347, which m ≥ 479 implies.
  - **(iv)–(vi) follow.** f = 1, the walk ends at q, and D = 5 − s.
  - **(vii) D = 2:**
    - e = 3 follows.
    - (α) and (β) give σ ≤ 12 < lo − 2, so a ≤ 12, against Claim K.
    - (γ), interior hole a: I recomputed all four rows of the table. The entries are correct, and the bounds 66, 78, 40, 28 hold even with the coarser estimates used. So (γ) needs only m > 78.

### Threshold and coverage (iv): no off-by-one
- L ≥ 476 is the same as m ≥ 479.
- C1 covers L ≤ 475 (m ≤ 478), so nothing falls between the hand proof and the search.
- The certificate threshold, m > 88 for C2b or m > 288 for C2a, is below 479.

### §3 Reduction and stabilisation (v): sound
- **Lemmas 3.1, 3.2 and 3.3 follow.** 3.2's three cases and its count criterion for sides are correct; the core-hole range is [−2,3] and the core shadow is at most 3.
- **The reduction to candidates is complete.** Every spiral deal fixes a side pattern, a bijection π (the shadows are distinct), a sign ε and a defect vector in the tight box.
- **Lemma 3.4 follows.** On each class, all quantities are affine in m, and a decision tree followed past its largest recorded root gives a fixed outcome.
- **`cert2.py` implements this soundly.**
  - The equation encoding is right for all three sides: L gives slope −1 and constant −δ, H gives slope +1 and constant −δ, C gives slope +1 and constant +κ. The box ranges match Lemma 3.2.
  - |Lo| is the correct affine form for each parity of m.
  - Facing labels are found by self-consistent counting, and the solution is unique because the count functions are monotone. Uniqueness is asserted.
  - `sgn` records the root of every non-constant comparison actually evaluated. Short-circuiting `any` is harmless, because the path is determined by the outcomes.
  - The period comparison uses lcm(alive moduli, 90090).
- **I reran `cert2.py`.** It printed 324 systems, 19,790 candidates, B = 88 and the same 44 classes as `results/certificates.txt`, with 0 mismatches.

### §4 Rows (vi): verified by hand for general p
- **Rows C, F, G, K and M** check out in full: side, j, facing label and shadow for each hole, plus the constraints e < b, e ≠ a and distinctness.
- **Core holes at p = 0:**
  - K: m = 7, holes {2,4,5}, shadows {4,1,2}.
  - I: m = 8, holes {2,4,5}, shadows {5,1,2}.
  - H: m = 6, shadows {2,3,4}.
- **Residue arithmetic is correct:** the CRT classes 5, 14, 35, 44 (mod 45), the count 2112, and the density 64/1365.

### Empirical tests (my code)
- **`enum.cpp`, an independent exhaustive deal search for 3 ≤ L ≤ 200** (6 minutes):
  - 626 deals in total. The per-L counts match `alldeals` (C1b) for every L.
  - No deal exactly at L = 44, 59, 89, 125, 149, 185, 194, which is the formula.
  - 58 non-alternating deals, the last at L = 32, with largest first-turn D = 7.
  - At all 57,949 alternating prefixes of all deals I tested: Lemma 1(a)–(d′) including the δ formulas and ranges, (1), t + f = s, and that later positions lie in W° ∪ U.
  - At every first turn I tested: (2), q's side, (F1), f ∈ {1,2}, free labels within 2D−2 of W, σ(g) ≤ 5D+2, 2.4(i), and σ(q) = D + d_{k+1}.
  - On every alternating deal I tested: the spiral form (Lemma 3.1), Lemma 3.2's sides, formulas and ranges, and shadows = {a,b,e}.
  - **0 violations.**
- **`stabcheck.py`, independent of `cert2.py`:**
  - It builds its own candidate list by Gaussian elimination: 19,790 candidates, the same count, 0 singular systems.
  - For all 20,778 integral (candidate, class) pairs it ran a concrete Spiral-Lemma test at every m in the class in (88, 88 + 6·D₂] and at 8 values of m up to about 10⁷. No class changed outcome.
  - The alive set equals cert2's 44 classes exactly. Its own period comparison gives 0 mismatches.
- **`spiralall.cpp`** found every spiral deal by brute force for 4 ≤ m ≤ 313, each one verified by an explicit walk.
  - For m ≤ 203 these are exactly the alternating deals from `enum`.
  - All 645 deals with m > 88 lie on alive classes.
  - A spiral deal exists exactly outside the failing set for every L ≥ 3.
- **`rows_ll.py`:** all twelve rows are valid for p ≤ 5000 (by an explicit walk for p ≤ 150). Together they cover exactly the complement of the failing set for 3 ≤ L ≤ 14990.

### Hand-proved versus computed
- **Hand-proved, no gap found:**
  - Lemma 1 and the counts (1) and (2).
  - Theorem A for m ≥ 479 (L ≥ 476).
  - Lemmas 3.1–3.4, the method only.
  - The twelve existence rows, for all p.
  - The residue arithmetic.
- **Computed:**
  - **C1:** Theorem W and alternation for 3 ≤ L ≤ 475, including L = 44.
  - **C2:** non-singularity of the 324 systems and the determinant list; the symbolic evaluation of each candidate class (B and the alive list); and the statement that no alive class meets the failing set, which is a one-period enumeration.

### Minor points, not gaps
1. **Claim K:** "b + e > m" is used without derivation. Add the condition m > 6K+5 = 347 to "The conditions used".
2. **§2.2 step 7:** state that p_2 > 1.
3. **§2.4(iv):** "is smaller than a and b" should read "its shadow is smaller than a and b".
4. **§2.4(ii):** 2D−3 is the sharp distance for the second free label. Harmless.
5. **(γ):** the table uses |ε| ≤ 4 where ε ∈ [−3,4], and coarse δ bounds. Harmless.
6. **Opening:** the document opens with a status line before the result, contrary to the repo's "lead with what was found" rule.
