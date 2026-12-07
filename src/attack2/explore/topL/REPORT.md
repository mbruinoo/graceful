<!-- Helper hand-back, saved verbatim by the coordinator. -->

Theorem W, the coin bound (Proved; complete argument in §1, not yet refereed).** Take any top block at offset `m` with `k` legs of lengths `ℓ_i ≥ 1`. Let `N = Σℓ_i`, let `E` be the number of legs of even length and `O` the number of legs of odd length. Then
   **`2m(N−k) ≤ (k−1)(N−k) + E·O`.**
   The argument is one picture. Every edge of a leg other than the edge at the centre puts 2 coins on its lower end, and every leg puts 1 coin on its tip. Then "coins × label" balances "label". The argument never uses the condition that lengths decrease along a leg.
2. **Lemma N_L, and more (Proved, corollary).** Suppose every leg has length `≥ 2` and all legs have lengths of the same parity. This covers every equal-length block `L^k` for every `L`, and also mixes such as `(10,2,2)`. Then `k ≥ 2m+1`.
   - The bound is sharp for every `L`: README §15's stacking block `BLOCK(m, L)` has `k = 2m+1`. I re-checked it from the definition with my own checker for `m ≤ 40`, `L ≤ 40`.
   - Lemmas N and N3 are the cases `L = 2, 3`.
3. **For mixed parity, `k ≥ 2m+1` Fails (smallest counterexample `m = 3`, legs `(3,3,2,2,2,2)`, `k = 6`).** One block: `(16,5,10) (14,4,11) (17,8) (15,7) (13,9) (12,6)`. Its lengths are 16,11,5 | 14,10,7 | 17,9 | 15,8 | 13,4 | 12,6, so labels and lengths are both exactly `4..17`.
   - The correct statement is Theorem W. For legs `≥ 2` it gives **`k ≥ (2+√2)(2m+1)/4 ≈ 0.854(2m+1)`** (Proved).
   - Observation: the integer form of Theorem W is attained for every `m` I tested. Mixed blocks with `k = 2m` exist at `m = 3, 4, 5, 6, 8, 9`. With `k = 2m−1` they exist at `m = 7`, and with `k = 2m−2` at `m = 10`.
4. **Legs of length 1 (Proved).** If some leg has length `≥ 2`, Theorem W gives `k ≥ m+1`. This is sharp: legs `(2, 1^m)` with the long leg `(2m+2, m+1)` form a block. If all legs have length 1, every `k` works. So the statement has to be about legs of length `≥ 2`.
5. **Equality case (Proved).** Equality in Theorem W holds exactly for "ladder" blocks:
   - every leg is a zigzag `x1 > x2 < x3 > …`;
   - its interior valleys are the `H` smallest labels;
   - next come the tips of the even legs, then the tips of the odd legs, then all peaks and first labels.

   In particular this holds at `k = 2m+1` whenever all legs have the same parity.
   - *Band blocks* are blocks where each position fills one band of width `k`. With `k = 2m+1` legs of length `L`, there are exactly **`(#CP(m,0))^{L−1}`** band blocks (Proved).
   - For `L = 2, 3` every block is a band block (as already known). For `L ≥ 4` there are strictly more blocks than band blocks (Observation, counts in §3). I have no formula for the total.
6. **Evidence tables (Observation).** For `L = 4..8` and `m ≤ 3`, a block of `k` legs exists exactly when `k ≥ 2m+1` (`k ≤ 2m+6`). Mixed tables for `m = 1, 2` are in §4.

### 1. Theorem W: statement and proof

**Setting.** A leg is `x1, …, xℓ` with `x0 = 0`. Its lengths are `L_j = |x_{j−1} − x_j|`, and every `L_j ≥ 1` because labels are distinct and positive. The block uses labels `m+1..m+N` once each and lengths `m+1..m+N` once each. The decreasing condition is not used anywhere below.

**Step 1: the coin identity.** For each leg, set `D = Σ_{j≥2} (x_j − L_j)`.
- Every first label equals its first length, and the label set equals the length set. So `Σ_legs D = 0`.
- For `j ≥ 2`, put `lo_j = min(x_{j−1}, x_j)`. Then `L_j = x_{j−1} + x_j − 2·lo_j`.
- Hence `Σ_{j≥2} L_j = 2Σx − x1 − xℓ − 2Σ_{j≥2} lo_j`, and so `D = 2Σ_{j≥2} lo_j + xℓ − Σ_{j=1}^{ℓ} x_j`.
- Define the coins `w(v)` on each label `v`: `w(v) = 2·#{edges j ≥ 2 of v's leg whose lower end is v} + [v is the tip xℓ]`. Summing over legs gives

  **(★) `Σ_v w(v)·v = Σ_v v`.**

  The total number of coins is `2(N−k) + k = 2N − k`.

**Step 2: coins per label.**
- An interior label touches 2 edges, so it carries at most 4 coins: 4 at a valley, 0 at a peak, 2 on a monotone stretch.
- A tip carries 3 coins if it is reached going down, 1 if going up.
- `x1` carries 2 coins if `x1 < x2`, otherwise 0. For `ℓ = 1`, `x1` is the tip and carries 1 coin.
- A leg of length `ℓ` holds `2ℓ − 1` coins. So its `j` lowest labels hold at most `B_ℓ(j) = min(4j, 2ℓ−1)` coins.
- `B_ℓ` has increments `4, …, 4, r, 0, …`. There are `⌈ℓ/2⌉ − 1` fours, and `r = 3` if `ℓ` is even, `r = 1` if `ℓ` is odd.

**Step 3: the ladder.** Let `W_t` be the number of coins on the `t` smallest labels of the whole block.
- `W_t` is a sum over legs of per-leg prefix sums, each bounded by `B_ℓ`. The increments of each `B_ℓ` do not increase. So `W_t ≤ G_t`, the sum of the `t` largest increments over all legs.
- In other words, `G` is the prefix-sum function of the *ladder*: 4 coins on ranks `1..H`, 3 coins on the next `E` ranks, 1 coin on the next `O` ranks, 0 after. Here `H = Σ(⌈ℓ/2⌉ − 1)`, so `2H = N − k − E`.
- Write labels as `v = m + r` with rank `r = 1..N`. Then (★) becomes `m(N−k) = N(N+1)/2 − Σ w·r`.
- By Abel summation, `Σ_r w_r·r = Σ_{t=0}^{N−1} (2N − k − W_t)`. So `Σ w·r ≥ Σ_r g_r·r`, where `g` is the ladder.

**Step 4: algebra.** Let `F = N(N+1)/2 − Σ_r g_r·r`.
- The ladder has `H + E` zero-coin ranks at the top, because `N = 2H + E + k`.
- So `2F = (H+E)(N+H+k+1) − 3H(H+1) − 2E(2H+E+1) = 2Hk + 2Ek − 2H − E − E²`.
- This equals `(k−1)(2H+E) + E(k−E) = (k−1)(N−k) + EO`. I checked it both by hand and with sympy.
- Hence `2m(N−k) ≤ (k−1)(N−k) + EO`. ∎

**Corollaries.**
- **Same parity.** If `N > k` and `EO = 0`, then `m ≤ (k−1)/2`, so `k ≥ 2m+1`. ∎
- **All legs `≥ 2`.** Here `N − k ≥ E + 2O`. With `a = 3 − 2√2`: `EO ≤ a(E+O)(E+2O)`. Put `E = tO`; the inequality becomes `a·t² + (3a−1)·t + 2a ≥ 0`, whose discriminant `a² − 6a + 1` is `0`. So `2m ≤ (k−1) + a·k`, i.e. `k ≥ (2m+1)/(4 − 2√2) = (2+√2)(2m+1)/4`. ∎
  - Computed: the least `k` allowed by the integer form of W equals `⌈(2+√2)(2m+1)/4⌉` for all `m ≤ 40`.
  - It equals `2m+1` exactly for `m ≤ 2`. It is `6, 8, 10, 12, 13, 15, 17, 18, …` for `m = 3, 4, …`.
- **Some leg even, legs of length 1 allowed.** `N − k ≥ E`, so `EO/(N−k) ≤ O ≤ k−1`, giving `m ≤ k−1`. ∎

**Equality (Proved).** Equality holds iff `W_t = G_t` for every `t < N`, i.e. the coins on the ranks are exactly the ladder. In that case:
- there are no 2-coin labels;
- every interior label is a valley (4 coins) or a peak (0 coins);
- `x1` has 0 coins, so `x1 > x2`;
- the odd-coin labels are exactly the tips: even legs end going down, odd legs end going up;
- each leg has at most `⌈ℓ/2⌉ − 1` interior valleys, and the total is `H`, so every leg has exactly that many.

So every leg is a zigzag, with ranks in the order: valleys, then even tips, then odd tips, then the rest. This matches top3's L=3 structure. Note that top3's per-leg step "uses `L3 < L2`", but the weight form shows that step is not needed.

**Band blocks at `k = 2m+1` (Proved).**
- Bands have width `k`, and band `q` is `qk + [−m, m]`. Suppose position `j` fills one band. Zigzag convergence forces the bands to be `L, 1, L−1, 2, …`.
- The lengths at position `j` sum to `d·k²` with `d = L − j + 1`. Peeling from the smallest band upwards ("sum of `k` distinct values ≥ band sum"), the lengths at each position fill band `d`.
- Write labels as `qk + u` with offset `u ∈ [−m, m]`. The block is then a sequence of maps `u_1, …, u_L` such that each `u_{j−1} − u_j` is a bijection onto `[−m, m]`. Each step is an independent choice of a permutation `σ` of `[−m, m]` for which `y − σ(y)` is a bijection.
- There are exactly `#CP(m,0)` such `σ` (substitute `σ'(i) = n+1−σ(i)`). So there are `(#CP)^{L−1}` band blocks. ∎

### 2. Mixed parity below `2m+1` (Observation)

Blocks found with legs `(2^E, 3^O)` at the least `k` allowed by Theorem W. Each block was checked from the definition by `sat.py`'s checker.

| m | k | 2m+1 | (E,O) found |
|---|---|---|---|
| 3 | 6 | 7 | (4,2), (3,3); exhaustive (`tbl`) |
| 4 | 8 | 9 | (3,5), (4,4), (5,3), (6,2): all four allowed |
| 5 | 10 | 11 | (3,7) … (8,2): all six allowed |
| 6 | 12 | 13 | (6,6) |
| 7 | 13 | 15 | (6,7), (7,6), (8,5), (9,4): all four allowed |
| 8 | 15 | 17 | (7,8), (8,7), (10,5) |
| 9 | 17 | 19 | (8,9), (10,7) |
| 10 | 18 | 21 | (9,9), (12,6) |

- At `m = 3`, Theorem W allows exactly the two multisets `(3,3,2^4)` and `(3^3,2^3)` with `k = 6`, and both exist. So this is the smallest failure of "`k ≥ 2m+1`" for legs `≥ 2`: `m ≤ 2` is excluded by W, and `N = 14` is the least `N`.
- The `m = 10` cases are equality cases of W, solved with the ladder structure imposed (`--ladder`; this structure is forced at equality). The `(9,9)` block is: `(52,16,37) (48,11,29) (47,12,36) (46,13,32) (45,14,34) (44,18,35) (43,15,31) (42,19,33) (39,17,30) (55,21) (54,22) (53,23) (51,24) (50,25) (49,20) (41,26) (40,28) (38,27)`.
- Not resolved (CP-SAT UNKNOWN at 280 s): `m = 10, (10,8)` and `m = 14, (13,12)`. The run of `m = 14, (15,10)` was cut off by the container restart and not repeated.
- **Conjecture (evidence above):** the integer form of Theorem W is exact for legs `≥ 2`. That is, the least `k` over all multisets is `⌈(2+√2)(2m+1)/4⌉`, attained by some `(2^E, 3^O)`.

### 3. Equality counts, `k = 2m+1` legs of length `L` (Observation, exhaustive; `equality.py` re-checks every block and the forced structure)

Blocks are counted as unordered sets of legs.

| L | m=1 | m=2 | m=3 | band blocks `#CP^{L−1}` (#CP = 2, 6, 28) |
|---|---|---|---|---|
| 2 | 2 | 6 | 28 | same |
| 3 | 4 | 36 | 784 | same |
| 4 | 10 | 348 | 86614 | 8, 216, 21952 |
| 5 | 24 | 4036 | 15601662 | 16, 1296, 614656 |
| 6 | 69 | 55111 | – | 32, 7776 |
| 7 | 203 | – | – | 64 |

- Every enumerated block is a zigzag with the ladder ranks, and the band-block counts match `#CP^{L−1}` in every case run.
- The `L = 5, m = 3` total comes from `tbl -c`. The structure check there was not run because the output is too large.
- For `L ≥ 4` the peaks, and for `L ≥ 5` the valleys, are not forced into single bands. Example at `L = 4, m = 1`: `(13,2,11,6) (12,4,8,5) (10,3,9,7)`.
- **Answer to the question asked: no, the count is not `(#CP)^{L−1}` for `L ≥ 4`.** That formula counts only the band blocks. I found no formula for the total.

### 4. Evidence tables (Observation; `tbl` exhaustive DFS, every block re-checked from the definition)

**Equal lengths.** For `L = 4, 5, 6, 7, 8` and `m = 1, 2, 3`:
- no block for every `k ≤ 2m` (exhaustive; also implied by Theorem W);
- a block for every `2m+1 ≤ k ≤ 2m+6`.

**Mixed lengths, all multisets with each leg `≥ 2`:**

| m | k | range | multisets | blocks | none |
|---|---|---|---|---|---|
| 1 | 3 | N ≤ 22 | 204 | 157 | 47; smallest `(10,2,2)` |
| 1 | 4 | N ≤ 24 | 359 | 359 | 0 |
| 2 | 5 | N ≤ 20 | 113 | 110 | 3: `(10,2^4)`, `(11,2^4)`, `(12,2^4)` |
| 2 | 6 | N ≤ 20 | 64 | 64 | 0 |

- For `m ≤ 2`, `2m+1` is the true minimum: W excludes every `k ≤ 2m` for `m = 1, 2`.
- "Every multiset works" first holds at `2m+2` in these ranges, which agrees with Conjecture TB.
- The `m = 1, k = 3` failures include mixed-parity triples such as `(14,5,3)` and all-odd triples such as `(15,3,3)`.

### Open

- A proof that W is exact for mixed parity (no explicit family found).
- A formula for the total number of blocks with `k = 2m+1` legs of length `L ≥ 4`.
- An explanation of the failures at `k = 2m+1` such as `(10,2,2)`. For same parity these are ladder blocks, so the full rank structure is forced, but I found no short contradiction.

### Dead ends

- **Per-leg `L·min − max`:** fails for `L ≥ 4`. Smallest violation is `(5,1,4,2)`.
- **Global relaxation "at most 4 coins per label":** too weak. It allows `k ≈ 8m/7` for length 2. The per-leg cap `min(4j, 2ℓ−1)` is what is needed.
- **Mixing coefficient vectors across different `L`** (the N/N3 style with min and max): cannot work, because mixed blocks really do beat `2m+1`.

### Files (all in `/home/user/graceful/src/attack2/explore/topL/`)

- `tbl.cpp`: exhaustive DFS, any leg lengths. Modes: `-c` counts, `-p` prints every block.
- `sat.py`: CP-SAT model (8 workers; 4 for the m=6 and restarted m=10 runs), with `--ladder` to impose the equality structure, plus the independent `check_block`.
- `verify.py`: checks the identity and the coin caps on all paths, with and without decreasing lengths, and the README band block for `m, L ≤ 40`.
- `ineq_test.py`: brute-force test of the per-leg inequalities. `greedy_bound.py`, `boundscan.py`: the bound itself. `equality.py`: equality structure and counts. `mixtable.py`, `mixscan.py`, `mixscan_parts.py`: mixed-length scans.
- Run scripts `lowk.sh`, `lowk2.sh`, `after.sh`, `after2.sh`; logs `lowk.out`, `lowk2.out`, `after.out`, `after2.out`, `m6.out`, `eqtable_*.out`.

The `tbl` binary is deleted and there is no `__pycache__`. I did not commit anything. However, `git status` shows this folder as already tracked: someone committed it while I was working, binary included. So the binary removal and my edits to `after.sh` and `ineq_test.py` now show as uncommitted changes. Novelty of Theorem W has not been checked against the literature (no web searches were allowed).


## Corrections after refereeing (coordinator, 7 Dec 2026)

Referees AD (opus) and AE (sonnet) found no gap in Theorem W, its corollaries, the equality structure or the m = 3 counterexample. Corrections:
* The name "Theorem W" is already used earlier in the README; the README calls this "the coin bound".
* Summary item 3: the least k found is 2m at m = 3..6, 2m−1 at m = 7, 8, 9, and 2m−2 at m = 10 (as in the §2 table).
* Same-parity corollary: the hypothesis needed is "same parity and some leg ≥ 2".
* k ≥ m+1: the hypothesis is "some leg ≥ 2"; the case E = 0 follows from the same-parity corollary.
* Equality: that even legs end going down follows per leg from 4·#valleys + tip coins = 2ℓ−1; legs of length 1 have x1 as an odd tip.
* Band-block count: "zigzag convergence forces the band order" is not a proof (AD). AD's replacement argument is in referee_topL_AD/REPORT.md §(3); it has had one reader, so the count stands as Observation in the README.
* AE did not rerun the tables of §2–§4; AD reproduced the §3 counts for the cases listed in its report.
