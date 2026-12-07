<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report on src/attack2/explore/mix23/REPORT.md (M1, M2, M3). I found no mathematical gap in any of the three claims, only wording and completeness fixes. I re-derived every line by hand and then ran my own code. That code is in /home/user/graceful/src/attack2/explore/referee_mix23_AI/ (`ref.py`, `ref2.py`, `ref3.py`, no `__pycache__`), and it does not use the report's code. Nothing was committed and no web was used.

## What I ran
- **Checker.** `check_block` follows the definition directly: labels are exactly m+1..m+N once each, lengths are exactly m+1..m+N once each, and lengths strictly decrease along each leg.
- **Lemma S.** Built from the CP(h,1) tables I read in topblock3/REPORT.md (s=1, h even and h odd) and the rotation for odd n. For all n = 1..1500 the map is a permutation with distinct sums inside [s₋,s₊]. The sum sets equal [h+1,3h+1]∖{2h+1} for n=2h and [h+2,3h+2] for n=2h+1.
- **Rot3.** My own builder of the block in rank form, checked for all m = 1..300 and every n with 7n ≥ 6m+3 and n ≤ m: 6,493 blocks, 0 failures, each checked from the definition. For m ≤ 150 and all n ≤ m, I also confirmed that the coin-bound inequality with E=O=n holds exactly when 7n ≥ 6m+3.
- **Lifts.** My own implementation of the lift, applied to the four stored bases A=(0,0,1), B=(1,2,1), C=(2,4,1), D=(3,4,2). Every lifted block up to m ≤ 1.5·10⁶ passes the definition check and the frame-Φ check. Each has exactly c(m) legs, computed in exact integer arithmetic. The offsets are:
  - A: 3, 20, 119, 696, 4059, 23660, 137903, 803760
  - B: 8, 49, 288, 1681, 9800, 57121, 332928
  - C: 13, 78, 457, 2666, 15541, 90582, 527953
  - D: 18, 107, 626, 3651, 21282, 124043, 722978
- **Extra test of M2.** All 89 blocks in `framescan_opt.out` (my parser) are in frame Φ. Lifting each of them twice gives valid frame-Φ blocks.

## Counts in the report that I reproduced
- Rot3 reaches c(m) at 44 offsets with m ≤ 300. The largest is 136 and the first runs are 3–6, 10–13, 17–19, 24–26.
- Rot3 is at most 3 above c(m) for m ≤ 300 (at m ≤ 150 the maximum is 2).
- Rot3 has 6,493 blocks for m ≤ 300.
- The catalogue gives 41 bases and 144 lifted blocks, all with exactly c(m) legs. Counting lifted offsets plus Rot3 offsets gives 77 for m ≤ 300 and 154 for m ≤ 20000. The ≤ 20000 count includes Rot3 offsets up to 20000 as well as the lifted ones.

## M1 (Rot3): no gap
- **p, q, μ.** p and q are odd. q ≥ 1 is equivalent to n ≤ m. p ≥ 1 holds because 7n ≥ 6m+3 gives p ≥ (10m+5)/7.
- **Lemma R.** Correct.
- **Lemma S.** Odd n: the rotation has sums 2i+h+1 and 2i−h, whose parities differ, so together they tile [h+2,3h+2]. Even n: the five-piece CP(h,1) tables give the stated sum set for all h up to 750, and the report cites a Proved result (README §15 and topblock3/REPORT.md). That table is the only place where the report relies on an external proof, and the tables are well-defined for every h ≥ 1.
- **V ⊆ [1,p].**
  - Lower end: s₋ ≥ 3m+3−3n becomes 7n ≥ 6m+3 for odd n. For even n it becomes 7n ≥ 6m+4, which is the same condition because 7n is even.
  - Upper end: s₊ ≤ m+n+1 holds since n ≤ 2m.
- **Ranks used once.** Sources [1,2n], length-3 tips [2n+1,3n], first labels [3n+1,5n]. Correct.
- **Differences.** I re-derived (a)=[3m−n+2, 3n+m], (b)=[m+1, 3m+1−2n], (c)=[3m−2n+2, 3m−n+1]. The three intervals are consecutive and tile [m+1, m+3n].
- **Decreasing lengths.** A > t holds because A ≥ n+2m+2 > 3n. Correct.
- **Sharpness.** With E=O=n the coin bound is exactly 7n ≥ 6m+3. At equality V=[1,n] and μ=(n+1)/2. Correct. The "if and only if" statement uses the Proved coin bound for necessity.
- **c(m) lower bound for legs of length ≥ 2.** I also re-derived it from the coin bound. Odd legs have length ≥ 3, so N−k ≥ k+O. The maximum of O(k−O)/(k+O) is (3−2√2)k, which gives k ≥ (2+√2)(2m+1)/4.

**Wording corrections for M1**
1. "For every m ≥ 1" is vacuous for m = 1, 2, because the hypotheses 7n ≥ 6m+3 and n ≤ m force m ≥ 3. Say "m ≥ 3".
2. Step 3 says "the first lengths are the first labels, which are the ranks [3n+1,5n]". They are the integers m+3n+1..m+5n, because the first length is the label, which is m plus the rank. Only differences are the same in rank form and in labels. The final sentence ("the lengths are exactly the ranks m+1…m+5n") should read "the integers m+1…m+5n".
3. "Status Proved in the sense of a complete written argument, not yet refereed": after this referee pass it can say "no gap found by referee AI". The status word needs a second independent referee.

## M2 (lift on frame Φ): no gap
Each of the six steps re-derives.
1. **First labels.** The three source blocks are [R+1,R+k'], [R+k'+1,R+k'+c] and [R+k−p+1,R+k]. They tile [R+1,R+k]. This uses k−p = k'+c and R−R' = p+2c.
2. **New valleys.**
   - They are [a+1,a+c] with a = k'−m'. Their top is a+c = k'+R' ≤ k'+p, since p = 2R'−1 ≥ R'.
   - So they lie among the old top m' inner sources and the rotation sources, and are disjoint from the old valleys, which are ≤ a.
3. **Tips.** Inner tips go to [k+c+1,R] and new tips to [k+1,k+c]. The sum k+c+1 = R−O'+1 is correct.
4. **Differences.**
   - Inner: [m+2c+1, m'+R].
   - Rotation: [R+m'+1, R+m], using R+c+(p−1)/2 = R+m.
   - Reversal: R−p+c+1−2j gives {m+2,…,m+2c}.
   - New valleys: k−a = m+c gives {m+1,…,m+2c−1} (odd offsets).
   - The two combs fill [m+1,m+2c], so the full set is [m+1, m+R].
5. **Decreasing lengths.** Every first label is above every tip. Correct.
6. **Frame kept.** The new valleys are ≤ a+c = k−m. E−m = E'−m' because E = E'+p.

**Wording correction for M2.** Step 2 only says the new valleys are "free sources". It should state a+c ≤ k'+p (equivalently R' ≤ p), which needs R' ≥ 1. It should also say that the shift R−R' applies to the tips but not to the valleys, so t−v shifts by R−R' and the third differences shift like the second ones.

## M3 (lift keeps k = c(m)): algebra correct, one gap in the written argument
- **Algebra.** X' = 3X+4Y−4v₀, Y' = 2X+3Y−4v₀, D' = D+4v₀(2X+4Y)−16v₀². I expanded these by hand from the lift's (m,k) update and the formulas match. The step identity D'−8X'+16 = (D−8X+16)+(v₀−2)(8X+16Y−16v₀) also expands correctly. Since v₀ ≥ 0 (the frame forces E ≥ m), v₀ ≤ 2 and Y ≥ 1 make the last term ≤ 0.
- **Gap (hypothesis X ≥ 4).** The equivalence "k = c(m) iff D < 8X−16" needs X ≥ 4. Block A (0,0,1) has X = 2 and D = 2, so D < 8X−16 fails there. It still has k = 1 = c(0), so the rule as literally stated ("k = c(m) and v₀ ≤ 2 imply the whole orbit has c(m)") has an unjustified base case at m = 0.
  - The fix has two parts. Say that k = c(m) with m ≥ 1 forces k ≥ m+2, hence X ≥ 6 ≥ 4, because (2+√2)(2m+1)/4 > m+1 for m ≥ 1. Then start the induction for orbit A at (3,3,3), whose D = 2 < 64 is checked directly. The report's table already lists (3,3,3) as the first lifted block, so the claim is true but the written argument does not say this.
  - The lifted blocks keep X' ≥ 4, since X' = 4k'+4R'−2.
- **Bases.** I verified each from the definition by hand and by program, including frame Φ.
  - Block A: (3,1,2) at m = 0.
  - Block B: (6,2),(8,3,5),(7,4) at m = 1.
  - Block C: m = 2, five legs.
  - Block D: m = 3, six legs, with k = 6 = c(3).
- **First lifted blocks.** The direct checks D < 8X−16 are 2 < 64 for (3,3,3), 98 < 192 for (8,9,6), 306 < 320 for (13,15,9) and 2 < 64 for block D itself.
- **Orbit formulas.** The first lifted blocks and the Pell relation m(m+1) = 2O(O−1) agree with my lifted data.
- **"Consequence" sentence.** "c(m) is exactly the least number of legs of any top block with all legs ≥ 2" is correct, given the Proved coin bound.

**Further wording corrections**
- §0 item 3: "77 offsets m ≤ 300 and 154 offsets m ≤ 20000" counts only lifted offsets plus Rot3 offsets. It does not count the stored blocks for 3 ≤ m ≤ 40 themselves, although the wording "add the stored blocks … then reach" suggests it does. Counting those as well gives 107 offsets for m ≤ 300 (my union; I did not compute the ≤ 20000 figure). Say which count is meant.
- The same §0 item 3 sentence says "The explicit families (Rot3 and the lift orbits) then reach c(m)". For the 154 figure, state that Rot3 offsets are counted up to 20000.
- "Gap grows like about 0.007·m": the exact slope is (12/7 − (2+√2)/2) ≈ 0.0072, so this is fine.

## Verdict
- **M1 (Rot3):** no gap. It depends on the CP(h,1) tables, which I checked for n ≤ 1500. Wording corrections 1–2 above.
- **M2 (lift):** no gap. Wording correction on step 2.
- **M3:** no gap in the algebra. The written argument needs the X ≥ 4 remark and the direct start of orbit A at (3,3,3). The four base blocks are valid and in frame Φ.
- The 44, 77, 154 and 6,493 counts all reproduce.
