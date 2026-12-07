<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report ZZ: bp4pic mirror picture (`fam_oddK18.json`, `walk_oddK18.txt`, REPORT.md)

## Result

**Claim (a): no gap found.** `fam_oddK18.json` solves the index problem for every K = 13 + 2i, i ≥ 0. That is every odd K ≥ 13, so J = 4K + 3 ≡ 7 (mod 8) with J ≥ 55. The table gives the centre-0 growth placement of S(J,3,M) for these J. It adds no new J: Theorem 22.27 already covers all J ≡ 3 (mod 4) with J ≥ 19, and bp5 table A already covers every odd K ≥ 9. What it adds is a smaller table (24 blocks, 18 repair arcs) and a clean picture.

**Claim (b): no gap found in the main statement. The description of the repair arcs has two errors.** The json has 8 growing blocks, each a reflection inside one quarter. It also has 16 constant blocks carrying 18 arcs (two of them have n = 2). The report's prose about where the repairs sit is wrong in detail; corrected below.

**Claim (c): no gap found.** `walk_oddK18.txt` is a correct certificate a person can follow. One limit on how readable it is: the r-pieces are not tied to particular arcs, so a reader needs the json to see that each block gives exactly one piece to each of its three sets.

**Claim (d): no gap found.** It holds for bp4's table and bp5's A–D, and also for bp5's `fam_K1mod4`, `fam_Kodd` and `fam_Keven` and for bp4pic's `fam_oddK` and `fam_evenK`.

**Parity-rule paragraph:** correct, but it explains only the displacement side. Details below.

**Repairs derived by hand:** yes, once the 8 mirrors are fixed. The 18 arcs are then the unique completion, and the derivation is given below. It does not start from the frame's holes alone, because the mirrors' end constants are not derived.

My scripts are in `/home/user/graceful/src/attack2/referee_bp4pic_ZZ/`. None of them imports bp3, bp4, bp5 or bp4pic code.

## Claim (c): reading `walk_oddK18.txt` line by line

I read every chain and redid the algebra in landmark form (a/2)K + b, with K odd. `zz_walk.py` repeats the same reading by machine, using exact fractions.

**Chain headers match the sets of bp4 §3.**
- U = {0} ∪ [4, K+2] ∪ [K+4, 3K+2] ∪ [3K+4, 4K+2].
- V_o = {3,4} ∪ [K+2, 2K+1] ∪ [2K+6, 3K+3].
- V_e = [5, K] ∪ {2K+2, 2K+3, 2K+4} ∪ [3K+4, 4K+2].
- D_o = [−K, K+1] ∖ {1, 2−K}. Since K is odd, −K+1 is even, so the even class is all of [−K+1, K+1] step 2 (both holes are odd). The odd class is {−K} ∪ [−K+4, −1] ∪ [3, K], skipping 2−K and 1. These are exactly the walk's four step-2 chains.
- D_e = [−K, K] ∖ {0, −3, K−2}. The even class is [−K+1, −2] ∪ [2, K−1]. The odd class is [−K, −5] ∪ [−1, K−4] ∪ {K}. These match the walk.

**Every piece abuts the previous one as an identity in K.** Some samples:
- U: r(4); A[5 .. (K+3)/2]; r[(K+5)/2 .. (K+7)/2]; B[(K+9)/2 .. K+2].
- V_o: D[K+2 .. (3K+1)/2]; r[(3K+3)/2 .. (3K+5)/2]; four singletons (3K+7)/2 … (3K+13)/2; C[(3K+15)/2 .. 2K+1].
- D_o: r(−K+1); D[−K+3 .. 0]; r(2), r(4), r(6); E[8 .. K+1].

Every chain starts at its header's lower end and ends at its upper end.

**Step-2 parity classes.** Every step-2 piece spans an even difference for all odd K, so the classes are right.

**Lengths.** All 24 lettered pieces have length K/2 + c:

| piece | length | at K = 13 |
|---|---|---|
| A | (K−5)/2 | 4 |
| B | (K−3)/2 | 5 |
| C | (K−11)/2 | 1 |
| D | (K−1)/2 | 6 |
| E | (K−5)/2 | 4 |
| F | (K−9)/2 | 2 |
| G | (K−1)/2 | 6 |
| H | (K−5)/2 | 4 |

All are ≥ 1 for K ≥ 13. The tightest are C, which is exactly 1 at K = 13 (in U, in V_o and as D_o [9 .. K−4]), and F at 2. All r-pieces have constant length ≥ 1.

**Pieces versus the json.** For every odd K from 13 to 401, the lettered pieces equal the source, target and displacement intervals of the 8 growing blocks. The r-pieces of each set equal, as multisets, the sources, targets and displacements of the 16 constant blocks. For example, A has source [5, (K+3)/2], target [(K+7)/2, K], and displacements from v − s − n + 1 = 2 to K − 5, which is De A[2 .. K−5]. The union of the pieces equals each set exactly at every one of those K.

## Claim (a): exact and symbolic check with my own code

**Exact check (`zz_index.py`).** The sets were written from bp4 §3 and bp5 §2, not imported. Multiset equality of sources, targets and displacements against U, V_o, V_e, D_o, D_e holds for i = 0..500 (K = 13..1013), 0 failures. The same holds for bp4's table and bp5 A–D at i = 0..500, and for bp4pic's `fam_oddK` and `fam_evenK` at i = 0..200.

**Symbolic argument.** Every end point (block ends, displacement ends, set bounds and holes) is c₀ + c₁·i.
- Let i₀ be the first i after which every two end-point functions with different slopes are at least 3 apart. Then the order of end points is fixed, and every growing gap contains integers of both parities.
- Fixed-gap pieces keep their content. Parities of end points depend only on i mod 2.
- So the multiplicity pattern at i equals the pattern at i + 2 for every i ≥ i₀.
- For `fam_oddK18`, i₀ = 12, so the exact range 0..500 covers i ≤ i₀ + 2 in both parities. The partition therefore holds for all i ≥ 0.
- Block lengths n₀ + a_n·i ≥ n₀ ≥ 1.

**Negative controls (`zz_controls.py`).**
- All 240 perturbations of a single entry (s, v, a_s, a_v or a_n by ±1, in every row) are rejected.
- At K = 11 (i = −1) block C is empty, so K ≥ 13 is the true lower end of the table.

**Trees built from the definitions (`zz_tree.py`).** The chain is: table → domino shifts → bp4 Lemma F frame (Q = 3k+4; (6,8) shift −6; (7,k+7) shift k−5; (k+6,3k+5) shift −(k−4)) → BP_J fibres → bp3 Lemma B zigzag for B0 → Lemma 22.22 core with the Theorem 20.8 Family 3 top (transcribed from the README and checked against Theorem 20.7's hypotheses) → Lemma 22.1 labels.

Checks made at each J:
- every shift in [−k, k] is used once;
- the fibres tile [1, 2J];
- φ maps onto {0} ∪ [2, 2J];
- the fibre minima are B0;
- the final tree has labels exactly [0, m], lengths exactly [1, m], centre label 0 with degree J, the shape S(J,3,M), and growth order (edges longest first, each new edge meets the tree in exactly one vertex).

| J | M checked | result |
|---|---|---|
| 55, 63, 71, 79, 87, 95, 103, 111, 119, 127, 135, 255, 511, 1007 | 2..4 | all pass |
| 2007 | 2..3 | pass |
| 4007 | 2 | pass |

Controls: bp4's table passes at J = 55, 71, 87. A perturbed table is rejected. A core with two c₁ values swapped, or two δ values swapped, fails the tree check.

## Claims (b) and (d): which blocks grow, and are they mirrors?

I wrote every block as linear functions of K (`zz_mirrors.py`). The mirror sum is σ = s + v + n − 1. A block counts as a mirror of quarter q when σ/K → 2q+1 and, in K-slopes, its source and target are the two halves [qK, (q+½)K] and [(q+½)K, (q+1)K].

| table | growing blocks | all are half-quarter mirrors | quarter → part | constant blocks / arcs |
|---|---|---|---|---|
| bp4 `fam_K1mod4` | 8 | yes | e o o e | 24 / 28 |
| bp5 A | 8 | yes | e o o e | 17 / 23 |
| bp5 B | 8 | yes | e o o e | 17 / 24 |
| bp5 C (frame E) | 8 | yes | e o e o | 11 / 17 |
| bp5 D (frame E) | 8 | yes | e o e o | 11 / 20 |
| bp5 `fam_K1mod4`, `fam_Kodd`, `fam_Keven` | 8 each | yes | e o o e | 24/28, 24/28, 36/38 |
| bp4pic `fam_oddK`, `fam_evenK` | 8 each | yes | e o o e | 43/47, 39/43 |
| `fam_oddK18` | 8 | yes | e o o e | 16 / 18 |

The report's repair counts (28 / 23 / 24 / 17 / 20 / 18) are arc counts, and they are right.

For `fam_oddK18` the mirror sums are:

| quarter | part | forward σ | backward σ |
|---|---|---|---|
| 0 | e | K+5 | K+7 |
| 1 | o | 3K+6 | 3K+1 |
| 2 | o | 5K+5 | 5K+8 |
| 3 | e | 7K+6 | 7K+6 |

**Imprecisions in the report's wording, none of them gaps.**
1. "Left half goes right (d > 0), right half goes left (d < 0)" is true only up to the centre. Mirror D's displacements are [−K+3, 0], so they include 0. The forward mirror G has displacements [−1, K−4], so it includes −1.
2. "Only the σ constants and the repair lists differ": the end constants of the mirrors differ too.

**The repair arcs: what is wrong in the report.** The report says the repairs are "centre jumps, |d| ≈ K, between the centres of neighbouring quarters" plus "short knots near 0, 2K, 3K and 4K". The actual 18 arcs are below.

*Long arcs (11):*
- 7 run between neighbouring quarter centres: K/2 → 3K/2 (twice), 5K/2 → 3K/2 (three times), 5K/2 → 7K/2, and 7K/2 → 5K/2.
- 4 run between quarter boundaries, not centres: K+4 → 2K+3, 3K+1 → 2K+2, 3K+2 → 4K+2, and 3K+4 → 2K+4.

*Short arcs (7, |d| ≤ 7):*
- near 0: 0 → 4 and 4 → 3;
- near 3K/2: (3K−1)/2 → (3K+11)/2;
- near 2K: 2K → 2K+7 and 2K+1 → 2K+6;
- near 5K/2: two arcs.

So the short arcs sit near 0, 3K/2, 2K and 5K/2, not near 3K and 4K; the arcs at 3K and 4K are long. The report's line "all within a constant distance of a multiple of K/2" is true.

## The parity-rule paragraph

The paragraph is correct, and its rule holds in all eleven tables above (checked by machine).

Why it is correct: a half-quarter mirror has displacements σ − 2u, a step-2 run of about K/2 values with σ's parity and one sign, set by its direction. In each part, D_p has about K/2 values in each of the four sign × parity classes. So four mirrors per part cover the bulk of D_p without collision exactly when the two forward mirrors have σ of opposite parity, and likewise the two backward mirrors.

The rule is a condition on the constants, not automatic. For example, σ₀ = K + c₀ and σ₃ = 7K + c₃ differ in parity exactly when c₀ − c₃ is odd.

What it does not explain is the source and target side. That part has a simple hand reason the report does not give: the quarter → part pattern is forced by where the targets lie.
- For J3: V_e = [5, K] ∪ {2K+2..2K+4} ∪ [3K+4, 4K+2], which is quarters 0 and 3. V_o = [K+2, 2K+1] ∪ [2K+6, 3K+3], which is quarters 1 and 2. Hence e, o, o, e.
- For frame E: V_e = [3, K+1] ∪ [2K+2, 3K−1] and V_o = [K+3, 2K+1] ∪ [3K+1, 4K−1]. Hence e, o, e, o.

So "eight" is 4 quarters × 2 halves on the source/target side and 2 parts × 4 sign-parity classes on the displacement side. The parity rule is what makes these two counts fit together.

## Can the 18 repairs be derived by hand?

Yes, once the 8 mirrors are fixed. `zz_repairs.py` removes the mirrors and enumerates every completion by single arcs. The completion is unique at every odd K from 13 to 151, and at K = 1001.

For comparison, the other tables are not forced in this way: bp4 has 67 completions, bp5 A 16, B 30, C 3, D 1.

**What is left after the mirrors.** These are exactly the walk's r-pieces.
- Sources: 0, 4, K/2+5/2, K/2+7/2, K+4, 3K/2−1/2, 2K, 2K+1, 5K/2 + {−1/2, 1/2, 3/2, 5/2, 7/2, 9/2}, 3K+1, 3K+2, 3K+4, 7K/2+9/2.
- V_o: 3, 4, 3K/2 + {3/2 … 13/2}, 2K+6, 2K+7, 5K/2 + {7/2, 9/2, 11/2}.
- V_e: 2K+2, 2K+3, 2K+4, 7K/2+3/2, 4K+2.
- D_o: −K, −K+1, −K+4, −K+6, −1, 2..7, K−2, K.
- D_e: −K, −K+1, K−3, K−1, K.

**Forced derivation.**
1. Source 4 can only reach target 3 (d = −1). Then 0 → 4 (d = 4).
2. K/2+5/2 → 3K/2+5/2 (d = K) is its only option. Then K/2+7/2 → 3K/2+3/2 (d = K−2), since d = K is used.
3. 3K+4 → 2K+4 (e, d = −K) is its only option. Then K+4 → 2K+3 (e, d = K−1).
4. Target 4K+2 can only be reached from 3K+2 (d = K). Then 2K+2 can only be reached from 3K+1 (d = −K+1). Then the last D_e value K−3 forces 5K/2+9/2 → 7K/2+3/2.
5. Targets 2K+6 and 2K+7 can now only come from 2K and 2K+1. Using d = 6 twice is impossible, so 2K → 2K+7 (d = 7) and 2K+1 → 2K+6 (d = 5).
6. 3K/2−1/2 → 3K/2+11/2, because d = 6 is the only short value left that it can use.
7. Value −K+6 must be 5K/2+1/2 → 3K/2+13/2. Value −K+4 must be 5K/2−1/2 → 3K/2+7/2. Target 3K/2+9/2 must be 5K/2+7/2 → (d = −K+1). Then 7K/2+9/2 → 5K/2+9/2 (d = −K). Finally 5K/2+3/2 → 5K/2+7/2 (d = 2) and 5K/2+5/2 → 5K/2+11/2 (d = 3).

This is exactly the json's repair list.

The derivation does not start from the frame's holes alone, as the report's open question puts it. The mirrors' end constants (σ and their inner and outer ends) remain solver choices, and I did not derive them.

## Minor notes

- REPORT.md says "Status: argument written, not refereed" rather than a status word from CLAUDE.md. It also says REPORT.md was not written, but the coordinator saved it.
- The report's "Not new coverage" list should also include `fam_oddK18` itself, since its J are already covered by Theorem 22.27.

Scripts, all in `/home/user/graceful/src/attack2/referee_bp4pic_ZZ/`:
- `zz_index.py`: exact check plus the stability bound;
- `zz_controls.py`: perturbation controls;
- `zz_tree.py`: trees built from the definitions;
- `zz_walk.py`: symbolic reading of the walk;
- `zz_mirrors.py`: growing blocks, mirror test, parity rule;
- `zz_repairs.py`: what is left after the mirrors, and uniqueness of the repairs.

There are no binaries and no `__pycache__`. I did not edit README.md, CLAUDE.md, INTUITION.md, LOG.md or any helper's files.
