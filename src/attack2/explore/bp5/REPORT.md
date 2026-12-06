<!-- Helper hand-back, saved verbatim by the coordinator. -->

bp5 report: explicit BP_J for every J ≡ 2, 3 (mod 4) from J = 19 and J = 14 on

## Result

**For every J ≡ 3 (mod 4) with J ≥ 19 and every J ≡ 2 (mod 4) with J ≥ 14, BP_J has an explicit solution with B = B0. So there is an A = 3 core with hooked top, and S(J,3,M) has a centre-0 growth placement for every M ≥ 2 (argument written, not refereed).**

This extends README Theorem 22.26 from one class mod 16 (J ≡ 7, J ≥ 55) to all of J ≡ 2, 3 (mod 4), except J = 10 and 15. Those two already have solver solutions (README Observation), and J = 7, 11 have no solution (Fails, bp3).

The solutions come in two parts:
* **Four linear families** of reversal blocks, each with period D = 2 in K (that is, J mod 8). Each comes with a symbolic certificate for all i ≥ 0.
* **Eleven single solutions** for J = 14…35, each checked by computer.

| J | frame | how | file |
|---|---|---|---|
| J ≡ 7 (mod 8), J ≥ 39 | bp4 Lemma F | family A, K = 9 + 2i, 25 blocks | famA_J3_Kodd.json |
| J ≡ 3 (mod 8), J ≥ 43 | bp4 Lemma F | family B, K = 10 + 2i, 25 blocks | famB_J3_Keven.json |
| J ≡ 6 (mod 8), J ≥ 38 | frame E (new, §2) | family C, K = 9 + 2i, 19 blocks | famC_J2_Kodd.json |
| J ≡ 2 (mod 8), J ≥ 42 | frame E | family D, K = 10 + 2i, 19 blocks | famD_J2_Keven.json |
| J = 19, 23, 27, 31, 35 | bp4 Lemma F | one solution each | single_K4..8.json |
| J = 14, 18, 22, 26, 30, 34 | frame E | one solution each | single_J2_K3..8.json |

Here J = 4K+3 for the Lemma F rows ("kind J3") and J = 4K+2 for the frame E rows ("kind J2").

**How it was found.** Two things made it work.
1. **Period 2 in K, not 4.** bp4's 32-block table already works with every slope halved (K = 13 + 2i). So bp4's own table also solves J ≡ 15 (mod 16), J ≥ 63 (fam_Kodd.json, certified below). bp4 never tried this because its search fixed D = 4.
2. **Searching next to a known family.** near.py builds the candidate blocks from a known family moved by half a step: positions are rounded and moved by ±R, and slopes by ±1. The solver then has only 10⁴ candidates instead of 10⁵, and returns in seconds. Unrestricted stretch searches on the even-K class did not finish in 10–15 min (dead ends below).

**Chain of results used.** Theorem 20.8 gives the top: Family 3 for J ≡ 3 and Family 4 for J ≡ 2 (mod 4). bp3 gives Lemma A (reduction to (I) + (II)) and Lemma B (B0 zigzag, for J = 2k+1 and for J = 2k). Then come the frame lemma (bp4 Lemma F, or Lemma F2 below), the index reduction, and Lemma C5 (the block tables). Lemma 22.22 and Lemma 22.1 then give the tree. Everything new here is in Lemma F2 and Lemma C5.

## 1. What changed from bp4

The index problem for J = 4K+3 is bp4 §3, unchanged; it is now in kinds.py as kind "J3". All four new families use **D = 2**: a block at step i is (part, s + i·a_s, v + i·a_v, n + i·a_n) at K = K0 + 2i.

D = 2 suffices for the certificate. All set end points have K-slope 1..4, so their slope in i is even, and their parities do not depend on i. Block slopes may be odd. prove.py still requires identities of linear functions, so a piece with an odd-slope start is used only where that is consistent.

## 2. Lemma F2: a frame for J ≡ 2 (mod 4) (argument written, not refereed)

Let J = 2k with k = 2K+1 odd, k ≥ 7 (K ≥ 3).
* **Top.** Theorem 20.8 Family 4 has H = {k−1} ∪ [k+1, 2k−2] ∪ [2k, 3k]. So T = H − J = {−(k+1)} ∪ [−(k−1), −2] ∪ [0, k], and T∖{0,1} has 2k−2 = J−2 elements.
* **Lemma B (bp3).** It holds for J = 2k with B0 = {1,3,6} ∪ odd[7, 2J−1].

**Frame E.** Q = 4k−5 (shift 1), P = {3,4,5} (shift 0), and these three long pairs:

| pair | shift | image |
|---|---|---|
| (6, 8) | −6 | (0, 2) |
| (7, k+5) | k−3 | (k+4, 2k+2) |
| (k+4, 4k−4) | −(k−2) | (6, 3k−2) |

Every other pair is a domino (2u+1, 2u+2).

*Argument.*
1. **Cells.** The domino cells are {1,2} ∪ [9, k+3] ∪ [k+6, 4k−6] ∪ [4k−3, 4k].
   * These runs have even lengths 2, k−5, 3k−11 and 4, and they start at odd cells.
   * With P, Q and the six frame cells they partition [1, 4k].
   * There are 1 + (k−5)/2 + (3k−11)/2 + 2 = 2k−5 dominoes, so 2k−2 pairs in all.
2. **Minima.** The domino minima are odd. The frame minima are 6, 7 and k+4 (odd); the leaves 8, k+5 and 4k−4 are even; Q is odd. So B = B0, and (II) holds by Lemma B.
3. **Shifts.** −6, k−3 and −(k−2) lie in T∖{0,1} and are distinct for k ≥ 7. The dominoes take the remaining 2k−5 shifts.
4. **Images.** P, Q and the frame cover {0, 2, 3, 4, 5, 6, k+4, 2k+2, 3k−2, 4k−4}. What is left of M = {0} ∪ [2, 4k] is

   M′ = [7, k+3] ∪ [k+5, 2k+1] ∪ [2k+3, 3k−3] ∪ [3k−1, 4k−5] ∪ [4k−3, 4k].

   Its runs have even lengths k−3, k−3, k−5, k−3 and 4. A run of even length has exactly one tiling by dominoes, so the target dominoes are forced. If the domino images are exactly these target dominoes, φ is a bijection onto M, which is (I).

By bp3 Lemma A, (I) and (II) give BP_J. □

**Index form (kind J2).** As in bp4 §3, write u = (b−1)/2. An anti image y = 2v has t = 2(v−u) − 1; an aligned image y = 2v+1 has t = 2(v−u).

| set | meaning | value |
|---|---|---|
| U | domino sources | {0} ∪ [4, K+1] ∪ [K+3, 4K−2] ∪ {4K, 4K+1} |
| V_o | anti targets | [K+3, 2K+1] ∪ [3K+1, 4K−1] |
| D_o | anti displacements | [2−K, K+1] ∖ {0, 1} |
| V_e | aligned targets | [3, K+1] ∪ [2K+2, 3K−1] ∪ {4K, 4K+1} |
| D_e | aligned displacements | [−K−1, K] ∖ {0, −3, K−1} |

The sizes check: |U| = 4K−3 = (2K−2) + (2K−1).

lemmaF.py recomputes these five sets from the cells of the frame (brute force) for K = 3..300, for both kinds. It also checks B = B0 and that M′ has even runs. Output: "J3 K = 5..300 frame lemma data == kinds.py", "J2 K = 3..300 … == kinds.py".

Found by: fewlong.py 30 2 gave (6,8,−6), (7,20,12), (19,56,−13), Q = 55 at J = 30. Reading that as linear in k and testing it at J = 22…38 (frame5.py) gave OPTIMAL at every J. The frame has a solution for every K = 3..9 (small2.py) and none at K = 2 (J = 10, INFEASIBLE).

## 3. Lemma C5: the four block tables (found by CP-SAT; exactness checked symbolically)

A block (part, s, v, n) maps u = s+j ↦ v+n−1−j, as in bp4 §4. Rows give the values at i = 0 and the slopes per step i. In cells:
* even part: y = 2v+1, shift 2(v−u);
* odd part: y = 2v, shift 2(v−u)−1.

Each row below is s, v, n; a_s, a_v, a_n. The full markdown tables are printed by `python3 tables.py <file>`.

**Family A** (J3, K = 9+2i, J = 39+8i).
* Even part, 11 blocks: 5,9,1;0,1,1 · 11,5,1;1,0,1 · 14,6,2;3,1,0 · 16,8,1;3,1,0 · 20,22,1;4,4,0 · 22,31,1;4,6,0 · 23,20,2;4,4,0 · 26,33,2;5,7,0 · 33,37,2;6,7,1 · 35,35,2;7,7,0 · 37,32,1;7,6,1.
* Odd part, 14 blocks: 0,3,1;0,0,0 · 4,4,1;0,0,0 · 6,13,1;1,3,0 · 7,16,2;1,3,0 · 9,14,2;1,3,0 · 13,18,1;2,3,1 · 17,26,1;3,5,0 · 18,11,2;3,2,1 · 21,19,1;4,4,0 · 25,27,1;4,5,1 · 28,24,2;5,4,1 · 31,30,1;6,6,0 · 32,28,1;6,6,0 · 38,29,1;8,6,0.

**Family B** (J3, K = 10+2i, J = 43+8i).
* Even part, 11 blocks: 5,9,2;0,1,1 · 12,6,1;1,0,1 · 14,5,1;2,0,0 · 16,7,2;3,1,0 · 22,24,1;4,4,0 · 24,34,1;4,6,0 · 25,22,2;4,4,0 · 29,37,2;5,7,0 · 36,41,2;6,7,1 · 39,39,2;7,7,0 · 41,35,2;7,6,1.
* Odd part, 14 blocks: 0,3,1;0,0,0 · 4,4,1;0,0,0 · 7,15,2;1,3,0 · 9,18,2;1,3,0 · 11,17,1;1,3,0 · 15,20,1;2,3,1 · 18,29,1;3,5,0 · 19,13,2;3,2,1 · 21,12,1;4,2,0 · 23,21,1;4,4,0 · 27,30,2;4,5,1 · 31,26,2;5,4,1 · 34,32,2;6,6,0 · 38,28,1;7,5,0.

**Family C** (J2, K = 9+2i, J = 38+8i).
* Even part, 12 blocks: 0,9,1;0,2,0 · 4,10,1;0,2,0 · 5,8,1;0,1,1 · 8,6,1;1,1,0 · 9,3,2;1,0,1 · 14,5,1;3,1,0 · 15,21,2;3,5,0 · 17,7,1;3,1,0 · 22,25,2;4,5,1 · 24,20,1;5,4,1 · 30,23,2;7,5,0 · 36,36,2;8,8,0.
* Odd part, 7 blocks: 6,14,2;1,3,0 · 12,16,2;2,3,1 · 18,12,2;3,2,1 · 20,18,2;4,4,0 · 25,34,2;6,8,0 · 27,31,3;6,7,1 · 32,28,3;7,6,1.

**Family D** (J2, K = 10+2i, J = 42+8i).
* Even part, 10 blocks: 0,10,1;0,2,0 · 4,11,1;0,2,0 · 5,8,2;0,1,1 · 9,5,3;1,0,1 · 13,3,2;2,0,0 · 15,22,2;2,4,0 · 24,28,2;4,5,1 · 30,24,2;5,4,1 · 35,26,2;7,5,0 · 40,40,2;8,8,0.
* Odd part, 9 blocks: 7,17,2;1,3,0 · 17,19,1;2,3,1 · 18,15,2;3,3,0 · 20,13,2;3,2,1 · 22,20,2;4,4,0 · 26,35,2;5,7,0 · 28,33,2;5,7,0 · 32,37,3;6,7,1 · 37,31,2;7,6,1.

**Picture.** In each family, four blocks per part grow by one domino per step and the others slide. The growing blocks are nested brackets that lengthen at both ends of the line. Families A and B are almost the same table: they have the same slopes in 19 of 25 rows, with starts shifted by about the slope.

### The two certificates

**Lemma C5.** For every i ≥ 0, each of families A–D solves its index problem.

There are two certificates, written independently:
* **prove.py** (bp4's walk, with sets read from kinds.py and the kind read from the json). Each set is walked piece by piece through identities of linear functions in i. Output [True]*5 for A, B, C, D, for bp4's table, for fam_Kodd.json and for fam_Keven.json.
* **cert5.py** (new, and does not import prove.py, idx.py or kinds.py). It writes the sets out again from the formulas.
  * Let I0 be the largest real crossing point of two non-identical linear end-point functions.
  * For integer i > I0 the order pattern of the end points is fixed, and their parities have period 2 in i.
  * Whether the pieces tile a set is decided by that order pattern and parity pattern.
  * So an exact check at every i ≤ max(I0 + 2, 5) proves the claim for all i ≥ 0.

  Results:

  | family | I0 | checked | bad |
  |---|---|---|---|
  | A | 7 | i ≤ 9 | none |
  | B | 6 | i ≤ 8 | none |
  | C | 4 | i ≤ 6 | none |
  | D | 5 | i ≤ 7 | none |

  It also accepts bp4's own table. On a negative control (one block end moved by 1) both certificates fail.

## 4. Verification of the trees (Observation)

check5.py is adapted from referee PP's core_pp.py and imports no bp3, bp4 or bp5 solver code. Family 4 was added, transcribed from README Theorem 20.8, together with frame E and Lemma B for even J. For each J it builds:
* the top, and checks the Theorem 20.7 hypotheses;
* the bottom from frame and blocks, and checks the BP_J sums literally;
* the core of Lemma 22.22, and checks the Lemma 22.1 hypotheses;
* the labelling, checked against the tree definition: spider shape, labels 0..m, lengths 1..m, centre 0, growth order.

check5_all.log has 199 lines, all True:

| family | J checked, M = 2..6 | also, M = 2 |
|---|---|---|
| A | 30 values, J = 39..271 | J = 2007, 4007 |
| B | 30 values, J = 43..275 | J = 2003, 4003 |
| C | 30 values, J = 38..270 | J = 2006, 4006 |
| D | 30 values, J = 42..274 | J = 2002, 4002 |
| fam_Kodd | 30 values, J = 55..287 | |
| fam_Keven | 30 values, J = 59..291 | |
| singles | all 11, M = 2..6 | |

A second route uses bp3's check_bp/to_core and bp4's treechk.py through family.py (famtest_*.out). It checked i = 0..12, M = 2..6, for all six families: bad = [].

## 5. How to re-run (from bp5/)

```sh
python3 lemmaF.py 300                                   # frame lemmas vs index sets (seconds)
for f in famA_J3_Kodd famB_J3_Keven famC_J2_Kodd famD_J2_Keven; do
  python3 prove.py $f.json; python3 cert5.py $f.json; done   # certificates (seconds)
python3 check5.py famC_J2_Kodd.json 38,46,54 6          # independent tree check
python3 family.py famD_J2_Keven.json 12 6               # bp3/bp4 checker route
# searches (CP-SAT, 4 workers):
BP5KIND=J2 python3 stretch5.py 9 2 3 30 500             # family C seed, ~3 min
BP5KIND=J2 python3 stretch5.py 10 2 3 30 500            # family D seed, ~4 min
BP5KIND=J2 python3 near.py famE2odd_raw.json 9 4 3 240 0 1   # fewest blocks near the seed -> C
python3 near.py fam_Kodd.json 14 3 4 400                # even-K J3 family from the odd one (fam_Keven)
python3 small.py 4,5,6,7,8 60; BP5KIND=J2 python3 small2.py 3,4,5,6,7,8 60   # single solutions
```

`near.py fam K0 steps R secs [extra] [obj]` takes the candidates from fam moved to K0: positions by ±R, slopes by ±1 when R > 2, and lengths by ±1. obj = 1 minimises the number of blocks. The tables were found in this order:
1. fam_Kodd (bp4's table with slopes halved).
2. near.py at K0 = 14 gave fam_Keven (44 blocks).
3. near.py moved down to K0 = 11/9 and 12/10.
4. near.py with obj = 1 gave A and B (25 blocks, OPTIMAL within their candidate sets).
5. C and D came from stretch5.py seeds (famE2*_raw.json, 25 and 29 blocks), then near.py with R = 3 and obj = 1 (19 blocks each).

## 6. Dead ends (kept)

INFEASIBLE and UNKNOWN refer only to the restricted model named in each row: reversal blocks, n ≤ 30, slopes per step in 0..4D.

| attempt | outcome |
|---|---|
| stretch5.py 14 4 2 30 600 (bp4 setting, J ≡ 11 mod 16, 2 steps, no objective) | 206,824 candidates, UNKNOWN at 600 s |
| stretch5.py 14 2 3 30 900 (D = 2, even K) | 160,030 candidates, UNKNOWN at 900 s (s14_2_3.out) |
| near.py fam_Kodd.json 14 3 2 (keep slopes, move ±2) | 1,691 candidates, INFEASIBLE |
| near.py at K0 = 5, 6, 7, 8 (J3, R = 4) | INFEASIBLE |
| stretch5.py J3, K0 = 7 and 8, D = 2, 3 steps (full candidate set) | INFEASIBLE |
| the same with 2 steps | K0 = 7 INFEASIBLE; K0 = 8 UNKNOWN at 120 s |
| stretch5.py J2, K0 = 7 and 8, D = 2, 3 steps | INFEASIBLE |
| Lemma F frame at K = 3 (J = 15) | index problem INFEASIBLE (small.py); BP_15 has a solver solution (README) |
| frame E at K = 2 (J = 10) | INFEASIBLE; BP_10 has a solver solution (README) |
| fewlong.py J = 22, 26 (two long pairs) | frames found, but they do not look linear in k (J = 22: (7,34,9), (33,42,2), Q = 41); only the J = 30 frame generalised |

So linear families with D = 2 start at K0 = 9 for both kinds. Below that, the single solutions are used.

## 7. Open

* **A single formula in K.** Families A and B, and C and D, look like one table read at K odd and K even. A table with floor(K/2) terms was not tried.
* **J = 10 and 15** have only solver solutions, and these do not use these frames.
* **No human-readable reason** why the blocks fit. Lemma C5 is a certificate, as in bp4.
* **Literature.** The trees S(J,3,M) are graceful classically (README §21). Whether a centre-0 growth placement for them is known has not been searched here.

## Files (all in src/attack2/explore/bp5/)

**Core**

| file | what it does |
|---|---|
| kinds.py | index sets for kinds J3 and J2 |
| idx.py | bp4 copy, sets from kinds.py (env BP5KIND) |
| stretch5.py | bp4's stretch with options; usage K0 D steps nmax secs [obj] [workers] |
| near.py | search near a known family |
| prove.py | bp4 copy, with kinds |
| cert5.py | second certificate |
| check5.py | independent tree builder |
| lemmaF.py | frame lemmas, brute force |
| family.py, mkcore.py, treechk.py | bp4 copies (kind-aware full) |
| small.py, small2.py | single-K solutions |
| frame5.py | frame template test |
| tables.py | prints the tables |

**Data**

| file | contents |
|---|---|
| famA_J3_Kodd.json, famB_J3_Keven.json, famC_J2_Kodd.json, famD_J2_Keven.json | the four families |
| fam_Kodd.json | bp4's table with slopes halved, K0 = 13 |
| fam_Keven.json | K0 = 14, 44 blocks |
| famE2odd_raw.json, famE2even_raw.json | stretch seeds for C and D |
| single_K4..8.json | single solutions, kind J3 |
| single_J2_K3..9.json | single solutions, kind J2 |
| fam_K1mod4.json | bp4 copy |
| few_*.json | fewlong.py output |

**Logs**

| file | contents |
|---|---|
| check5_all.log | tree checks |
| famtest_*.out | family.py runs |
| s14_2_3.out | the UNKNOWN run |

**Exploration:** free.py, fewlong.py and view.py (bp4 copies).
