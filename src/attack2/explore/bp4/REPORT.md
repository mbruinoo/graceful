# bp4 report: an explicit BP_J family for J ≡ 7 (mod 16)

## Result

**For every J ≡ 7 (mod 16) with J ≥ 55, BP_J has an explicit solution, so there is an A = 3 core with hooked top (argument written, not refereed).**

The solution is a fixed *frame* of three long pairs plus 32 linear *reversal blocks* of dominoes. Every block end point is linear in i, where J = 55 + 16i. Through Lemma 22.1 and Theorem 20.8 this gives S(J,3,M) a centre-0 growth placement for every such J and every M ≥ 2. That conclusion inherits the status of those two results.

This is the first residue-class result for BP_J. bp3 had only individual J ≤ 71.

To get it, I changed the pairing. DCC is replaced by "frame + dominoes", while B = B0 and Lemma B from bp3 are kept. Under DCC the shifts stay irregular; under the frame they fall into a few dozen arithmetic blocks.

How the argument splits:
* The frame lemma and the index reduction are short, written arguments.
* The covering by the 32 blocks is a computer-found table. A mechanical symbolic check (`prove.py`) shows the table is exact for all i ≥ 0 at once. That check is an identity check of linear functions, not a sampled test.

**Verification (Observation).**
* Cores were built with bp3's `bp.check_bp` and `bp.to_core`. My own tree checker `treechk.py` (written from Lemma 22.1 and the tree definition) checked M = 2..6 for every J = 55, 71, …, 311, that is K = 13..77 (`famtest_K1.out`, bad = []).
* bp3's `certs.verify_core` also accepts the cores at J = 55, 71, 87, 103 and 119 for M = 2..8. It runs `coord_core.ok`, `treecheck`, `mycheck` and `is_hook`.

**Other classes.** The other classes are open (see the end of this report).

## 1. Setting (from bp3)

bp3 Lemma A reduces BP_J to two conditions:
* **(I)** φ(x) = x + t(x) is a bijection [1,2J] → M = {0} ∪ [2,2J]. Here every t ∈ T∖{0,1} labels one pair (a minimum b and a leaf l), t = 0 labels P = {3,4,5}, and t = 1 labels one single cell Q.
* **(II)** The set B of minima admits the s + w matching.

bp3 Lemma B proves (II) for B0 = {1,3,6} ∪ odd[7, 2J−1], explicitly (`bq.w0`). bp3 item 3 shows that B0 forces (1,2) and P = {3,4,5}.

Take J = 2k+1 with k odd, so J ≡ 3 (mod 4). Then T = [−k, k], and T∖{0,1} has 2k−1 = J−2 elements. Write N = 2J = 4k+2.

## 2. Frame lemma (argument written, not refereed)

**Frame.** Put Q = 3k+4 (shift 1) and the three long pairs below. Every other pair is a *domino* (2u+1, 2u+2).

| pair | shift | image |
|---|---|---|
| (6, 8) | −6 | (0, 2) |
| (7, k+7) | k−5 | (k+2, 2k+2) |
| (k+6, 3k+5) | −(k−4) | (10, 2k+9) |

**Lemma F.** Let k be odd, k ≥ 11. Suppose the domino sources u ∈ U are given shifts so that the domino shifts are exactly
* the odd values of [−k, k] except 1 and −(k−4), and
* the even values of [−(k−1), k−1] except 0, −6 and k−5,

each used once, and so that the domino images tile M′ (below). Then the result is a BP_J solution with B = B0.

*Argument.*
1. **Cells.** The domino cells are {1,2} ∪ [9, k+5] ∪ [k+8, 3k+3] ∪ [3k+6, 4k+2]. These are runs of even length starting at odd cells, because k is odd. Together with P = {3,4,5}, Q = 3k+4 and the frame cells {6, 7, 8, k+6, k+7, 3k+5}, they partition [1, N]. The domino count is 1 + (k−3)/2 + (k−2) + (k−3)/2 = 2k−4, so there are 2k−1 pairs in all.
2. **Minima.** The domino minima are the odd cells. The frame minima are 6, 7 (odd) and k+6 (odd); the leaves 8, k+7 and 3k+5 are even; Q = 3k+4 is odd. So B is exactly B0, and (II) holds by Lemma B.
3. **Shifts.** The frame uses −6 and k−5 (even) and −(k−4) (odd); P uses 0 and Q uses 1. With the domino shifts above, every t ∈ T = [−k, k] is used exactly once.
4. **Images.** The images of P, Q and the frame are {3,4,5}, {3k+5}, {0,2}, {k+2, 2k+2} and {10, 2k+9}. Removing these from M leaves

   M′ = [6,9] ∪ [11, k+1] ∪ [k+3, 2k+1] ∪ [2k+3, 2k+8] ∪ [2k+10, 3k+4] ∪ [3k+6, 4k+2].

   If the domino images tile M′, then φ is a bijection onto M, which is (I).

By Lemma A, (I) and (II) give a BP_J solution. □

**Parity of a domino image.** A domino with shift t maps (2u+1, 2u+2) to (y, y+1), where y = 2u+1+t.
* If t is even, y is odd; call the domino *aligned*.
* If t is odd, y is even; call it *anti*.

## 3. Index reduction (argument written, not refereed)

Write k = 2K+1, so J = 4K+3, and index a domino by u = (b−1)/2.
* An anti image y = 2v gives shift t = 2(v−u) − 1.
* An aligned image y = 2v+1 gives shift t = 2(v−u).

Translating Lemma F into indices (this is a direct substitution) gives these sets:

| set | meaning | value |
|---|---|---|
| U | domino sources | {0} ∪ [4, K+2] ∪ [K+4, 3K+2] ∪ [3K+4, 4K+2] |
| V_o | anti targets | {3,4} ∪ [K+2, 2K+1] ∪ [2K+6, 3K+3] |
| D_o | anti displacements | [−K, K+1] ∖ {1, 2−K} |
| V_e | aligned targets | [5, K] ∪ {2K+2, 2K+3, 2K+4} ∪ [3K+4, 4K+2] |
| D_e | aligned displacements | [−K, K] ∖ {0, −3, K−2} |

The cover of M′ is split by parity:
* V_o covers [6,9], [k+3, 2k+1] and [2k+10, 3k+4] with even starts;
* V_e covers [11, k+1], [2k+3, 2k+8] and [3k+6, 4k+2] with odd starts.

**Index problem.** Split U = U_o ⊔ U_e and give bijections U_o → V_o and U_e → V_e whose displacement multisets are exactly D_o and D_e.

Any solution gives a BP_J solution through Lemma F (`idx.py`, `family.py: full`). Sizes match: |U| = 4K−2 = |V_o| + |V_e| = |D_o| + |D_e|.

## 4. The block family (table found by CP-SAT; exactness checked symbolically)

**Reversal block.** A block (part, s, v, n) sends u = s+j ↦ v+n−1−j for j = 0..n−1.
* Its source is the interval [s, s+n−1].
* Its target is [v, v+n−1].
* Its displacements are {v−s−n+1, v−s−n+3, …, v−s+n−1} (step 2).

**Family.** For K = 13 + 4i (i ≥ 0), so J = 55 + 16i, use the 32 blocks below. Each row gives (part, s, v, n) at i = 0 and the slopes (a_s, a_v, a_n). At step i the block is (part, s + i·a_s, v + i·a_v, n + i·a_n).

Even part (aligned, 13 blocks):

| s | v | n | a_s | a_v | a_n |
|---|---|---|---|---|---|
| 4 | 11 | 3 | 0 | 2 | 2 |
| 12 | 6 | 2 | 2 | 0 | 2 |
| 15 | 5 | 1 | 4 | 0 | 0 |
| 19 | 10 | 1 | 6 | 2 | 0 |
| 20 | 8 | 1 | 6 | 2 | 0 |
| 22 | 9 | 1 | 6 | 2 | 0 |
| 25 | 28 | 1 | 8 | 8 | 0 |
| 29 | 29 | 2 | 8 | 8 | 0 |
| 35 | 48 | 1 | 10 | 14 | 0 |
| 37 | 49 | 1 | 10 | 14 | 0 |
| 44 | 50 | 5 | 12 | 14 | 2 |
| 49 | 44 | 4 | 14 | 12 | 2 |
| 54 | 43 | 1 | 16 | 12 | 0 |

Odd part (anti, 19 blocks):

| s | v | n | a_s | a_v | a_n |
|---|---|---|---|---|---|
| 0 | 3 | 1 | 0 | 0 | 0 |
| 7 | 18 | 3 | 2 | 6 | 0 |
| 10 | 21 | 2 | 2 | 6 | 0 |
| 14 | 4 | 1 | 4 | 0 | 0 |
| 17 | 24 | 2 | 4 | 6 | 2 |
| 21 | 17 | 1 | 6 | 6 | 0 |
| 23 | 15 | 2 | 6 | 4 | 2 |
| 26 | 40 | 1 | 8 | 12 | 0 |
| 27 | 27 | 1 | 8 | 8 | 0 |
| 28 | 32 | 1 | 8 | 8 | 0 |
| 31 | 26 | 1 | 8 | 8 | 0 |
| 32 | 38 | 2 | 8 | 10 | 2 |
| 34 | 36 | 1 | 10 | 10 | 0 |
| 36 | 23 | 1 | 10 | 6 | 0 |
| 38 | 35 | 1 | 10 | 10 | 0 |
| 39 | 37 | 1 | 10 | 10 | 0 |
| 40 | 33 | 2 | 10 | 8 | 2 |
| 43 | 42 | 1 | 12 | 12 | 0 |
| 53 | 41 | 1 | 16 | 12 | 0 |

The file is `fam_K1mod4.json`. In cells, an even-part image is y = 2v+1 (shift 2(v−u)) and an odd-part image is y = 2v (shift 2(v−u)−1).

As a picture, each block is a set of nested brackets: n consecutive dominoes reflected onto n consecutive targets. The family grows by lengthening 8 of the blocks (corrected after referee PP) by 2 per step and sliding the rest.

**Lemma C (mechanical certificate).** For every i ≥ 0, the blocks solve the index problem at K = 13 + 4i.

*Check.* All end points are linear in i, so every source, target and displacement piece has linear end points and length ≥ 1 for i ≥ 0. Each of U, V_o, V_e, D_o and D_e is a union of intervals with linear end points; D_o and D_e are split by parity into step-2 progressions around their holes.

`prove.py` *walks* each set. Start at the first interval's start. Find the unique unused piece whose start is *identical as a linear function*, jump past it, and continue at the next interval at each interval end. Finish by confirming that every piece was used once.

Identity of linear functions makes each step valid for all i at once. So a successful walk shows that the pieces partition the set for every i ≥ 0. The output is `[True, True, True, True, True]`.

Lemma C needs a referee to re-run or re-check `prove.py`; nothing else in it is computer-dependent. Below K = 13 some block lengths become ≤ 0, so the family starts at J = 55.

**Theorem (two referees, PP and QQ, no gap; README Theorem 22.26).** For J ≡ 7 (mod 16), J ≥ 55, the frame (Lemma F) plus the family of Lemma C is a BP_J solution with B = B0. Hence there is an A = 3 core with hooked top, and (via Lemma 22.1 and Theorem 20.8) S(J,3,M) has a centre-0 growth placement for all M ≥ 2.

## 5. Facts found on the way

* **Parity lemma (argument written, not refereed).** With B = B0, the pair (6, l6) has an even shift. Count image parities:
  * dominoes with an even shift keep the parity pattern, and those with an odd shift flip it;
  * P contributes one excess odd target and Q one excess even target;
  * the parity balance of M then leaves no room for an odd shift on the only pair with an even minimum.

  This is why the frame keeps (6, 8) with shift −6.
* **Flow lemma (argument sketch).** Across any boundary c + ½ the net number of cells moved right is 0. A run of odd-shift dominoes offset by ±1 carries flow ±1, so it must be balanced by long pairs. This kills every "domino-only + mirror blocks" picture (see the dead ends) and is why the frame needs long pairs.
* **Few long pairs (Observation, CP-SAT, fewlong.py).**
  * At J = 31, a solution with B = B0 and exactly one long pair besides (6, ·) is INFEASIBLE.
  * With two it is feasible, which led to the frame.
  * At J = 30 the solver also found a two-long-pair frame: (6,8,−6), (7,20,12), (19,58,−9), Q = 57. It was not generalised. J = 34 and 38 were unknown at 120 s.
* **The frame is feasible for both k mod 4 (Observation).** frame.py solved J = 31, 35, 39, 43 and 47 with all non-frame pairs dominoes (OPTIMAL; `frame_*.json`). So the frame itself is not the obstacle for the other classes.

## 6. Dead ends (all kept)

INF means infeasible by CP-SAT for that restricted model only.

| attempt | outcome |
|---|---|
| Regularity objectives on free B0 solutions (free.py, runreg.py: same gap and same shift step across neighbouring pairs) | only short runs, at J = 27–47 |
| Chain-prefix template (tmpl1.py: (7+2i, 10+2i) with shift k−4i, plus a carry) | feasible, but the rest is irregular |
| Two in-shuffle blocks (blocks.py, bwin.py, bsoft.py, sweep.py) | exact placement INF; window and soft searches leave about 8 or more exceptions at J = 31–43 |
| Four mirror blocks, one per residue mod 4 (mirrors.py, msweep.py) | excluded by the flow lemma |
| "All odd shifts outside one even self-block" (oddsub.py, oddsub2.py) | INF at k = 7..15 by the parity count; still INF at k = 11 with one slot removed |
| One long pair besides (6, ·) (fewlong.py) | INF at J = 31 |
| Frame + two odd mirror blocks (tmpl2.py) | INF with window 0; with window 1–2 feasible but messy |
| Fewest blocks for a fixed K (cover.py, cover2.py) | 10 at k = 7, 11 at k = 11 (optimal), 14 at k = 19, ≤ 18 at k = 23. The minimum seems to grow, so no single-K picture generalises. The linear-family search (stretch.py) was the method that worked. |

## 7. Open

* **J ≡ 11, 15 and 3 (mod 16), i.e. K ≡ 2, 3, 0 (mod 4).** The same stretch search (`stretch.py K0 4 3 30 1200` with K0 = 14, 15, 16) did not settle these classes:
  * K0 = 14 (J ≡ 11 mod 16): 124,624 candidate families, solver result UNKNOWN after 1200 s (`stretch14.out`).
  * K0 = 15 (J ≡ 15 mod 16): 177,584 candidate families; the run was stopped by the session time limit before the solver finished (`stretch15.out`).
  * K0 = 16 (J ≡ 3 mod 16): not reached.

  The frame is feasible at J = 35, 39 and 43 (§5), so the next step is longer runs, a larger D (for example 8), or a different K0.
* **J ≡ 2 (mod 4).** This has a different T and needs its own frame. It is not done.
* **A human-readable reason why 32 blocks work.** Not found. Lemma C is a certificate, not a picture.

## Files (all in /home/user/graceful/src/attack2/explore/bp4/)

**Main pipeline**

| file | what it does |
|---|---|
| `idx.py` | index sets and a CP-SAT solver for one K |
| `stretch.py` | searches linear block families over K0, K0 + D, …; usage `python3 stretch.py 13 4 3 30 600` |
| `fam_K1mod4.json`, `stretch_13_4_3.json` | the family |
| `prove.py` | the symbolic certificate; usage `python3 prove.py fam_K1mod4.json` |
| `family.py` | expands the family, builds the frame and the core, and verifies; usage `python3 family.py fam_K1mod4.json 16 6`; output in `famtest_K1.out` |
| `xcheck.py` | runs bp3's `certs.verify_core` on family cores |
| `mkcore.py` | turns pairs into a BP_J solution and a core, then verifies |
| `treechk.py` | independent tree checker (labels, lengths, legs, leaves, growth order) |
| `frame.py`, `frame_*.json` | frame solutions for J = 31..47 |

**Exploration and dead ends**
* free.py, runreg.py, view.py, tmpl1.py, tmpl2.py, blocks.py, bwin.py, bsoft.py, sweep.py, mirrors.py, msweep.py, oddsub.py, oddsub2.py, fewlong.py, framereg.py, cover.py, cover2.py
* their `.json` and `.out` outputs
