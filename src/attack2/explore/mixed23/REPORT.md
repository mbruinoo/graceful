<!-- Helper hand-back, saved verbatim by the coordinator. -->

Mixed top blocks: legs of length 2 and 3 together (src/attack2/explore/mixed23/)

The harness refused to let me write REPORT.md ("subagents return findings as text"), so this message is the whole report. Please save it as `src/attack2/explore/mixed23/REPORT.md`. Notation follows README §15: a block `(a, b)` at offset `m` has `a` legs of length 2 and `b` legs of length 3, `k = a+b` legs, `N = 2a+3b` edges. Labels and lengths are both exactly `m+1 … m+N`, and lengths strictly decrease outward along every leg.

## 0. Findings

1. **Theorem M: every split at `k = 2m+1` (Proved; complete argument in §2; not yet refereed).**
   - For every `m ≥ 0` and every `a, b ≥ 0` with `a+b = 2m+1` there is an explicit block `(a, b)` at offset `m`.
   - The two kinds of leg sit side by side on the rail. Their second labels are `2m+1+D2` and `2m+1+D3`, where `D2 ⊔ D3 = [−m, m]` and each part is the displacement set `{φ(v)−v}` of some permutation φ.
   - One part is a reversal comb. The other is the complement of a comb, which is exactly a `CP(m,s)` solution, explicit for every `s` (README §15, Proved).
   - Checked from the definition for every `m ≤ 150` and every split: 22,952 blocks.
2. **Theorem A1: one leg of length 2 plus any even number `b ≥ 2m` of legs of length 3 (Proved, §3).** This answers question 3.
   - `b = 2m` is Theorem M.
   - For `b = 2m+2t` (`t ≥ 1`), take family O and cut its top leg `T2 = (7m+6t+3, 2m+t+1, 5m+5t+2)` down to `(5m+5t+2, 2m+t+1)`. This works because its second length equals its third label.
   - Checked for `m, t ≤ 150`: 22,801 blocks.
   - **Consequence (Corollary 15.5's argument).** On any graceful tree with `m` edges, at the vertex labelled 0, attach either an odd number `b ≥ 2m+1` of legs of length 3 (Theorem 15.2), or one leg of length 2 plus an even number `b ≥ 2m` of legs of length 3. Either way the result is graceful. So the open even gap is bypassed at the cost of one leg of length 2.
3. **Three moves (Proved, §4)** and two families built from them:
   - *Top cut:* turn a leg of length 3 at the top label into a leg of length 2. Many-leg form included.
   - *Top lift:* the inverse of the top cut.
   - *Bottom extension:* in a block at offset `μ`, a leg ending at label `2μ` gets a new last vertex `μ`, and the block moves to offset `μ−1`.
   - **Theorem B (Proved, §5).** Let `1 ≤ j ≤ m+1` and `k = 2m+1+2j`. There is an explicit block for every split with `a ≥ j`, `b ≥ j+1` and `a ≡ j (mod 2)`, and also for `(2m+1+j, j)`.
   - **Ladder line (Proved, §5):** `(2m+2+j, j)` with `k = 2m+2+2j`.
   - Both checked for every `m ≤ 40`: 25,543 blocks.
   - Result: about half the splits of each odd `k` in `[2m+3, 4m+3]` are explicit.
4. **Search (Observation).** In the range below, no `(a, b)` with `a+b ≥ 2m+1` lacks a block. Overall, a block exists exactly when the coin bound `2m(N−k) ≤ (k−1)(N−k) + ab` allows it.
   - Range: `m ≤ 5` with `a+b ≤ 2m+12`, and `m = 6` with `a+b ≤ 14`.
   - Blocks with `a+b = 2m` exist from `m = 3`. That part is not new (README §15, family Rot3, `mix23/REPORT.md`).
   - I first expected the exceptions to be "all `a+b ≤ 2m`"; they are not (exact list in §6).
5. **Not reached.**
   - A rule for every `(a, b)` with `a+b ≥ 2m+1`. Its case `a = 0` contains the open even case of Theorem 15.2, so it is at least as hard.
   - Two legs of length 2 with an even `b`: `k` is even, and nothing here covers it.
   - `(1, b)` with `b` odd and above `2m+1` legs.
   - Legs of length 1 add nothing (§7).

**Literature:** not searched (no web access). The tools — reversal combs and `CP(h,s)` — are those of README §15 and of the lift in `mix23/REPORT.md`.

## 1. The picture (Theorem M)

Labels, bottom to top:
```
[m+1 ...... 3m+1] [3m+2 .. 3m+1+b] [3m+2+b ...... 5m+2] [5m+3 .. 5m+2+b]
 all second labels   3-leg tips      2-leg first labels   3-leg first labels
 (= 2m+1 + displacement)
```
Lengths, bottom to top:
```
[m+1..m+b]  [m+b+1 .. 3m+1]  [3m+2 .. 3m+1+b]  [3m+2+b .. 5m+2+b]
 3-leg 3rd    2-leg 2nd         3-leg 2nd          first lengths
```
- A 2-leg goes down into the bottom band.
- A 3-leg goes down into the bottom band, then up into the tip band.
- The two kinds interact only in the bottom band, which their second labels must tile. That tiling is the displacement partition.

Example, `m = 2`, `(a, b) = (2, 3)`, with `D3 = {−2, 0, 2}` and `D2 = {±1}`:
`(15,7,10) (14,5,9) (13,3,8) (12,6) (11,4)`. Labels and lengths are both `3 … 15`.

## 2. Theorem M: statement and proof

**Definition.** A set `D` of `n` distinct integers is *realizable* if some permutation φ of `[0, n−1]` has `{φ(v)−v} = D`.

**Two realizable sets.**
- *Comb.* The reversal `v ↦ s−1−v` realizes `C_s = {s−1, s−3, …, −(s−1)}`.
- *CP.* Let σ solve `CP(m,s)`: `n = 2m+1−s`, `c = n+1`, and `{i+σ(i)} = [c−m, c+m] \ (c + C_s)`.
  - Set `χ(v) = n − σ(v+1)`. Then `χ(v) − v = c − (i+σ(i))`.
  - So χ realizes `[−m, m] \ C_s`, using that `C_s` is symmetric.

**Lemma D.** Let `a+b = 2m+1`. Let φ on `[0, b−1]` and ψ on `[0, a−1]` realize `D3` and `D2`, with `D3 ⊔ D2 = [−m, m]`. Then the following legs form a block `(a, b)` at offset `m`:
- 3-legs, `v = 0..b−1`: `(5m+3+φ(v), 2m+1+φ(v)−v, 3m+2+φ(v))`
- 2-legs, `v = 0..a−1`: `(3m+2+b+ψ(v), 2m+1+ψ(v)−v)`

*Proof.* Here `N = 4m+2+b`, so both labels and lengths must be `[m+1, 5m+2+b]`.
- **Labels.** They fall into four intervals that tile `[m+1, 5m+2+b]`:
  - 3-leg first labels: `[5m+3, 5m+2+b]`;
  - 2-leg first labels: `[3m+2+b, 5m+2]`;
  - second labels: `2m+1 + [−m, m] = [m+1, 3m+1]`;
  - third labels: `[3m+2, 3m+1+b]`.
- **Lengths.** A 3-leg has lengths `x1`, `3m+2+v`, `m+1+v`. A 2-leg has lengths `x1`, `m+1+b+v`. The sets are:
  - first lengths `[3m+2+b, 5m+2+b]`;
  - 3-leg second lengths `[3m+2, 3m+1+b]`;
  - 3-leg third lengths `[m+1, m+b]`;
  - 2-leg second lengths `[m+1+b, 3m+1]`.
  These again tile `[m+1, 5m+2+b]`.
- **Order.**
  - 3-leg: `x1 ≥ 5m+3 > 3m+2+v` because `v ≤ 2m`; and `3m+2+v > m+1+v`.
  - 2-leg: `x1 ≥ 3m+2+b > 3m+1 ≥ m+1+b+v`. ∎

**Theorem M.** Take `m ≥ 1` and `s = min(a, b) ≤ m`.
- If `b ≤ a`: let φ be the reversal (`D3 = C_b`) and let ψ = χ from `CP(m, b)`.
- If `a < b`: let ψ be the reversal (`D2 = C_a`) and let φ = χ from `CP(m, a)`.
- For `m = 0`, the blocks are `(2,1)` and `(3,1,2)`. ∎

Remarks:
- The ends `b = 0` and `a = 0` are the known `k = 2m+1` blocks: a rotation-type block of 2-legs and a band block of 3-legs.
- **How it was found.**
  - `shape.py` imposed the banded shape and found it for all `m ≤ 5` and every `b`.
  - `disp.py` showed exhaustively, for `m ≤ 7`, that a partition of `[−m, m]` into two realizable sets exists for every `b`.
  - The comb/CP pair is the partition the CP theorem already supplies.
- **Corollary M (Proved).** Any graceful tree with `m` edges, plus `a` legs of length 2 and `b` of length 3 attached at the vertex labelled 0 with `a+b = 2m+1`, is graceful. The vertex labelled 0 is unchanged, so towers of such blocks are graceful too.

## 3. Theorem A1

**Lemma T (top cut).** Let `H = m+N` be the top label, and let `(H, x2, x3)` be a 3-leg with `H − x2 = x3` and `x3 > |x3−x2|`. Replacing it by `(x3, x2)` gives a block at offset `m` with `N−1` edges.

*Proof.*
- The labels lose only `H`.
- The leg's lengths change from `H, x3, |x3−x2|` to `x3, |x3−x2|`, so the lengths also lose only `H`.
- The shortened leg still decreases, by the hypothesis `x3 > |x3−x2|`. ∎

**Applying it to family O.**
- O has top label `7m+6t+3`, carried by T2. For T2, `H − x2 = 5m+5t+2 = x3`, and `|x3−x2| = 3m+4t+1 < x3`.
- Lemma T therefore gives `(1, 2m+2t)`.
- Example, `m = t = 1`: `(13,3,8) (14,7,9) (11,5,2) (15,6,10) (12,4)`, with labels and lengths `2 … 15`.

**Dead end (`demote.py`).** I tried the top cut on the other explicit 3-leg blocks:
- F2, L4, L6 and L8 have no cuttable top leg.
- O has only T2.
- F1 can only be cut on all `2m+1` legs at once, which just gives back the rotation.

So the top cut cannot produce `(1, b)` with `b` odd, nor `(2, b)`, above `2m+1` legs.

## 4. Moves (Proved)

- **Top cut, many legs.** Let `S` be a set of 3-legs whose first labels are the top `|S|` labels, with `{|x1−x2|} = {x3}` over `S` and `x3 > |x3−x2|` on each leg. Then all legs of `S` can be cut to `(x3, x2)`. The proof is the same as Lemma T.
- **Top lift (the inverse).**
  - *Hypotheses:* a set `S` of 2-legs `(y, x2)` and a bijection π of `S` such that `{x2(ℓ) + y(πℓ)} = [H+1, H+|S|]` and `y(πℓ) > |y(ℓ)−x2(ℓ)|`.
  - *Move:* replace each leg ℓ by `(x2(ℓ)+y(πℓ), x2(ℓ), y(ℓ))`.
  - *Search:* `promote.py` finds such sets inside the CP-frame blocks for scattered `|S|`. For example, at `m = 3`, `k = 8`, `|S| = 4..7` works. I extracted no pattern.
- **Bottom extension.**
  - *Move:* in a block at offset `μ`, a leg ending at label `2μ` gets a new last vertex `μ`, joined by a new edge of length `μ`.
  - *Why it is valid:* the leg's previous last length is at least `μ+1`, so lengths still decrease. Labels and lengths both become `[μ, μ+N]`, and the block is at offset `μ−1`.
- **Splits.** Theorem M and A1 blocks have no split (`splits.py`), so hole insertion does not apply to them.

## 5. Theorem B and the ladder line

**Setup.** Let `μ = m+j`, `a0 = a+j`, `b0 = b−j`, so `a0 + b0 = 2μ+1`.

**Key fact.** In a Lemma D block at offset `μ`, the 2-leg with displacement `−(2i+1)` ends at label `2(μ−i)`.

**Construction.** If `O_j = {−1, −3, …, −(2j−1)} ⊆ D2`, apply the bottom extension `j` times, each time to a different 2-leg. The result is `(a, b)` at offset `m`.

**Choosing the partition:**
- `b0 = 0`: take `D2 = [−μ, μ]`. It contains `O_j` because `2j−1 ≤ μ`.
- `b0` odd and `b0 ≤ μ+1`: take `D3 = C_{b0}`, which is all even. Then `D2` (from `CP(μ, b0)`) contains every odd number, hence `O_j`.
- `b0` odd and `b0 ≥ μ+2`: then `a0 ≤ μ−1` is even. Take `D2 = C_{a0}`, which is all odd; it contains `O_j` iff `a ≥ j`. Take `D3` from `CP(μ, a0)`.
- `b0` odd is the same as `a ≡ j (mod 2)`. ∎

Example, `m = 2`, `j = 1`, `(1, 6)`: `(22,10,15) (21,7,14) (20,9,13) (19,4,12) (18,5,11) (17,8) (16,6,3)`.

**Ladder line.** Start from the ladder (README B2) at offset `μ`. Its legs `(3μ+2+2i, μ+i)` can be extended at `i = μ, μ−2, …, μ−2j+2`. This gives `(2m+2+j, j)`. ∎

**Dead end: the other parity of Theorem B.** It would need a realizable `D3` of even size that avoids `O_j` and has a realizable complement.
- `b0 = 2` is impossible: `D3` would have to be `{±1}`, which contains −1.
- Larger even sizes are sparse in exhaustive search (`bottom_scan.py`, `μ ≤ 7`). For example, at `μ = 7`, `j = 2` only `b0 = 10` works.

## 6. Search data (Observation)

**Methods.**
- CP-SAT via `sweep.py` with the model `sat23.py`. Every stored block was re-checked from the definition by `summarize.py`.
- Exhaustive DFS with `own_tb` for `a+b ∈ {2m−1, 2m}` (`m ≤ 5`) and `a+b = 2m−1` (`m = 6`). `own_tb` is my recompiled copy of `newshape/own_tb.cpp`; the run is `below.sh`, output in `below.log`.
- Cases CP-SAT left open were resolved by `resolve.py`: by the explicit families where they apply, otherwise by longer CP-SAT runs.

**Coverage.**

| m | a+b complete | blocks found | no block |
|---|---|---|---|
| 1 | 1–15 | 130 | 5 |
| 2 | 3–16 | 138 | 9 |
| 3 | 5–18 | 164 | 11 |
| 4 | 7–20 | 190 | 13 |
| 5 | 9–22 | 216 | 15 |
| 6 | 11–14 | all 8 coin-allowed pairs at k = 12 (two by direct 300 s CP-SAT runs, not stored); all of k = 13, 14 | k = 11 all (DFS); k = 12 coin-forbidden pairs |

At `m = 4` and `m = 5`, some "no block" entries are CP-SAT UNKNOWN for coin-forbidden pairs. Those pairs are settled by the coin bound (Proved), and for `k ∈ {2m−1, 2m}` also by DFS.

**Exception list (no block).** Every exception is coin-forbidden and has `a+b ≤ 2m`.
- `m = 1`: all `a+b ≤ 2`.
- `m = 2`: all `a+b ≤ 4`.
- `m = 3`: all `a+b ≤ 5`, and `(0,6), (1,5), (2,4), (5,1), (6,0)`.
- `m = 4`: all `a+b ≤ 7`, and `(0,8), (1,7), (2,6), (7,1), (8,0)`.
- `m = 5`: all `a+b ≤ 9`, and `(0,10), (1,9), (2,8), (9,1), (10,0)`.
- `m = 6`: all `a+b ≤ 11`, and at `k = 12` the coin-forbidden pairs `(0,12), (1,11), (2,10), (11,1), (12,0)` (by the Proved coin bound; `(12,0)` also UNSAT by CP-SAT).

At `a+b = 2m` the coin bound reads `a+2b ≤ ab`.

**No disagreement with the coin bound anywhere in the range.** *Conjecture (from this evidence):* for legs of lengths 2 and 3, the coin bound is the only obstruction.

## 7. Legs of length 1

A leg of length 1 can be added freely at either end of any block:
- at the top, as label `H+1`;
- at the bottom, as label `μ`, which moves the block from offset `μ` to `μ−1`.

So `(a, b, c)` blocks follow from `(a, b)` blocks and never change the parity of `b`. A lift `(y) ↦ (2y, y)` when `2y = H+1` led nowhere.

## Files (all in `src/attack2/explore/mixed23/`)

- `mixed.py`: Lemma D, Theorem M, A1, Theorem B and the ladder line. `python3 mixed.py 150 150` re-checks Theorem M and A1 for `m, t ≤ 150`. The Theorem B / ladder count of 25,543 was the run `python3 mixed.py 40 10`, which loops Theorem B over every `m ≤ MMAX`.
- `sat23.py`: the CP-SAT model and the definition checker.
- `sweep.py`, `resolve.py`, `summarize.py`, `results.json`, `sweep.log`: the search and its data.
- `own_tb.cpp`, `below.sh`, `below.log`: the exhaustive DFS.
- `disp.py`, `shape.py`, `bottom_scan.py`, `demote.py`, `promote.py`, `splits.py`, `gadget_try.py`, `show.py`: exploration.

**Housekeeping.**
- `__pycache__` and the `own_tb` binary are deleted. I also removed `__pycache__` directories my imports created in `../cpsum`, `../top3b` and `../topblock3`.
- Nothing was committed or pushed.
- `git status` shows deletions in `src/attack2/explore/rehang/`. I did not touch that directory.

## Corrections after first referee (AU, 7 Dec): no gap found; wording fixes

1. "About half the splits of each odd k in [2m+3, 4m+3] are explicit" should read "between about a quarter and a half" (Theorem B covers m+2 of the 2m+2+2j splits).
2. "ladder (README B2)": the formula is in `src/attack2/explore/topblock2/REPORT.md` §B2; the README only names the family. Legs: (3μ+2+2i, μ+i) for i=1..μ+1, (3μ+3+2i, 2μ+2+i) for i=1..μ, and (2μ+2, 3μ+3).
3. Bottom extension needs the hypothesis μ ≥ 1 (true wherever it is used).
4. "Theorem M and A1 blocks have no split" is an Observation (referee scan: m ≤ 7, t ≤ 7), not part of the proved moves.
5. §6, m=6, k=12: the two blocks from unstored CP-SAT runs are withdrawn until stored.
6. Status is "awaiting second referee", not Proved.
7. Theorem A1 goes around the even case for attaching legs; it says nothing about even k for legs of length 3 alone.

## After second referee (AX, 7 Dec): no gap found by either referee

8. Ladder line: state the range `1 ≤ j ≤ m+1`.
9. Theorem B: `(a0, b0) = (a+j, b−j)` are the counts before extending; the `j` extensions turn `j` 2-legs into 3-legs, giving the final `(a, b)`.

**Status: Lemma D, Theorem M, Theorem A1, Lemma T, the bottom extension, Theorem B and the ladder line are Proved; M and A1 are entered in README §15.**
