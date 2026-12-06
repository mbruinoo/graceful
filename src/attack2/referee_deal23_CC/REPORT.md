<!-- Helper hand-back, saved verbatim by the coordinator. -->

# Referee CC: `src/attack2/explore/deal23/REPORT.md`

The harness refused to let me write `REPORT.md`, so this message is the report. My scripts and outputs are in `/home/user/graceful/src/attack2/referee_deal23_CC/`. I edited no other file, committed nothing, and read no other `referee_*` directory.

## Verdict

**No gap found in any statement I was asked to referee.** Three wording repairs are needed; none of them changes a proof.

My own code built every construction as stated and checked it against the tree definition: 2,449 placements, 0 failures. The same code reproduced every column of Table 1 for all 13 rows. It also reproduced the helper's exhaustive counts for Theorem F (341) and Theorem G (721) exactly.

| item | verdict |
|---|---|
| §1 hub-shift table (all rows, with `b0`) | no gap found; matches for every base built (344) |
| Prop. 1 (i)–(iv) | no gap found |
| Prop. 2 | no gap found; `(2J−1, J−1)` is the only non-trivial seam, `J = 7..403` |
| Prop. 3 and its three consequences | no gap found |
| Prop. 4 | no gap found (repair 1 is to a summary line, not the proposition) |
| Prop. 5 | no gap found |
| `{a^e, (−a)^e}` is a jump multiset iff `a \| e` | no gap found |
| comb / sandwich lemma | no gap found |
| rotation | no gap found |
| Lemma Z | no gap found; the greedy argument is complete |
| Theorem F | no gap found; boundaries `J = 10, 14` checked |
| Theorem G | no gap found, with repair 2; boundaries `J = 7, 11` checked |
| Theorem M | no gap found, with repair 3; the bound `z ≤ (k−1)\|E\|` is correct and tight |
| Theorem A3 | no gap found, given the stored cores; all four shift sets as claimed |

## Proof checks

**Shift table.** Subtracting the offset from the hub sets gives exactly the stated shift sets:
- Families 1 and 3: `[−k, k]`.
- Family 2: `[−k, k] ∖ {0}`.
- Family 4: `{−k−1} ∪ [−k+1, −2] ∪ [0, k]`, which is `F`.
- Theorem 20.11, `J ≡ 3 (mod 4)`: `{−k−1, −k} ∪ [−k+2, k]`, which is `S′`, with sum −2.

The base sizes `b0` are right: 2 for Theorem 20.7, which needs `M ≥ 2`, and 1 otherwise.

**Prop. 1.**
- (ii) The mid–hub edge has length `≤ τ` and the new leaf has length `τ + σ > τ`. The leaf is further from the centre, so the condition of Theorem 7 fails. The argument is sound.
- (iii) Every mid lies above the seam. By Lemma 21.1 (no mid below the seam) the offset is `J`.

**Prop. 2.**
- The leaf at `2J+1` belongs to hub `J+1` and has length `J`.
- The other `J−1` leaves lie below the seam, with lengths `[1, J−1]`.
- Every other edge has length at least `J`.

**Prop. 3.** In each insertion `Σ(π − σ) = 0`, and the consequences follow by direct calculation.

**Prop. 4.**
- Three distinct nonzero jumps on `[1, 3]` cannot sum to 0.
- When `D = 2` the jumps must be `{±1}`, and `−1 ∉ F`.

**`{a^e, (−a)^e}`.** Each residue class mod `a` is a path. A permutation moving every point to a neighbour pairs the points off, so every class needs an even number of points. That holds exactly when `a | e`.

**Lemma Z.** The greedy ordering argument is complete:
- An element of the needed sign always remains.
- The partial sums stay in `[min A + 1, max A]`.
- They are distinct, because a repeat would give a proper zero-sum segment.
- So the elements form a single cycle.

**Theorem F.** Every row used lies in `F` for every odd `k ≥ 5`:
- `R_N` (odd `N ≤ k`): even values with absolute value at most `k−1`.
- `Y_N`: `−3, 0, 1, 2` need `k ≥ 5`, and `±5 … ±(N−1)` need `N ≤ k−1`.
- `{±2}`.

By program at `J = 10, 14, 18`, `R_k` and `Y_{k−1}` lie in `F` but `R_{k+2}` and `Y_{k+1}` do not. So the hypotheses are exactly how far the method reaches. The chains nest as claimed.

**Theorem G.** `N_{r−1} ≤ J − 4` keeps the window radius at most `k−2`, which avoids the one missing shift `−(k−1)`. That is the method's exact limit, not the limit of what deals reach: some vectors with `N_{r−1} = J−3` are reached by other deals.

**Theorem M.** In each atom the partial sums are distinct, so `max − min ≥ |A|` and `z ≥ 0`. Because `max − min ≤ 2k` and every atom has at least 2 elements, `z ≤ (k−1)|E|`. Equality holds for atoms `{k, −k}`.

**Theorem A3.** Computed from `certs_A3.jsonl` (with `β = T − 1`):

| `J` | `T` | `s` | shifts |
|---|---|---|---|
| 4 | 12 | 4 | `{±1, ±2}` |
| 5 | 15 | 5 | `[−2, 2]` |
| 6 | 18 | 6 | `{±1, ±2, ±3}` |
| 7 | 21 | 7 | `{0, ±2, ±3, ±4}` |

All four are exactly as claimed.

## Repaired statements (wording only)

1. **Finding 2.** "`(3,3,2,…,2)` when `J ≡ 2 (mod 4)`" should read "`J ≡ 2 (mod 4)`, `J ≥ 10`". At `J = 6`, `(3,3,2,2,2,2)` is reached by a deal; the only `J = 6` exception is `(2,2,2,1,1,1)`, as Table 1 already shows. Prop. 4 itself says "with shifts `F`" and is correct.
2. **Theorem G.** The statement should say "`J = 2k+1 ≥ 7`, `J ≡ 3 (mod 4)`"; at present the congruence is only in the heading. The Theorem 20.11 base exists only for those `J`.
3. **Theorem M.** Two hypotheses should be explicit:
   - all `M_t ≥ b0`;
   - `b0 = 1` for Family 1 and `J = 3`, and `b0 = 2` for Family 3.

   It should also note that `z` depends on how the multiset is split into atoms, and that the theorem holds for every split.

**Suggestion (not a gap), Theorem A3.** The proof should say that when `v_r > 2` it also deals `v_r − 2` rows on all hubs. These are a jump multiset by hypothesis (P) of the core. My first builder left them out and 151 checks failed; that was my bug, and after the fix every check passed.

## What I computed

The library `cc.py` contains:
- **Checker.** Labels `0..m` once and lengths `1..m` once. The shape is rebuilt from the edge list: centre at 0 of degree `J`, stems of `A` vertices, and the multiset of hub sizes. Growth is simulated: edges longest first, each bringing exactly one new vertex.
- **Seam finder** (brute force) and **Lemma 21.2 insertion**.
- **Exact jump-multiset search.** It agrees with brute force on all 2,093 zero-sum multisets with `D ≤ 7`.
- **Explicit permutations** for reversal, sandwich, comb, rotation, the Lemma 21.4 windows and the Lemma Z greedy.

The base placements come from `allJ/coord_allj.py` and `m1hook/coord_m1.py`, plus Theorem 20.3 typed from the README. All were re-checked with my checker.

| test | count | failures |
|---|---|---|
| bases re-checked, `J ≤ 79` plus samples to 403, `M ∈ {1, 2, 3, 5}`; every eligible seam has offset `J` and the claimed shifts | 344 | 0 |
| `J ≡ 2 (mod 4)`, `M = 1`, `J = 10..402`: no seam other than the trivial one | 99 | 0 |
| Prop. 2 seam unique, `J = 7..403` | 100 | 0 |
| Table 1, all 13 rows and all columns, including `J = 10` (sizes ≤ 6) and `J = 14` (≤ 4); the only exceptions are Prop. 4's vectors | all match | 0 |
| Prop. 5 builds, `J = 3`, sizes ≤ 10 | 100 | 0 |
| `{a^e, (−a)^e}` criterion, `a, e ≤ 8` | 64 | 0 |
| comb lemma and its negative, random | 3,000 | 0 |
| rotation, `p, q ≤ 14` | 196 | 0 |
| Lemma Z: all minimal zero-sum multisets with values in `[−7, 7]` and size ≤ 7, greedy permutation verified, plus 3 random greedy orders each | 435 | 0 |
| Theorem F exhaustive: `J = 10` (sizes ≤ 7), 14 (≤ 5), 18 (≤ 4), 22 and 26 (≤ 3); cases (a) 227, (b) 84, (c) 30 | 341 | 0 |
| Theorem F random, `J ≤ 202` | 193 | 0 |
| Theorem G exhaustive: `J = 7` (≤ 7), 11 (≤ 5), 15 (≤ 4), 19 and 23 (≤ 3) | 721 | 0 |
| Theorem G random, `J ≤ 203` | 200 | 0 |
| Theorem M random, `J ≤ 151` | 150 | 0 |
| Theorem A3 exhaustive: `J = 4` (≤ 8), 5 (≤ 7), 6 (≤ 6), 7 (≤ 6) | 259 | 0 |
| Theorem A3 random, sizes ≤ 60 (45 eligible draws plus 400 structured) | 445 | 0 |

**Probes just outside the hypotheses** (`t5_probe.txt`). Some vectors outside Theorems F and G are still reached by other deals, so both theorems are sufficient conditions, not characterisations; neither claims more. Some are not reached at all, for example `(3,3,2^8)` at `J = 10`.

## Files

All in `/home/user/graceful/src/attack2/referee_deal23_CC/`:
- `cc.py`: checker, seams, insertion, jump-multiset search and permutations.
- `t1_bases.py`: bases, seams and the shift table.
- `t2_jump.py`: the §3 lemmas and Prop. 4.
- `t3_reach.py`: Table 1 reach and the sum condition.
- `t4_rules.py`: Props. 2 and 5, Theorems F, G, M and A3.
- `t4b_a3rand.py`: structured random Theorem A3 vectors.
- `t5_probe.py`: probes outside the hypotheses.
- `t6_cols.py`: the Theorem 21.5 and F/G columns of Table 1.
- Outputs are the matching `*.txt` files. `t4_rules.txt` still shows the A3 run from before my builder fix; `t4_a3.txt` has the corrected run.
