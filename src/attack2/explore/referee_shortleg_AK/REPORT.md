<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report AK on shortleg/REPORT.md (Theorem F and Theorem S2). Files are in /home/user/graceful/src/attack2/explore/referee_shortleg_AK/. Binaries and __pycache__ are deleted and nothing was committed.

## Verdicts
- **Theorem F: no gap in the argument, but three unstated justifications must be added to the write-up (listed below).** The thresholds b ≥ 4m+4 (m ≥ 2) and b ≥ 10 (m = 1) are correct, and b = 10 at m = 1 is sharp against b = 8.
- **Theorem S2: no gap in Lemma NL, Lemma X, or the two hand cases of Lemma B.** The other seven Lemma B rows rest on `corner.py` alone. I re-derived all nine rows with an independent program and got identical numbers. There is one wording problem in the "Suppose λ ≥ 9" opening of Lemma B (below).

## Independent searches
I wrote `ex.cpp`, which does not reuse repo code. It processes lengths from the top down. Each length either starts a new leg at label = length or extends a started leg by ±length. Every block found is re-verified from the definition: labels, lengths, strictly decreasing lengths.

**(2^{2m}, b), b even, b ≤ 30.** Everything beyond the listed b has no block.

| m | b with a block | no block for |
|---|---|---|
| 1 | 2, 4, 6, 8 | 10..30 |
| 2 | 2, 4, 6, 8 | 10..30 |
| 3 | 2, 4, 6, 8, 10 | 12..30 |

This matches the report's observation of the largest b (8, 8, 10).

**m = 1, k = 3, multisets containing a 2, N ≤ 28** (`run3.out`). The blocks are exactly these, and every multiset with N from 18 to 28 has no block:
- N=6: (2,2,2).
- N=7: (2,2,3).
- N=8: (2,2,4), (2,3,3).
- N=9: (2,2,5), (2,3,4).
- N=10: (2,2,6), (2,3,5), (2,4,4).
- N=11: (2,2,7), (2,3,6), (2,4,5).
- N=12: (2,2,8), (2,3,7), (2,4,6), (2,5,5).
- N=13: (2,2,9), (2,3,8), (2,4,7), (2,5,6).
- N=14: (2,3,9), (2,4,8), (2,5,7), (2,6,6).
- N=15: (2,3,10), (2,5,8), (2,6,7).
- N=16: (2,3,11), (2,4,10), (2,5,9), (2,6,8), (2,7,7).
- N=17: (2,3,12), (2,4,11), (2,5,10), (2,6,9), (2,7,8).

This agrees with S2: N ≤ 17 and sharp. Under N=15 the multisets (2,2,11), (2,4,9), (2,2,10), (2,2,12) and similar have no block, so "no block" is not confined to N ≥ 18.

**m = 1, (2,2,2,b), b = 2..45.** (2,2,2,30) has no block (2,187 nodes, no timeout). The only b with no block are 30, 38, 39, 42, 43. Every other b from 2 to 45 has a block. This matches §4 of the report, so the Fails of Conjecture TB (2,2,2,30) is reproduced.

**Lemma NL and Lemma X, checked on data.** I enumerated all blocks for every multiset with legs ≥ 2, m = 1, k = 3, N ≤ 20 (4,135 blocks, `nl_ak.py`).
- Every block is a ladder (1,419), α (1,302) or β (1,414), with no other shape.
- Every leg is a zigzag.
- The first labels are N+1, N and one of N−1 or N−2.

## Theorem F in detail
**Definitions I used.**
- Column of a label is N+1 minus its rank, so the top label has column 1. Label = m + rank, and A's peaks are C_1 < C_2 < … < C_{H+1}.
- The depth of a non-first edge is rank(lower end) + column(upper end), which equals N+1 minus its length. A first edge at column p has depth p − m.
- The depths needed are exactly 1−m … N−m, each once.
- The ordering of A's valleys and peaks follows from strictly decreasing lengths. Peaks decrease outward and valleys increase outward. So valley i has rank i, and the tip is above the last valley.

**Verified.**
- Each cell has depth i + C_i = 2i + g_i or i + C_{i+1} = 2i+1+g_{i+1}.
- Peak j covers 2j−1+g_j and 2j+g_j. Peak 1 covers only 2+g_1, and peak H+1 covers only 2H+1+g_{H+1}.
- The gap between peaks j and j+1 is the depths 2j+g_j+1 … 2j+g_{j+1}. That is exactly one hole at depth i+p for each short column p between C_i and C_{i+1}.
- Every tip edge has depth ≥ H+2.
- **Step 1.** Cells have depth ≥ 2+g_1, so depths 1−m … 1+g_1 are first edges. That makes columns 1 … m+1+g_1 all first labels, and so g_1 ≤ m. The m columns after C_1 are short firsts.
- **Step 2.** The m holes sit at depths g_1+3 … g_1+m+2, which is ≤ 2m+2 < H+2. So they are plugged by first edges at columns m+g_1+3 … 2m+g_1+2. That needs 2m + g_1 short legs, so g_1 = 0. The short columns are exactly {2..m+1} ∪ {m+3..2m+2}, C_2 = m+2 and C_3 = 2m+3.
- **Step 3.** The holes at depths m+5 … 2m+4 are above every first edge (≤ m+2). They are below peak 3's cells (≥ 2m+5) and above peak 2's cells (≤ m+4). Only tip edges remain. A tip edge has depth ≥ H+3, because column 1 is A's first label and is adjacent to no tip. So H ≤ m+2.
- **Thresholds.** The proof needs H ≥ 2m+1 and H ≥ m+3. For m ≥ 2, H ≥ 2m+1 already gives H ≥ m+3, which is b ≥ 4m+4. For m = 1 it needs H ≥ 4, which is b ≥ 10. For b = 8 at m = 1 (H = 3) the argument correctly does not apply, and the program finds the block `13 2 11 3 9 4 8 6 | 12 5 | 10 7`.

**m = 1, b = 10 by hand (N = 14, H = 4).**
1. Labels 2..15, columns 1..7 for the highs, firsts at 3 columns, depths 0..13.
2. g_1 = 1 would put firsts at columns 1,2,3, with a hole at depth 4. Plugging it needs a fourth first at column 5, which is impossible. So g_1 = 0.
3. With g_1 = 0 the firsts are at columns 1, 2, 4, the peaks at columns 1, 3, 5, 6, 7 (g = 0, 1, 2, 2, 2).
4. Cell depths are {2,4,5,7,8,9,10,11} and first-edge depths are {0,1,3}.
5. Depth 6 is uncovered. It needs a tip edge of depth ≥ H+3 = 7, which is a contradiction.
6. This matches my search, which finds no block for b = 10.

**Gaps and wording corrections for F (all three are presentational).**
- Step 3 asserts "tip depth ≥ H+3" with no reason. State: after g_1 = 0, column 1 is A's first label, whose neighbours are the centre and v_1, so a tip's upper end has column ≥ 2.
- Step 1 uses "cells ≥ 2+g_1 and tips ≥ H+2 > 1+g_1", but not that g_1 ≤ 2m < H+1. Say it, with the consequence g_1 ≤ m. Make the hypothesis H ≥ 2m+1 explicit at the start of Step 1, not only in Step 2.
- "Hole" is never defined. Define it as a depth not covered by A's cells, lying between two cell runs, with one hole per short column between C_i and C_{i+1} at depth i + p.
- The ladder structure needs a justification line: for m with k = 2m+1 all-even legs, equality in Theorem W holds, so the block is exactly a ladder. A's valleys then increase outward and its peaks decrease outward by the decreasing-lengths condition, which is where "in order outward" comes from.

## Theorem S2 in detail
- **Lemma NL: no gap.** Δ = EO/2 ∈ {0,1}, from Σ(G_t−W_t). Δ = 1 means W_t = G_t−1 at one t, so one coin moves from rank t to t+1. I checked every adjacent pair in the ladder 4^H 3^E 1^O 0^…, for E=2,O=1 and E=1,O=2.
  - (4,3)→(3,4) is α.
  - (1,0)→(0,1) is β.
  - (4,4)→(3,5) gives a 5-coin label.
  - (3,3)→(2,4) gives H+1 four-coin labels, but those are valleys and there are at most H.
  - (3,1)→(2,2) and (1,1)→(0,2) change the count of odd-coin labels, which must be 3 (the tips).
  - E = 0 does not arise, because the 2-leg is even.
  - The data check above confirms it.
- **Lemma X: no gap.** I re-derived it. Lengths N+1 and N are forced to be first edges because the largest label difference is N−1. If N−1 is not a first edge it is {2, N+1}, which gives x_2 = 2 in the leg starting at N+1. Then N−2 cannot be {3, N+1}, since N+1 has no free neighbour, and cannot be {2, N}, since N is a first label and label 2 is already used. This gives p ≥ N−2 for every first label. It is verified on all N ≤ 20 blocks.
- **Lemma B, nine placements.** The model is a valid relaxation:
  - Lengths 2..λ−1 are non-first edges of A or B, because they are below the first labels ≥ N−2 and the 2-leg's own edges are p and λ.
  - Each leg's edges of length ≤ T form a suffix ending at its tip.
  - The model gives extra freedom (outside-window ranks unreserved), so it gives an upper bound.
  - The nine rows are exactly the (E,O,Δ) classes with S at each even tip: three for (3,0), two for (2,1) α, two for (2,1) β, one for (1,2) α, one for (1,2) β. That is all of them.
  - My independent re-implementation (`corner_ak.py`, roles rebuilt from the ladder and the α/β swaps) gives the same longest runs: 2..6, 2..4, 2..2, 2..7, 2..3, none, 2..3, 2..6, 2..4.
  - The λ lower bounds and the final N bounds in the table recompute correctly from p ≥ N−2 and N = 2H+E+3. They are 16, 14, 12, 17, 13, 7, 13, 16, 14.
- **The two hand cases.** I re-derived both and found no gap. They must be read as taking S's tip as given, and the argument assumes λ is larger than the lengths it covers.
  - **(3,0), S at H+1.**
    - Lengths 2 and 3 are tip edges: cells have length ≥ 4 and the 2-leg's tip edge is λ.
    - The cell v1h1 has length 4, which forces its leg X and the tip edge (2 on X).
    - v2h1 is impossible for length 5, because h1 is full. So v1h2 is in X, and Y's last peak is h3 with tip t3.
    - v1h3 and v3h1 are excluded for length 6, which leaves v2h2.
    - For length 7, every candidate is blocked, because v1, h1, h2 are full, h3 belongs to Y and v2 to X. So the run ends at 6.
    - The same argument forces S's tip to be t1, which is the VVSEEH row.
  - **(1,2) β.** Length 2 is v1 to the odd tip at H+2, in X. Length 3 is v1 to the high at H+3. Length 4 is v2 to that high. Length 5 has no edge. So the run ends at 4.
- **What rests only on `corner.py`:** the other seven rows. Note that my independent re-implementation shares the modelling assumptions, so it checks the arithmetic of the search and not the model. The model itself is justified in the bullets above.

**Gap and wording correction for S2.**
- The opening "Suppose λ ≥ 9" of Lemma B is a mis-scoped assumption. The argument gives λ − 1 ≤ longest run for every λ. For a run that reaches only 2..7, this is the same as saying λ ≥ 9 is impossible. The step "λ ≥ 9 ⇒ lengths 2..T are all A/B edges" only needs λ ≥ T+1 for the T used. State the conclusion as λ ≤ (longest run)+1 with no case split on λ ≥ 9, and say that the model needs all lengths 2..λ−1 to be non-first and non-S edges. As written, a reader cannot tell whether λ ≤ 8 is handled; it is, via the table's lower bound on λ.
- Add that N ≥ 18 gives H ≥ 6, and that the lengths used (≤ 7 or 8) then stay inside the window ranks 1..N. State that the program's unreserved ranks outside 1..N make the model an upper bound.
- Lemma NL as written says "Check: all 9,600 blocks with N ≤ 22 have this form". That agrees with my smaller check (N ≤ 20, 4,135 blocks, no deviation), but I did not reproduce the number 9,600.
