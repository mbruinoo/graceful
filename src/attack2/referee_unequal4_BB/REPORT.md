# Referee BB: unequal hubs on stems of length 4 (REPORT.md of explore/unequal4)

**Result.** No wrong statement found. Nine of the ten statements have no gap. Theorem U.7 as written has one gap: it omits the hypothesis "smallest size >= 2", which its proof needs, because the skeleton core has `q = 2`. With that hypothesis added, the proof is complete. U.7 is not false, though: a search found a placement for all 20 `J = 8` vectors that have a hub of size 1 and meet the partial-sum condition. Two sentences contain small slips (listed after the table) that do not affect any proof.

All code is mine, in this directory, written from the README definitions and the statements. I did not import the helper's `lib.py` or `rules.py`, and I did not read any other `referee_*` directory. The only helper data I read is the stored cores `explore/a4even/certs_A4even.jsonl`, `explore/stems3/certs_A3.jsonl`, `certs_A4.jsonl` and `certs_A3q1.jsonl`. I loaded them as data and re-checked every one with my own checker.

## Verdicts

| Statement | Verdict | Basis |
|---|---|---|
| Lemma U.1 (row insertion at a general seam) | No gap found | The proof was checked line by line: labels, lengths, growth by Theorem 7, both new seams. Program: 720 row insertions into 240 chains of 3 on placements for `J = 5, 7, 9` (22.8 core) and `J = 8` (skeleton). |
| Lemma U.2 (seams `(B+j, s+j)` for block-closed `j`) | No gap found | The proof was checked, including the "iff" for `rho`. Program: for 100 random placements (`J = 5, 7, 9, 11`), the seams found by scanning every `p` in `[B, B+D]` equal exactly the predicted set `{(B+j, s+j) : rho([1,j]) = [1,j]}`, and all `J` hubs are eligible at each. The offset is `B - s = 2J` for `A = 4`. |
| Lemma U.3 (Deal Lemma) | No gap found | The proof was checked against Lemma 22.1. The shift is `t_i = c_A - (B - s)` for `A` even, so `pi - sigma = t_i` is the same as `sigma = delta - s`, `pi = c_A + delta - B`. It also works with hub on top (`beta = T - 1`, `A = 3`). Program: 126 placements with random non-constant `d` and a DM found by CP-SAT, on stored cores `A = 3` (`J = 4..12`, `q = 2`), `A = 4` (`q = 2` and `q = 1`) and `A = 3`, `q = 1`. All passed the full check. |
| Prop U.4 (parity split) | No gap found | The proof is right. Program: for all 33,097 multisets `{h}` of size `D <= 8` (values in the natural range), "`{2h}` is a DM" is equivalent to "`{h}` splits into two DMs of sizes `ceil(D/2)`, `floor(D/2)`". 0 mismatches. |
| Prop U.4a (windows) | No gap found | The proof is right: the sizes `a, a` and `a+1, a` of the halves force the ranges. Program: all 43,681 non-empty hub subsets for `J = 3, 5, ..., 15` were decided exactly by CP-SAT. The DM subsets are exactly `W_0..W_k`. |
| Theorem U.5 (windows) | No gap found | The proof is right. The stated shifts `2h`, `h` in `[-k, k]`, are the true shifts of the Theorem 22.8 core. Program: 291 vectors built exhaustively (`J = 5, 7, ..., 15`) plus 300 random vectors with `J <= 259`. All passed the full check. |
| Theorem U.6 | No gap found | See the three points after this table. Program: 626 vectors built exhaustively (`J = 5..13`) plus 298 random (`J <= 301`), 0 failures. |
| Prop U.7a | No gap found | The proof is right, and the realisation of `Q_a` by the modified reversal is right. Program: every subset for even `J = 8..20` (1,398,009 subsets) was decided exactly. The DM subsets are exactly `{0}` and `Q_2..Q_k`. `Q_a` was also checked for every `a < 60`. |
| Theorem U.7 | **Gap, repair stated** | The statement does not say that all sizes are `>= 2`, but the proof starts from the `q = 2` skeleton and needs `v_r >= 2`. Repair: add "all `M_i >= 2`". See below for the computer evidence. |
| Prop U.8 (a), (b) | No gap found | The proofs are right. Program: for `J = 5, 7, 9, 11` over all sizes in `[2, H]` with `H = 8, 5, 4, 3` (462, 120, 55, 12 vectors), every (a) and (b) vector is uncovered by the Deal Lemma with the 22.8 core, by an exact test over all hub assignments. |

**U.6, three points checked.**
- Pieces: `P_a`, `R_n` and `R_{a+1} + R_a = [-a, a]` are DMs with the stated permutations (`a, n < 40`).
- Counting: pair `a` is used `sum_{b >= a} Delta_b = f_a` times.
- Balancing: the balancing condition is exactly `e_0 >= 2|sum O_1 - sum O_2| - 1`, which is the stated hypothesis `2|...| <= c - 1`. The claim "this includes U.5" is true. In all 322 U.5 vectors tested, `|O| <= c - 2`; the general reason is `|O| <= sum of the odd Delta_a <= p_1 - 2 <= c - 2`.

**U.7, the gap.** For `J = 8`, every vector with sizes in `1..4`, smallest size 1, and partial sums `1` or even `>= 4` has a growth placement with the centre at 0 (20 vectors). This came from my own CP-SAT model (`truth.py`, `sweep_J8.py`, `sweep_J8.txt`), and each solution was re-checked by my checker. `(1,...,1)`, `(2,1^7)` and `(3,1^7)` are among them. So U.7 with `v_r = 1` is plausibly true, but it is not given by the stated proof. I found no smallest counterexample, because none exists in the cases tried.

**Small slips (no effect on a proof).**
- U.6, balancing: "parity forces equality when `e_0` is even" should read "parity forces `e_0 >= 2|sum O_1 - sum O_2|`". The condition `e_0 >= 2|...| - 1` with `e_0` even already gives `>=`, not `=`.
- U.7 inherits the qualifier of Theorem 22.16. For `J <= 80` it rests on the stored skeleton cores. For `J >= 82` it rests on Theorems 22.13-22.15. The statement should carry "given the stored cores" for `J <= 80`. I verified that all 35 stored cores (`J = 8, 14, 16, ..., 80`) are valid placements and have exactly the skeleton shift set.
- Section 2, "outside the dealt region, no seam with an eligible hub, except two ...": in my scan (22.8 core `J = 5, 7, 9`; skeleton `J = 8, 14`; `M = 2, 3, 5`, equal sizes), seams outside `[B, B+D]` exist (2 each) but none had any eligible hub. I found no exceptions. This is a remark, not a statement.

## What I computed

My own checker is `check_placement` in `mylib.py`. It verifies, from the edge list alone:
- labels `0..m` once each;
- lengths `1..m` once each;
- shape exactly `S(J, 4, sizes)`, read off the graph from label 0;
- growth by direct simulation: edges longest first, each with exactly one new endpoint.

It does not use Theorem 7.

**Cores built by me from the README text.**
- Theorem 22.8 core for every odd `J = 5..401`: stems, odd leaves and even leaves (Family 1 for `J = 1 mod 4`, table `R` for `J = 3 mod 4`). All 199 are valid placements at `M = 2`, with shifts exactly `2 * [-k, k]`.
- Even skeleton with Family I pairing, `k = 8, 12, ..., 204` (`J = 16..408`), 49 cores. All valid, with shift set exactly "odd numbers in `[-(J-1), J-1]` with `-1, 3` replaced by `0, 2`".
- Stored even cores `J = 8, 14..80`: all valid, with the same shift set.

**Construction tests, each placement run through the full check.**

| Test | Count |
|---|---|
| U.5 (hypotheses as stated) | 291 exhaustive + 300 random = 591 |
| U.6 | 626 exhaustive + 298 random = 924; 124 + 102 vectors fell outside the hypotheses and were not built |
| U.7, exhaustive on cores `J = 8` (sizes 2..6), `14`, `16` (sizes 2..4) | 70 + 36 + 45 |
| U.7, every stored core `J = 14..80`, sizes 2..4 | 1,565 |
| U.7, random with the partial-sum hypothesis, stored cores plus Family I cores up to `J = 320` | 576 |
| U.3 on `A = 3, 4` stored cores | 126 |
| U.1 insertions | 720 |
| **Total placements checked** | about 4,100, 0 failures |

**Exact negative and coverage results.**
- U.4a: 43,681 subsets. U.7a: 1,398,009 subsets. U.4: 33,097 multisets. These decided all three statements exactly, with no mismatch.
- The "Observation" table (exact Deal coverage with the 22.8 core) is reproduced for `(J, H) = (5, 8), (7, 5), (9, 4), (11, 3)`. Every number matches the helper's:
  - Vectors: 462, 120, 55, 12.
  - U.5: 84, 35, 21, 7.
  - U.6 with `O_w = O`: 172, 59, 29, 7.
  - U.6 full: 178, 65, 34, 7.
  - Deal exact: 352, 110, 47, 7.
  - One odd multiplicity: 196, 80, 45, 12.
  - Of those, covered: 192, 76, 41, 7.
  - In every row, the uncovered "one odd" vectors are exactly the U.8 vectors (4, 4, 4, 5).
- `J = 8`, sizes 2..4: windows (U.7) cover 15 of 45 and exact Deal coverage with the stored `J = 8` core is 34. Both match the helper's.
- The remark that the majorisation test is not sufficient for DMs is right. Over all multisets of size `D <= 8`, the first failure is `D = 6`, `{2,2,2,-2,-2,-2}`, as the report says. The counts of failures are 1, 6, 32 for `D = 6, 7, 8`.

**Boundary and outside-hypothesis probes.**
- Sizes below 2 are refused by my U.5, U.6 and U.7 builders, because the `q = 2` base cannot make them. This is the U.7 gap above.
- Partial sums 2, 3 and odd `>= 5` for the skeleton (U.7), and unsplittable `O` (U.6), return "not built". The exact Deal search says some of these vectors are covered anyway, for example `(4,4,3,3,2)`. This is incompleteness, not error.
- `J = 10, 12` have no skeleton core. They are excluded from U.7 and I did not test them.

## Files (this directory)

- `mylib.py`: checker, core builders (22.8, Family I skeleton, stored-core loader).
- `cons.py`: constructions for U.5, U.6, U.7, the deal and the pieces `P_a`, `R_n`, `Z`, `Q_a`.
- `dm.py`: exact DM test (CP-SAT).
- `truth.py`: whole-tree CP-SAT search.
- Tests: `t_core.py`, `t_even_core.py`, `t_familyI.py`, `t_U5.py`, `t_U6.py`, `t_U7.py`, `t_U7b.py`, `t_subsets.py`, `t_subsets7.py`, `t_cover.py`, `t_cover8.py`, `t_seam.py`, `t_seam2.py`, `t_U3gen.py`, `t_misc.py`, `t_dmtest.py`, `sweep_J8.py`.
- Output logs: `sweep_J8.txt`, `truth_J8_ones.txt`.

Status words: the nine statements with no gap were not refereed before this run. After this referee (own implementation, no gap found), they are as strong as the README's own referee practice requires from one referee. The README rule asks for two. Theorem U.7 needs the added hypothesis before it can be called **Proved**. The `J = 8` placements for hub size 1 are an **Observation**.
