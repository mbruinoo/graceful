# Top blocks of equal legs of length 4 and 5 (`src/attack2/explore/hairs45/`)

## What was found

1. **New lines `k = 2m+2` and `k = 2m+3`.** At every offset `m ≥ 0` there is a top block of `k = 2m+2` legs and of `k = 2m+3` legs, for legs of length 4 and for legs of length 5 (Theorem LB below; **Proved** here, not yet refereed).
   - For `m ≥ 3` the blocks are explicit; for `m ≤ 2` they are search blocks.
   - With stacking (`k = 2m+1`, README 15) and fattening (`k = (2m+1)K`), the explicit lines at every `m` are now `2m+1`, `2m+2`, `2m+3` and every multiple of `2m+1`.
2. **README Conjecture P is settled (Theorem PW; Proved here, not yet refereed).** The punctured window `[−m,m] ∖ {0}` is self-similar for every `m ≥ 3`, by explicit translation pieces in each class of `m` mod 4, with a symbolic interval proof.
   - This is the core ingredient of item 1.
   - It also gives the README 15 consequence of Theorem 13A for every `m ≥ 3`, not only `m ≤ 30`: if `S` has a deal on `m` edges and `T_0`, `T_1` have deals on the same number of edges, then `S + T_0 + 2m·T_1` has a deal.
3. **Thresholds (Observation).** For lengths 4 and 5, search found a block for every `k ≥ 2m+1` it tried. The ranges are in the table below: `L = 4`, `m ≤ 5`; `L = 5`, `m ≤ 4`; `k` up to about `2m+12`. The coin bound `k ≥ 2m+1` is necessary (README, Proved), so in this range the coin bound is the exact threshold. For length 6 the only failure is the known `(m, k) = (0, 2)`.
4. **The mechanism: a band frame plus a small gadget.** It is the same picture for every leg length.
   - `2m` "k-step" legs zigzag between bands of `k` labels, with lengths dropping by exactly `k` per step; together they are one permutation of the punctured window.
   - `s+1` gadget legs (`k = 2m+1+s`) own `s+1` whole residue columns.
   - The gadget exists for `s = 1, 2`. With a punctured-window core it does **not** exist for `s = 3, 4` (searched at small `m`, dead end 3).

## Threshold table

*Observation.* Search: CP-SAT `cpsat.py`, with the DFS `tb.cpp` at small cases. Every block found was re-checked from the definition. The coin bound gives `k ≥ 2m+1` for equal legs of any length `L ≥ 2` (README 15, Proved).

| L | m | k searched | blocks found |
|---|---|---|---|
| 4 | 0 | 1–15 | every k (also Theorem 13.2) |
| 4 | 1 | 3–17 | every k |
| 4 | 2 | 5–19 | every k |
| 4 | 3 | 7–21 | every k |
| 4 | 4 | 9–23 | every k |
| 4 | 5 | 11–23 | every k (k = 11 is the stacking block) |
| 5 | 0 | 1–15 | every k (also Theorem 13.3) |
| 5 | 1 | 3–17 | every k |
| 5 | 2 | 5–19 | every k |
| 5 | 3 | 7–21 | every k |
| 5 | 4 | 9–23 | every k |
| 6 | 0 | 1–15 | every k except k = 2 (**Fails**, exhaustive; already README 13) |
| 6 | 1 | 3–17 | every k |
| 6 | 2 | 5–16 | every k |

*Notes on the table.*
- Logs: `scan_L4.out`, `scan_L5.out`, `scan_L6.out` (one core, 300 s per case).
- Eleven cases timed out on one core. All eleven were then found on 4 cores (`rerun.out`).
- No case with `k ≥ 2m+1` was shown infeasible except `(L, m, k) = (6, 0, 2)`.

**Conjecture:** for `L = 4, 5`, a block exists for every `m ≥ 0` and every `k ≥ 2m+1`.

## The band frame

Fix `L`, `m` and `k = 2m+1+s`.

- **Bands.** `B_b = [m+(b−1)k+1, m+bk]` for `b = 1..L`, and `B_b.r = m+(b−1)k+r` for `r ∈ [1,k]`. Call `r` the *column*.
- **k-step leg.** For columns `(r, t)`:
  - `L = 4`: the leg is `(B4.r, B1.t, B3.r, B2.t)`;
  - `L = 5`: the leg is `(B5.r, B1.t, B4.r, B2.t, B3.r)`.
- **Its lengths.** With `e = r − t`, the leg moves down, up, down, … and its lengths are `B_L.r`, `(L−1)k+e`, …, `2k+e`, `k+e`.
  - One line per move; for example `B3.r − B1.t = 2k+e`.
  - Consecutive lengths drop by `k`. The first drop is `x_2 > 0`.
- **Length columns.** Every length in `[m+1, m+Lk]` lies in exactly one *length column* `{c, c+k, …, c+(L−1)k}` with `c ∈ [m+1, m+k]`.
  - The top element of a length column is a first length, that is, a label of `B_L`.
  - A k-step leg with jump `e` uses the rest of column `c = k+e`.

## Theorem PW (punctured window; Proved here, not yet refereed)

**Statement.** For every `m ≥ 3` there is a permutation `σ` of `R_m = [1, 2m+1] ∖ {m+1}` whose jumps `r − σ(r)` run over `[−m, m] ∖ {0}`, each once.

Equivalently, `P_m = [−m,m] ∖ {0}` is self-similar in the sense of Theorem 13A, via `ψ(x) = σ(x+m+1) − (m+1)`. This proves README Conjecture P.

**Construction.**
- Write `m = 4a + res`.
- List `R_m` increasingly and cut it into runs. On each run put `τ(r) = r + d`, and set `σ(r) = 2m+2 − τ(r)`.
- The requirement becomes: `τ` permutes `R_m`, and the sums `r + τ(r)` run over `[m+2, 3m+2] ∖ {2m+2}`.
- All entries below are affine in `a`. `python3 pwproof.py --table` prints the full tables (runs, shifts, images, sums) for all four classes.

`m = 4a+3`:

| r | d | image | sums (step 2) |
|---|---|---|---|
| [1, 2a+2] | 6a+5 | [6a+6, 8a+7] | [6a+7, 10a+9] |
| [2a+3, 3a+2] | 2a+2 | [4a+5, 5a+4] | [6a+8, 8a+6] |
| [3a+3, 4a+3] | −2a−1 | [a+2, 2a+2] | [4a+5, 6a+5] |
| [4a+5, 5a+5] | −4a−4 | [1, a+1] | [4a+6, 6a+6] |
| [5a+6, 6a+6] | −1 | [5a+5, 6a+5] | [10a+11, 12a+11] |
| [6a+7, 8a+7] | −4a−4 | [2a+3, 4a+3] | [8a+10, 12a+10] |

`m = 4a`:

| r | d |
|---|---|
| [1, 2a−2] | 6a+3 |
| {2a−1} | 4a+2 |
| [2a, 4a−2] | 2 |
| [4a−1, 4a] | 2a+3 |
| [4a+2, 5a+2] | −4a−1 |
| [5a+3, 6a+2] | −2 |
| [6a+3, 7a+1] | −2a−1 |
| [7a+2, 8a+1] | −6a |

`m = 4a+1`:

| r | d |
|---|---|
| [1, a] | 4a+2 |
| {a+1} | 4a+2 |
| [a+2, 2a+1] | 2a−1 |
| {2a+2} | 6a+1 |
| [2a+3, 4a+1] | 4a |
| {4a+3} | 4a−1 |
| [4a+4, 5a+2] | −2a−2 |
| [5a+3, 6a+1] | 1 |
| [6a+2, 8a+2] | −6a−1 |
| {8a+3} | −4a−2 |

`m = 4a+2`:

| r | d |
|---|---|
| [1, a] | 4a+3 |
| [a+1, 2a] | 2a+2 |
| [2a+1, 4a+2] | 4a+3 |
| [4a+4, 5a+4] | −2a−4 |
| [5a+5, 6a+3] | 0 |
| [6a+4, 7a+3] | −6a−3 |
| {7a+4} | −2a |
| [7a+5, 7a+6] | −4a−4 |
| [7a+7, 8a+5] | −6a−6 |

**Proof.**
- Images of runs are intervals; sums `2r+d` are step-2 runs.
- Every `d` has an even coefficient of `a`, so the parity of each sum run does not depend on `a`.
- `pwproof.py` checks three chains *as identities in `a`*: each run starts at the previous run's end plus the step, and the first and last endpoints are the ends of the target interval.
  1. The domain runs chain into `[1, m]` and `[m+2, 2m+1]`.
  2. The image runs chain into the same two intervals.
  3. In each parity class, the sum runs chain into `[m+2, 3m+2] ∖ {2m+2}`; the even class is split at `2m+2`.
- Example, `m = 4a+3`:
  - Images: `[1,a+1]`, `[a+2,2a+2]`, `[2a+3,4a+3]` and `[4a+5,5a+4]`, `[5a+5,6a+5]`, `[6a+6,8a+7]`.
  - Odd sums: `[4a+5,6a+5]`, `[6a+7,10a+9]`, `[10a+11,12a+11]`.
  - Even sums: `[4a+6,6a+6]`, `[6a+8,8a+6]`, then the hole `8a+8 = 2m+2`, then `[8a+10,12a+10]`.
- Every run is nonempty for `a ≥ 2` (`res = 0, 1, 2`) and for `a ≥ 1` (`res = 3`). So the chains prove the statement for `m ≥ 7` (`res = 3`), `m ≥ 8, 9, 10` (`res = 0, 1, 2`).
- The six cases left, `m = 3, 4, 5, 6, 8, 9`, are the same formulas evaluated directly, a check of 6 to 18 elements each. `pwfam.py 500` confirms every `m = 3 … 2003`. ∎

*Literature.* Not searched (no web access).
- The involution case is a Skolem-type pairing of `R_m` with differences `1..m`, possible only for `m ≡ 0, 3 (mod 4)`. Rosa-type sequences are Classical, but which paper covers which case was not checked here.
- The permutation version for all `m` was not searched.

*How it was found.* `cpfam.py` is a CP-SAT model with the cut points and shifts affine in `a`, solved simultaneously at `a = 2, 3, 4`. The minimum number of pieces was 6 (`res = 3`), 8 (`res = 0`), 9 (`res = 2`) and 10 (`res = 1`). Fewer pieces were INFEASIBLE.

## Theorem LB (lines k = 2m+2 and 2m+3; Proved here, not yet refereed)

**Statement.** For `L ∈ {4, 5}`, every `m ≥ 0` and `k ∈ {2m+2, 2m+3}`, there is a top block of `k` equal legs of length `L` at offset `m`.
- For `m ≥ 3` it is the explicit block below.
- For `m ≤ 2` it is a stored search block (`scan_L4.out`, `scan_L5.out`).

**Corollary (README Corollary 15.5's argument, which uses nothing but the definition of a top block).** Let `T` be any tree with `m ≥ 1` edges and a graceful labelling, and let `v` be the vertex labelled 0. Hanging at `v` new legs, all of length 4 or all of length 5, gives a graceful tree with `v` still labelled 0, when their number is
- `2m+1` (stacking),
- `2m+2` or `2m+3` (this theorem), or
- `(2m+1)K` for any `K ≥ 1` (fattening).

*Literature.* Not searched (no web access).

**Construction.** Let `k = 2m+1+s` with `s ∈ {1, 2}`.
- Let `σ` be the Theorem PW permutation, translated to `R = [a_0, a_0+2m] ∖ {a_0+m}`. The translation is `a_0 = 1` for `s = 1`, `a_0 = 3` for `(s,L) = (2,4)`, and `a_0 = 2` for `(s,L) = (2,5)`.
- **K-legs.** For each `r ∈ R`, the k-step leg with columns `(r, σ(r))`. There are `2m` of them, and their jumps `e = r − σ(r)` run over `[−m, m] ∖ {0}`.
- **Gadget.** `s+1` legs on the columns `P = [1,k] ∖ R`:

| case | columns P | gadget legs |
|---|---|---|
| s=1, L=4 | c = m+1, e = k | (B4.c, B1.c, B3.e, B1.e), (B4.e, B3.c, B2.c, B2.e) |
| s=1, L=5 | c = m+1, e = k | (B5.e, B3.e, B2.c, B3.c, B2.e), (B5.c, B1.c, B4.e, B1.e, B4.c) |
| s=2, L=4 | 1, 2, p = m+3 | (B4.p, B3.1, B1.p, B2.1), (B4.2, B2.2, B3.2, B2.p), (B4.1, B1.1, B3.p, B1.2) |
| s=2, L=5 | 1, p = m+2, k | (B5.k, B2.p, B4.k, B3.p, B3.1), (B5.p, B1.k, B4.p, B2.k, B3.k), (B5.1, B1.1, B4.1, B2.1, B1.p) |

**Example** (`m = 3`, `L = 4`, `k = 8`). The K-legs are `(28,5,20,13) (29,4,21,12) (30,9,22,17) (32,10,24,18) (33,6,25,14) (34,8,26,16)`. The gadget is `(31,7,27,11) (35,23,15,19)`.

**Proof.**
- *Labels.*
  - A K-leg fills column `r` in bands `L, L−1, …` and column `σ(r)` in bands `1, 2, …`. Since `σ` permutes `R`, the K-legs fill every band on the columns of `R`.
  - The gadget fills every band on the columns of `P`. This is read off the table: in each row, every column of `P` appears once in each band.
- *First lengths.* They are the first labels, which are all of `B_L`.
- *Other lengths.*
  - A K-leg with jump `e` takes length column `c = k+e`. For `e ∈ [−m,m] ∖ {0}` that is `c ∈ [m+1+s, m+k] ∖ {k}`, each once.
  - What is left is the columns `c ∈ {m+1, …, m+s} ∪ {k}`.
- *Gadget lengths*, computed from `B_b.r = m+(b−1)k+r`:
  - s=1, L=4: `3k, 2k+m+1, 2k` and `k+m+1, k, m+1`;
  - s=1, L=5: `2k, k+m+1, k, m+1` and `4k, 3k+m+1, 3k, 2k+m+1`;
  - s=2, L=4: `k+m+2, k+m+1, m+1`; `2k, k, m+2`; `3k, 2k+m+2, 2k+m+1`;
  - s=2, L=5: `3k+m+1, 2k+m+1, k+m+1, m+1`; `3k+m+2, 2k+m+2, k+m+2, k`; `4k, 3k, 2k, m+2`.
- These are exactly the leftover columns, in full.
- Each list decreases, because `k ≥ 2m+2 > m+2`. Each first drop equals the second label, which is positive.
- *Range.* Every last length of a K-leg is `k+e ≥ k−m ≥ m+2`. All labels lie in `[m+1, m+Lk]`. ∎

**Check.** `python3 lines.py 300 --family-only` builds every case `3 ≤ m ≤ 300`, `L ∈ {4,5}`, `s ∈ {1,2}` from these formulas, with `σ` from the PW families only, and checks each block from the definition. All pass.

## Fattening (Proved: README Theorem 13 map applied to Theorems 13.2 and 13.3)

Fattening the offset-0 deals with `h = m` gives `k = (2m+1)K` for every `m ≥ 0` and `K ≥ 1`.
- Checked from the definition by `fatten.py`: 1,640 blocks per length, `m, K ≤ 40`.
- Fattening a Theorem LB block from offset `μ`, with `2m+1 = w(2μ+1)`, gives `k = 2m+1+w` and `k = 2m+1+2w`. These are new only when `2m+1` is composite.

## Dead ends (kept)

1. **Affine ansatz on whole legs** (`ansatz.py`) is too slow: in 5 minutes it did not recover the known length-3 Family O. k-step pieces plus free gadgets (`kpiece.py`) work instantly for `L = 3`, but returned UNKNOWN for `L = 4` with O's piece sizes `(m, m+t−1)`.
2. **Blocks made only of band legs need `k = 2m+1`.** A sum over the bands shows that if every leg is a band leg, then `k = 2m+1`; so larger `k` needs defect legs. Maximising the number of k-step legs (`kstep.py`) found `2m` of them each time, at `L = 4`, `(m, k) = (3, 8)` and `(4, 11)`. That count is what led to the frame.
3. **The frame stops at `s = 2` with a punctured-window core.** No gadget exists on the complement of any translate of the punctured window for these `(m, s, L)` (exhaustive over gadgets, `PMODE=pw python3 gadgetL.py m s L`):
   - `(5,3,4)`, `(6,3,4)`, `(7,3,4)`, `(8,3,4)`, `(6,4,4)`;
   - `(6,3,5)`, `(7,3,5)`, `(7,4,5)`.

   Gadgets for `s = 3, 4` do exist on other column sets, with a solvable core there (`gadget2.py`; for example `m = 6`, `s = 3`, `P = {1,2,9,10}`). But those cores are not punctured windows, and no uniform family was found. For length 6, no two-leg gadget exists at `s = 1`, `m = 6`.
4. **Reflection pieces only** (`σ(r) = c − r` on runs): no core with at most 5 pieces for `m = 8, 9, 10, 12` (`cpieces2.py`). Odd-symmetric cores need `m ≡ 0, 3 (mod 4)` (README B4).
5. **Interval cores.** A core on an interval of `2m` columns, where CP(m,1) would apply, admits no two-leg gadget at `s = 1` (`gadget.py`, `m = 6, 7`). The sum of the jumps forces the gadget's two columns to differ by `m+1`.

## Next

- **General `s`.** Possible cores are two nested punctured windows (jumps `±[1,m_1]` and `±[m_1+1, m]`), or gadgets taking more columns, with the gadget found as a family in `s`. The tools are `gadget2.py` and `gadgetL.py`.
- **Length 6.** Only `m = 6`, `s = 1` was tried, and no gadget exists there. Larger `m` is untried.

## Files (`/home/user/graceful/src/attack2/explore/hairs45/`)

- **Search.** `tb.cpp` (copy of `newshape/own_tb.cpp`); `cpsat.py` (CP-SAT search and the checker `check`).
- **Threshold scans.** `scan.py`, `scan_L*.out`, `rerun.sh`, `rerun.out`.
- **Fattening.** `fatten.py`.
- **Theorem PW.** `pwfam.py` (the families), `pwproof.py` (symbolic proof; `--table`).
- **Theorem LB.** `lines.py`.
- **Search tools and dead ends.** `cpfam.py`, `cpieces.py`, `cpieces2.py`, `frame.py`, `kstep.py`, `kpiece.py`, `ansatz.py`, `gadget.py`, `gadget2.py`, `gadgetL.py`, `kstep4.out`, `kpiece_m5k12.out`, `cpfam_res*.out`.

## Corrections after first referee (AW, 7 Dec): no gap found; wording fixes

1. Status is "awaiting second referee", not Proved.
2. For m = 1, 2 the k = 2m+2, 2m+3 blocks are stored search certificates (scan_L4.out, scan_L5.out), not formulas; at m = 0 the gadget alone is the block.
3. Small cases left by the chain proof are m = 3, 4, 5, 6 only. The referee's generating-function proof (`referee_hairs45_AW/pw_ref.py`) needs no small cases: valid for every m ≥ 3.
4. "Conjecture P" means the unnamed conjecture after Theorem 13A in the README ("a block for every 3 ≤ m ≤ 30 … Conjecture: for every m ≥ 3").
5. Literature for PW (a permutation with prescribed distinct displacements; compare Skolem/Langford sequences, orthomorphisms) not yet searched: no novelty claim.

**Status after second referee (AY, 7 Dec): no gap found by either referee. Theorems PW and LB are Proved; entered in README §13 and §15.**
