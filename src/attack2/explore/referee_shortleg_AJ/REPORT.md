<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee AJ: shortleg/REPORT.md

**Verdicts.** Theorem F: no gap. The written proof is too terse, and the full version is below. Theorem S2: no gap; Lemma B needs one wording fix. TB counterexample: confirmed, including minimality, for every k and every N ≤ 40 at m = 1.

Everything I wrote is in `/home/user/graceful/src/attack2/explore/referee_shortleg_AJ/`. All of it is my own code, none of the repo's:
- `blk.cpp`: exhaustive search. It deals lengths largest first. Because lengths decrease outward, each length goes on the current outer end of some leg, so the search is complete. Every block it finds is re-checked from the definition.
- `satcheck.py`: a CP-SAT model, as a second method.
- `nl.cpp`: enumerates all blocks at m = 1, k = 3 and checks Lemma NL.
- `corner2.cpp`: my own re-implementation of the Lemma B relaxation.
- `tbscan.py`: drives the TB scan.
- Logs: `F.out`, `S2.out`, `NL.out`, `corner2.out`, `sat.out`, `tb_m1_N*.out`.

I committed nothing; the binaries and `__pycache__` are deleted. **Someone else committed this folder while I was working, binaries included.** `git status` now shows `blk`, `corner2` and `nl` as deleted and `sat.out` as modified.

### (F) Theorem F: no gap

I rebuilt the proof step by step.

**Setting.**
- All 2m+1 legs are even, so the coin bound's slack is Δ = EO/2 = 0. The coin word is exactly the ladder: ranks 1..H are valleys, ranks H+1..H+2m+1 are tips, and ranks H+2m+2..N are 0-coin labels ("highs").
- Here H = b/2 − 1 and N = 4m + b.
- A short leg (p, q) has its first label p among the highs and its tip q among the tips. It has no interior vertices, so the long leg A owns every valley.
- On A = a1 … ab, write a_{2i−1} = high i (for i = 1..H+1) and a_{2i} = valley i.

**Step needed but not written: monotonicity.**
- Lengths decrease outward. From a_{2i−1} − a_{2i} > a_{2i+1} − a_{2i} we get a_{2i−1} > a_{2i+1}, so the highs decrease outward.
- From a_{2i+1} − a_{2i} > a_{2i+1} − a_{2i+2} we get a_{2i} < a_{2i+2}, so the valleys increase outward.
- So valley i has rank i. This is where F uses the decreasing condition; the coin bound itself never does.

**Columns and depths.**
- The column of a high is c = N+1 − rank. The top H+2m+1 ranks are exactly the highs, so C_i = i + g_i, where g_i is the number of short-leg first labels above A's i-th high.
- Depth is defined as r(lower end) + c(upper end) = N+1 − length, with the centre at rank −m. The depths are therefore exactly 1−m … N−m, as the report says.
- Every formula checks:
  - A's first edge has depth 1 + g_1 − m.
  - A's cells have depths 2i + g_i and 2i + 1 + g_{i+1}. This is a run with one hole at depth p + i for each short-leg column p strictly between C_i and C_{i+1}.
  - A short leg's first edge has depth p − m.
  - A short leg's tip edge has depth ≥ (H+1) + c(p). A's tip edge has depth ≥ 2H + 2.

**Step 1.**
- Cells have depth ≥ 2 + g_1, and tip edges have depth ≥ H + 2 > 1 + g_1, because g_1 ≤ 2m < H.
- So depths 1−m … 1+g_1 must all be first edges. That makes columns 1 … m+1+g_1 all first labels.
- A has only one first label, at column 1 + g_1. So columns g_1+2 … g_1+m+1 are short legs lying between C_1 and C_2. They make holes at depths g_1+3 … g_1+m+2.

**Step 2.** The report skips one step here.
- First, counting short legs gives g_1 + m ≤ 2m, so g_1 ≤ m. Hence every hole has depth ≤ 2m + 2 < H + 2 when H ≥ 2m+1. So no tip edge can plug a hole.
- The holes must therefore be first edges, at the new columns g_1+m+3 … g_1+2m+2.
- That uses g_1 + 2m short legs in total, so g_1 = 0. Then C_2 = m+2, and C_3 = 2m+3 because H ≥ 2.

**Step 3.**
- The second group sits between C_2 and C_3 and makes holes at m+5 … 2m+4. These are interior to the cell run.
- No short legs are left, so only tip edges can plug them. A short leg's tip edge has depth ≥ (H+1) + 2 = H + 3, since its column is ≥ 2. A's tip edge has depth ≥ 2H + 2.
- So H + 3 ≤ m + 5, i.e. H ≤ m + 2. Against H ≥ 2m+1 this is impossible for m ≥ 2, and leaves only H = 3 for m = 1.
- The thresholds follow: H ≥ 2m+1 is b ≥ 4m+4; for m = 1 the excluded range is H ≥ 4, i.e. b ≥ 10.

**Exhaustive check** (even b from 2 to 4m+16). The largest b with a block is:

| m | largest b with a block | theorem's range | blocks in that range |
|---|---|---|---|
| 1 | 8 | b ≥ 10 | none |
| 2 | 8 | b ≥ 12 | none |
| 3 | 10 | b ≥ 16 | none |
| 4 | 10 | b ≥ 20 | none |

- This agrees with the report's Observation 2⌊(m+1)/2⌋ + 6.
- The theorem is sharp only at m = 1. For m ≥ 2 the true threshold is far lower (b ≥ 10, 10, 12, 12 fail for m = 1..4).
- CP-SAT agrees on these cases: (2^4, 8) has a block; (2^4, 10) and (2^6, 12) have none; (2^6, 10) and (2^8, 10) have blocks. (2^8, 12) was UNKNOWN at 600 s; `blk` says none.

**Wording.** Add the monotonicity step, the definitions of column and g_i, the g_1 ≤ m step, the tip-edge bound H + 3 (column ≥ 2), and the remark that F uses decreasing lengths. Say that the threshold is sharp only at m = 1.

### (S2) Theorem S2: no gap; Lemma B needs rewording

**Lemma NL is correct.**
- The coin identity gives Σ w·r = N(N+1)/2 − m(N−k). Abel summation gives Σ(w − g)·r = Σ_t (G_t − W_t) = Δ.
- So Δ = ((k−1−2m)(N−k) + EO)/2. At k = 3 this is EO/2, and EO ∈ {0, 2}.
- Δ = 1 means exactly one t has W_t = G_t − 1, i.e. one coin moves up one rank.
- Checking each adjacent pair of the ladder:
  - (4,4) and (0,0) are impossible (a label would get 5 coins, or −1).
  - (3,3), (3,1) and (1,1) change the number of odd-coin labels. That number must be 3, because the odd-coin labels are exactly the tips.
  - That leaves only α and β. E ≥ 1 and O ≥ 1 are forced because EO = 2.
- The "H+1 four-coin labels" reason in the report is true but redundant.
- My own enumeration of every block at m = 1, k = 3, legs ≥ 2, N ≤ 22 gives exactly the report's 3,296 ladder, 3,015 α and 3,289 β blocks. Extending to N ≤ 28 (119,253 blocks) finds no other coin word.

**Lemma X is correct.**
- Labels lie in 2..N+1, so the largest non-first length is N−1. Lengths N+1 and N are therefore first edges.
- If N−1 is not a first edge, it is the edge {2, N+1}, so 2 is x2 of the N+1 leg.
- Length N−2: the edge {3, N+1} is impossible (N+1 is full), and {2, N} is impossible (N starts a different leg). So N−2 is a first edge.

**Lemma B is a valid relaxation.** In `corner.py`:
- The roles match Lemma NL rank for rank, and the 9 variants are exactly the possible cases. (E,O) = (2,1) or (1,2) forces α or β, and S's tip is an even tip.
- Tails can start only at E/O tips other than S's tip, and cannot pass through a tip.
- Valley/high alternation is enforced, and labels are used once.
- What it leaves free: ranks below 1 and above N, p, the first labels, which leg owns which tip, and the lengths of A and B.
- So every real block gives a run in the model, and the model's run is an upper bound.

My `corner2.cpp` reproduces all 9 values: 6, 4, 2, 7, 3, 1, 3, 6, 4. The model is also tight: across all real blocks with N ≤ 28, the largest λ in each variant is exactly run + 1.

The "λ ≥" and "N ≤" columns follow from λ ≥ N − 3 − rank(q) with N = 2H + E + 3. I checked all 9 rows. The two hand cases are right:
- (3,0) is the S-tip-at-H+1 row. The argument forces X's tip to t2, Y's to t3, S's to t1, and the run to 2..6.
- (1,2)β gives 2..4.

**Wording fix for Lemma B.** As written, it uses T without defining it and assumes "λ ≥ 9", which is not the real hypothesis. State it as:

> min(λ − 1, N − 3) ≤ R(variant), where R is the table's longest run.

Proof: lengths 2..min(λ−1, N−3) are neither S's lengths (p and λ) nor first lengths (each ≥ N−2), so they are non-first edges of A or B. Then for N ≥ 18 we have N − 3 ≥ 15 > 7 ≥ R, so λ ≤ R + 1, and the table gives N ≤ 17. Keep "one step is a finite case check by program".

**Exhaustive check** (every (2, a, b), 6 ≤ N ≤ 32):
- N = 17 has blocks: (2,3,12), (2,4,11), (2,5,10), (2,6,9), (2,7,8). In each, S = (15, 7) and λ = 8, the α corner.
- Every multiset containing a 2 fails for 18 ≤ N ≤ 32.
- The only failures below 18 are (2,2,10..13) and (2,4,9), as the report says.

### (TB) Counterexample (2,2,2,30): confirmed, and smallest

- `blk` finds no block (2,187 nodes). My own CP-SAT model also returns INFEASIBLE.
- Without the decreasing condition, CP-SAT finds a block (344 s), which matches the report's contrast.
- **Coverage at m = 1:** every multiset with k ≥ 4 legs, each ≥ 2, for every k from 4 to ⌊N/2⌋ and 8 ≤ N ≤ 40. That is 16,611 multisets for N ≤ 36 and 35,476 for N ≤ 40. Every one was decided, with no timeouts, and the only one without a block is (2,2,2,30).
- m = 1 is the least m allowed, so this is the smallest counterexample by least m, then least N.
- Spot checks of other claims in the report:
  - (2,2,2,b) has no block at b = 38, 39, 42, and has one at b = 28, 32, 36, 40.
  - At m = 2, (2^5, 26) has no block (both methods); (2^5, 24) has one.

**Wording.** "Fails" is the right status word. The report's coverage sentence ("k = 4 from N = 23; …; README covers N ≤ 26") can be replaced by "all k ≥ 4, all N ≤ 40 (`referee_shortleg_AJ/tbscan.py`)".
