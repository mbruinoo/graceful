<!-- Helper hand-back, saved verbatim by the coordinator. -->

# Referee count_A: three counting arguments about cores (README §22)

**Note on delivery.** You asked for `src/attack2/referee_count_A/REPORT.md`, but the harness refused to write it ("Subagents should return findings as text"). So this message is the report. Everything else is in `/home/user/graceful/src/attack2/referee_count_A/`: code and `*.log` files. No other file was edited and nothing was committed.

**Verdicts:**

1. **`m1a4/REPORT.md` §2 (`A = 4`, `q = 1`, one-sided): gap, with repair.**
   * The opening identity `Up = J` and identities (a)–(d) are correct.
   * **(e) has the wrong formula.** The correct one is `Up = J + 5s/2`, not `J + 3s/2`. The conclusion still holds: `s` must be even, so `s = 1` is impossible.
   * **The second sentence of (f) is wrong.** Smallest counterexample: `J = 5`, or `J = 6` if cell 4 must be a leaf.
   * Two smaller wording repairs, given below.
2. **`a6/REPORT.md` §1 and §3: no gap in the mathematics; two statements need hypotheses written in.**
   * The §1 reduction is correct, but the text leaves out one step: where the top leaves go. That placement always exists, and is written out below.
   * The upward-budget comparison holds only for the u-block skeleton with `q = 2` and no top leaves. The §5 consequence ("impossible for `A ≥ 10`") needs the same qualifier.
3. **`a3two/REPORT.md` item 1 (`A = 3`, `s ≥ (J−1)/2`): no gap found.**
   * The bound holds for every `q`, not only `q = 2`, and is attained at `J = 4`.
   * The companion sentence "smallest feasible `s` is 3, 4, 5, 5 at `J = 5..8`" is established only at `J = 5`.

## 0. Set-up and checking code

Notation as in README §22. `U` ("Up") and `Dn` are the total lengths of same-side leaves above and below their hub. Since (S) makes the same-side lengths exactly `[1, s]`:

    U + Dn = s(s+1)/2,    U − Dn = Σ_leaves (f − h).        (★)

Every identity below is (★) plus sums read off (T), (B), (K) and (P).

All code is my own, written from the README text:

| File | What it does |
|---|---|
| `core.py` | Checks (T), (B), (S), (K), (P), (O) directly; builds `S(J,A,M)` by Lemma 22.1 and checks the tree definition (labels `0..m` once, lengths `1..m` once, each edge shorter than its parent edge) |
| `sat.py` | Generic CP-SAT model of core data for any `(J, A, q, s)` |
| `m1model.py` | `A = 4`, `q = 1`, `M = 1` model; explicit top/bottom cell sets, optional layers, optional top leaves |
| `ublock.py` | The a6 u-block skeleton for any even `A`; the top-leaf condition can be switched off |

The runs are `stored.py`, `claim1.py`, `claim1b.py`, `claim1f.py`, `claim2.py`, `claim3.py`, `a6gap.py` and `sanity.py`, each with its log.

**Validation.**
* All 120 stored cores pass both checks at `M = q, q+1, q+3`:
  * `stems3/certs_A3` (34), `certs_A3q1` (4), `certs_A4` (22);
  * `a4even/certs_A4even` (35);
  * `m1a4/certs_m1` (25; these are `M = 1` only, without (P)).
* Cores produced by my models also pass the checker.
* A first version of `core.py` had a dictionary-key clash that made the (T), (B), (K) tests always pass. I fixed it and reran every run reported here.

## 1. `m1a4/REPORT.md` §2

Setting: `A = 4`, `q = 1`, one-sided, so `T = 2J`, `B = 3J`, `s = J`, `K = 4J`. Each stem is `(u_1, b_2, u_3, b_4 = h, f)` with the leaf `f` at the bottom.

**Opening claim: with (P), `Up = J`. Correct.**
* (P) gives `Σh = J(B − s) = 2J²`.
* Then (a) gives `Dn = J(J−1)/2`, which is Proposition 22.9 at `A = 4`.
* By (★), `Up = J`.
* Computed: true on all 22 stored `certs_A4` cores and on 24 fresh cores from `sat.py` (`J = 3..10`).
* **Repair:** "So a one-sided `q = 1` core never needs an opposite-side leaf" does not follow. The identity only shows that counting puts no obstruction on one-sided cores for `A = 4`. It does not show that they exist.

**(a) `2Σb_2 + Σh = 4J²` and `2Dn = (3/2)Σh − 2J² − J`. Correct.**
1. Sum (K): `2Σu_1 + 2Σb_2 + 2Σu_3 + Σh = 8J² − 2J`.
2. (T): `Σu_1 + Σu_3 = 2J² − J`. Subtracting gives `2Σb_2 + Σh = 4J²`.
3. (B): `Σf = (5J² + 3J)/2 − Σh/2`, so `U − Dn = (5J² + 3J)/2 − (3/2)Σh`.
4. With (★) this gives the second identity.
* Computed: holds on all 25 `certs_m1` cores and on 33 fresh tree-checked `M = 1` placements.

**(b) Four layers give `Σb_2 = J²`, `Σh = 2J²`, `Up = J`. Correct.**
* Only layers 1 and 2 are needed: layer 1 is `{u_1} = [0, J−1]`, and layer 2 sums to `Σ[J, 2J−1]`.
* Computed, with layers 1 and 2 exact:
  * `J = 3, 4, 5, 7`: placements found, all with `Σb_2 = J²`, `Σh = 2J²`, `U = J`.
  * `J = 6, 8`: infeasible.

**(c) All leaves below their hub needs `3 | J`. Correct.**
* `Up = 0` gives `Dn = J(J+1)/2`, so `Σh = 2J² + 4J/3`.
* Computed: `J = 6` and `J = 9` found, with `Σh = 80` and `Σh = 174`, as predicted. `J = 3, 4, 5` are infeasible (so the condition is necessary, not sufficient).
* **Wording repair:** "J = 8 and 10 time out, as the identity predicts". The identity predicts infeasibility; a timeout does not confirm it.

**(d) Layered with `n` top leaves gives `Dn = J(J−1)/2` and `Up = N(N+1)/2 − J(J−1)/2` (`N = J − n`), so `n ≤ 1`. Correct.**
* Setting: top leaves at cells `[2J, 2J+n−1]` with co-lengths `[4J, 4J+n−1]`. The report states the cell range as an assumption; layering does not force it.
* Argument:
  1. Layers 1 and 2 give `Σb_2 = J²`. The path co-lengths are then `[0, 4J−1]`, so `Σh = 2J²`.
  2. The opposite-leaf hubs sum to `Σ[4J, 4J+n−1] − Σ[2J, 2J+n−1] = 2Jn`.
  3. (B) gives `Σf_same = Σ[1, 2J+N] − 3J²`.
  4. Hence `U − Dn = N(N+1)/2 − J(J−1)`; with (★) this gives both formulas.
  5. `U ≥ 0` forces `N ≥ J − 1`. For `n = 1`, `U = 0` and the hub is `4J − 2J = 2J`.
* Computed:
  * `J = 3`, `n = 1`: a tree-checked placement with `U = 0` and hub 6.
  * Every `n = 0` placement found matches the formulas.
  * `n = 2, 3` is infeasible for `J = 3..9`.

**(e) Hook: top set `[0, 2J−2] ∪ {2J−1+s}`. Report says `Up = J + 3s/2`. Wrong; the correct formula is `Up = J + 5s/2`.**
* Argument:
  1. At `M = 1` the bottom cells are `[1, 3J+1] \ {3J+1−s}`, with sum `Σ[1, 3J] + s`. The top cells sum to `2J² − J + s`.
  2. Layers 1 and 2 give `Σb_2 = J²`; summing (K) then gives `Σh = 2J² − 2s`.
  3. So `Σf = (3J² + 3J)/2 + 3s` and `U − Dn = (3J − J²)/2 + 5s`.
  4. With (★), `U = J + 5s/2`.
* The conclusion stands: `U` is an integer, so `s` must be even and `s = 1` is impossible.
* Computed: tree-checked growth placements of `S(J,4,1)` with the hook, layers 1 and 2 exact:

  | `J` | `s` | `U` found | `J + 5s/2` | report's `J + 3s/2` |
  |---|---|---|---|---|
  | 5 | 2 | 10 | 10 | 8 |
  | 5 | 4 | 15 | 15 | 11 |
  | 6 | 2 | 11 | 11 | 9 |
  | 6 | 4 | 16 | 16 | 12 |
  | 7 | 2 | 12 | 12 | 10 |
  | 7 | 4 | 17 | 17 | 13 |
  | 8 | 2 | 13 | 13 | 11 |
  | 8 | 4 | 18 | 18 | 14 |
  | 9 | 2 | 14 | 14 | 12 |
  | 9 | 4 | 19 | 19 | 15 |

  * **Smallest counterexample to the printed formula: `J = 5`, `s = 2`, `U = 10 ≠ 8`.**
  * Every odd `s` that was decided is infeasible.
  * With all four layers exact, `s = 2, 4` is infeasible for `J = 3..9`. The algebra above covers that case too, since it uses only layers 1 and 2.

**(f) Theorem 22.8's skeleton cannot give `M = 1`.**
* **First sentence: correct for odd `J ≥ 5`.**
  * Argument: the hubs are the even numbers in `[J+1, 3J−1]` and leaf lengths are at most `J`. So leaf 2 must hang from hub `J+1` (length `J−1`), and leaf 4 then needs hub `J+3` (length `J−1` again) or hub `J+5` (length `J+1`, too long).
  * Computed: CP-SAT finds this infeasible for `J = 5, 7, …, 15`. `J = 3` is feasible.
* **Second sentence ("more generally, `b_2` = all odd numbers below `2J` fails at the leaf in cell 4"): wrong.**
  * With hubs free, tree-checked placements exist for every `J = 3..15`.
  * Smallest counterexample, `J = 5`: stems `(u_1, b_2, u_3, b_4, f)` = `(0,5,2,14,15)`, `(1,1,5,4,2)`, `(3,7,7,11,6)`, `(4,9,6,13,10)`, `(8,3,9,8,12)`.
    * Legs: `0–25–5–23–14–15`, `0–24–1–20–4–2`, `0–22–7–18–11–6`, `0–21–9–19–13–10`, `0–17–3–16–8–12`.
    * Lengths per leg: `25,20,18,9,1` / `24,23,19,16,2` / `22,15,11,7,5` / `21,12,10,6,3` / `17,14,13,8,4`.
    * Here cell 4 is a hub.
  * Counterexample with cell 4 forced to be a leaf, `J = 6`: stems `(0,11,3,16,17)`, `(1,1,2,6,2)`, `(4,3,10,10,4)`, `(5,5,7,15,18)`, `(6,9,8,13,8)`, `(9,7,11,12,14)`. Leaf 4 hangs from hub 10.
  * With cell 4 a leaf, placements exist for all `J = 6..15`; `J = 5` is infeasible.

## 2. `a6/REPORT.md`

### §1 reduction: correct, but one step is missing from the text

Setting: `A = 6`, stems `c = 0..J−1`.
* Path tops: `u_1 = c`, `u_3 = J + c`, `u_5 = 2J + c`.
* Path bottoms: `b_2 = J + r(c) − c`, `b_4 = 2J + w(c) − c`, `b_6 = 3J + z(c) − c`.
* `δ = s + 1 + c`.
* `n_t` top leaves per hub, `q_b = q − n_t` bottom leaves per hub.
* `n = n_t·J`, `s = q_b·J`, `B = 3J + s`, `K = 6J + n`.

Full argument:
* **(K), path edges.** The co-lengths are `c, J+r, 2J+r, 3J+w, 4J+w, 5J+z`: six full layers, `[0, 6J−1]`.
* **Top leaves (the missing step).**
  * The report says only that a top leaf "has co-length `6J + y(c)`". In fact (T) needs the top-leaf cells to be exactly `[3J, 3J+n−1]`, and (K) needs their co-lengths to be exactly `[6J, 6J+n−1]`. This is a genuine condition.
  * It can always be met. Put the `t`-th top leaf of stem `c` (`t < n_t`) at `u_f = (3+t)J + c`. Its co-length is `(6+t)J + z(c)`, so the cells and co-lengths fill exactly the required ranges. (This is `y = z`.)
  * (O) for a top leaf holds because `u_f ≥ 3J > u_5`.
* **(P).** `b_6 + δ = B + 1 + z(c)`, which fills the next row.
* **(O), path.** `b_4 − b_2 = J + w − r ≥ 1` and `b_6 − b_4 = J + z − w ≥ 1`.
* **What remains is (B) and (S).**
  * Partition: each of the three sets `{kJ + p(c) − c}` has distinct elements (distinct displacements), and the three sets are disjoint.
  * Pairing: the remaining cells of `[1, B]` go `q_b` to each hub, with lengths exactly `[1, s]`.
  * Range is automatic when `q_b ≥ 1`, since every `b` lies in `[1, 4J−1] ⊆ [1, B]`.
  * When `q_b = 0` the case is empty: `Σb = 6J²`, but `Σ[1, 3J] ≠ 6J²` for `J > 1`. A brute-force run (`a6gap.py`, `J ≤ 6`) agrees.

For top leaves on arbitrary hubs (the report's `mixed.py` variant), the top-leaf condition is a genuine extra constraint. For example, a single top leaf forces `z(c) = c` for some `c`. Both `lay6.py` and `mixed.py` impose that condition, so the report's computer results are unaffected.

Computed (`claim2_1.log`):
* My own model with the top-leaf condition dropped: every "partition + pairing" solution found admits a top placement (`A = 4`, `q = 2, 3`, `n_t = 1`, `J = 3..6`; up to 300 solutions per case). For `A = 6` the same settings have no solutions at all.
* `ublock.py` cores pass the full checker at `A = 4` (`claim2_25.log`).
* For `A = 6` my model reproduces the report's infeasibility: `q = 2`, `n = 0` is infeasible at `J = 3–6` and `8`; `J = 7` is undecided in 10 s.

### §3, bullet 1: correct

* Proposition 22.9 and `Dn ≤ Σ[1, qJ]` give `A(J−1) ≤ 4q(qJ+1)`.
* For `A = 6`, `q = 1` this is `J ≤ 5`. With Corollary 22.10, only `J = 4, 5` remain.
* Computed: CP-SAT finds an `A = 6`, `q = 1` one-sided core at `J = 4` (checker passes).

### §3, bullet 2: correct, and slightly sharper

* The bottom leaves are the `J` holes of `[1, 4J]`.
* `U − Dn = (2J² + 2J) − 3J² = 2J − J²`, and `U + Dn = J(J+1)/2`, so `U = (5J − J²)/4`.
* This needs `J ≤ 5`, as stated. Integrality also excludes `J = 2, 3`.
* Computed: CP-SAT finds `J = 3..8` infeasible.

### §3, bullet 3 (parity): correct

For odd `J`, count odd cells:
* By path parity, the odd `b_2` number `J − 2e_1`, the odd `b_4` number `2e_2`, and the odd hubs number `J − 2e_3`. This uses `#{c odd, p(c) even} = e_p`.
* So the number of odd leaves is `(5J+1)/2 − (J − 2e_1) − 2e_2 − (J − 2e_3)`.
* Counting the same leaves by hub parity gives `2a + 2(J − 2e_3) − L_odd`, where `L_odd = J` is the number of odd lengths.
* Equating the two counts gives the report's formula.
* For the reversal (the 22.8 path), all `e_i = 0`, so `a < 0`.
* Computed: the general form `2a = (J+1)/2 + 2e_1 − 2e_2 + 6e_3 − 2J + L_odd` holds on 817 random instances (odd `J ≤ 13`).

### §3, bullet 4 (upward budget): correct only with the hypotheses stated

The hypotheses are: u-block skeleton, `q = 2`, no top leaves, so `B = (a+2)J` with `A = 2a`.

* The `J+1` cells `[(a+1)J, (a+2)J]` are leaves lying above every hub.
* Each hub holds at most 2 of them, and the positive displacements of a permutation sum to at most `⌊J²/4⌋`.
* So their upward length is at least `J² + 3J/2`.
* The budget is `U = 2J² + J − aJ(J−1)/4`.
* The slack (budget minus that minimum) is:

  | `A` | slack |
  |---|---|
  | 4 | `J²/2` |
  | 6 | `(J² + J)/4` |
  | 8 | `J/2` |
  | 10 | `(3J − J²)/4`, negative for `J ≥ 4` |

* What is new: this rules out the skeleton at `A = 10`. For `A ≥ 12`, Proposition 22.11 already excludes every one-sided core.
* **Repair:** state these hypotheses in bullet 4, and in the §5 sentence "impossible for `A ≥ 10`". The bound says nothing for `n > 0`, for `q ≥ 3`, or for non-u-block cores.
* Computed: on 44 real `A = 4`, `q = 2` one-sided u-block cores (35 `certs_A4even` with `J = 8..80`, and 9 fresh with `J = 3..11`):
  * the hubs are at most `3J − 1`;
  * the leaves in `[3J, 4J]` all lie above their hub, with total length at least `J² + 3J/2`;
  * `U` equals the formula exactly.

## 3. `a3two/REPORT.md` item 1: `s ≥ (J−1)/2`. No gap found.

The argument holds for every `q` and uses only (T) and (P):
1. (P) gives `Σu_h = J(T − s − 1) = J(2J − 1)`, with `T = 2J + s`.
2. The other `J + s` top cells (`u_1` and `u_f`) are distinct and non-negative, with sum `(4Js + s² − s)/2`.
3. That sum is at least `(J+s)(J+s−1)/2`, which rearranges to `2Js ≥ J² − J`.

Computed (`claim3.log`, own model, 60 s per case, every core found verified):
* All 38 stored `A = 3` cores satisfy the bound; all have `s = J`.
* Every `s` below the bound is proved infeasible for `J = 3..9`, except `J = 8`, `s = 3`, which timed out.
* **The bound is attained at `J = 4`:** a core with `s = 2` passes the tree check.

**Repair to the report's next sentence** ("not tight: smallest feasible `s` is 3, 4, 5, 5 at `J = 5..8`"):
* `J = 5`: smallest feasible `s = 3` is confirmed.
* `J = 6`: `s = 3` is exactly the bound and is undecided in the report's table and in my runs (60 s and 600 s).
* `J = 8`: `s = 4` is in the same position (undecided at 600 s).
* `J = 7`: `s = 4` is undecided in the report's table. My 60 s run was undecided at `s = 3` and `s = 4`; the 600 s run at `s = 4` was cut off by the background time limit before it finished.

So the listed minima at `J = 6, 7, 8` are only upper bounds. "Not tight" holds at `J = 5`, and at `J = 7` by the report's own table, but the bound is attained at `J = 4`.

## Summary

| Claim | Verdict | Repair |
|---|---|---|
| m1a4: `Up = J` | no gap | say "no counting obstruction", not "never needs an opposite leaf" |
| m1a4 (a)–(d) | no gap | in (c), a timeout is not a confirmation |
| m1a4 (e) | wrong formula | `Up = J + 5s/2`; the parity conclusion is unchanged; counterexample `J = 5`, `s = 2`, `U = 10` |
| m1a4 (f), second sentence | wrong | works for `J = 3..15`; smallest counterexample `J = 5` (`J = 6` with cell 4 a leaf) |
| a6 §1 | no gap in substance | add the top-leaf placement `u_f = (3+t)J + c` |
| a6 §3, bullets 1–3 | no gap | bullet 2 also excludes `J = 2, 3` |
| a6 §3 bullet 4, and §5 | gap, with repair | state "u-block, `q = 2`, no top leaves"; new only at `A = 10` |
| a3two item 1 | no gap | holds for every `q`; attained at `J = 4`; the listed minima at `J = 6, 7, 8` are not established |
