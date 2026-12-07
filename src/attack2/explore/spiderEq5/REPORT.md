<!-- Helper hand-back, saved verbatim by the coordinator. -->

Result: legs of length 5, every K ≥ 1 (Proved here: complete written argument below, not yet refereed)

**Theorem.** For every K ≥ 1, the spider with K legs of length 5 has a valid deal.
- K = 1 and K = 2 are small deals.
- Every K ≥ 3 is covered by three explicit families: K = 3a+3, 3a+4 and 3a+5, for all a ≥ 0.

Under CLAUDE.md this becomes **Proved** only after two independent referees. Equal-leg spiders are Classical as graceful trees (Bahls–Lake–Wertheim). The statement here is the deal with the centre at 0. I did no literature search on it.

**What the families look like.** Each family has three fat groups A_u, B_u, C_u.
- Each group goes up, down, up, down, up, with numbers and labels affine in a and u (slopes ±1, ±2).
- A and B interleave on odd/even cells in two number windows. A with C, and B with C, interleave in two label windows.
- Three single "patch" legs T1, T2, T3 complete each family.

All three families come from the same infinite-width shape (one of only six three-group shapes; see "How it was found"). Only the width offsets and the patch legs change between residues.

**Uncovered for L = 5:** none.
**L = 6:** no rule. Details under "What failed".

## Formulas

Each leg is listed as its numbers (largest first), then the labels it visits. m = 5K.

**K = 3a+3, m = 15a+15** (A, B, C for u = 1..a)
| leg | numbers | labels |
|---|---|---|
| A_u | 10a+9+u, 10a+9−u, 9a+8−u, 6a+5+2u, 2u+1 | 10a+9+u, 2u, 9a+8+u, 3a+3−u, 3a+4+u |
| B_u | 11a+10+u, 6a+4+2u, 4a+3−u, 3a+3−u, 2u+2 | 11a+10+u, 5a+6−u, 9a+9−2u, 6a+6−u, 6a+8+u |
| C_u | 14a+13+u, 14a+14−u, 13a+13−u, 6a+4−u, 5a+4−u | 14a+13+u, 2u−1, 13a+12+u, 7a+8+2u, 12a+12+u |
| T1 | 12a+11, 10a+9, 9a+8, 8a+7, 1 | 12a+11, 2a+2, 11a+10, 3a+3, 3a+4 |
| T2 | 15a+15, 11a+10, 6a+4, 4a+3, 2 | 15a+15, 4a+5, 10a+9, 6a+6, 6a+8 |
| T3 | 15a+14, 13a+13, 12a+12, 8a+6, 6a+5 | 15a+14, 2a+1, 14a+13, 6a+7, 12a+12 |

**K = 3a+4, m = 15a+20** (A, B for u = 1..a; C for u = 1..a+1)
| leg | numbers | labels |
|---|---|---|
| A_u | 10a+13+u, 10a+13−u, 9a+12−u, 6a+8+2u, 2u | 10a+13+u, 2u, 9a+12+u, 3a+4−u, 3a+4+u |
| B_u | 11a+14+u, 6a+7+2u, 4a+5−u, 3a+4−u, 2u+1 | 11a+14+u, 5a+7−u, 9a+12−2u, 6a+8−u, 6a+9+u |
| C_u | 14a+18+u, 14a+19−u, 13a+18−u, 6a+8−u, 5a+6−u | 14a+18+u, 2u−1, 13a+17+u, 7a+9+2u, 12a+15+u |
| T1 | 11a+14, 9a+12, 8a+11, 6a+8, 2a+2 | 11a+14, 2a+2, 10a+13, 4a+5, 2a+3 |
| T2 | 12a+15, 8a+9, 5a+6, 3a+4, 1 | 12a+15, 4a+6, 9a+12, 6a+8, 6a+9 |
| T3 | 15a+20, 12a+16, 10a+13, 8a+10, 2a+3 | 15a+20, 3a+4, 13a+17, 5a+7, 7a+10 |

**K = 3a+5, m = 15a+25** (A, B for u = 1..a+1; C for u = 1..a)
| leg | numbers | labels |
|---|---|---|
| A_u | 10a+18+u, 10a+18−u, 9a+17−u, 6a+12+2u, 2u | 10a+18+u, 2u, 9a+17+u, 3a+5−u, 3a+5+u |
| B_u | 11a+19+u, 6a+11+2u, 4a+8−u, 3a+7−u, 2u−1 | 11a+19+u, 5a+8−u, 9a+16−2u, 6a+9−u, 6a+8+u |
| C_u | 14a+24+u, 14a+23−u, 13a+22−u, 6a+10−u, 5a+8−u | 14a+24+u, 2u+1, 13a+23+u, 7a+13+2u, 12a+21+u |
| T1 | 12a+21, 5a+9, 2a+5, 2a+4, 2a+3 | 12a+21, 7a+12, 9a+17, 7a+13, 9a+16 |
| T2 | 14a+24, 14a+23, 13a+22, 10a+18, 6a+10 | 14a+24, 1, 13a+23, 3a+5, 9a+15 |
| T3 | 15a+25, 8a+15, 6a+12, 6a+11, 5a+8 | 15a+25, 7a+10, 13a+22, 7a+11, 2a+3 |

**Small cases (labels):**
- K = 1: numbers 5,4,3,2,1; labels 5,1,4,2,3.
- K = 2: numbers 10,4,3,2,1 with labels 10,6,3,5,4; numbers 9,8,7,6,5 with labels 9,1,8,2,7.

## Proof

**1. Moves.** Each label is the previous label ± the next number, an identity in a and u.
- Every A, B, C leg moves up, down, up, down, up.
- The patch legs also move +−+−+, except T1 for 3a+4 and T3 for 3a+5, which move +−+−−.
- Example, K = 3a+5, A_u: (10a+18+u) − (10a+18−u) = 2u; then 2u + (9a+17−u) = 9a+17+u; then (9a+17+u) − (6a+12+2u) = 3a+5−u; then (3a+5−u) + 2u = 3a+5+u.
- The other 17 legs are the same one-line computations. `symproof.py` prints and checks all of them symbolically.

**2. Number tiling.** Pieces in increasing order. "X+Y" marks two step-2 progressions starting at consecutive cells; they interleave to fill the interval. Xj is family X at level j.
- **3a+3:** 1 T1; 2 T2; [3,2a+2] A5+B5; [2a+3,3a+2] B4; [3a+3,4a+2] B3; 4a+3 T2; [4a+4,5a+3] C5; [5a+4,6a+3] C4; 6a+4 T2; 6a+5 T3; [6a+6,8a+5] B2+A4; 8a+6 T3; 8a+7 T1; [8a+8,9a+7] A3; 9a+8 T1; [9a+9,10a+8] A2; 10a+9 T1; [10a+10,11a+9] A1; 11a+10 T2; [11a+11,12a+10] B1; 12a+11 T1; 12a+12 T3; [12a+13,13a+12] C3; 13a+13 T3; [13a+14,14a+13] C2; [14a+14,15a+13] C1; 15a+14 T3; 15a+15 T2.
- **3a+4:** 1 T2; [2,2a+1] A5+B5; 2a+2 T1; 2a+3 T3; [2a+4,3a+3] B4; 3a+4 T2; [3a+5,4a+4] B3; [4a+5,5a+5] C5; 5a+6 T2; [5a+7,6a+7] C4; 6a+8 T1; [6a+9,8a+8] B2+A4; 8a+9 T2; 8a+10 T3; 8a+11 T1; [8a+12,9a+11] A3; 9a+12 T1; [9a+13,10a+12] A2; 10a+13 T3; [10a+14,11a+13] A1; 11a+14 T1; [11a+15,12a+14] B1; 12a+15 T2; 12a+16 T3; [12a+17,13a+17] C3; [13a+18,14a+18] C2; [14a+19,15a+19] C1; 15a+20 T3.
- **3a+5:** [1,2a+2] B5+A5; 2a+3, 2a+4, 2a+5 T1; [2a+6,3a+6] B4; [3a+7,4a+7] B3; [4a+8,5a+7] C5; 5a+8 T3; 5a+9 T1; [5a+10,6a+9] C4; 6a+10 T2; 6a+11, 6a+12 T3; [6a+13,8a+14] B2+A4; 8a+15 T3; [8a+16,9a+16] A3; [9a+17,10a+17] A2; 10a+18 T2; [10a+19,11a+19] A1; [11a+20,12a+20] B1; 12a+21 T1; [12a+22,13a+21] C3; 13a+22 T2; [13a+23,14a+22] C2; 14a+23, 14a+24 T2; [14a+25,15a+24] C1; 15a+25 T3.

**3. Label tiling.** Level-1 labels equal level-1 numbers.
- **3a+3:** [1,2a] C2+A2; 2a+1 T3; 2a+2 T1; [2a+3,3a+2] A4; 3a+3, 3a+4 T1; [3a+5,4a+4] A5; 4a+5 T2; [4a+6,5a+5] B2; [5a+6,6a+5] B4; 6a+6 T2; 6a+7 T3; 6a+8 T2; [6a+9,7a+8] B5; [7a+9,9a+8] B3+C4; [9a+9,10a+8] A3; 10a+9 T2; [10a+10,11a+9] A1; 11a+10 T1; [11a+11,12a+10] B1; 12a+11 T1; 12a+12 T3; [12a+13,13a+12] C5; [13a+13,14a+12] C3; 14a+13 T3; [14a+14,15a+13] C1; 15a+14 T3; 15a+15 T2.
- **3a+4:** [1,2a+1] C2+A2; 2a+2 T1; 2a+3 T1; [2a+4,3a+3] A4; 3a+4 T3; [3a+5,4a+4] A5; 4a+5 T1; 4a+6 T2; [4a+7,5a+6] B2; 5a+7 T3; [5a+8,6a+7] B4; 6a+8, 6a+9 T2; [6a+10,7a+9] B5; 7a+10 T3; [7a+11,9a+11] C4+B3; 9a+12 T2; [9a+13,10a+12] A3; 10a+13 T1; [10a+14,11a+13] A1; 11a+14 T1; [11a+15,12a+14] B1; 12a+15 T2; [12a+16,13a+16] C5; 13a+17 T3; [13a+18,14a+18] C3; [14a+19,15a+19] C1; 15a+20 T3.
- **3a+5:** 1 T2; [2,2a+2] A2+C2; 2a+3 T3; [2a+4,3a+4] A4; 3a+5 T2; [3a+6,4a+6] A5; [4a+7,5a+7] B2; [5a+8,6a+8] B4; [6a+9,7a+9] B5; 7a+10, 7a+11 T3; 7a+12, 7a+13 T1; [7a+14,9a+14] B3+C4; 9a+15 T2; 9a+16, 9a+17 T1; [9a+18,10a+18] A3; [10a+19,11a+19] A1; [11a+20,12a+20] B1; 12a+21 T1; [12a+22,13a+21] C5; 13a+22 T3; 13a+23 T2; [13a+24,14a+23] C3; 14a+24 T2; [14a+25,15a+24] C1; 15a+25 T3.

In each list the pieces are consecutive, start at 1 and end at m. The endpoints are affine identities, so the lists hold for every a ≥ 0; at a = 0 the empty families give empty intervals. For an interleaved pair, the two progressions have equal counts or the first has one more. Example, 3a+5 labels: B3 = 9a+16−2u for u = 1..a+1 gives 7a+14, …, 9a+14; C4 = 7a+13+2u for u = 1..a gives 7a+15, …, 9a+13.

**4. Decrease.** The differences of consecutive numbers on a leg are:
- **3a+3:** A: 2u, a+1, 3(a−u+1), 6a+4. B: 5a−u+6, 2a+3u+1, a, 3a−3u+1. C: 2u−1, a+1, 7a+9, a. Patch legs: positive constants or multiples of a plus positive constants.
- **3a+4:** A: 2u, a+1, 3a−3u+4, 6a+8. B: 5a−u+7, 2a+3u+2, a+1, 3a−3u+3. C: 2u−1, a+1, 7a+10, a+2.
- **3a+5:** A: 2u, a+1, 3a−3u+5, 6a+12. B: 5a−u+8, 2a+3u+3, a+1, 3a−3u+8. C: 2u+1, a+1, 7a+12, a+2. T1: 7a+12, 3a+4, 1, 1. T3: 7a+10, 2a+3, 1, a+3.

All are positive over the stated ranges of u. In 3a+3, B and C are non-empty only when a ≥ 1, which makes the differences "a" positive.

**5. Conclusion.** With all labels distinct and numbers decreasing outward, each family is a deal with the centre at 0. ∎

## Checks

- `rule5.py 2000`: every K = 1..6005, checked from the definition only (numbers and labels each exactly 1..m, moves, first move up, decrease). All valid, about 40 s.
- `xcheck5.py 3005`: every K = 1..3005 through the repository's `check_deal` (`src/rules/equal/rule_equal.py`). All valid.
- `tiling.py r` for r = 3, 4, 5: prints the tilings in §2–3 and checks the adjacency of the pieces symbolically. True for all three.
- `symproof.py`: symbolic moves and decreases.

## How it was found (method, reusable for other L)

1. **Infinite-width limit.** With widths w·a + O(1) and a bounded number of single legs, divide everything by a. The fat groups become a tiling of [0, 5G) on the number line and on the label line by unit cells and shared dominoes, with the walk P_j = P_{j−1} ± N_j on centres. Single legs shrink to points. `contdfs.py` enumerates these exactly; `contcheck.py` re-checks them.
   - L = 5 with three equal groups: exactly **6 shapes** (aligned shares).
2. **Finite corrections.** Every position is a·α + β, and the walk must hold separately for the α parts and the β parts. The β equations of the fat groups are linear in:
   - the width offsets c_g,
   - the residues of the shared slots,
   - the number of single-leg cells in each gap.

   `betasym.py` prints them. A single leg's α-walk runs over slot boundaries and adds a fixed vector to these equations (`effect.py`).
3. **Exact search for 3 single legs.** A meet-in-the-middle over those vectors (`mitm3.py`, C++ helper `mitm3.cpp`) lists every count-feasible triple. A rank assignment inside the gaps then fixes the single legs' β walks (`twophase.phase2`).
   - The search takes about 10 s per shape.
   - It returned all three residues for shape 1 of 6, with solutions valid for every a.
   - `formulas.py` turns a stored solution in `sols/` into the tables above.

The same pipeline rebuilds Theorem 13.2's even L = 4 rule exactly: the same three patch walks, valid for a = 0..30 (and the odd case K = 2a+5 with p = 4).

## What failed or remains open

**L = 5, other shapes and fewer patch legs:**
- Shape 1 cannot be finished with fewer than 3 single legs:
  - p = 1: CP-SAT proved the relaxed model infeasible.
  - p = 2: exhaustive meet-in-the-middle. Count-feasible combinations exist, but none admits a rank assignment.
- Of the 6 three-group shapes with p = 3:
  - shape 1: all residues, every a;
  - shape 2: residues 3a+3 and 3a+4, every a;
  - shapes 3, 4, 6: some residues, but only for a of one parity (a (x,x,x) step triple needs odd width);
  - shape 5: none.

**Two groups are infeasible in the limit** (CP-SAT, bricks allowed; plus exhaustive DFS without bricks). For L = 5 and L = 6 there is no continuum shape with:
- two equal groups, steps {1,2} or {1,2,3};
- weights (1,2), steps {1,2,3};
- one group alone (DFS).

By the scaling argument in "How it was found", no family with two groups of widths about a (or a and 2a) and boundedly many single legs exists for large a. This explains the earlier "(100,100)/(100,101) infeasible" result. The scaling argument is sketched, not written in full; the infeasibility itself is "the computer checked it".

**A flaw in the earlier search.** Both `cont.py` (my first version) and the earlier `spiderEq/fatk.py` break symmetry with a strict `<` on the level-1 start of equal-width groups. That excludes two equal groups sharing a level-1 slot. I fixed it to `<=` in `cont.py`, which affects nothing reported above. The earlier "(100,100) with ≤ 5 single legs infeasible" therefore rested on an incomplete model, but the continuum result above confirms the conclusion for large widths.

**L = 6: no rule. Every K except 1, 3, 4 is uncovered.**
- **K = 2 is impossible (Observation, exhaustive, two programs).** The two-leg spider (6,6) has no valid deal: `small.py`, plus an independent brute force over all number splits and signs. Two-leg spiders (6,6) to (10,10) all have none, and (3,3) has none too; (1,1), (2,2), (4,4), (5,5) have deals. This is consistent with README §13, whose exhaustive checks cover only spiders with ≥ 3 legs.
- K = 1, 3, 4 have deals (`small.py 6 4`).
- **Continuum shapes:**
  - no shape with 2 or 3 equal groups (exhaustive DFS);
  - 4-group shapes exist (3,000 enumerated, enumeration capped).
- **Single-leg searches, all undecided:**
  - With p = 3 single legs restricted to strictly zigzag walks, none was found for 56 random 4-group shapes.
  - With zigzag walks allowed to repeat a gap, none was found for 8 of 10 small shapes; the remaining 2 timed out.
  - p ≥ 4 and unrestricted walks were not searched (the pair tables get too large).

**Not done:** literature search; refereeing.

## Files (all in `/home/user/graceful/src/attack2/explore/spiderEq5/`)

- **The rule and its checks:** `rule5.py` (the theorem, `python3 rule5.py 2000`), `xcheck5.py`, `tiling.py`, `symproof.py`, `small.py`.
- **Search pipeline:**
  - `contdfs.py`, `cont.py`, `contcheck.py` (continuum shapes);
  - `betasym.py`, `effect.py` (β equations and their vectors);
  - `mitm3.py` with `mitm3.cpp`, and `mitm.py` for p ≤ 2 (exact single-leg search);
  - `twophase.py`, `tp2.py`, `beta2.py`, `disc.py` (CP-SAT versions; slow on the loaded machine);
  - `sweep3.py`, `formulas.py`.
- **`sols/`:** the three solutions (`L5_K3a+3.json`, `L5_K3a+4.json`, `L5_K3a+5.json`), the continuum shape `cont5_1.json`, and all six L = 5 three-group shapes `cont5_G3_all.jsonl`.

No binaries, logs or `__pycache__` are in the folder; the `mitm3` binary and run logs are in the scratchpad. I edited nothing outside this folder.
