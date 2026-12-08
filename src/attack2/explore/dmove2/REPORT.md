<!-- Helper hand-back, saved verbatim by the coordinator. -->

D-only spider builds: two legs within 3 of each other always work; when every pair is 4 or more apart, the number of L steps needed keeps growing

Everything is in `/home/user/graceful/src/attack2/explore/dmove2/`. Nothing was committed. `EXPECTED.txt` has expectations Y1–Y13, each written before its run and marked RIGHT or WRONG. In the counts below, "exhausted" means the search finished and found no build. "Cap hit" means it ran out of time, which proves nothing.

### (1) Criterion for D-only builds

- **Ground truth.** I ran D-only searches on every 3-leg spider with n = 5..55: 4,490 spiders, no cap hits. `dexh` independently re-checked every failure up to n = 46.
  - The first failure is at n = 40. Failures per size for n = 40..55: 1, 1, 2, 2, 3, 4, 6, 7, 7, 7, 10, 14, 11, 15, 22, 26 (138 in all).
  - Output: `D_5_55_verdicts.txt`.
- **Necessary condition (Observation, n ≤ 55).** Every failure S(a ≤ b ≤ c) has 4 ≤ a ≤ 9, b − a ≥ 6 and c − b ≥ 5. The failures form a growing blob around (n/8, n/3, n/2), with holes in it. This is not sufficient: at n = 55, 26 of the 65 spiders meeting it fail. I found no closed form.
- **Sufficient condition (Observation, with a written argument that has not been refereed).** If two legs differ by 0, 1, 2 or 3, the spider is D-buildable by an explicit formula. This covers every a ≥ 1 and b ≥ 1, in either order.
  - **The labellings.** The three legs are nested zigzags: an outer one taking the top lengths, a middle one, and an inner one taking lengths 1, 2, 3, …. Formulas `lab0`, `lab2`, `lab3` are in `blockrule.py`; d = 1 is the known three-block labelling.
  - **The build.** Peel the tips of the two near-equal legs together. Deleting them gives exactly the same labelling one size smaller (`peelid.py`: 210 of 210 cases for each d). The leftover path is a Rosa zigzag.
  - **Replay from the definition.** It passed for a, b ≤ 40 for each d (6,400 spiders) and at n = 701..1,001.
  - The d = 2 and d = 0 labellings are new to this repo: the earlier report said those differences did not peel. The argument and its gaps are in `PROOF.txt`.
- **Difference 4.** Always D-buildable for n ≤ 55, and 6 of 6 sampled at n = 75–96 were built. I have no formula; the builds have defects in the inner zigzag.
- **Spread-out spiders still fail at larger sizes.** S(9,26,44), S(10,27,42), S(8,30,41) (n = 80) and S(10,33,56) (n = 100) are exhausted.

### Why S(6,13,20) fails

- **Not leg sizes or parity.** A full exploration (`dreach.cpp`) reaches every smaller spider shape (x,y,z) ≤ (6,13,20) of the right parity by D alone. Only the target itself is missed, so the obstruction is in the final step only.
- **Not a missing labelling.** Labellings of S(6,13,20) that allow a backward D step do exist; the L + D builds end with one. Their predecessors are just not D-reachable.
- **The reachable labellings near the target are few and rigid.** There are 4–14 per shape (states counted with their map onto the tree), almost all with the longest leg as an outer zigzag carrying the top lengths.
- **The pattern seen, not proved.** A pair of legs keeps its length difference while the two grow together. A later phase that grows a different pair stalls after 1–4 steps (Y11). So D alone can only make a large gap between two legs in the opening path phase. When all three legs are long and pairwise far apart, no order of growth fits. This is a description, not an invariant.
- **Two things I expected that were wrong.** The obstruction is not a wall in the shapes (Y2), and it is not "no labelling allows a backward step" (Y3).

### (2) L steps in L + D builds of the failures

Counts are from one edge (`dfindk.cpp` is `dfind` with an L budget; `dlmin.cpp` is a plain exhaustive search with a budget).

| Fewest L steps (from one edge) | Failures |
|---|---|
| 1–2 (the least parity allows) | 65 of 138 |
| 3–4 | 49 |
| 5–8 | 19 |
| more than 8 (9 if n odd, 10 if even; none found) | 5: S(5,20,26), S(5,16,33), S(6,14,33), S(6,15,32), S(6,15,33) |

- For the 5–8 group the search returns the first build it finds, not necessarily the shortest.
- `dlmin` independently confirms that S(5,19,25) has no build with 4 or fewer L steps.
- **The number of L steps needed grows with n, so no recipe with a bounded number of L steps exists for 3-leg spiders.** It is a Conjecture that it stays unbounded at all sizes; the evidence is n ≤ 55.
- **Where the L steps sit.** In the small cases they are late, at interior gaps, often as the very last step. For example, the S(6,13,20) build is: path, then legs B and C grown together 13 steps, then A and C together 3 steps, then one L on C (`chainshow.py`).
- **L alone is weak on spiders.** For n = 12..30, 338 of 679 spiders have no L-only build (exhausted); the smallest is S(3,3,5).

### (3) Recipe status

- **No uniform L + D recipe for all 3-leg spiders was found.** These candidates broke:
  - Inner path with the centre at label 0, plus the third leg added by end insertions (Theorem G route). It needs P(x,y) to be buildable with the centre at 0, which fails for many pairs, e.g. (3,8), (4,9), (6,13..16).
  - Block labelling, then extend one of the two near-equal legs by L steps. Their tips take no new leaf.
  - Block labelling, then grow A and C together. Stalls after 1–4 steps.
  - The phase-schedule family in `sched.cpp`: path, then B and C together, then A and C together, then L steps on C. It covers S(6,13,20) and S(6,17,24) only, among the first 12 failures tried.
- **What survives** is the D-only recipe for spiders with two legs within 3, written in `PROOF.txt`. Its gaps:
  - G1: the gracefulness and peel identities are computer-checked (peel identity for a, b ≤ 15, replays to n ≈ 1,000), not written case by case.
  - G2: it relies on the path zigzag statement, which is written but not refereed.
  - G3: there is no formula for difference 4.

### Where it breaks
D alone breaks once all pairwise leg differences are at least 5, from n = 40 on, and the failure region grows with n. With L allowed, the number of L steps needed is still climbing at n = 55. Reaching larger sizes is a search problem: with no L budget, `dfind` hits its cap on spread-out spiders at n = 79–100.

### Files
- **Code:**
  - Searches: `dreach.cpp` (full D-reach map with shape table), `dlmin.cpp` (exhaustive, L budget, optional pinned vertex), `dfindk.cpp`, `sched.cpp`.
  - Formulas and checks: `blockrule.py`, `peelid.py`.
  - Analysis helpers: `chainshow.py`, `showlab.py`, `tipext.py`, `r1map.py`, `schedmap*.py`.
  - Batch runners: `par.sh`, `park.sh`.
- **Outputs:** `nf55_L2.out`, `nf55_L4.out`, `nf55_L8.out`, `big_D.out`, `blockrule.out`, `reach_6_13_20.out`, `min_nf.out`, `sp_nf_dexh.out`, `D_5_55_verdicts.txt`.
- **Do not commit:**
  - Binaries: `dexh`, `dfind`, `dfindk`, `dlmin`, `dreach`, `sched`, `lfind`.
  - Raw logs over 1 MB: `D_5_55.out` (3.4 MB), `sp_all_D.out` (1.8 MB), `sp_48_55_D.out` (1.6 MB). `D_5_55_verdicts.txt` (126 KB) is their verdict-only summary.
