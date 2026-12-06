<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report: src/attack2/explore/spiderOffset/REPORT.md**

Overall result: no gap found in any of the three items. Every failure list in the report is reproduced exactly for the ranges asked.

Scripts and outputs are in /home/user/graceful/src/attack2/referee_spiral_WW/: deal.cpp, recheck.py, spiral_brute.py, families.py, and results/deals_L_2_1.txt and results/deals_L_2_2.txt. There are no binaries or __pycache__. I wrote all the code myself and did not touch the helper's files, README, CLAUDE.md, INTUITION.md or LOG.md.

---

### (1) Exhaustive deal search, (L,2,1) and (L,2,2): no gap found

**Method (deal.cpp).** Only the definition is used. The completeness argument is below.
- For (L,2,1), I enumerate every leaf label a and every 2-leg (u,v) with v != u, |u-v| < u and all labels distinct. I also require the three short-leg lengths (a, u, |u-v|) to be distinct.
- For (L,2,2), I enumerate every pair of 2-legs (u,v) and (u2,v2) with u < u2. Swapping the two legs is a symmetry. All labels and the four lengths must be distinct.
- On the long leg the lengths must strictly decrease outward and use up the lengths the short legs left over, so the length sequence d_1 > ... > d_L is forced.
- The DFS then tries both p+d and p-d at each step, over all unused labels in 0..m. The first step from 0 can only go up.
- Nothing is assumed about zigzag or alternation.
- The L steps visit L distinct unused labels, and exactly L labels are unused, so a successful walk uses every label.
- Each deal found is checked by a separate check() in C++ and again by an independent Python checker, recheck.py. recheck.py also checks that the leg lengths are (L,2,1) or (L,2,2).

**Results.**

| Spider | L range searched | L with no deal | Deals re-verified |
|---|---|---|---|
| (L,2,1) | 3..200 (198 values) | **44, 59, 89, 125, 149, 185, 194** | all others, 0 failures |
| (L,2,2) | 3..170 (168 values) | **99, 159** | all others, 0 failures |

Both lists match the report exactly. The DFS node counts for the exhaustive "none" cases are 946,816 at L=44, 690,729,369 at L=99 and 7,068,310,364 at L=159.

For (L,2,2), L=3..84 was run with an earlier loop order of the same enumeration, and L=85..170 with the final, descending loop order. The code in deal.cpp is the final version. The enumeration is the same set of candidates in a different order, so completeness is unaffected.

---

### (2) Spiral Lemma (§2): no gap found

**Brute force (spiral_brute.py).** I took every subset X of {0..m} containing 0, for m = 1..13. For each X satisfying the hypothesis (no hole between max Lo and min Hi), I computed the zigzag step lengths and the shadows |f(h)-h|. I then checked that steps and shadows together are exactly {1..m}, each value once.
- 8191 hypothesis-satisfying sets were tested in total: 2^(m-1) for each m.
- There were 0 failures.
- X = {0} is degenerate (Hi is empty, so "h > min Hi" is undefined) and is skipped. The lemma is vacuous there. This is a small omission in the statement, not a gap.

This is exhaustive for m <= 13. The report's own test was random (16,644 hole sets).

**Proof, line by line.**
- *Path notation a_0, b_1, a_1, b_2, ...* The path x_0, x_N, x_1, x_{N-1}, ... has exactly this form, with a_i the increasing Lo elements and b_j the decreasing Hi elements. The step lengths are b_1-a_0 > b_1-a_1 > b_2-a_1 > .... They strictly decrease because the a's increase and the b's decrease. The proof states the lengths but not their monotonicity. It is immediate.
- *Values between b_j-a_{j-1} and b_j-a_j are b_j-h for h strictly between a_{j-1} and a_j.* This follows. Under the hypothesis, X restricted to [0, max Lo] is Lo, so every integer strictly between consecutive Lo elements is a hole. Such an h has exactly j elements of Lo below it, so f(h) is the j-th largest of Hi, which is b_j. The shadow is b_j-h. OK.
- *Values between b_j-a_j and b_{j+1}-a_j are h-a_j for h strictly between b_{j+1} and b_j.* This follows in the same way. These holes have j elements of Hi above them, so f(h) = x_j = a_j. OK.
- *Values above b_1 are h-0 for holes h > b_1.* Here j = 0, so f(h) = 0. OK.
- *The last length is min Hi - max Lo = 1.* This holds in both parities. If the path has an odd number of vertices it ends with b_k-a_k. If even, it ends with b_k-a_{k-1}. In both cases the two endpoints are max Lo and min Hi, which differ by 1 under the hypothesis. Nothing lies below length 1, so nothing is skipped there. OK.
- *Covering and distinctness.* Each hole falls in exactly one of the three gap types, so each gets exactly one shadow. The shadows are distinct because they are distinct skipped values between distinct consecutive lengths.

Verdict on the proof: it is correct and complete up to routine omissions. The unstated points are the monotonicity of the lengths, the two parities of N, the degenerate case |X| = 1, and the index range 1 <= j <= |Hi| for low holes (it holds, since j <= |Lo|-1 <= |Hi|). None of these is a gap.

---

### (3) Theorem A (A-E) and Theorem B (F, G1, G2) families: no gap found

**Method (families.py).** I implemented each table row exactly as printed. The long leg is the zigzag of the labels not used by the short legs. Validity is checked from the definition.

For each family I used the stated L-residue and lower bound, and took m from the table (m = L+3 or L+4):

| Family | L values tested (<= 3000) | Failures |
|---|---|---|
| A | 999 | 0 |
| B | 1000 | 0 |
| C | 599 | 0 |
| D | 600 | 0 |
| E | 599 | 0 |
| F | 999 | 0 |
| G1 | 599 | 0 |
| G2 | 599 | 0 |

In every case the table's m equals L+3 or L+4.

Negative controls: perturbing family A's 2-leg label and family F's second leg makes the checker reject them.

**Coverage.** Families A-E together cover every L in 3..3000 except those with L = 5 or 14 (mod 15). There are 400 such uncovered L, the first being 5, 14, 20, 29, 35, 44, 50, 59. No L = 5 or 14 (mod 15) is covered. This reproduces the claim.

**Theorem B.** F, G1 and G2 leave uncovered the residues {0,1,3,4,6,9,10} mod 15. The report's failures L = 99 and 159 (and 324) are = 9 (mod 15), so they lie outside these families, as stated.

The report checked the families to L = 1500, and I checked to 3000.

---

### Notes (not gaps)

- The report writes "Proved-by-me". That is not one of the project's status words. Per CLAUDE.md, "Proved" also requires two independent referees. This report is one of them, for the items above.
- Exhaustive results I confirm as Observation: no deal for (L,2,1) with L in {44, 59, 89, 125, 149, 185, 194} (L <= 200), and none for (L,2,2) with L in {99, 159} (L <= 170). This is an independent exhaustive search, with complete enumeration of the short legs and a forced length order on the long leg. I did not test the report's higher failures (215 and above, and 324).
