<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report on topL/REPORT.md. I found no gap in (1)–(4), only wording problems. These are listed at the end.

**Own check.** I wrote two files in /home/user/graceful/src/attack2/explore/referee_topL_AE/. `ref.cpp` is an independent enumerator; `chk.py` does the algebra and the integer minima. I deleted the binary and there is no `__pycache__`. Nothing is committed.

`ref.cpp` enumerates every top block for every partition of N into leg lengths ≥ 1. A block has labels m+1..m+N and lengths m+1..m+N, each used exactly once. It covers m = 0, 1, 2, 3, with N ≤ 13 for all four m. For m = 3 it also covers N ≤ 15. It runs with and without the decreasing-length condition. Equal-length legs are ordered by first label, so each block counts once.

For each partition it does three things:
- **Inequality.** It tests Theorem W (2m(N−k) ≤ (k−1)(N−k) + E·O). For N = k it counts the inequality as satisfied, since both sides are 0. It also searched exhaustively over all partitions that violate the inequality, to look for any block.
- **Coin identity.** On up to 2000 blocks per partition for N ≤ 13, and up to 300 per partition for the N ≤ 15 runs, it tests (★) Σ w·v = Σ v. It also checks the per-leg cap on the coins of the j lowest labels, min(4j, 2ℓ−1), for every j. That makes about 530,000 blocks tested.
- **Block counts.** Existence is exhaustive for every partition. The block counts are not complete, because of the cap.

Results:
- **Inequality violations:** 0. Of 372 partitions per m, the number violating the inequality was 0 at m = 0, 52 at m = 1, 181 at m = 2 and 260 at m = 3. None of these had a block, with or without the decreasing condition.
- **(★) failures:** 0.
- **Per-leg cap failures:** 0.

The program ignores some blocks that the checker does see: it enumerates every block, so it covers all of them without the decreasing condition, and decreasing blocks are a subset.

The `chk.py` algebra check, using sympy:
- Writing the ladder sum as a function of H, E, O, 2F − [(k−1)(N−k) + E·O] simplifies to 0, so the final algebra is correct.
- For legs ≥ 2, the least k allowed by the integer form equals ⌈(2+√2)(2m+1)/4⌉ for every m from 1 to 40. I took N−k = E + 2O, because larger N−k only loosens the inequality when k ≤ 2m, and it never matters when k ≥ 2m+1.

**(1) Coin bound (Theorem W): no gap.** I re-derived each step by hand.
- **Coin identity (★).** The identity D = −Σx + x_ℓ + 2Σlo holds. It is correct for ℓ = 1, where D is an empty sum and the single coin sits on the tip. Summing D over all legs gives 0, because each first label equals its first length and the label set equals the length set.
- **Per-leg cap.** x_1 gets at most 2 coins, because the centre edge is excluded. Interior labels get at most 4. A tip gets at most 2 + 1 = 3. A leg holds 2ℓ−1 coins in total, so its j lowest labels hold at most min(4j, 2ℓ−1). Spot checks: ℓ = 1 has increment 1, ℓ = 2 has 3, ℓ = 3 has 4 then 1, ℓ = 4 has 4 then 3. The count of fours is ⌈ℓ/2⌉−1 and r = 3 for even ℓ, 1 for odd ℓ, both correct.
- **Sum of t largest increments.** Each B_ℓ has non-increasing increments, so it is concave. For each t the lowest-t labels split as Σj_i = t over the legs. Then ΣB(j_i) ≤ the sum of the t largest pooled increments. This is the standard step and it is valid.
- **Abel summation.** Σ_r w_r·r = Σ_{t=0}^{N−1}(total − W_t), with total = 2N−k. The ladder has total 4H+3E+O = 2N−k, so it is consistent.
- **Final algebra.** The conversion m(N−k) = N(N+1)/2 − Σ w·r is correct. N = 2H+E+k and N−k = 2H+E are consistent.

The decreasing condition is never used. My exhaustive runs agree.

**(2) Corollaries: no gap.**
- **Same parity (k ≥ 2m+1).** The proof is valid whenever N > k and E·O = 0. This needs only that some leg has length ≥ 2. The hypothesis "all legs ≥ 2" is stronger than necessary.
- **All legs ≥ 2.** N−k ≥ E + 2O is correct. The inequality E·O ≤ a(E+O)(E+2O) with a = 3−2√2 is correct. Its discriminant a²−6a+1 is exactly 0, and the leading coefficient is positive. Dividing by N−k > 0 is fine, which gives k ≥ (2+√2)(2m+1)/4.
- **k ≥ m+1 with length-1 legs allowed.** The correct hypothesis is "some leg has length ≥ 2" (item 4 of the report), and it is proved. Cases:
  - If some leg is even, then N−k ≥ E ≥ 1 and E·O/(N−k) ≤ O ≤ k−1, so 2m ≤ 2(k−1) and k ≥ m+1.
  - If no leg is even but some leg is odd and ≥ 3, then E·O = 0 and N > k, so k ≥ 2m+1 ≥ m+1.

  The "Some leg even" bullet under Corollaries is only the first case, so it does not prove item 4 alone.
- **Sharpness.** Legs (2, 1^m) with the long leg (2m+2, m+1) form a block: lengths {2m+2, m+1} ∪ {m+2..2m+1}. This gives k = m+1.

**(3) Equality case: no gap.**
- Equality holds iff W_t = G_t for every t, since each G_t − W_t is ≥ 0.
- There are no 2-coin labels. Interior labels carry 0, 2 or 4 coins, and x_1 carries 0 or 2, so odd-coin labels are exactly the tips. Each leg's coin total 2ℓ−1 forces the tip to carry 3 coins when ℓ is even and 1 coin when ℓ is odd, since 4v + t = 2ℓ−1.
- x_1 has 0 coins, so x_1 > x_2. The leg is then forced to alternate: x_2 must be a valley, x_3 a peak, and so on.
- Each leg has exactly ⌈ℓ/2⌉−1 valleys.
- The converse also holds: any block with this rank structure has coins equal to the ladder, so equality holds.
- At k = 2m+1 with all legs the same parity and N > k, every block is an equality block, because 2m = k−1.

**(4) Counterexample: no gap.** Legs (16,5,10) (14,4,11) (17,8) (15,7) (13,9) (12,6) have labels exactly 4..17 and lengths exactly 4..17. All lengths decrease along every leg. E = 4, O = 2, k = 6 < 7 = 2m+1. W gives 48 ≤ 5·8 + 8 = 48, which is equality. The block is a ladder: valleys 4 and 5 are the two smallest labels, the even tips 6, 7, 8, 9 come next, then the odd tips 10 and 11.

**Wording corrections.**
1. Line 3: "Proved" is premature. CLAUDE.md requires two independent referees for Proved. The line itself says "not yet refereed". Use the status word only after both referees have signed off, or use "Observation (checked ...)" for now. This referee found no gap.
2. Item 2 (Lemma N_L): the hypothesis "all legs ≥ 2" can be weakened to "same parity and some leg ≥ 2" (so N > k). Length-1 legs are allowed when all legs are odd.
3. Under Corollaries, "Some leg even, legs of length 1 allowed": this covers only one case. Restate it as "some leg of length ≥ 2", or cite the E = 0 case alongside it. Keep item 4's hypothesis as it is.
4. Line 18, "In particular this holds at k = 2m+1 whenever all legs have the same parity": say instead that every block with k = 2m+1 and same parity is an equality block, and that N > k is needed.
5. Line 5: "Every edge of a leg other than the edge at the centre puts 2 coins on its lower end" is correct. Add that for ℓ = 1 the tip carries 1 coin.
6. The report's code tables (`sat.py`, `tbl.cpp` and the rest) were not rerun here, so statements resting only on them (the mixed-parity table in §2, the equality counts in §3) are unchecked by this referee, except the m = 3 example.
7. I did not check any literature, so novelty is unchecked.
