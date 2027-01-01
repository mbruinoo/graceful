# Referee A: "on average the path gives the fewest different lengths" (1 Jan 2027 UTC)

Page: `notes/path_mean.md`. Programs: `path_mean_check/` (`./run.sh <scratch dir>`), written before the author's were opened.

## Verdict

**A, B (d = 1 and d >= n/3), C and the step from shifts to all trees stand: no gap in the argument was found, for any n >= 4.** Every step is by hand; no step rests on a computation (the table at n = 7, 8, 9, 11 is four sums, rechecked). One thing to change before anyone quotes the page: **the credit is too narrow** (point 1 below). The rest is wording.

## Changes asked, smallest repair

1. **Wu, Yan and Zhang proved more than the page says.** Their Theorem 3.4 is the shift along a single edge, with any two non-empty bundles, for every number r of matching edges in the complement; their identity (19), a sum over one first node from each side, is the identity behind (1) when Q is one edge. Theorem 3.1 is the bare-leg case the page does mention (Theorems 3.2, 3.3 also move legs). Moreover, by symmetry the chance of missing d >= n/2 **is** (number of (n-d)-matchings in the complement of T) / (number in the complete graph). So for d >= n/2, B along an edge and along their leg moves is **Classical**, not "close to Classical", and "the path is highest" for one such d is theirs too. Repair: say this in "Method and credit" and in row B; "all shifts" as new should read "shifts with Q of two or more edges that are not among their leg moves".
2. **Weights are never put into the counting inequality.** State it: with w = number of good namings, sum of w over plus numberings reached >= (1/2) sum over minus of v·w (inside) or sum of v·w (end). "plus - minus" there means weighted by w.
3. **The three classes of images are disjoint, and this is used but not said.** The step keeps both places, so "same strand", "different strands, both inside" and "one at an end" are preserved. One sentence.
4. **"Programs":** `gainloss.py` computes a sharper per-position loss (5.5 at n = 8, table: 12), not "(2) and (3) before rounding", and does not produce the n = 7 row. Reword.
5. The table's numbers are per pair (u, v), times n(n-1)(n-2)(n-3). Say so above it.

## Line by line

| step | finding | hand or machine |
|---|---|---|
| Four trees, shared edges, f = -(a_x - a_y)(b_x - b_y) | right; f does not change when x, y swap names | hand; brute force to 8 nodes (9: every 12th shift) |
| (1), d >= n/2 | right, including F_uv and m - 2 | hand; exact on all shifts to 14 |
| Reversal, different strands | only new side-by-side pair is the two far ends (one old pair may be lost, which is harmless); the map is the same whichever of X, Y is written first; it undoes itself | hand; machine |
| X or Y a single place; x next to an end; y's strand of one place | first two fine; the third cannot occur where the reversal is used (d < n/2 gives strands of 2 or more) | hand |
| Same strand | the stretch between has at least 2 places because x is full and y is not; fine | hand; machine |
| **Edges of Q** (pressed) | right for Q one edge, two edges (x' = y') and longer; the count of good namings never drops | hand; machine asserts w(image) >= w on every move |
| **"Each plus from at most 2"** (pressed) | right: one preimage for each choice of which place was full, and that fixes the two sides. Inside: 2 occurs; end: 1; same strand: 1 | hand; machine |
| "3 of 4" and "both"; strands <= 3, so B | right: the blocked edges would join u to v avoiding x and y. Case y at an end with v = 0 does occur (d < n/3) | hand; machine |
| **1/N with u or v at a strand end** (pressed) | count 2(n3 + n2(n1 - 1)) and both bounds right; u at an end in the two-edge case right; both at ends impossible | hand; exhaustive, all trees to 13 nodes |
| 1/N, neither at end | path count (N-2)^2/4, forests, N >= 5: right | hand; machine to 13 |
| (2), factor 1/2, n - 2d places, at most N/3 lengths, total < n^2/3 | right | hand; (2) holds on all shifts to 14 |
| (3) and the comparison; n = 7, 8, 9, 11; n = 10, n >= 12 | right | hand; arithmetic to 399 |
| B used for all other d, including n/3 <= d < n/2 | yes; gains only from d >= n/2 | hand |
| n = 4, 5, 6 strict | right | hand; exact |
| Shifts to all trees, both ends, uniqueness | right | hand |
| C, both cases for length n-2, p < (n-3)(1+S) | right | hand; brute force to 9, inequality to 14 |

## Checked by program

* A, B, and B's Observation for every d: no failure, all shifts on 4 to **14** nodes (page: 13).
* Author's programs, rerun after mine: `onelength.py` to 13, `bijection.py` 5, 6, 7 and 8 (every sixth), `gainloss.py 200`, `top2.py 14` agree.
* D (7 to 11; fails at 6 with j = 4), the 22 of 512 and 4 of 1024 sets, 47 of 105 for {1, n-1} at 10, 91 of 512, shortest-first: all reproduced.
* **Not rerun:** the sampling table ("Aim high first"), the figure, "L_(n-1) falls along some shifts".

## Literature (about 30 minutes)

* Wu, Yan, Zhang, arXiv:1411.7458: **read pages 1-9** (introduction to the proof of Theorem 3.5); the rest unread.
* Bing Zhou, "The maximum number of cycles in the complement of a tree", Discrete Math. 69 (1988) 85-94, doi 10.1016/0012-365X(88)90180-X: **not read**; bibliographic record (Crossref) and search summaries only, which say it proves Reid's conjecture that the path has the most cycles in its complement (n >= 9 in one summary), by moving to trees of larger diameter. That counts cycles of all lengths, not Hamiltonian paths, so it is not the d = 1 statement as stated; a lemma length by length could be. Name the author on the page.
* Reid 1976, Discrete Math. 15, 163-174: **not read** (record only). His conjecture as summarised: path maximum, and unique, for n >= some N <= 12.
* Average number of different lengths of a given tree, or expected number of distinct edge labels under a random numbering: nothing found in two searches (not found is not absent).
