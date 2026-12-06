<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Result: nothing solved.** I found no formula and no skeleton that holds for a whole residue class. What I did find: a small bound on the number of same-side leaves, which shapes of two-sided `q = 2` core exist for small `J`, and some regular skeletons that are infeasible. The general solver also stops finding cores in under a minute once `J ≥ 10`.

**1. Bound on same-side leaves (argument written, not refereed).** In any `A = 3`, `q = 2` core with `s` same-side (top) leaves, `s ≥ (J−1)/2`.
- Here `T = 2J+s`, `B = 3J−s` and `K = 5J−s`. Hypothesis (P) gives `Σu_h = J(2J−1)` for every `s`.
- So the `J+s` distinct values `u_1 ∪ u_f` sum to `T(T−1)/2 − J(2J−1) = (4Js + s² − s)/2`.
- That sum is at least `(J+s)(J+s−1)/2`, which rearranges to `2Js ≥ J² − J`.
- In particular there is no core with all leaves at the bottom (`s = 0` forces `Σu_1 = 0`).

**2. Which shapes exist (Observation, CP-SAT, `src/attack2/explore/a3two/gen.py`).** The model is Lemma 22.1 for `A = 3`, `q = 2`, with each leaf's side left free and stems ordered by `δ`. Feasible `s`, 10 s per solve:

| `J` | feasible | infeasible | not decided in 10 s |
|---|---|---|---|
| 5 | 3..9 | 0..2, 10 | |
| 6 | 4..11 | 0..2, 12 | 3 |
| 7 | 5..13 | 0..3, 14 | 4 |
| 8 | 5..16 | 0..3 | 4 |
| 9 | 7..18 | 0..4 | 5, 6 |

So many leaf-side mixes exist, and hubs need not carry one leaf on each side.
- `s = 2J` is feasible only at `J = 8, 9`, which agrees with Corollary 22.10.
- The bound in item 1 is not tight: the smallest feasible `s` is 3, 4, 5, 5 at `J = 5..8`, against bounds of 2, 3, 3, 4.

**3. Layering the first two path edges (Observation).** Take the co-lengths of edge 1 (`u_1`) to be `[0, J−1]` and of edge 2 (`u_1 + b_2`) to be `[J, 2J−1]`, as in the `A = 4` work.
- This is feasible at `J = 8` for `s = 5..11`, and at `J = 9` for `s = 6..13`.
- It fails for `s ≥ 8` at `J = 6` and `s ≥ 10` at `J = 7`; smaller `s` there was not decided in 8 s.
- Since `b_f > b_2`, every opposite leaf's co-length exceeds its own hub's edge-3 co-length. So the lowest free co-length `2J` must be an edge-3 value, and `Σ(u_h + b_2) = 3J² − J` holds whenever these two edges are layered (any `s`). That is why the edge-3 co-lengths cannot form a single interval.

**4. Skeleton candidates tried, and dead ends:**
- **`u_1 = c`, `b_2 = 2J−1−2c`.** Edge co-lengths are then `c` and `2J−1−c`, and `b_2` is the odd numbers in `[1, 2J−1]`. This is feasible at `J = 8` (`s = 5..9`) and `J = 9` (`s = 6..10`). At `J = 10` nothing was found within 60 s for `s = 9, 10, 11` or 40 s for `s = 7, 8`; `s = 6` was never reached because I stopped the run. At `J = 9, s = 9` the most regular hubs found have 4 of 7 second differences zero (proved optimal); at `J = 12` the best found was 4 (bound 7). So I could not fix the hubs by a formula.
- **Hubs an interval, `u_h = (3J−1)/2 + c`, on the skeleton above.** Here `δ` can be matched by formula (`π_c = 2c` or `2c−J`). But it is impossible by hand: the co-lengths `[2J, (5J−3)/2]` can then never be filled, because `b_f > b_2` forces every leaf co-length above that range.
- **Two hub classes** (`J = 2k`, `s = J`; lower hubs with edge-3 co-lengths `[4k, 5k−1]` and two bottom leaves, upper hubs with `[7k−1, 8k−2]` and two top leaves, one swap in each class). CP-SAT proves this infeasible for `J = 8, 10, 12, 14, 16, 20`.
- **Edge-3 co-lengths as two intervals** `[2J, 2J+p−1] ∪ [X, …]`, with edges 1 and 2 layered. At `J = 8` the only solution found was `s = 7, p = 4`, and it is irregular. Proved infeasible for `s ∈ {4, 9..12}` (every `p`); `s = 5..8` left undecided at most `p`. Not pursued.

**5. Checker.** `a3two/check.py` is my own check from the tree definition. It agrees with `coord_core.ok` on all 34 stored `A = 3` cores for `M = 2..6` (170 placements), and both reject a perturbed core. All cores found here passed `coord_core.ok` for several `M`. None were saved.

**Not reached:** steps (c) and (d). No skeleton fixes all path coordinates and offsets, so there is no residual pairing puzzle to state, and nothing was verified up to `J = 2000`. The main obstacle is that the generic model cannot get past `J ≈ 10`. A next attempt should use a stronger formulation (Boolean cell assignment rather than AllDifferent with dummy values). It should also look for a skeleton where edges 1 and 2 are layered and the hubs are two residue classes. Item 3 says such hubs need edge-3 co-lengths starting at `2J` and summing to `3J² − J`.

Everything is in `/home/user/graceful/src/attack2/explore/a3two/`:
- `gen.py`: the general model
- `check.py`: the checker
- `show.py`: prints a core
- `sk1.py`, `sk2.py`, `try1.py`, `reg1.py`: layered and odd-`b_2` runs
- `two.py`: the two-class design
- `twoint.py`: the two-interval design
- `lay.py`: layered-edge solutions
- `oddsk.py`, `oddsk.log`, `oddsk2.log`: the odd-`b_2` sweep at `J = 10, 11` (`J = 11` was not reached)

Nothing was committed; no other directory was touched.
