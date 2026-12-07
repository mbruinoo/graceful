<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report for topL/REPORT.md (Theorem W, the coin bound)

**Result: Theorem W and all its corollaries hold. I found no mathematical gap in (1), (2) or (4). There is one justification gap in (3), in the band-block count, and I give a fix below. There are also some wording errors.** My brute force found no counterexample and no break in the equality structure, in the range listed at the end.

### (1) Theorem W: no gap
- **Coin identity (★).**
  - `Σ_legs Σ_{j≥2} x_j = Σ_legs Σ_{j≥2} L_j` holds because the label set equals the length set and `x1 = L1`.
  - The formula `L_j = x_{j−1} + x_j − 2lo_j` is right, so `D = 2Σlo_j + xℓ − Σx` is right.
  - Summing `D` over the legs gives exactly `Σ w(v)·v = Σ v`.
  - Each leg holds `2ℓ−1` coins, so the total is `2N−k`.
- **Per-leg cap.** `B_ℓ(j) = min(4j, 2ℓ−1)` is right. No label carries more than 4 coins:
  - an interior label carries at most 4;
  - `x1` carries 0 or 2 when `ℓ ≥ 2`;
  - a tip carries 1 or 3;
  - when `ℓ = 1`, `x1` is the tip and carries 1.
  - The leg total is `2ℓ−1`.
  - The increments are right. `2ℓ−1 = 4(⌈ℓ/2⌉−1) + r`, with `r = 3` for even `ℓ` and `r = 1` for odd `ℓ`. For `ℓ = 1` there are no fours and `r = 1`; for `ℓ = 2` there are no fours and `r = 3`.
  - Coins depend only on relative order, so checking all permutations of `1..ℓ` covers every leg. For `ℓ ≤ 9` the cap holds and is attained.
- **Sum of the t largest increments.** Each `B_ℓ` is concave with `B_ℓ(0) = 0`, so the best sum over allocations with `Σ j_i = t` is the greedy sum of the `t` largest increments. I also checked this by exhaustive allocation on sample leg sets.
- **Counting.** `2H = N − k − E` is right, so there are `H + E` zero ranks.
- **Abel summation.** `Σ w_r·r = Σ_{t<N} (T − W_t)` holds, with the same total `T = 2N−k` for the block's coins and the ladder. So `W_t ≤ G_t` gives `m(N−k) ≤ F`.
- **Algebra.** `2F = (k−1)(N−k) + EO` holds. I checked it exactly for all `H, E, O < 30`.
- **Decreasing condition.** The decreasing condition is indeed never used. My brute force confirms this on free (non-decreasing) blocks as well.

### (2) Corollaries: no gap
- **Same parity.** This is immediate. It needs only `N > k` and `EO = 0`, so it is slightly more general than "legs ≥ 2".
- **All legs ≥ 2.**
  - `N−k ≥ E+2O` holds.
  - With `a = 3−2√2`, the discriminant `a² − 6a + 1` is 0, which gives `EO ≤ a(E+O)(E+2O)`. I also checked this numerically for `E, O < 200`.
  - So `k ≥ (2m+1)/(1+a) = (2+√2)(2m+1)/4`. This step is correct.
  - The integer-form least `k` equals `⌈(2+√2)(2m+1)/4⌉` for `m ≤ 40`, and equals `2m+1` exactly for `m ≤ 2`.
  - The sequence for `m = 3..10` is `6, 8, 10, 12, 13, 15, 17, 18`, as stated.
- **Legs of length 1 allowed.** "Some leg ≥ 2" is the correct and stronger hypothesis, but the §1 proof covers only `E ≥ 1`.
  - For `E ≥ 1`: `N−k ≥ E ≥ 1` and `O ≤ k−1`, so `k ≥ m+1`.
  - For `E = 0` with some leg ≥ 3: the same-parity corollary gives `k ≥ 2m+1 ≥ m+1`.
  - So the §1 corollary should say "some leg ≥ 2" and add the `E = 0` case in one line.
  - Sharpness: the block `(2m+2, m+1)` plus the singletons `m+2..2m+1` is valid and decreasing. I checked it for `m < 60`, and it attains equality in W.
  - The integer form gives least `k = m+1` for `m < 30`.

### (3) Equality case: no gap. Band-block count: one justification gap
**Equality structure: no gap.**
- Equality holds iff `W_t = G_t` for every `t`, that is, iff the coins by rank are exactly the ladder.
- The deductions in §1 are valid: no 2-coin labels, `x1 > x2`, every interior label a peak or a valley, and the leg alternates.
- One step should be made explicit. That even legs end going down follows per leg from `4·#valleys + tip = 2ℓ−1 (mod 4)`. This also gives exactly `⌈ℓ/2⌉−1` valleys per leg.
- The converse is also true: a ladder block attains equality.

**Band blocks: gap at one step.**
- **The gap.** "Zigzag convergence forces the bands to be `L, 1, L−1, 2, …`" is asserted, not shown. Total variation alone does not force it: at `L = 4` the order `3,1,4,2` has the same total `10k²` as `4,1,3,2`.
- **The fix.** The fix is short and does not need the order in advance. Let `d_j = |a_{j−1} − a_j|`, where `a_0 = 0` and `a_j` is the band at position `j`. With `k = 2m+1`, the lengths at position `j` lie in `(d_j·k − k, d_j·k + k)`.
  - By induction on `d`, the value `dk−m` can only be a length at a position with `d_j = d`.
  - That position's `k` lengths sum to `d·k²` and come from band `d` plus `m` values of band `d+1`. So they are exactly band `d`.
  - A second position with the same `d` would have only `m < k` values available.
  - Hence the `d_j` are a permutation of `1..L`. So `0, a_1, …, a_L` is a graceful labelling of a path with 0 at one end, and that labelling is the unique zigzag `L, 1, L−1, 2, …`. The induction forces it: the edge of length `L` must be `0–L`, the edge of length `L−1` must be `L–1`, and so on. I checked uniqueness for `L ≤ 9`.
  - With that in place, the rest of the count is correct, including the bijection between offset steps and `CP(m,0)`. `#CP(m,0) = #{σ on [−m,m] : y − σ(y) bijective} = 2, 6, 28, 244` for `m = 1..4`.
  - So with this fix the claim stands.
- **Counts reproduced independently.** Every one matches §3 (blocks / band blocks):

| m | L = 2 | L = 3 | L = 4 | L = 5 | L = 6 | L = 7 |
|---|---|---|---|---|---|---|
| 1 | 2 / 2 | 4 / 4 | 10 / 8 | 24 / 16 | 69 / 32 | 203 / 64 |
| 2 | 6 / 6 | 36 / 36 | 348 / 216 | | | |
| 3 | 28 / 28 | | | | | |

  These are with decreasing lengths. Dropping the decreasing condition gives the same counts for every case I ran (`m = 1, L ≤ 5`; `m = 2, L ≤ 3`; `m = 3, L = 2`).

### (4) Counterexample: no gap
- The block `(16,5,10) (14,4,11) (17,8) (15,7) (13,9) (12,6)` is valid and decreasing. Its labels and its lengths are each exactly `4..17`. It is an equality (ladder) block.
- **Smallest:**
  - for `m ≤ 2`, W excludes every `k ≤ 2m` with legs ≥ 2 (checked for legs ≤ 13);
  - at `m = 3`, W allows exactly `(3,3,2^4)` and `(3^3,2^3)` with `k ≤ 6` (legs 2..11), so `N = 14` is least.
  - "Smallest" here means least `m`, then least `N`, among blocks with legs ≥ 2.
- I also checked the `m = 10`, `(9,9)` block with 18 legs: it is valid and decreasing.
- I did not check the existence of `(3^3,2^3)` at `m = 3` separately.

### Wording corrections
1. **Summary item 3 contradicts the §2 table.** It says "k = 2m at m = 3,4,5,6,8,9; k = 2m−1 at m = 7". The table gives `k = 15 = 2m−1` at `m = 8` and `k = 17 = 2m−1` at `m = 9`. It should read: `k = 2m` at `m = 3..6`, `k = 2m−1` at `m = 7, 8, 9`, `k = 2m−2` at `m = 10`.
2. **Item 4 vs §1.** Use "some leg ≥ 2" in both places and add the `E = 0` case to the §1 proof, as in (2) above.
3. **Band-block step.** Replace "zigzag convergence forces" with the graceful-path argument in (3).
4. **Equality list.** "Then all peaks and first labels": for legs of length 1, `x1` is an odd tip, so the wording should allow for that. The tip-direction step should cite the per-leg mod-4 count.
5. **Status word.** The report's opening line says "Proved … not yet refereed". Under CLAUDE.md, a multi-agent result is **Proved** only after two independent referees find no gap, so the coordinator should state it that way.
6. **Novelty.** The report says Theorem W has not been checked against the literature. That should stay stated until someone checks it.

### Independent program and range covered
- **`brute.cpp`** is my own exhaustive DFS. For every block it checks the coin identity (★), the inequality W, and that equality holds iff the block has the ladder structure (checked directly from the labels). It also counts band blocks.
  - Free lengths, all multisets of legs:
    - `m = 0`: `N ≤ 12`
    - `m = 1..4`: `N ≤ 14`
  - Decreasing lengths, all multisets:
    - `m = 1..5`: `N ≤ 16`
  - Extra runs at `k = 2m+1` with all legs the same length `L`:
    - `m = 1`: `N = 18, 21`
    - `m = 2`: `N = 20`
  - About 2.3 million blocks in total. There were 0 failures of the identity, 0 violations of W, 0 equality cases without the ladder structure, and 0 ladder blocks without equality.
- **`checks.py`** checks the per-leg cap (`ℓ ≤ 9`), the algebra, the corollary bounds, the counterexamples, the `CP` counts and the uniqueness of the band order.

I did not check README §15's `BLOCK(m, L)` (the sharpness claim in summary item 2).

Files are in /home/user/graceful/src/attack2/explore/referee_topL_AD/:
- brute.cpp
- checks.py

I deleted the binary, and there is no `__pycache__`. I committed nothing. However, someone else committed this folder while I was working, including the binary. So `git status` now shows `brute` as deleted and `brute.cpp` as modified.
