<!-- Helper hand-back, saved verbatim by the coordinator. -->

# Referee AA: unequal hubs on stems of length 4 (`explore/unequal4/REPORT.md`)

The harness blocked writing `REPORT.md` ("subagents should return findings as text"). This message is the report; please save it as `src/attack2/referee_unequal4_AA/REPORT.md`. The code and logs are already in that directory. I edited no other file and committed nothing.

## Result

Nine of the ten statements hold as written: U.1, U.2, U.3, U.4, U.4a, U.5, U.6, U.7a and U.8. I found no gap in their proofs, and my own programs agree with every count the helper reports that I recomputed.

**Theorem U.7 has a gap, with a simple repair.** Its statement leaves out the hypothesis that every size is at least 2. The proof starts from a `q = 2` core, so it only produces trees whose sizes are all at least 2. As written, the statement claims vectors that contain a 1. For example, with all sizes 1, every partial sum condition holds (`N_1 = J`), so U.7 would claim that `S(J,4,1)` has a centre-0 growth placement for every even `J ≥ 14`. The README has that only as an **Observation**, for `J ≤ 47`, from explicit placements.

The smallest vectors that are claimed but not proved are at `J = 8`: `(1^8)`, `(3,1^7)` and `(2^4,1^4)`. These are not counterexamples. My CP-SAT search (`cpsize1.py`) finds centre-0 growth placements for `(1^8)`, `(3,1^7)`, `(2^4,1^4)` and `(3^4,1^4)`, and my checker confirms each one. So the fault is in the statement, not in the mathematics.

## Verdicts

| Statement | Verdict |
|---|---|
| Lemma U.1 (row insertion at a seam, any stem length) | No gap found |
| Lemma U.2 (seams `(B+j, s+j)` at the fixed blocks of `ρ`; every hub eligible) | No gap found |
| Lemma U.3 (Deal Lemma) | No gap found |
| Prop U.4 (parity split) | No gap found |
| Prop U.4a (distinct-hub rows on the 22.8 core are the windows `W_a`) | No gap found |
| Theorem U.5 (windows, odd `J`) | No gap found |
| Theorem U.6 (pieces `P_a`, `R_n`, `Z`, balancing) | No gap found |
| Prop U.7a (distinct-hub rows on the skeleton are `{0}` and the `Q_a`) | No gap found |
| Theorem U.7 (nested chain, even `J`) | **Gap, with a stated repair** (below) |
| Prop U.8 (what the 22.8 core cannot do) | No gap found |

### Repaired statement of U.7

> **Theorem U.7.** Let `J = 8` or `J` be even with `J ≥ 14`, and let all sizes be `≥ 2`. Let the distinct sizes be `v_1 > … > v_r`. Suppose every partial sum `N_j = n_1 + … + n_j` of the multiplicities is either 1 or an even number `≥ 4`. Then `S(J,4,(M_i))` has a growth placement with the centre at 0. (Status: Proved; for `J ≤ 80` it rests on the stored cores, as Theorem 22.16 does.)

The status note is needed for this reason. The skeleton cores for `J = 8` and `J = 14..80` have computer-found `P(k)` pairings (`a4even/certs_A4even.jsonl`). Explicit formulas start at `J ≥ 82`: Theorems 22.13–22.15.

## Line-by-line notes

**Shifts.** The shift of hub `i` is `t_i = c_A(i) − (β − s)`, with `β = B` for a bottom hub. It is exactly the displacement `π − σ` that a dealt leaf of that hub needs. The dealt leaf sits at `β + π` and has length `s + σ`.

- *Theorem 22.8 core:* `B = 4J` and `s = 2J`, so the offset is `2J` and `t_j = J + 1 + 2j − 2J = 2(j − k)`. The half-shifts are `[−k, k]`, as stated.
- *Even skeleton:* `t_c = b_4 − 2J = w(c) − c`. Without the exceptions this is the odd number `J − 1 − 2c`. The three exceptions `w(k−2), w(k−1), w(k) = k, k−1, k+1` turn the shifts `3, 1, −1` into `2, 0, 1`. So the shift set is `S` = the odd numbers in `[−(J−1), J−1]`, with `−1` and `3` replaced by `0` and `2`, as stated.
- My program computed the shifts of every stored even core (`J = 8, 14, …, 80, 92, 116, …, 260`) and of my own skeleton built with the `pk/pk2/pk4` pairings. The shift set is `S` in every case.
- Every even `J` in `[82, 4000]` has a `pk`, `pk2` or `pk4` table.

**U.1.** Write `p = τ + c`. A new leaf `i` then has length `τ + σ(i)`. Edges that do not cross `p` keep their length, which is `≤ τ`. This covers edges with both ends above `p`, so the generalised seam definition is handled. Crossing edges gain exactly `k`. The growth argument and the two-seam argument go through as written. A tacit condition: `p ≥ 0`, and no `b_i` is the root. The latter follows from "its edge towards the root crosses `p`".

**U.2.** The proof is correct. Here `ρ` means `σ(x) ↦ π(x)`. For even `A` there are no top–top edges, so every edge that crosses is a top–bottom edge, of length `≥ s + D + 1`.

**U.3.** This is the proof of Lemma 22.1 with `RJ` replaced by `D`. Hypothesis (P) is not used, and it is replaced by the DM condition.
- Labels: the dealt labels are `[B+1, B+D]` for a top hub as well. With `β = T − 1`, the labels are `m − (T − 1 + π)`, which fill `[m−T−D+1, m−T] = [B+1, B+D]`.
- Lengths and growth: the core's lengths, and the comparisons along each stem, shift uniformly, so they carry over.

**U.4 and U.4a.** Both proofs are correct as written. In U.4a, the reversal row gives the actual shifts `2h` directly: `σ = a+1−h` and `π = a+1+h` have difference `2h`.

**U.5.** Every partial sum `N_j` is odd, so the windows `W_{a_j}` are nested and the last one is the whole hub set. A hub first reached in window `j` gets `2 + Σ_{i≥j} (v_i − v_{i+1}) = v_j` leaves.

**U.6.** I checked each step.
- `R_{a+1} ⊎ R_a = [−a, a]`.
- Each window and each `Z` contains exactly one 0.
- The value `±b` is used `Σ_{a≥b} Δ_a = f_b` times. When `a ∈ O`, this is because `2⌊Δ_a/2⌋ + 1 = Δ_a`.
- Balancing: `e_0` units of `±1` can bring the difference `2E` into `{−1, 0, 1}` exactly when `e_0 ≥ 2|E| − 1`. The parity of `e_0` then makes this `e_0 ≥ 2|E|` when `e_0` is even, which is the stated hypothesis `2|E| ≤ c − 1`.
- "Includes U.5" holds. Under U.5's hypotheses `c = v_1`, and `v_1 − 2 ≥ |O|`, because `v_1 ≥ v_r + r − 1` and `|O| ≤ r − [v_r = 2]`. My exhaustive runs found no U.5 vector that U.6 fails to claim.

**U.7a.** The counting is correct. `|S ∩ [−(2a−1), 2a−1]| = 2a` for `a ≥ 2`. `|S ∩ [−2a, 2a]|` is also `2a`, because `±2a ∉ S` for `a ≥ 2`. The cases `N = 2` and `N = 3` have sums 1 and 3, not 0. The modified reversal is a permutation with displacements `Q_a` whenever `a ≥ 2`.

**U.7.** Apart from the missing hypothesis, the proof is correct:
- `0 ∈ Q_a` for `a ≥ 2`, so the chain `{0} ⊂ Q_2 ⊂ …` is nested;
- `Q_k = S`;
- the sizes come out as in U.5.

**U.8.** The proof is correct.
- (α): `d_i ∈ {0, 1}`, so the dealt hubs form a set, and by U.4a that set has odd size.
- (β): the sum `(v−2)(t_i + t_j) = 0` forces `t_j = −t_i ≠ 0`. Each half then has odd size `v − 2` and only the values `±a`, which is impossible.

**Side claims.**
- "First failure of the majorisation test at `D = 6`" is right. Exhaustively, there is no failure for `D ≤ 5`; at `D = 6` the only failure is `{2,2,2,−2,−2,−2}`; at `D = 7` there are 6.
- Remark (not one of the statements I was asked to referee): the stored `J = 3` core (`q = 1`) has shifts `{2, 0, −2}`. The U.6 construction with base size 1 (`e_0 = c − 1`, `p_{k+1} = 1`) gave 270 placements for `J = 3`, sizes `1..12`, and all 270 passed.

## What I computed

All code is my own and lives in this directory. It is written from the README and the statements; it does not call the helper's `lib.py` or `rules.py`.
- **Cores:** the Theorem 22.8 core is built from the README formulas, including Family 1 of Theorem 20.8 and the pairing `R`. Even cores come from `certs_A4even.jsonl` and `certs_k10.jsonl`, or from my own skeleton built with the `pk/pk2/pk4` pairings.
- **Pieces:** `P_a`, `R_n`, `Z` and `Q_a` are built as explicit permutations, and each one is checked to be a bijection with the stated displacements.
- **Checker (`ref.check`):**
  - labels `0..m` once each;
  - lengths `1..m` once each;
  - connected;
  - the centre at label 0 with degree `J`;
  - each branch a path of 4 ending in a hub whose other neighbours are all leaves;
  - the multiset of hub sizes equal to the target;
  - growth, simulated directly: the edges taken longest first, with the first edge `{0, m}`, and every later edge bringing exactly one new vertex.

| Test | Placements or cases | Result |
|---|---|---|
| 22.8 cores, odd `J = 5..59`, `M = 2, 3, 5` | 84 | all ok |
| Even cores, `M = 2` and `M = 3` (one `Q_k` row), 49 values of `J` from 8 to 260 | 98 | all ok, shift set `S` |
| U.5, exhaustive: `J = 5` sizes 2..9, `J = 7` 2..6, `J = 9` 2..5, `J = 11, 13` 2..4 | 310 | all ok |
| U.6, exhaustive over the same ranges, **every** admissible partition `(O_w, O_1, O_2)` of every claimed vector | 1,606 placements (626 vectors claimed, 124 with one odd multiplicity not claimed) | all ok |
| U.6 and U.5, random, odd `J ≤ 301`, including `c = 2` with `O = [1, k]` | 324 U.6 + 104 U.5 | all ok |
| U.6, random, exact subset-sum balancing, `J` up to 301, 92 of them with `\|O\| ≥ 10` | 364 | all ok |
| U.7, exhaustive: `J = 8` sizes 2..6, `J = 14, 16` sizes 2..4 | 151 | all ok |
| U.7, random, `J ∈ {8} ∪ [14, 400]` (82 stored cores, 318 skeleton+`pk`) | 400 | all ok |
| U.3, random **non-block** deals (random walk on `ρ` keeping displacements in the shift set; `d` vectors arbitrary): every stored `A = 3` core (34 with `q = 2` and opposite leaves, top hubs; 4 with `q = 1`), every stored `A = 4` core (22 with `q = 1`), 22.8 cores and skeleton cores | 414 (318 with non-constant `d`) | all ok, shapes right |
| U.2: claimed seams present on 22.8 and skeleton placements with random non-block deals | 100 | all present |
| U.1: insertion at every seam found by a full scan, with random small DMs on eligible vertices | 706 | all growth placements; both seams kept |
| U.4 split against a direct DM search | 654 even multisets | agree |
| U.4a, all subsets, `J = 5..13` | | rows = windows exactly |
| U.7a, all subsets of `S`, `J = 8, 14, 16` | | rows = `{0}`, `Q_2..Q_k` exactly |
| U.8, all (α) subsets and (β) pairs, `J = 5, 7, 9`, `v = 3..9` | 601 | no deal exists |
| Exact Deal Lemma coverage with the 22.8 core (all hub assignments, exact DM test) | `J = 5` (H 8), 7 (5), 9 (4), 11 (3) | 352, 110, 47, 7 covered; with one odd multiplicity 192/196, 76/80, 41/45, 7/12; every one missed is U.8 (α) or (β) |
| Helper's table columns U.5 / U.6 with `O_w = O` / U.6 full | same ranges | 84/172/178, 35/59/65, 21/29/34, 7/7/7: identical |

**Negative controls.**
- Swapping `π` between dealt leaves of different hubs in the `J = 7` example: 268 of 268 perturbed placements were rejected by the length check.
- My run produced no instance of the planned control "U.1 at an ineligible vertex", because no ineligible vertex had the required label `c`.

**Not refereed.** These are outside my list and I did not re-check them:
- the consecutive-shift cores (Finding 4);
- the truth tables of §6;
- the seam scan in `seams.py`;
- the profile Observation and Conjecture U.9.

## Files

All in `/home/user/graceful/src/attack2/referee_unequal4_AA/`:
- **Code:**
  - `ref.py`: cores, pieces, placement and checker;
  - `run.py`: U.5, U.6 and U.7 drivers;
  - `dm.py`: exact DM tests, U.4, U.4a, U.7a, U.8, majorisation and coverage;
  - `gen.py`: U.3 for general `A`, U.1 and U.2;
  - `cpsize1.py`: CP-SAT for the size-1 vectors.
- **Logs:** `odd_exh.log`, `odd_rand.log`, `even_exh.log`, `even_rand.log`, `dm_checks.log`, `cover.log`, `u3.log`, `u12.log`, `cpsize1.log`, `j3_and_negctl.log`.
