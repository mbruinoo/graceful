<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE V REPORT on src/attack2/explore/pk2/REPORT.md (code pk2.py)

VERDICT
- Table A, all four subclasses (k = 11, 3, 7, 15 mod 16; k = 27 and every k >= 35): no gap found.
- Table B, k = 13 mod 16 (k >= 29) and k = 5 mod 16 (k >= 37): no gap found.
- k = 21: no gap, but the report understates it. It is not "computer only"; see item 2 below.
- Every block table in the report agrees with pk2.py. My own pairings built from the report text equal pk2.pairs(k) as multisets for every class k up to 6000.
- Only the prose has defects: one wrong density, wrong counts in the "what was run" section, and loose wording in coverage steps 2 and 3. None affects the mathematics.

HAND CHECK (k = 4t+3 in Table A, m = (k-1)/2)
The lower half is the same for every odd k, and I checked it for general k.
- L1: hubs [k+1, (3k+3)/2], leaves [(k-3)/2, k-1], lengths even 2..k+3.
- L2: hubs [(3k+7)/2, 2k-1], leaves [2, (k-5)/2], lengths odd k+6..2k-3.
- L3: hub 2k+1, leaf 1, length 2k.
- L4: hub p = (3k+5)/2, leaf (7k-3)/2 = 3k+1+(k-5)/2, length 2k-4.
- The hubs L1, p, L2 tile [k+1, 2k-1]. The leaves of L1, L2, L3 tile [1, k-1].
- What remains is exactly as stated: hubs I = [1, k-4] ∪ {k-2, k}; leaves j in {0} ∪ [2, k-1] minus (k-5)/2; odd sums 3..k+4; even sums k+5..2k-2 minus 2k-4.

Table A blocks (hub i, leaf j = i+d, sum 2i+d):
- **U1:** j in [2, 2t-3], sums odd 3..4t-7.
- **U2:** j in [2t, 2t+4], sums odd 4t-3..4t+5.
- **H0:** j = 2t-2, sum 4t+7.
- **Z:** j = 0, sum 4t-5.
- Together these give the odd sums 3..4t+7 = k+4 with no gap, and the leaves {0} ∪ [2, 2t+4] minus 2t-1, the leaf taken by p.
- **Chain:**
  - The holes are h_s = 2t+9+8s for s < S. All of them lie below top, since last-8 < top.
  - H0 covers hole h_0. The H hubs 2t+17+8s are h_1, ..., h_{S-1} and last, so every hub of [2t+2, top] ∪ {last} is used exactly once.
  - H_s (j = i-12, sum 2i-12 = 2h_s+4) restores exactly the sum that U3 loses at h_s. All S holes are restored, and the sums are the even numbers in [4t+8, 2*top+4], each once.
  - Leaves: H_s has leaf 2t+5+8s, which equals h_{s-1}+4, the leaf U3 skips at h_{s-1}. So H_{s+1} fills h_s's skip. The leaf 2t+5 is new, and h_{S-1}+4 = last-4 is left over. Net: [2t+5, top+4] minus {last-4}.
  - Both cases check by hand, including the endpoints (first and last terms) and S = 0 (see item 3 below).
  - S = 0: no holes, H is empty, H0 is "last" (2t+9 = last), and leaf 2t+5 = last-4 is left over. S = 1: one hole, and H has the single hub last = 2t+17.
- **Top blocks:** I matched hubs, leaves and sums block by block in all four subclasses.
  - Remaining hubs are (top, 4t-1] minus {last, 4t-5}, plus 4t+1 and 4t+3. Remaining leaves are [top+5, 4t+2] ∪ {last-4}. Remaining sums are the even numbers [2*top+6, 8t+4] minus 8t+2.
  - Result: all match the report's rows and its listed ranges (sums 8t-6..8t, 8t-10..8t, 8t-16..8t, 8t-24..8t, each with 8t+4; leaves 4t-1..4t+2 with 4t-7, 4t-3..4t+2 with 4t-11, 4t-6..4t+2 with 4t-13, 4t-10..4t+2 with 4t-17).
  - Per-block sums, t mod 4 = 2: 8t-4, 8t, 8t-2, 8t-6, 8t+4. t mod 4 = 0: T1 gives 8t-8, 8t-4, 8t; T2 gives 8t-6, 8t-2; T3 gives 8t-10; T4 gives 8t+4. The other two subclasses also close.
- **Special hubs:**
  - Z = 4t-5 > top. It never equals H0 (that would need t = 7, which is excluded) or last.
  - The holes are <= last-8 < 4t-5, so they never meet the top-block hubs.
  - The unused i = 4t (= k-3) and i = 4t+2 (= k-1) are never touched, since the maximal hub below the top block is <= 4t-1.
- **Lower bounds:**
  - S >= 0 gives t >= 6, 8, 9, 11 for the four subclasses, so k >= 27, 35, 39, 47.
  - Hence k = 27 and every k >= 35 of the form 4t+3. k = 31 is rightly excluded (t = 7 gives S = -1 in subclass 3).

Table B (k odd, m = (k-1)/2 even):
- The lower half and the remainder are as above. U1 gives odd sums 3..k-10, Z gives k-8, U2 gives k-6..k+4. Together: odd 3..k+4.
- The H hubs are m+9+8s for s = 0..S, with last = m+9+8S.
  - H_0 gives sum k+5 and leaf m-3 (the smallest even sum and the leaf not covered by U1, U2 or p).
  - H_s fills hole_{s-1}'s sum for s >= 1, and hole_{s-2}'s leaf for s >= 2.
  - H_1 contributes the new leaf m+5. last-4 is left over.
  - The hole at last lies outside U3's range, so no sum is skipped for it.
- 8S = (k-29)/2 for k = 13 mod 16 and 8S = (k-37)/2 for k = 5 mod 16, so S >= 0 means k >= 29 and k >= 37. The 16 | (k-29) and 16 | (k-37) divisibilities hold.
- Top blocks:
  - k = 13 mod 16: hubs k-7, k-5, k-4, k-2, k. Sums 2k-12, -10, -8, -6, -2. Leaves k-3, k-1, k-4, k-10, k-2.
  - k = 5 mod 16: hubs k-9, k-7, k-6, k-5, k-4, k-2, k. Sums 2k-16..2k-6 (even) and 2k-2. Leaves k-6..k-1 and k-14.
  - All match the report.

NUMERICAL CHECKS (my own code, written from the report text; pk2.py compared only afterwards)
- Files are in /home/user/graceful/src/attack2/referee_stems_V/: pkV.py (pairings and P(k) check), treeV.py (tree builder and verifier), sweepV.py, cmpV.py.
- P(k): every class k up to 12000 passes the exact check on hubs (2k+1 twice, 2k+3, ...), leaves and lengths. That is 4490 values, with no failures. I used the README P(k) definition for k odd.
- Trees:
  - The skeleton, a P(k) solution and Lemma 22.1 dealing give the tree. For each tree I checked: labels are exactly 0..m, edge lengths are exactly 1..m, the tree is connected and acyclic with the S(J,4,M) shape, and lengths strictly decrease along every path from label 0.
  - 500 trees pass, with no failures: every class k in [27, 399] at M = 2, 3, 6; every class k in [1003, 1099] at M = 2, 4; a few k near 2000 at M = 2. The smallest k of each subclass (27, 35, 39, 47, 29, 37) also passes at M = 2, 3, 5, 9.
- Negative control: 120 of 120 random leaf swaps were rejected by both the P(k) check and the tree check.
- k = 21: I took the Table B formulas with H empty and S treated as "-1". The blocks are U1 [1,5] d=1; U2 [6,11] d=3; Z 13; {12,14,16} d=4; {15,17} d=0; 19 d=-12; 21 d=-2. The pairing passes, and trees pass at M = 2, 3, 4, 7. It equals pk2.pairs(21). I also did this check by hand.
- My pairings equal pk2.pairs(k) as multisets for every class k up to 6000 (excluding 21, which I checked separately).

IMPRECISIONS AND STATEMENTS STRONGER THAN ARGUED (none is a mathematical gap; all repairable by rewording)
1. **Density.** The Result says "23 of every 24 values of k". This is wrong. Uncovered k are exactly k = 10 mod 12 (residues 10, 22, 34, 46 mod 48), so coverage is 22 of 24, i.e. 11/12. Three parts of the report need correcting:
   - "23 of every 24" in the Result.
   - "covers every odd k >= 33" is fine and checked.
   - The list of odd k without a table omits k = 3 (P(3) has no solution, README) and counts 21 as covered.
2. **k = 21.** The report says "outside the argument, correct by computer check only". In fact the same block formulas with H empty close by hand (see above). It could be stated as a fifth degenerate case with the endpoint check, not "by computer". Conservative, not wrong.
3. **Table A step 2 wording.**
   - "U3, H0 and H give every even sum in [4t+8, 2top+4]": H0's sum 4t+7 is odd. It should say U3 and H give the even sums; H0 supplies hub h_0 and the odd sum.
   - "They use the hubs [2t+2, top] together with H" is wrong as a union. The correct statement is [2t+2, top] ∪ {last}, with U3, H0 and H partitioning it, because H contains holes already removed from U3 plus last.
   - The case S = 0 (H0 = last, H empty, leaf 2t+5 = last-4) is not spelled out, though the formulas cover it. The "H hub i = (hole)+8" wording should say that the H hubs are h_1, ..., h_{S-1} and last.
4. **Step 3 is asserted, not shown.** "Each subclass's top block is a finite check, done symbolically" lists only the target sums and leaves, not the per-block matching. Hub, leaf and sum matching is correct (I did all four subclasses and both Table B tops by hand). The coverage steps for Table B ("same telescoping") are likewise asserted. The Table B variants differ: H_s fills the leaf skipped two holes earlier, and the first hole is itself an H block. The statement "H adds the leaves m-3 and m+5 and leaves last-4" is correct.
5. **Counts in "What was run".**
   - The run covers 3741 values for k <= 10000 (624+623+623+623+624+624, from running pk2.py), not 3745.
   - "about 104 values per residue mod 16" is wrong; it is about 624.
   - The "Full trees" count and the k ranges in the table were not independently recounted by me. I used different M and ranges, with no failures.
6. **Solver claims.** "CP-SAT found the remainder feasible only for j = (k-5)/2 or (k-1)/2" and "dead ends ... infeasible" are solver scans. They are not needed for the proof. I did not re-run them.
7. **Status.** "The coverage argument below is written for general k but has not been refereed" is the right status. I found the argument correct apart from items 1 to 5.

SUMMARY
Tables A (all four subclasses) and B (both subclasses) are correct for general k at the stated lower bounds. Items 1 to 5 above are the only things to fix before the argument goes into the README.
