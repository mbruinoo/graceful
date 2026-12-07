<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee AL report on `src/attack2/explore/top3b/REPORT.md`

**Result.** I found no mathematical gap. Family O, the even-k stacking claim, L4, L6, L8, the fattening lemma and the reduction all hold. My own program rebuilt every family from the written formulas and checked it against the definition with zero failures. There are four things to fix:
- L6 and L8 have no written argument in the report. I supply it below.
- Two of the stated order-slack values are wrong. Both are still positive, so validity is unaffected.
- The statements in items 3 and 6 need `m ≥ 1`, because offset 0 has no 2-leg block.
- A few wording points.

**Program.** `/home/user/graceful/src/attack2/explore/referee_top3b_AL/ref.py`, run with `python3 -B ref.py`, about 20 s. It shares no code with top3b. F1 is built from README §15's stacking closed form, whose numbers are *lengths* (up, down, up), not labels. Ranges checked, all with 0 failures:
- O: every m ≤ 150, t ≤ 150 (22,650 blocks).
- O over the whole odd window t ≤ 7m+3 for m ≤ 60 (12,993 blocks).
- L4, L6, L8: every m ≤ 1500 (1,501 blocks each).
- F1: m ≤ 400.
- Stacked even blocks: every even k in [16m+8, 16m+86] for m ≤ 30 (1,240 blocks).
- Offset 0: exhaustive search confirms **no** block with G = 2. It found blocks for G = 3, 4, 5.
- Fattening, 506 blocks: offset-0 bases G ∈ {1,3,4,5} with h ≤ 24; L4, L6, L8 and F1 at μ ≤ 7 with h ≤ 7; O at μ ≤ 4, t ≤ 5, h ≤ 5. Each result was checked at offset wμ+h with wG legs.

### (O) Family O: no gap
I re-derived every line by hand.
- **Labels.** All runs are as stated and tile [m+1, 7m+6t+3].
- **Lengths.** Both parity chains are as stated:
  - m+1, …, 5m+4t+1 comes from P2.L3, T1.L3, Q.L2, T2.L3 and P1.L2.
  - m+2, …, 5m+4t comes from Q.L3, P1.L3, P2.L2 and T1.L2.
  - T2.L2 = 5m+5t+2 fills the one hole in L1.
- **L1 > L2.** Every leg has x2 < x1, so L1 − L2 = x2 > 0.
- **Edge cases.**
  - m = 0: P1 is empty, and the runs [t+1, t], [3t+2, 3t+1] and [5t+3, 5t+2] are empty.
  - m = 0, t = 1: P2 is empty, and its run [2m+2t+3, 3m+3t+1] = [5, 4] is empty. The block is (6,3,1), (8,4,5), (9,2,7). The chain then starts at T1.L3 = 1 = m+1, and T1.L2 = 4 continues it.
  - P2 is short (m = 0, t ≥ 2): the chains still close, with Q.L3 topping out at 2t and P2.L2 starting at 2t+2.
- **Fix.** The order slack for T1 is L2 − L3 = (5m+4t) − (3m+2t−1) = **2m+2t+1**, not "2m+1". The other slacks are as stated: 2m+2t+1 (P1, P2), 2m−3+4j (Q), 2m+t+1 (T2).

### (E) Claim 2: no gap
- F1(m) uses labels and lengths [m+1, 7m+3]. Any top block at offset M = 7m+3 with k′ legs sits on top of it. Labels, lengths and order are separate per leg, so the union is a top block at offset m with 2m+1+k′ legs.
- At offset 7m+3, the odd k′ ≥ 14m+7 are explicit by F1 and O. So the explicit totals are exactly the even k ≥ 16m+8.
- The threshold is optimal for this method. With both pieces odd, the smallest bottom (2m+1 legs, top label 7m+3) forces k′ ≥ 14m+7.
- **Wording fix.** At k = 16m+8 the upper piece is F1(7m+3), not O, because O needs t ≥ 1. Write "F1 or O at offset 7m+3".

### (L) L4, L6, L8: no mathematical gap; the written argument for L6 and L8 was missing
**L4.** The written bookkeeping is correct, line by line. Order slacks are m+2+3i, 3i, and 2m+3, 1, 3m+3, 4m+5 on the four single legs.

**L6.** A_i = (5m+14+2i, m+2+i, 4m+8−i) for i ≤ m; B_i = (5m+13+2i, 2m+4+i, 5m+13−i) for i ≤ m+1; S1..S5 in the report's order.
- Labels:
  - m+1 (S3), m+2 (S5), [m+3, 2m+2] (A.x2), 2m+3 (S1), 2m+4 (S5).
  - [2m+5, 3m+5] (B.x2), 3m+6 (S1), 3m+7 (S4), [3m+8, 4m+7] (A.x3).
  - 4m+8 (S4), 4m+9 (S3), 4m+10 (S2), 4m+11 (S1), [4m+12, 5m+12] (B.x3), 5m+13 (S3), 5m+14 (S2).
  - [5m+15, 7m+15]: B.x1 takes offsets 15, 17, …, 2m+15 and A.x1 takes 16, …, 2m+14.
  - 7m+16 (S2), 7m+17 (S4), 7m+18 (S5).
- L3: A gives m+6, …, 3m+4 (step 2). B gives m+7, …, 3m+7 (step 2). Together that is [m+6, 3m+5] ∪ {3m+7}. The singles give m+3 (S1), m+4 (S2), 3m+8 (S3), m+1 (S4), m+2 (S5).
- L2: B gives [3m+10, 4m+10] and A gives [4m+13, 5m+12]. The singles give m+5, 3m+6, 4m+12, 3m+9, 5m+14.
- So L2 ∪ L3 = [m+1, 5m+14] ∖ {4m+11, 5m+13}, which has 4m+12 = 2k elements. L1 = {4m+11, 5m+13} ∪ [5m+15, 7m+18]. Together they are exactly [m+1, 7m+18].
- Order slacks: m+6+3i (A), 3i (B), and 2, 2m+2, m+4, 2m+8, 4m+12 on S1..S5.
- m = 0: the runs [6, 5] and [13, 12] are empty and the rest is consistent.

**L8.** A_i = (5m+19+2i, 2m+6+i, 5m+15−i) for i ≤ m; B_i = (5m+16+2i, m+2+i, 4m+10−i) for i ≤ m+2; S1..S6 in the report's order.
- Labels:
  - m+1 (S5), m+2 (S6), [m+3, 2m+4] (B.x2), 2m+5 (S6), 2m+6 (S3).
  - [2m+7, 3m+6] (A.x2), 3m+7 (S3), [3m+8, 4m+9] (B.x3).
  - 4m+10 (S5), 4m+11 (S2), 4m+12 (S1), 4m+13 (S4), 4m+14 (S5), [4m+15, 5m+14] (A.x3).
  - 5m+15 (S4), 5m+16 (S2), 5m+17 (S3).
  - [5m+18, 7m+20]: B.x1 takes the even offsets 18, …, 2m+20; S1.x3 = 5m+19; A.x1 takes offsets 21, …, 2m+19.
  - 7m+21 (S4), 7m+22 (S1), 7m+23 (S2), 7m+24 (S6).
- L3: B gives m+4, …, 3m+6 (step 2). The other parity class is m+5 (S2), m+7 (S1), then A's m+9, …, 3m+7. The rest are m+1 (S3), m+2 (S4), m+3 (S6) and 3m+9 (S5). So L3 = [m+1, 3m+7] ∪ {3m+9}.
- L2: 3m+8 (S4), 3m+10 (S1), 3m+11 (S3), 3m+12 (S2), 3m+13 (S5), [3m+14, 4m+13] (A), [4m+15, 5m+16] (B), 5m+19 (S6).
- So L2 ∪ L3 = [m+1, 4m+13] ∪ [4m+15, 5m+16] ∪ {5m+19}, which has 4m+16 = 2k elements. L1 = {4m+14, 5m+17} ∪ ([5m+18, 7m+24] ∖ {5m+19}). Together they are exactly [m+1, 7m+24].
- Order slacks: B is m+6+3i. The singles are 2m+3, 2m+7, 2m+10, 2m+6, 4, 4m+16.
- **Fix.** A's slack is (3m+13+i) − (3m+9−2i) = **3i+4**, not "m+5+3i".

**On bookkeep.py.** It is not a symbolic proof as it stands. It fits endpoints numerically from m = 40 and m = 41, and it does not check run adjacency or the small-m degeneracies. Every coordinate is affine in (m, i), so the tables above, checked by hand for all m ≥ 0 including the empty runs at m = 0, are the proof. With them inserted, L4, L6 and L8 are complete.

### (Fat) Fattening: no gap
Theorem 13's proof carries over with labels in [μ+1, μ+3G], with δ and τ on [−h, h].
- **Labels.** The windows wℓ+[−h, h] for ℓ ∈ [μ+1, μ+3G] tile [wμ+h+1, wμ+h+3wG], using w − h = h+1.
- **Lengths.** Every length c ≥ μ+1 ≥ 1, so wc > h ≥ |τ| and directions are kept. Each length becomes the window wc + [−h, h].
- **Order.** Consecutive lengths drop by at least w − 2h = 1.
- **Result.** Offset wμ+h, with wG legs.
- **Corollary 20.12.** Its S(J,2,1), with the centre at 0, is exactly an offset-0 top block of J legs of length 3, for J ≥ 3. G = 1 is (3,1,2), and G = 2 has none, which I confirmed exhaustively.
  - So k = (2m+1)G for G ∈ {1} ∪ [3, ∞).
  - The even values in [2m+2, 16m+6] are 8m+4 and 12m+6 (G = 8 gives 16m+8).
  - The composite case: if 2m+1 = w(2μ+1), then wμ+h = m. Correct.
- I did not verify "splits carry over as wT0+h" in detail. It is plausible, since the windows are monotone in ℓ, but it is unused here.

### (R) Reduction and dead end: no gap, but the target statement needs m ≥ 1
**Reduction.** The equivalence holds **for each fixed m** separately: odd k by F1 and O, even k ≥ 16m+8 by (E), and nothing from other offsets is used.
- **Scope fix.** At m = 0, k = 2 = 2m+2 there is no block (exhaustive). So "a block for every m and every k ≥ 2m+1" **Fails** at (m, k) = (0, 2). Items 3 and 6 should say m ≥ 1 wherever k = 2m+2 is involved. F2 is stated for m ≥ 1 only.
- At m = 0 every other k ≥ 1 is covered: odd k by F1 and O, k = 4 and 6 by L4 and L6, even k ≥ 8 by (E).

**Layering on (x1, x2).** The proof is sound. One step is stated before it is proved.
- From {x1} ∪ {x2} = S = {L1} ∪ {L2} and {x1} = {L1}, we get {x2} = {L2}, and so {x3} = {L3} = I ∖ S.
- The report's "c = b + c′ with both above S" is premature: only c is immediately above S.
  - In a down-leg, c′ = b − c ≤ M+2k−m−1, so c′ is below S.
  - The above-S lengths therefore all come from the A up-legs, which forces every up-leg's c′ above S.
  - Then Σc = Σc′ over the up-legs gives Σb = 0, so there are no up-legs.
  - So S is the top 2k labels, and Lemma N gives k ≥ 2(m+k)+1, a contradiction.
- **Suggested wording.** "Up-legs have c above S; down-legs have c and c′ below S. Counting then forces c′ above S for every up-leg."

### Other wording corrections
- Item 4: say "Proved by the interval tables (written out for L4; L6 and L8 as in referee AL)" rather than pointing at script output.
- Item 1 and the fattening lemma are still "Proved … not yet refereed". This is one referee's verdict; CLAUDE.md requires two.

Files: only `/home/user/graceful/src/attack2/explore/referee_top3b_AL/ref.py`. There is no `__pycache__` and no binary, and nothing is committed.
