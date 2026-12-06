# Referee QQ report on bp4/REPORT.md (Lemma F, index reduction, Lemma C, Theorem for J = 55 mod 16) and bp3 Lemmas A, B

Verdict: no gap found in any of them. Programs: `qq_check.py` (direct check, i = 0..300), `qq_more.py` (table vs json, negative controls, crossing bound). Neither imports repo code. The only repo data I used is `fam(J)` from allJ/coord_allj, run by hand once, to confirm that the hub set is T = [-k,k] for J = 55, 71, 87, 103, 151 (the hooked top; bp3 and the earlier referee LL took this as given).

## 1. Line-by-line

**bp3 Lemma A: no gap found.** With the pin {b-w} = S', the remaining sums {b+h'} U {l+h'} must be [1,3J] \ S' = {J} U [J+2,3J]. Subtracting J, with h' = J+t, gives {x+t(x)} = {0} U [2,2J] = M. Part sizes are 3, 1, 2 for t = 0, 1, other, so 2J cells in all. Conversely, (II) gives s = b-w a bijection onto S' and w onto [0,J-1], so all of [1,3J] is covered. Only the direction (I)+(II) => BP_J is used, and that direction is sound.

**bp3 Lemma B: no gap found.** For J = 2k+1, the s-values are {1,2,4} U odd[3,2k-1] U even[6,2k+2], which is S'. The w-values are {0,1,2} U even[4,2k] U odd[3,2k-1], which is [0,2k]. This is also checked by program for every J = 55+16i, i <= 300. Cosmetic: the report's "{3,...,2k-1}" means odd numbers, step 2.

**Lemma F: no gap found.** I redid the bookkeeping by hand.
* Cell partition: {1,2} | P = 3..5 | 6,7,8 | [9,k+5] | k+6, k+7 | [k+8,3k+3] | Q = 3k+4 | 3k+5 | [3k+6,4k+2]. The three domino runs have lengths k-3, 2k-4, k-3. These are even and start at odd cells because k is odd. The domino count is 2k-4 and the pair count is 2k-1 = |T \ {0,1}|.
* B = B0: dominoes give the odd cells, and 6, 7, k+6 and Q = 3k+4 are all odd or 6. The leaves 8, k+7 and 3k+5 are even. So B = {1,3,6} U odd[7,4k+1].
* Frame images: (0,2), (k+2,2k+2), (10,2k+9), P -> {3,4,5}, Q -> 3k+5.
* M' = M minus these = [6,9] U [11,k+1] U [k+3,2k+1] U [2k+3,2k+8] U [2k+10,3k+4] U [3k+6,4k+2], as written. The runs have even lengths 4, k-9, k-1, 6, k-5, k-3, and their start parities are as stated.
* Shift multiset: frame -6, k-5 (even), -(k-4) (odd); P = 0; Q = 1. This leaves exactly the dominoes' lists.
* Domino parity: t even gives y odd, called aligned; t odd gives y even, called anti. Correct.

**Section 3 (index reduction): no gap found.** I re-derived all five sets with u = (b-1)/2, k = 2K+1.
* U = {0} U [4,K+2] U [K+4,3K+2] U [3K+4,4K+2].
* V_o (y even in [6,9], [k+3,2k], [2k+10,3k+3], v = y/2) = {3,4} U [K+2,2K+1] U [2K+6,3K+3].
* V_e (y odd in [11,k], [2k+3,2k+7], [3k+6,4k+1], v = (y-1)/2) = [5,K] U {2K+2,2K+3,2K+4} U [3K+4,4K+2].
* D_o = (t+1)/2 for t odd: range [-K,K+1], holes t = 1 -> 1 and t = -(k-4) -> 2-K.
* D_e = t/2 for t even: range [-K,K], holes t = 0, -6, k-5 -> 0, -3, K-2.
All match the table. Sizes: |U| = 4K-2.

**Lemma C and the Theorem: no gap found, given the checks in sections 2 and 3 below.** The Theorem is Lemma F plus Lemma C. Lemma F holds for all odd k >= 11 (k = 2K+1 >= 27 here), so the hand argument covers every i.

## 2. Direct verification (qq_check.py)

The 32 blocks are transcribed from the REPORT tables, not from the json (`qq_more.py` confirms that they agree with the json). For each i = 0..300 (J = 55..4855) the program builds the dominoes, the frame, P and Q in cells and checks:
* the domino cells equal the listed runs;
* the domino shifts are exactly as listed;
* the domino images are exactly M';
* φ is a bijection onto M, and the shifts over T \ {0,1} are each used once;
* B = B0;
* the Lemma B matching has s-values S' and w-values [0,J-1];
* BP_J literally (leaf counts, order, sums {b-w} U {b+h'} U {l+h'} = [1,3J], hub set [J-k,J+k]).

All pass. Negative controls: shifting a target in any of the 13 even blocks is detected in 13/13 cases. At i = -1 (K = 9) the check fails, as the REPORT says.

**Why this covers all i.** Every endpoint of every source, target and displacement piece, and of every set interval, is linear in i, with all slopes even. So all parities are constant. Two linear functions cross at most once. For same-category endpoints, `qq_more.py` computes the latest crossing index: it is <= 0. So the order of all endpoints is the same for every i >= 1. Then the partition property (which piece covers which set interval, with which parities) cannot change for i >= 1. All block lengths satisfy n >= 1 and a_n >= 0. I verified i = 0..300, so this is an independent derivation of "all i", not a sampled test.

## 3. prove.py (symbolic walk)

Re-run output: `[True, True, True, True, True]`. The walk is a valid argument for all i >= 0, provided the assumptions below hold. The script does not check them. I checked each by hand or by `qq_more.py`.
1. Piece lengths are >= 1 (n >= 1, a_n >= 0). This is true for the table, and is used to keep the walk strictly increasing. Without it, "cur == end" would not prove disjointness.
2. The index sets coded in `index_sets` equal section 3. I checked this; they do.
3. Parity splitting of D_o and D_e uses only the constant term of each endpoint. This is valid because K's slope 4 is even. The holes are assumed to be interior and ordered (2-K < 1, -3 < K-2); both are true for K >= 13. It also assumes each hole's parity class contains the hole.
4. Set intervals are assumed nonempty and pairwise disjoint for all i. This is not checked, but is trivially true: the endpoint lists above never cross for i >= 1, and the boundary cases at i = 0 are covered by direct checking.
5. Uniqueness of the candidate piece is checked only among unused pieces. This is conservative and costs nothing in soundness.
6. Part "o" is taken to mean anti and "e" aligned. It matches section 3, and the direct check confirms it.

So the walk shows that sources partition U and targets partition V_o and V_e. Displacements partition D_o and D_e, as AP pieces of step 2 inside a parity class. The walk also gives the block-wise reversal displacements v-u = v+n-1-s-2j, which are the stated step-2 progression.

## Wording issues (not errors)
* Lemma F says "k >= 11", but the family needs k >= 27.
* "Parity lemma" and "Flow lemma" (section 5) were not part of this referee task and are not used by the Theorem.
* The Theorem's use of Lemma 22.1 and Theorem 20.8 is outside my scope, as is the claim of novelty.
