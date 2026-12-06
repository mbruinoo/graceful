<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee TT report on bp5 (`src/attack2/explore/bp5/REPORT.md`)**

**Verdict: no gap found in any of the five items.** The claim holds: for every J ≡ 3 (mod 4) with J ≥ 19, every J ≡ 2 (mod 4) with J ≥ 14, and every M ≥ 2, S(J,3,M) has a centre-0 growth placement. The chain is: frame (bp4 Lemma F or the new Lemma F2), then the index reduction, then Lemma C5 (or a single solution), then bp3 Lemmas B and A, then BP_J with the Family 3 or Family 4 top, then Lemma 22.22, then Lemma 22.1. I have three wording notes and one caveat; none of them affects the result.

I wrote my own code (no bp3, bp4 or bp5 code, and no earlier referee's code). Everything is in `/home/user/graceful/src/attack2/referee_bp5_TT/`:
- `tt_sets.py`
- `tt_frame.py`
- `tt_cert.py`
- `tt_negctl.py`
- `tt_tree.py`
- `tt_run.py`
- `tt_tree_negctl.py`
- logs: `tt_*.log`

There are no binaries and no `__pycache__`. I did not edit anything in bp5, README.md, CLAUDE.md, INTUITION.md or LOG.md. Running bp5's scripts briefly created a `__pycache__` in bp5; I deleted it.

---

**(1) Lemma F2 (frame E, J = 2k, k = 2K+1 odd, k ≥ 7): no gap found.**

I redid every step by hand.

- **Cells.** In order, [1,4k] is: {1,2}, P = {3,4,5}, 6, 7, 8, [9,k+3], k+4, k+5, [k+6,4k−6], Q = 4k−5, 4k−4, [4k−3,4k].
  - The domino runs have lengths 2, k−5, 3k−11 and 4. All are even, and all start at odd cells.
  - That gives 2k−5 dominoes, so 2k−2 = J−2 pairs.
- **Minima.** The minima are 1, 3, 6, 7, odd[9,k+2], k+4, odd[k+6,4k−7], 4k−5, 4k−3 and 4k−1. This is exactly B0 = {1,3,6} ∪ odd[7,4k−1]. Every leaf is above its minimum.
- **Shifts.** T = H − J = {−(k+1)} ∪ [−(k−1),−2] ∪ [0,k].
  - −6 ∈ T needs k ≥ 7. k−3 ∈ T needs k ≥ 5. −(k−2) ∈ T needs k ≥ 4.
  - −6 = −(k−2) only at k = 8, which is excluded because k is odd.
- **Images.** The removed images are {0,2,3,4,5,6,k+4,2k+2,3k−2,4k−4}. What is left is M′ = [7,k+3] ∪ [k+5,2k+1] ∪ [2k+3,3k−3] ∪ [3k−1,4k−5] ∪ [4k−3,4k].
  - The run lengths are k−3, k−3, k−5, k−3 and 4. All are even, so each run has exactly one domino tiling.
  - Every domino image is a consecutive pair, so the target dominoes are forced.
- **Theorem 20.8 Family 4** (checked in the README itself): J = 4r+2, k = 2r+1, r ≥ 2. Its H is {k−1} ∪ [k+1,2k−2] ∪ [2k,3k], as the report says. Hub J has no first leaf and hub J+1 has two, as BP_J requires. F2's k ≥ 7 means r ≥ 3, which is inside the family's range.
- **bp3 Lemma B for J = 2k, k ≥ 3.** I re-derived the s-values ([1,2k−1] ∪ {2k+1}), the w-values ([0,2k−1]) and s + w = b. Nothing in the proof needs k odd.
- **bp3 Lemma A.** Earlier referees checked it only against Family 3. The statement in bp3 is general: shifts are T = H − J, hub J gets the 3-cell part, and hub J+1 gets the single cell. The direction used, (I)+(II) ⇒ BP_J, needs nothing about Family 3. I re-derived it for Family 4: {φ}+J = {J} ∪ [J+2,3J] is disjoint from S′ = [1,J−1] ∪ {J+1}, and their union is [1,3J].
  - **Note:** the README's summary of Theorem 22.26 writes the shift set as "[−k,k]∖{0,1}". That is the odd-J case only. For even J it must read T∖{0,1} with T = H − J.
- **Brute force** (`tt_frame.py`): for every K = 3..1500 (J2) and K = 4..1500 (J3), my script computes the cells, partition, B = B0, shift membership and distinctness, and the even runs of M′.
  - At K = 4 (J = 19, k = 9), bp4 Lemma F's frame also passes, although bp4 states the lemma only for k ≥ 11. The J = 19 single solution therefore uses the frame slightly outside the stated range. This is harmless, because that case is checked in full anyway.

**(2) Index reduction, kind J2: no gap found.**

I derived all five sets by hand, using u = (b−1)/2, anti shift t = 2d−1, aligned shift t = 2d:
- U = {0} ∪ [4,K+1] ∪ [K+3,4K−2] ∪ {4K,4K+1}
- V_o = [K+3,2K+1] ∪ [3K+1,4K−1], from the even-start runs of M′
- V_e = [3,K+1] ∪ [2K+2,3K−1] ∪ {4K,4K+1}, from the odd-start runs
- D_o = [2−K,K+1]∖{0,1}: the odd shifts are odd[−(k−4),−3] ∪ odd[3,k]
- D_e = [−K−1,K]∖{0,−3,K−1}: the even shifts −(k+1), even[−(k−1),−2] and even[2,k−1], minus −6 and k−3

Sizes: |U| = 4K−3 = (2K−2) + (2K−1). All five sets match the report and kinds.py. `tt_frame.py` also recomputes them from the cells for K = 3..1500 and compares them with my own typed sets: they agree.

**(3) Lemma C5: no gap found.**

- **Is cert5's argument a valid proof? Yes**, with one step that should be stated.
  - For the interval sets, the end points are half-open (start, one past end). So adjacency is equality of two functions, and the covering count is constant between consecutive breakpoints. Equal order patterns therefore give equal verdicts.
  - For the step-2 displacement classes, cert5's one-line justification is too thin. The argument does go through: map class r to the lattice (x−r)/2. A set boundary a then becomes ceil((a−r)/2). Its order against a piece end e ≡ r is decided by comparing a with e, and the boundary case a = e−1 is caught because a+1 is in cert5's function list (offsets −2..3 on the set end points). So the order pattern plus the parity pattern does decide each class.
  - A block length n ≥ 1 for large i is covered, because s and s+n are both in the list.
  - The unstated step: cert5 *fits* the set end points as linear functions from i = 2..5. That the run structure stays fixed for all K ≥ K0 is true from the formulas (the gaps have constant width), but cert5 does not prove it. This is a soundness note, not a gap.
- **Odd slopes.** All 88 blocks have even slope for the displacement start (a_v − a_s − a_n). Only a_s and a_v are odd in places. So prove.py's parity split is also valid for these tables.
- **My own certificate** (`tt_cert.py`):
  - It substitutes i = 2i′+p for p = 0, 1, which makes every slope even and every parity fixed.
  - It walks U, V_o, V_e and each parity class of D_o and D_e, holes removed, by *identities* of linear functions in i′. Each step checks that the next piece starts exactly one past the end of the previous piece.
  - It requires every piece length ≥ 1 for all i′ ≥ 0, and a fixed order of holes and set intervals.
  - Such a chain is a partition for every i′ ≥ 0.
- **Results.** All four families, plus fam_Kodd and fam_Keven, give symbolic: True, and an exact independent check finds no failure for i = 0..600.
- **Negative controls.** I made 1144 single-entry perturbations of A–D (±1 on each of the six numbers, and flipping the part), plus 416 of fam_Kodd. Both checks rejected every one.
- The report's printed tables match the JSON row for row. The growth counts hold: 4 growing blocks per part in each family. fam_Kodd is exactly bp4's table with every slope halved.

**(4) Chain to the tree: no gap found.**

`tt_tree.py` builds everything from the definitions:
- the Family 3 and Family 4 tops, typed from the README tables, with all Theorem 20.7 hypotheses asserted;
- the frame and dominoes;
- (I) checked literally;
- B = B0, Lemma B's w, and the BP_J sums;
- the Lemma 22.22 core (c1 = J−1−w, c2 = b, c3 = h′+J−1, δ = J+e−h′);
- the Lemma 22.1 dealing.

It then checks the result against the tree definition: labels 0..m, lengths 1..m, the S(J,3,M) shape by BFS from 0, and lengths strictly decreasing away from 0 (Theorem 7).

Results (`tt_run.log`): 796 trees, 0 failures.
- Each family A–D: i = 0..40 and i = 60, 123, 250, 377, 500, at M = 2..5. That is J = 39..4039, 43..4043, 38..4038 and 42..4042.
- All 11 single solutions (J = 14, 18, 22, 26, 30, 34, 19, 23, 27, 31, 35) at M = 2..6. Also the extra single_J2_K9 (J = 38).

Negative controls (`tt_tree_negctl.log`): 1742 out of 1742 rejected. These were label swaps (automorphic swaps excluded), swapped pair shifts, and swapped w bypassing the BP_J check.

**(5) Coverage: no gap found.**

- J = 4K+3, K ≥ 4: K = 4..8 are the singles, odd K ≥ 9 is family A, even K ≥ 10 is family B.
- J = 4K+2, K ≥ 3: K = 3..8 are the singles, odd K ≥ 9 is family C, even K ≥ 10 is family D.

An enumeration up to J = 5000 found no J missed in either class.

**Wording notes**
1. "Extends Theorem 22.26 to all of J ≡ 2, 3 (mod 4), except J = 10 and 15" should also exclude J = 3, 6, 7 and 11.
2. As in (1): the J = 19 single uses bp4's frame at k = 9, below bp4's stated k ≥ 11. The frame does hold there, and the case is checked in full.
3. As in (1): the README's "[−k,k]∖{0,1}" phrasing of Lemma A should be generalised to T∖{0,1} with T = H − J before the even-J case is cited.

Caveat: the step "A and B share slopes in 19 of 25 rows" was not checked. It is cosmetic.
