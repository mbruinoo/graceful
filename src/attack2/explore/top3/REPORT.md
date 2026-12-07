<!-- Helper hand-back, saved verbatim by the coordinator. -->

Top blocks of legs of length 3: report (`src/attack2/explore/top3/`)

### What was found

1. **Lower bound (Proved; written out below, not yet refereed).** A top block of `k` legs of length 3 at offset `m` needs `k ≥ 2m+1`. This is the same bound as Lemma N for length 2. At `k = 2m+1` the shape is forced, and the blocks there correspond exactly to ordered pairs of solutions of the README's `CP(m,0)`. So the number of blocks is `(#CP(m,0))²`. The counts 4, 36, 784, 59536 for `m = 1..4` agree with exhaustive enumeration.
2. **Existence table (Observation).** For `m = 1..6` and `k ≤ 3m+12`, a block exists exactly when `k ≥ 2m+1`. Every `k ≤ 2m` is UNSAT by exhaustive search, including `m = 6, k = 12` (3.4·10⁹ nodes).
3. **Explicit families (Proved; written out below, not yet refereed).**
   - **F1, `k = 2m+1`:** a band rotation. This line is not new: README §15's stacking consequence of Theorem 13 with `L = 3` already covers it.
   - **F2, `k = 2m+2`:** new. Two "doubling" pieces plus three tight legs, valid for every `m ≥ 1`.
   - Both were checked from the definition by my own checker for every `m ≤ 300`.
4. **Hole insertion works for legs of any length (Proved).** For length 3 there is also a split bound `T ≥ m + 2k/3`, and it is sharp: *perfect ladders* meet it (Observation, `m ≤ 3`). This gives a conditional reduction to a window, but no family of split blocks is known for general `m`.
5. **Not reached.** There is no CP-style frame covering a range of `k`. Dead ends are listed below.

### 1. Lower bound (Lemma N3)

Write a leg as `(x1, x2, x3)` with lengths `L1 = x1`, `L2 = |x1−x2|`, `L3 = |x2−x3|`. Every first label equals its own first length, so the set `{x1}` is the same set as `{L1}`. Hence the other two labels of each leg and the other two lengths of each leg fill the same `2k`-set, and
`Σ_legs D = 0`, where `D = x2 + x3 − L2 − L3`.

Go through the four direction types, using `L3 < L2` only where it is needed:
- up-up: `D = x1 + x2 ≥ 3x1 − x3`, because `x2 + x3 ≥ 2x1`;
- up-down: `D = x1 + 2x3 − x2`, and `L3 < L2` gives `x3 > x1`, so `D ≥ 3x1 − x2`;
- down-up (the zigzag): `D = 3x2 − x1`;
- down-down: `D = x2 + 2x3 − x1 ≥ 3x3 − x1`.

In every case `D ≥ 3·min(leg) − max(leg)`. The `k` leg minima are distinct labels, and so are the `k` maxima. So

`0 ≥ 3·(sum of the k smallest labels) − (sum of the k largest labels) = 2km + k − k²`,

which gives `k ≥ 2m+1`. ∎

**Equality case.** At `k = 2m+1` all the inequalities above are tight. The other three types cannot be tight, so every leg is a zigzag (up, down, up). The second labels are then the bottom band `B = [m+1, 3m+1]`, the first labels are the top band `A = [5m+3, 7m+3]`, and the third labels are the middle band `C = [3m+2, 5m+2]`.

The lengths are forced too. `ΣL3 = ΣC − ΣB = k²`, and `ΣB = k²` is the smallest possible sum of `k` values from `B ∪ C`. So `{L3} = B` and `{L2} = C`.

Write `b = m+i`. Then `c = 2m + i + σ(i)` and `a = 4m + 1 + i + τ(i)`, and the block is valid exactly when `σ` and `τ` both solve `CP(m,0)`: their sums `i + σ(i)` and `i + τ(i)` each fill `[m+2, 3m+2]`. Any two solutions can be paired, because `L3 ∈ B` always lies below `L2 ∈ C`. The block count `(#CP)²` was confirmed with `tb3 count` for `m ≤ 4`.

### 2. Existence table

Exhaustive search with `tb3.cpp` (deal the numbers from the top). Cases it left unresolved were finished with CP-SAT (`sat3.py`, 8 workers).

| m | no block | block found |
|---|---|---|
| 1 | k ≤ 2 | 3–15 |
| 2 | k ≤ 4 | 5–18 |
| 3 | k ≤ 6 | 7–21 |
| 4 | k ≤ 8 | 9–24 |
| 5 | k ≤ 10 | 11–27 (26 and 27 by CP-SAT) |
| 6 | k ≤ 12 | 13–30 (26–30 by CP-SAT) |

Every block reported was checked from the definition.

### 3. Families

**Picture: zigzag legs.** In every family each leg goes up to `a`, down to `b`, then up to `c`, with `b < c < a`. The lengths are `a`, `a−b` and `c−b`. So a zigzag block is simply:
- a partition of the labels into triples,
- such that the "differences from the bottom point" (`a−b` and `c−b`) are exactly the non-first labels.

The leg's choice of `L3` and its choice of `L2` are two independent sum-matchings out of `B`. The only coupling between them is `L3 < L2`.

**F1 (`k = 2m+1`; already known).** Three bands of width `K = 2m+1` stacked on the line:
- bottom band `B`: the second vertices;
- middle band `C`: the third vertices;
- top band `A`: the first vertices.

For `x ∈ [−m, m]`, using Theorem 13's `δ` and `τ = x − δ`:
- `b = 2m+1+δ(x)`, `c = 4m+2+x`, `a = c + K`;
- `L3 = 2m+1+τ(x)` runs over `B`, and `L2 = 4m+2+τ(x)` runs over `C`.

Every leg drops from the top band into the bottom band, then climbs to the point exactly `K` below where it started. This is the stacking line already in README §15.

**F2 (`k = 2m+2`, every `m ≥ 1`; new).** Legs are written `(a, b, c)`:
- **P1**, `i = 1..m`: `(6m+8−i, m+i, 3m+3+2i)`. Lengths `L2 = 5m+8−2i`, `L3 = 2m+3+i`.
- **S1**: `(5m+7, 2m+1, 5m+6)`. Lengths `3m+6`, `3m+5`.
- **S2**: `(3m+4, 2m+2, 3m+3)`. Lengths `m+2`, `m+1`.
- **P2**, `j = 1..m−1`: `(7m+7−j, 2m+2+j, 3m+4+2j)`. Lengths `L2 = 5m+5−2j`, `L3 = m+2+j`.
- **S3**: `(5m+5, 3m+2, 5m+4)`. Lengths `2m+3`, `2m+2`.

*Proof by interval bookkeeping.*
- **Second labels:** `[m+1,2m] ∪ {2m+1, 2m+2} ∪ [2m+3,3m+1] ∪ {3m+2} = [m+1, 3m+2]`.
- **Third labels:** P1 gives the step-2 run `3m+5, …, 5m+3` and P2 gives `3m+6, …, 5m+2`, so together they fill `[3m+5, 5m+3]`. Adding S1–S3 gives `C = {3m+3} ∪ [3m+5, 5m+4] ∪ {5m+6}`.
- **First labels:** P1 gives `[5m+8, 6m+7]` and P2 gives `[6m+8, 7m+6]`. Adding S1–S3 gives `A = {3m+4, 5m+5} ∪ [5m+7, 7m+6]`.
- These three sets partition `[m+1, 7m+6]`.
- **First lengths:** `L1 = A`.
- **Third lengths:** P2 gives `[m+3, 2m+1]` and P1 gives `[2m+4, 3m+3]`, plus `m+1`, `2m+2`, `3m+5` from the S legs.
- **Second lengths:** P1 gives `3m+8, …, 5m+6` and P2 gives `3m+7, …, 5m+3` (both step 2), which together fill `[3m+7, 5m+4] ∪ {5m+6}`. The S legs add `m+2`, `2m+3`, `3m+6`.
- The union of all lengths is `[m+1, 7m+6]`.
- **Order:** P1 needs `5m+8−2i > 2m+3+i`, i.e. `3i < 3m+5`, true for `i ≤ m`. P2 needs `3j < 4m+3`, true for `j ≤ m−1`. The S legs have `L2 = L3 + 1`. In every leg `b < c < a`. ∎

*Picture.* The second vertices are the bottom `2m+2` labels.
- In the two pieces, the third vertex is at double distance: `c = 2b + (m+3)` in P1 and `c = 2b − m` in P2. The two step-2 runs of third vertices interleave into one interval.
- The first vertices are the top band, read backwards: `a = 7m+8−b` in P1 and `a = 9m+9−b` in P2.
- Three "tight" legs, with `L2 = L3 + 1`, patch the ends.

F2 was found from solver solutions with the fewest pieces; the solver gave the same structure at `m = 4` and `m = 5`. It has not been searched for in the literature.

### 4. Hole insertion and splits

**Hole insertion, any leg lengths (Proved).** A split `T` of a block is a value such that every move "bigger = smaller + L" has as many summands above `T` as results above `T`. If a block has a split at `T`, shift every label and length above `T` by `3j` and place any length-3 top block at offset `T` with `j` legs into `[T+1, T+3j]`. The result is a block with `k + j` legs. The argument is README §15's, and nothing in it uses length 2.

**Split bound (Proved).** Every move has at least one summand `≤ T`. Each value `v ≤ T` can be a summand at most three times: at most twice as the second label of its leg, and at most once as a second or third length. So `2k ≤ 3(T − m)`.

**Perfect ladders (Observation).** These are split blocks that meet the bound: `k = 3h`, `T = m + 2h`. Every label in `[m+1, T]` is the second label of a leg whose other two lengths are above `T`; the remaining `h` legs use pairs from `[m+1, T]` as their lengths. Found (all zigzag):
- `m = 1`: `h = 3..6`;
- `m = 2`: `h = 4..7` (none at `h = 2, 3`);
- `m = 3`: `h = 5, 6` (none at `h = 3, 4`).

The least sum `k + 2T` over zigzag split blocks is 20 at `m = 1` (`k = 6`, `T = 7`) and 27 at `m = 2` (`k = 9`, `T = 9`).

**Reduction (Proved, conditional).** Suppose for every `m` there is a block with a split at `T(m)` and `k_s(m)` legs. Then "every `k ≥ 2m+1` at every offset" follows from "every `k` in `[2m+1, k_s + 2T]` at every offset", by strong induction on `k`. Two cases:
- with perfect ladders at `h = m+2`, the window would be `[2m+1, 9m+14]`;
- with plain stacking (split at the top), it would be `[2m+1, 16m+7]`.

No explicit split family is known for general `m`.

### 5. Open

- An explicit `k = 2m+3` and the rest of the range: there is no frame and no CP reduction.
- A perfect-ladder family for every `m`.
- Whether zigzag blocks whose second labels are the bottom `k` labels exist for every `2m+1 ≤ k ≤ 3m+1`. Observation: they exist for exactly `5..7`, `7..10` and `9..13` at `m = 2, 3, 4`, and are UNSAT just above for `m = 2, 3`. The case `m = 4, k = 14` timed out, and my rerun was blocked by tool errors.

### 6. Dead ends (kept)

- **First labels as a single top band:** only `k = 2m+1` (UNSAT for `m = 2, 3` up to `k = 2m+11`).
- **Pure sum frame** (`L3` set = `B`, `L2` set = `C`): it forces `ΣI = 6ΣB`, which is a parity condition (`km + k(3k+1)/2` must be even), so it misses half the residues. With `B` the bottom band it is impossible for `k > 2m+1` (Proved: the sums would need `k ≤ 2m+1`).
- **First labels as a band shifted down by `t`:** UNSAT for small cases.
- **Fixed run patterns `c^{m+1}A²c^{m+1}A^{2m}`:** feasible for `m = 2..8` (UNSAT at `m = 1`), but the matchings the solver found are unstructured.
- **Minimising pieces or distinct offsets:** reproduces F2 at `k = 2m+2`; at `k = 2m+3` it gives 6–11 breaks with no visible pattern.
- **Fattening (top-block form of 13A):** only reaches `k = (2w+1)·k_T`, i.e. sparse points.

### Files (all in `/home/user/graceful/src/attack2/explore/top3/`)

- `tb3.cpp`: exhaustive search, with `table` and `count` modes.
- `sat3.py`: general CP-SAT model and checker.
- `families.py`: F1, F2 and an independent definition checker. Run `python3 families.py 300`.
- `splits.py`: split finder and hole insertion.
- `splitsearch.py`: search for split blocks.
- `du.py`, `sumframe.py`, `pieces.py`, `runsmin.py`, `fixsets.py`, `slope21.py`, `bandtest.py`: the structured searches behind the dead ends.
- Logs: `fill.out`, `dfs_6_12.out`, `splitscan.out`, `batch1.out`.

The `tb3` binary has been deleted, and no `__pycache__` was created. Nothing is committed. Shell commands stopped getting through near the end, so the logs and helper scripts are still in the folder; delete or keep them as you prefer.
