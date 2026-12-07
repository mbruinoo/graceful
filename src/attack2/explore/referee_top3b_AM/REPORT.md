<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report on top3b/REPORT.md (referee AM).

**Verdict: (O) no gap in the construction, one wrong line in the write-up. (E) no gap in the construction, wording gap at k = 16m+8. (L4) no gap. (S) no gap in the argument, but item 6 needs hypotheses stated.**

Files are in /home/user/graceful/src/attack2/explore/referee_top3b_AM/. `ref.py` is my own code and shares nothing with `families3b.py` or `check.py`. `bf.py` is a brute-force check. `__pycache__` is deleted, nothing is committed, and I did not touch the web page.

I re-derived every step by hand and ran the program. The checker enforces, from the definition: labels = `{m+1..m+3k}` exactly once; lengths `L1 = x1`, `L2 = |x1−x2|`, `L3 = |x2−x3|` = the same set exactly once; and `L1 > L2 > L3 > 0` on every leg. Negative control: 300 of 300 randomly perturbed blocks were rejected.

**(O) Family O: no gap in the construction, one error in the order paragraph.**
- Label tiling: every interval in the report checks. P1, P2, Q, T1 and T2 account for exactly `[m+1, 7m+6t+3]`.
- Length chains: the two parity chains tile `[m+1, 5m+4t+1]` with no overlap. Each run is a step-2 interval and the endpoints match run to run. T2's L2 = `5m+5t+2` is the one value left over. L1 is the first-label set `[5m+4t+2, 7m+6t+3] ∖ {5m+5t+2}`. The counts `2m+2t+1`, `2m+2t`, 1 are right.
- Signs: the formulas for L2 and L3 as written assume `x1 > x2` on every leg, `x3 > x2` in P1 and P2, and `x2 > x3` in Q. All hold. The report's Q condition `m+2t+2 > 2j` is the correct one.
- Edge cases by hand, all fine:
  - m=0, t=1 gives k=3: `(6,3,1)`, `(8,4,5)`, `(9,2,7)`. Labels are 1..9 and lengths are `{6,3,2,8,4,1,9,7,5}` = 1..9.
  - m=0: P1 is empty. The runs `[m+t+1, 2m+t]` and `m+2t+2 … 3m+2t` have b = a−1 and b = a−2 respectively, so they are empty and their counts are right. The parity-m chain then reads Q `2..2t`, P2-L2 `2t+2..4t−2`, T1 `4t`, with no gap.
  - m+t−1 = 0 (m=0, t=1): P2 is empty. Its runs `[5,4]` and `1 … −1` (step 2) have count 0, so there is no contradiction, but "`m+1 … 3m+2t−3`" reads oddly as written.
- **Wrong line in the order paragraph:** "T1: 2m+1" for `L2 − L3`. The true value is `L2 − L3 = 5m+4t − (3m+2t−1) = 2m+2t+1`. It is positive, so the conclusion survives, but the written number is wrong. It is wrong for all 22,650 blocks in my range.
- Wording suggestions: say that the runs are empty when m = 0 or m+t−1 = 0. Also note that "`L1 − L2 = x2 > 0`" relies on `x1 > x2`, which follows from L2 being positive.

**(E) Even k ≥ 16m+8: no gap in the construction, one wording gap.**
- Offset: F1(m) has `2m+1` legs and top label `m+3(2m+1) = 7m+3`, so the upper block sits at offset `M = 7m+3`.
- Leg counts: O(M, t) has `2M+1+2t = 14m+7+2t` legs, and the total is `16m+8+2t` for t ≥ 1.
- O needs t ≥ 1, so the smallest total from O is `16m+10`. The report says "stack F1(m) with O at offset 7m+3", but k = 16m+8 is **not** reached that way. It is F1(m) under F1(7m+3), which is `t = 0` with `F1(M)` on top. Say this, and then every even `k ≥ 16m+8` is covered.
- The upper block is any block at offset `M`, and the legs are independent. A union of the two blocks is a block at offset m: labels and lengths concatenate, and the order condition holds leg by leg.
- Verified from the definition: m = 0..20, t = 0..60, so `k = 16m+8 … 16m+8+120`. That is 1,281 blocks, and every even value in that range appears. Failures: 0. For larger t the argument is O's proof plus the stacking lemma, with no further test.

**(L4) k = 2m+4: no gap.**
- I recomputed all four single legs and both families. The label list in the report is exactly right, including the interleaved run `[5m+10, 7m+9]` (A gives odd offsets, B gives even).
- Third lengths: A gives `3m+5−2i` and B gives `3m+4−2i`. Together they make `[m+4, 3m+3]`, plus `m+1, m+2, m+3` and `4m+6`.
- Second lengths: `3m+4`, `[3m+5, 4m+4]`, `4m+5`, `4m+7`, `[4m+8, 5m+7]`, `5m+8`. The missing `4m+6` is a third length, as the report says. First lengths are `[5m+9, 7m+12]`.
- Order: `L2 − L3` is `m+2+3i`, `3i`, and positive on the singles. `L1 > L2` is not stated in the bookkeeping, but it is trivial.
- m = 0: A and B are empty and the four singles give labels and lengths `{1..12}` exactly. Every written interval has b = a−1, so it is empty.
- m = 1: all 18 labels and lengths come out as 2..19.
- Program: L4, L6 and L8 for every m = 0..500. F1 and F2 (the latter for m = 1..500) also pass. Failures: 0.
- L6 and L8 have no written bookkeeping (the report points to `bookkeep.py`), so by my default they are "gap in the write-up". The constructions themselves are correct for m ≤ 500, but the "Proved" status for L6 and L8 rests on a script, not on text. Either write the tables or label L6 and L8 as "checked for m ≤ 500, interval table in `bookkeep.py`".

**(S) Spider consequence: no gap in the argument, but state the hypotheses.**
- The combination is valid. Base spider: centre 0, labels `0..m`, lengths `1..m`, a valid deal. Add legs from the centre. New labels and lengths are `m+1..m+3k`, so the union has labels `0..m+3k` and lengths `1..m+3k`. The new legs keep L1 > L2 > L3, so it is a deal.
- Needed hypotheses: the base must be a deal in the README §13 sense on exactly `m` edges, with the centre at label 0. The new legs must all attach at the centre.
- Corrections:
  - Odd `k ≥ 2m+1` and every `m ≥ 0` is fine.
  - Even `k ∈ {2m+4, 2m+6, 2m+8}` is fine for every `m ≥ 0`.
  - **`k = 2m+2` needs m ≥ 1.** It is F2, which comes from README §15 and not from this report. At m = 0 there is no 2-leg block: I enumerated all 720 labelings and found 0. At offset 0 with 3 legs I found 24 blocks.
  - Even `k ≥ 16m+8` is fine, as in (E).
- The example "one leg of length m plus k legs of length 3" needs m ≥ 1. The m-leg zigzag deal `0, m, 1, m−1, …` is a valid deal.
- Scope: the claim "every spider with a valid deal gets k odd legs" covers only legs of length exactly 3.

**Ranges run**
- O: 0 ≤ m ≤ 150, 1 ≤ t ≤ 150, 22,650 blocks, 0 failures. The per-piece claimed intervals and chains also matched on every block.
- L4, L6, L8: 0 ≤ m ≤ 500, 0 failures.
- Stacked: m ≤ 20, t = 0..60, 1,281 blocks, 0 failures.
- F1 and F2 (m ≥ 1): m ≤ 500, 0 failures.

**Wording corrections**
1. In the order paragraph, replace "T1: 2m+1" with "T1: 2m+2t+1".
2. In (E), say "k = 16m+8 is F1(m) under F1(7m+3); k ≥ 16m+10 is F1(m) under O(7m+3, t)".
3. In item 6, add m ≥ 1 for `k = 2m+2`, and attribute that line to F2 (README §15), not to this report.
4. State that the runs are empty when m = 0 or m+t−1 = 0.
5. Item 1 says "Proved, not yet refereed". After this referee, no gap is found in O, but L6 and L8 have no written argument, so keep them as "checked for m ≤ 500" unless the tables are written.
