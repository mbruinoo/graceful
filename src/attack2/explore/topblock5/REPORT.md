<!-- Helper hand-back, saved verbatim by the coordinator. -->

TOP BLOCKS AT OFFSET m = 3 AND m = 5: THE RECURSION CLOSES (topblock5)

## Result
1. **m = 3: a top block with k legs of length 2 exists for every k ≥ 7.** Status: **Proved**. The argument is complete and written below. It rests on topblock4's L1, L2 and L4, on the families H_2, H_5, H_8 (with referee AA's explicit H_5), and on a finite base of 44 stored blocks, each checked from the definition. Under CLAUDE.md it still needs the two independent referees before it counts as Proved for a multi-agent result.
   - The base is 36 class blocks plus 8 direct blocks.
   - Every k from 7 to 2000 was rebuilt by the rule and passed three checks: the definition, a replay checker, and an independent rebuild with referee AA's own families, merge and checkers.
   - Index reachability is complete to k = 100,000.
2. **m = 5: a top block exists for every k ≥ 11.** Status: **Proved**, on the same terms. The base is 75 stored blocks (60 class, 15 direct). Every k from 11 to 2000 passed the same three checks, and reachability is complete to 100,000.
3. **The class starts L_e are exact minima, and the same answer comes from two independent methods** (Observation, m ≤ 5): CP-SAT reports UNSAT below each start, and the LP relaxation of the same model is already infeasible there (scipy/HiGHS).
   - The LP relaxation gives lower bounds on L_e up to m = 11. For m = 1, 3, 5 these equal the true minima.
   - L_e grows by 9 or 12 in T per step m → m+2, i.e. about 5.4m.
4. **Nothing is missing.** Every base case asked for was found. There are no open (m, e, T) cases for m = 3 or m = 5.

## Base table
T is the split; k = T + (e − m)/2. "UNSAT" means CP-SAT proved infeasible; in every such case the LP relaxation is infeasible too.

| m | class e | k covered | stored class T (all T ≡ −e mod 3) | below L_e | direct blocks |
|---|---|---|---|---|---|
| 3 | 1 | k ≡ 1 mod 3, k ≥ 16 | 17..50 (12 blocks) | 8, 11, 14 UNSAT | |
| 3 | −1 | k ≡ 2 mod 3, k ≥ 20 | 22..37 (6) | 10, 13, 16 UNSAT; 19 UNSAT (1742 s with 2 workers; 0.1 s with 4) | |
| 3 | 3 | k ≡ 0 mod 3, k ≥ 12 | 12..63 (18) | 9 UNSAT | |
| 3 | direct | | | | k = 7, 8, 9, 10, 11, 13, 14, 17 |
| 5 | 1 | k ≡ 0 mod 3, k ≥ 27 | 29..86 (20) | 14, 17, 20, 23, 26 UNSAT | |
| 5 | −1 | k ≡ 1 mod 3, k ≥ 31 | 34..73 (14) | 16..31 UNSAT | |
| 5 | 3 | k ≡ 2 mod 3, k ≥ 23 | 24..99 (26) | 12, 15, 18, 21 UNSAT | |
| 5 | direct | | | | k = 11..22, 24, 25, 28 |

- Some low cases first timed out at 600 s with 2–3 workers: (5, 1, 23/26), (5, −1, 28/31), (5, 3, 21). With 4 workers they are UNSAT in 0.1–0.2 s. All attempts are recorded in results5.json.
- The largest class solves were k = 63 for m = 3 and k = 98 for m = 5.

## Closure argument (Proved; general for odd m, then the numbers)

**Setup.** Classes e ∈ {1, −1, 3}, with partner p(e) = 2 − e: 1 maps to itself, −1 pairs with 3. By L2 and L4, a block in E_p(T) merged with H_{s+1}(T) gives a block in E_e(3T + s + p).
- The three families H_2, H_5, H_8 exist at every offset T ≥ 1: hand proofs for large T (topblock2 B2, referee AA for H_5, topblock4 for H_8) and machine checks for small T.
- Here they were re-checked for T = 1..300 by tb5.py, and they match topblock4's graphs.

**Source lemma.** Take a target T′ ≡ −e (mod 3).
- The candidates T = (T′ − p − s)/3 for s = 7, 4, 1 are three consecutive integers t, t+1, t+2, with t = (T′ − p − 7)/3. They are integers because T′ − p − 1 ≡ 0 (mod 3).
- Exactly one candidate is ≡ −p (mod 3); that one is the source.
- If T′ ≥ 3L_p + p − 1, then t ≥ L_p − 8/3, so t ≥ L_p − 2. The only class value in [L_p − 2, L_p + ∞) below L_p would be L_p − 3, which is excluded. So the source is ≥ L_p.
- The source is < T′, because it is ≤ (T′ − p − 1)/3 and p ≥ −1.

**Induction.** Use strong induction on T, all three classes together.
- Every class T in [L_e, 3L_p + p − 2] is stored.
- Every larger class T′ comes from a source in [L_p, T′), which has a block by induction.
- So every class T ≥ L_e has a block.

**m = 3.**
- e = 1: stored T = 17..50. A target T′ ≥ 53 uses the source in [(T′−8)/3, (T′−2)/3] that is ≡ 2 (mod 3). That source is ≥ 15, hence ≥ 17 = L_1. Example: 53 ← 17 with s = 1.
- e = −1: stored T = 22..37. A target T′ ≥ 40 uses the source in [(T′−10)/3, (T′−4)/3] that is ≡ 0 (mod 3). It is ≥ 10, hence ≥ 12 = L_3.
- e = 3: stored T = 12..63. A target T′ ≥ 66 uses the source in [(T′−6)/3, T′/3] that is ≡ 1 (mod 3). It is ≥ 20, hence ≥ 22 = L_{−1}.
- Coverage in k:
  - k ≡ 0 (mod 3), k ≥ 12: class 3, T = k.
  - k ≡ 1 (mod 3), k ≥ 16: class 1, T = k + 1.
  - k ≡ 2 (mod 3), k ≥ 20: class −1, T = k + 2.
  - Direct blocks: 7, 8, 9, 10, 11, 13, 14, 17.
  - So every k ≥ 7 is covered. k ≥ 7 = 2m+1 is also necessary (topblock2 Lemma N).

**m = 5.**
- e = 1: stored 29..86. A target T′ ≥ 89 has a source ≥ 27 that is ≡ 2 (mod 3), so ≥ 29.
- e = −1: stored 34..73. A target T′ ≥ 76 has a source ≥ 22 that is ≡ 0 (mod 3), so ≥ 24.
- e = 3: stored 24..99. A target T′ ≥ 102 has a source ≥ 32 that is ≡ 1 (mod 3), so ≥ 34.
- Coverage in k:
  - k ≡ 0 (mod 3), k ≥ 27: class 1.
  - k ≡ 1 (mod 3), k ≥ 31: class −1.
  - k ≡ 2 (mod 3), k ≥ 23: class 3.
  - Direct blocks: 11–22, 24, 25, 28.
  - So every k ≥ 11 is covered.

**Why the stored range [L_e, about 3L_p] cannot be avoided** (Proved, from L2 and Lemma N).
- A merge of a source in a used class with any H at offset T_src has j ≥ 2T_src + 1 legs and split S = j − d with d = (e′ + e_src)/2 ≤ 3.
- So T′ = S + T_src + e_src ≥ 3T_src − 2 + e_src.
- No single merge from the used classes reaches below about 3·min L. The base always has to reach about 3L directly.

## Check ranges
- `check5.py 3 2000 100000`: k = 7..2000 all valid (definition and replay). Class blocks have their split and excess. Index reachability has no gaps for k ≤ 100,000. Output in check3.txt.
- `check5.py 5 2000 100000`: the same for k = 11..2000 and reachability to 100,000. Output in check5_m5.txt.
- `crosscheck.py 3 2000` and `crosscheck.py 5 2000`: every k rebuilt with referee AA's H2/H5/H8, merge, valid and replay. All valid.

## How L_e grows (Observation)
First T with a feasible LP relaxation, per class (lpscan.txt). For m ≤ 5 these are the true L_e. For m = 7, 9, 11 they are lower bounds only (LP infeasible means no block).

| m | L_1 | L_{−1} | L_3 |
|---|---|---|---|
| 1 | 8 | 10 | 3 (the bound here is k ≥ 3, not the LP) |
| 3 | 17 | 22 | 12 |
| 5 | 29 | 34 | 24 |
| 7 | ≥41 | ≥43 | ≥36 |
| 9 | ≥50 | ≥55 | ≥45 |
| 11 | ≥62 | ≥64 | ≥57 |

- Steps are 9 or 12, about 5.4m.
- The base therefore needs class blocks up to T ≈ 3L ≈ 17m (k ≈ 100 at m = 5) and direct blocks for k up to about 5.5m.
- What limits this is solver time in the middle of the stored range, not the existence of blocks.

## Dead ends and lessons
- **CP-SAT worker count matters a lot.**
  - With 2–3 workers, many solves timed out, both UNSAT and feasible.
  - With 4 or more workers, the max_lp subsolver proves the low cases infeasible from the LP relaxation in 0.1 s. Example: (3, −1, 19) took 1742 s with 2 workers and 0.1 s with 4.
  - With 8 workers, feasible solves were about 10× faster.
- **Mid-range solve times are heavy-tailed.** For T around 44–87 at m = 5, round-robin with 180–300 s limits and fresh seeds finished every case. Single long runs of 900–1200 s timed out on several of them: (5,1,44), (5,−1,58/61), (5,3,51/96).
- **Redundant linear cuts did not help.** I tried Σ outer = Σ second numbers and the high-outer count (T+e)/3.
- **Found class blocks have no hidden recursive structure.** Their only splits are T and the top, so they are not merges and cannot be decomposed further.
- **A hand counting bound is far too weak.** Bounding the LHH equations gives only T ≥ 3m + 3 − e, against the LP's roughly 5.4m. The LP dual weights are piecewise linear but I did not turn them into a closed-form bound. That would be the next step towards a Proved lower bound on L_e.

## Files (src/attack2/explore/topblock5/)
- **Rule and checking:**
  - tb5.py: self-contained checker, replay, H_2/H_5/H_8 written out from the reports, merge, and the rule.
  - check5.py: the rebuild and closure check.
  - crosscheck.py: the independent rebuild with referee AA's code.
- **Search:** solve5.py (CP-SAT), findbase5.py (the m = 3 base search), phase2.py, roundrobin.py, direct.py, lowretry.py, merge_p2.py (the m = 5 pipeline).
- **LP certificates:** lpcert.py, lpscan.py, lpscan.txt.
- **Data:**
  - bases5.json: all stored blocks.
  - results5.json: status, time, limit and workers of every solve, including earlier attempts.
- **Logs:** fb3.log, fb5.log, p2_5_*.log, rr5*.log, probe5_*.log, retry_3_m1_19.log, lowretry_5.log, direct_5.log, t_*.log (the cuts and worker tests), check3.txt, check5_m5.txt.

No other folders or files were edited, and no binaries or __pycache__ were left. I imported topblock4 and the referee's ref.py read-only with bytecode writing disabled. All my processes have ended.
