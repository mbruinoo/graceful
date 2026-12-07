<!-- Helper hand-back, saved verbatim by the coordinator. -->

Short legs at k = 2m+1, and a counterexample to Conjecture TB

All work is in `/home/user/graceful/src/attack2/explore/shortleg/`. Nothing was committed and there was no web access, so no result below has been checked against the literature.

### 0. What was found

1. **Conjecture TB (README §15) Fails.** The smallest counterexample, taking least m and then least N, is **m = 1 with legs (2,2,2,30)**: 4 = 2m+2 legs, N = 36.
   - `tbl` (exhaustive DFS) returns UNSAT after 2,187 nodes, and CP-SAT (`../topL/sat.py`, 4 workers) also returns UNSAT.
   - It is the only multiset at m = 1 with at least 4 legs, each ≥ 2, and N ≤ 36 that has no block. I scanned every k from 4 to 18 over 27 ≤ N ≤ 36; k = 4 from N = 23; k = 5, 6 from the smallest N. The README already covers N ≤ 26.
   - At m = 2 the analogue is (2^5, 26), also at N = 36. It is the only failure with k = 6 and 27 ≤ N ≤ 36.
   - The obstruction is one very long leg among short ones, and it does not go away with more legs (§4). The README's "Proved implication" from TB therefore loses its hypothesis.
2. **Theorem S2 (Proved; not yet refereed; one step is a finite case check by program).** At m = 1, k = 3, all legs ≥ 2: if some leg has length 2, then **N ≤ 17**. This is sharp, because (2,7,8), (2,6,9), … at N = 17 have blocks.
3. **Theorem F (Proved; not yet refereed; all by hand).** The multiset (2^{2m}, b) with b even has no top block at offset m when **b ≥ 4m+4 (for m ≥ 2)**, or **b ≥ 10 (for m = 1, sharp)**. This gives the "hole chain" picture in §2.
4. **Observation (m = 1, k = 3, exhaustive for N ≤ 40, all 1,461 multisets, 0 mismatches).** With s the shortest leg and legs s ≤ a ≤ b, a block exists if and only if all three hold:
   - N ≤ 7s+3;
   - not (a = s and N ≥ 7s);
   - (s,a,b) ≠ (s, s+2, 5s−1).

   The bound N ≤ 7s+3 comes from the **7-rule** (Observation, every one of the 22,239 blocks with N ≤ 24): in every block, every leg has x1 ≥ N−2, consecutive lengths along a leg differ by at most 7, and the last length is ≤ 8. These give N−10 ≤ 7(s−1).
5. **The general m picture is only partly explained.** At m = 2 and m = 3, Theorem F explains 8 of 368 failures (m = 2, N ≤ 34) and 2 of 29 failures (m = 3, N ≤ 30). The rest are unexplained (§5). The pattern in the data is a run rule (Observation): at k = 2m+1, a run of consecutive lengths that uses only j legs has length ≤ 3j.

### 1. Theorem S2 and its proof

**Lemma NL (near ladder; m = 1, k = 3, legs ≥ 2; Proved).**
- In the coin proof, N(N+1)/2 − Σ g·r − m(N−k) = Δ := Σ_t (G_t − W_t), and every term is ≥ 0. At m = 1, k = 3 this gives Δ = EO/2 ∈ {0, 1}.
- If Δ = 0 the block is a ladder.
- If Δ = 1, the coin word equals the ladder 4^H 3^E 1^O 0^{H+E} except at one adjacent pair, where one coin moves up one rank. The only admissible moves are:
  - **α**: (4,3) → (3,4) at ranks H, H+1, so the lowest even tip sits below the top valley;
  - **β**: (1,0) → (0,1) at ranks H+3, H+4, so the top odd tip sits above the lowest high.
- Every other move is ruled out for one of three reasons:
  - a label would carry 5 coins;
  - there would be H+1 four-coin labels, but these are interior valleys and there are at most Σ(⌈ℓ/2⌉−1) = H of them;
  - the count of odd-coin labels would change, but it must equal the 3 tips.
- No label carries 2 coins, so every leg is a zigzag with x1 > x2. Even legs end going down and odd legs end going up.
- Check: all 9,600 blocks with N ≤ 22 have this form (3,296 ladder, 3,015 α, 3,289 β; `nearladder.py`).

**Lemma X (any block with m = 1, k = 3; Proved).** The first labels are N+1, N, and one of N−1 or N−2.
- Lengths N+1 and N are first edges, because labels lie in 2..N+1, so the largest difference is N−1.
- If N−1 is not a first edge, it is the edge {2, N+1}, so 2 = x2 of the leg starting at N+1.
- Length N−2 is then {2, N}, {3, N+1} or a first edge. {3, N+1} is impossible because N+1 already has its two neighbours, 0 and 2. {2, N} is impossible because N is the first label of a different leg.
- So N−2 is the third first label.

**Lemma B (bottom corner; Proved by finite check).** Let S = (p, q) be the leg of length 2, with q its even tip, and λ = p − q.
- Suppose λ ≥ 9. Since p ≥ N−2 is huge, every length 2..T is the length of a non-first edge of A or B.
- Lengths decrease outward, so A's edges of length ≤ T form a final stretch ending at A's tip, and the same holds for B. Reading the lengths 2, 3, 4, … upward, each new length either starts the stretch at a free tip or extends one stretch by one edge away from its tip. Near the boundary the roles of the labels are fixed by Lemma NL.
- `corner.py` enumerates all 9 placements (variant × position of S's tip). The longest run A and B can make is:

| case (E,O), variant | ranks H−1… | longest run | q at rank | λ ≥ | so N ≤ |
|---|---|---|---|---|---|
| (3,0) ladder | VVSEEH | 2..6 | H+1 | H+2 | 16 |
| (3,0) ladder | VVESEH | 2..4 | H+2 | H+1 | 14 |
| (3,0) ladder | VVEESH | 2..2 | H+3 | H | 12 |
| (2,1) α | VSVEOH | 2..7 | H | H+2 | **17** |
| (2,1) α | VEVSOH | 2..3 | H+2 | H | 13 |
| (2,1) β | VVSEHO | none | H+1 | H+1 | 7 |
| (2,1) β | VVESHO | 2..3 | H+2 | H | 13 |
| (1,2) α | VSVOOH | 2..6 | H | H+1 | 16 |
| (1,2) β | VVSOHO | 2..4 | H+1 | H | 14 |

Here V = valley, E = even tip, O = odd tip, H = high, and S = S's tip.

- The lower bound on λ is p − q ≥ (N−2) − (1 + rank q), with N = 2H+E+3.
- The model is a relaxation: ranks outside 1..N, first labels inside the window, and p are all left unreserved. So its "longest run" is an upper bound.
- For N ≥ 18 (so H ≥ 6), every case contradicts. ∎

Two cases by hand (the program does the other seven):
- **(3,0).** Number the top valleys v1 > v2 > … and the lowest highs h1 < h2 < … . Then a cell has length h_j − v_i = 2+i+j and a tip edge has length h_j − t_s = 3+j−s.
  - Lengths 2 and 3 are not cells, so they are the tip edges of A and B.
  - Length 4 must be the cell v1h1, in a leg X. Then h1 is X's last peak.
  - Length 5 must be v1h2, because h1 has no second valley neighbour. So h2 is in X.
  - Y's last peak is then h_j with j ≥ 3, and its tip edge 3+j−s ≤ 3 forces j = s = 3.
  - Length 6 must be v2h2, so v2 is in X.
  - Length 7 has no possible edge: v1 and h2 are full, h3 is Y's, and v2 is X's.
- **(1,2) β.**
  - Length 2 must be v1–t(H+2), in leg X.
  - Length 3 forces X's last peak to be the high at H+3.
  - Length 4 forces X's previous valley to be v2.
  - Length 5 has no edge.

**Proof of S2.** Lemma X gives p ≥ N−2. Lemma NL fixes the rank of q. Lemma B gives λ ≤ (longest run) + 1. The table then gives N ≤ 17. ∎

The exceptions below 18 are (2,2,10..13) and (2,4,9) (Observation). Theorem F explains (2,2,10) and (2,2,12).

### 2. Theorem F (one long leg, the hole chain)

**Setting.** All legs are even, so the coin bound holds with equality and the block is an exact ladder. A owns all H = b/2−1 valleys, in order outward. Measure each edge by its depth: the sum of the rank-from-bottom of its lower end and the rank-from-top of its upper end, which equals N+1 minus its length. Depths must be exactly 1−m … N−m.

**What each piece contributes.**
- Write A's highs as columns C_i = i + g_i, where g_i is the number of short-leg columns above C_i.
- A's cells have depths 2i+g_i and 2i+1+g_{i+1}. This is a run with **one hole, at depth p+i, for each short-leg column p lying between A's columns i and i+1**.
- A short leg at column p fills depth p−m with its first edge.
- Every tip edge has depth ≥ H+2.

**Step 1: the top forces m columns.** The top m+1+g_1 depths can only be first edges. So the m columns right after A's first label are short legs. They punch m shallow holes, at depths g_1+3 … g_1+m+2.

**Step 2: plugging those holes uses up the short legs.** If H ≥ 2m+1, tip edges are too deep to plug the shallow holes. So m more short legs sit at columns m+3 … 2m+2, and this forces g_1 = 0 and uses all 2m short legs.

**Step 3: the last holes cannot be plugged.** The second group sits in gap 2 and punches holes at depths m+5 … 2m+4. Only tip edges remain, and their depth is ≥ H+3. So H ≤ m+2. This contradicts H ≥ 2m+1 for m ≥ 2, and leaves only H = 3 for m = 1. ∎

**Observation (`tbl`).** The true largest b with a block is 2⌊(m+1)/2⌋ + 6, i.e. b = 8, 8, 10, 10, 12, 12 for m = 1…6. At m = 7, b = 14 has a block and b = 16, 18 timed out at 300 s.

### 3. Tables at k = 2m+1 (all multisets with legs ≥ 2; at k = 2m+1 the coin bound allows every multiset)

| m | k | N | multisets | no block | explained by a proof |
|---|---|---|---|---|---|
| 1 | 3 | ≤ 40 | 1,461 | 643 | every one with a 2-leg at N ≥ 18, plus (2,2,10), (2,2,12) |
| 2 | 5 | ≤ 34 | 2,225 | 368 | (2^4, even b ≥ 12): 8 |
| 3 | 7 | ≤ 30 | 728 | 29 | (2^6,16), (2^6,18) |

Notes on the table:
- At m = 1, the criterion in §0 item 4 is exact over the whole range. Failures with s ≥ 3 are Observation only.
- At m = 2, multisets containing (2,2,2) have blocks only for N ≤ 23; all with 24 ≤ N ≤ 34 fail. The largest N with a block is:

  | three shortest legs | largest N with a block |
  |---|---|
  | (2,2,3) | 27 |
  | (2,2,4) | 29 |
  | (2,2,5) | 31 |
  | (2,3,3) | 31 |

  Within N ≤ 34, every larger N fails for these. (3,3,3,3,b) fails at N = 29 and 30.
- At m = 3, the failures are (2^6, 12..18), (2^5,3,14), and (2^5,a,b) at N = 28 and 30 (and all eight at N = 29), plus (2^4,3,3,16).
- Every listed failure is unexplained by a proof except those in the last column. Logs are `m*k*.out`.
- **Run rule (Observation, `runs.py`):** at k = 2m+1, a run of consecutive lengths using only j legs has length ≤ 3, 6, 9 for j = 1, 2, 3 (m = 2, up to N = 26). At m = 1 the bound for j = 2 is 6, which is the 7-rule. At k = 2m+2 there is no such bound: 2-leg runs of 13 occur at m = 1.

### 4. What this means for TB (k = 2m+2 and beyond)

Results of the long-leg searches (`tbl`, exhaustive):
- m = 1, (2,2,2,b): fails for b = 30, 38, 39, 42, 43, 48–51, and every b from 54 to 100.
- m = 1, (2,2,3,b): fails sporadically from 68, and for all b from 93 to 100.
- m = 1, (2,2,4,b): fails sporadically from 78.
- m = 1, (2,3,3,95): fails.
- m = 1, (3,3,3,b), (2,4,4,b), (4,4,4,b), (2,2,b,b): no failures in the range searched (b ≤ 100; b ≤ 20 for (2,2,b,b)).
- m = 2, (2^5, b): fails for every b from 26 to 60.
- More legs do not cure it:
  - m = 1, k = 5, (2^4, b): fails at b = 129, 144, 145 (searched b ≤ 150).
  - m = 2, k = 7, (2^6, b): fails for every b from 66 to 80.

**Mechanism (picture only, not proved).** The long leg spirals inward and each short leg punches holes, as in §2. Holes roughly double in depth along the chain, so k−1 short legs can plug them only up to a depth that grows geometrically in k.

**Conjecture:** for every m and k, (2^{k−1}, b) fails for all large b. If so, no form of TB that only counts legs can hold, and a corrected TB must bound the longest leg in terms of the others.

**Consequence for the README's "Proved implication".** Its route is blocked. For example, take the spider with six legs of length 2 and one of length 26. Dealing a leg of length 2 alone leaves (2^5, 26) at offset 2, which fails. Whether that spider has a valid deal by some other route was not checked.

Contrast: (2,2,2,30) becomes feasible once the decreasing-lengths condition is dropped (`relax.py --nodec`). The k = 2m+1 failures (2,2,10), (2,4,14) and (3,3,15) stay infeasible without it.

### 5. Dead ends and open problems

- **The top corner is not a local obstruction.** With S frozen after its first label, two legs can cover the top lengths as deep as the search went (`topcorner.py` reaches depth 22, its cap). So the 7-rule's step bound, and N ≤ 7s+3 for s ≥ 3, need a global argument. The bottom corner is local because tips have degree 1.
- **A purely local window lemma cannot work.** Two legs far apart along the anti-diagonal can cover any window locally. A proof would need "the legs stay close", which is observed in the blocks (`runshow.py`) but not proved.
- **Open:** a proof of the 7-rule or of the run rule; the exact threshold in Theorem F; an explanation of the m = 2, 3 failures beyond Theorem F; a proof of the TB-failure family.

### 6. Files

All in `/home/user/graceful/src/attack2/explore/shortleg/`:
- **Scans:** `scan.py`.
- **Bottom and top corner models:** `corner.py` (S2's Lemma B), `topcorner.py` (top-corner model, the dead end).
- **Checks:** `nearladder.py` (Lemma NL), `gaps.py` (7-rule), `runs.py` (run rule), `thresh.py` (largest N with a block, by shortest legs), `relax.py` (decreasing-lengths relaxation).
- **Viewers:** `show.py`, `words.py`, `runshow.py`.
- **Logs:** `m1k3.out` … `m1k18.out`, `m2k5*.out`, `m2k6.out`, `m3k7*.out`, `gaps_m1k3_N24.out`.

The `tbl` binary is deleted and there is no `__pycache__`.

Commit `2fb4129` (someone else's) had already committed early versions of `scan.py`, `relax.py`, three logs and the `tbl` binary from this folder. So `git status` shows the binary as deleted. The modified files in `top3b/` are not mine.


## Corrections after refereeing (coordinator, 7 Dec 2026)

Referees AJ (opus) and AK (sonnet) found no gap in Theorem F or Theorem S2 and both reproduced the counterexample (2,2,2,30).
* Theorem F: the proof as written here is too terse. The complete version is in referee_shortleg_AJ/REPORT.md, section (F): the monotonicity step (peaks decrease and valleys increase outward, from decreasing lengths), the definitions of column, g_i and hole, g_1 ≤ m, and the tip-edge bound H+3 (a tip edge's upper end has column ≥ 2). The theorem is sharp only at m = 1.
* Lemma B: replace "Suppose λ ≥ 9" by: min(λ−1, N−3) ≤ R(variant), R the table's longest run; lengths 2..min(λ−1, N−3) are neither the short leg's lengths nor first lengths, so they are non-first edges of the two long legs. For N ≥ 18, N−3 > 7 ≥ R, so λ ≤ R+1.
* Lemma NL: the "H+1 four-coin labels" reason is redundant.
* TB coverage at m = 1 (AJ): every multiset with k ≥ 4 legs, each ≥ 2, N ≤ 40: (2,2,2,30) is the only one without a block.
