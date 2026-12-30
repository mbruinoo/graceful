# Referee A, first pass: the short proof of the bound (30 Dec 2026)

Read: `notes/proofs/short_B_30dec.md` (the final target; it contains the theorem of `bound_B_30dec.md`, whose
swap lemma, constants and section 6 were also read). The author's check programs were not opened.

| part | verdict |
|---|---|
| swap lemma (section 2) | **stands** |
| constants: 5·10⁴, 144, 576·g | **stands** |
| section 6, including steps 3-4 for every finite abelian group | **stands** |
| sums in sections 2 (Erdős–Ginzburg–Ziv for products), 4 and 5 | **stands** |

No gap found, no repair needed. `bound_B_30dec.md` section 7 (the older sums text) was not judged.

## Swap lemma
Checked line by line. Each full value f rules out at most β indices j by the first condition and β′ by the second;
(β+β′)·D/(β+β′+1) < D, so a good j exists and is not i. Both new differences occurred at most K−2 times, so they
end at most K times even when equal; z₀ loses at least one, so the total excess over K strictly falls. The multiset
of y is kept, hence so is the sum of the differences (used in step 5 of section 6).
Program (`swap.py`): the repair run 30000 times on lopsided lists over Z_k, never stuck, excess asserted to fall at
every swap; brute force on 7500 small cases never needs more than β+β′ (100 need more than max(β,β′)).
Control: with threshold K = max β the step gets stuck, 2214 of 3000.

## Constants
Recomputed: (T3) gives q ≥ 8ck·ln(8k²), hence 144; Δ₅ ≤ 0.00664 W, Δ₆ ≤ 0.00775 W; Bernstein exponents ≥ L with
B = 1 and B = 2; 4Δ+6 ≤ 0.02657 W < W/36; pattern means W/(72g) and W/24 − g/k; 576·g from W/(576g) ≥ ln(16gk²);
3.5Δ+5.5+12g ≤ 0.0275 W; g < 0.73 L; the third term first exceeds the first at g = 85. Table of `bound_B` agrees
(rounded up). `const.py` runs the g = 1 conditions for k ≤ 10⁵ and powers of ten to 10³⁰: all hold. The group
conditions were recomputed by hand only.
The tightest is W/5000 ≥ 10L (equality at 5·10⁴); it asks for more than the union bound needs.

## Section 6 and the group steps
By hand: merging keeps the edge values outside I independent and uniform; (C) and its coefficients (0, −1 for sums;
−8, −1, −3 for differences); the excess ranges; J exists on the tree a → a − e_i (degree ≤ g+1); a value is used at
most 7g+1 ≤ 12g times; tops occur at most 5 times per type; (★); parities of t_i; 2(Z − Σz) = 0; full tops minus
half tops is (d/2)e_i up to sign; the trade keeps values used and every t_i, so it does not disturb the earlier
choices; leftovers in every class, class 0 included, have size a multiple of k and sum 0.

Programs (all recount from the definition; one labelling per tree; the probability bounds are not measured):
* `whole.py` (differences, the construction of `bound_B` sections 5-6), k = 2..9, up to 3.5 million nodes, seven
  trees each: all k-gracious. Controls: (C) violated, wrong number of moves (even and odd k), a single class h = 0:
  all fail.
* `groups.py whole` (sums) on Z2×Z2, Z4, Z6, Z2×Z3, Z2×Z4, Z2×Z2×Z2, Z3×Z3, seven trees each at the theorem's
  size (path, long legs, subdivided random tree, two combs with few leaves, k−1 leaves at every spine node,
  random recursive tree): 49 of 49 A-cordial.
* `groups.py pairs` (steps 3-4 alone): 4611 random excesses satisfying (C) in 26 groups up to 64 elements
  (Z2^6, Z4×Z4, Z8×Z8, Z3×Z3×Z3, Z5×Z4×Z3 ...), all right.
* Controls: one cycle choice flipped fails every time it applies (2611 of 2611); never using the half cycle fails
  1578 of 4611; dropping the parity cycle fails 717 of 4611 (where it passes, it was not needed).
* `groups.py small`: paths of 4 and 5 nodes are not Z2×Z2-cordial, as the file quotes; 6 nodes is.

Outputs: `work_bound_short/*.out`.
