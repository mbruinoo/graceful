<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report: gridpieces REPORT.md §0 items 1–3 and §2

Scripts are in `/home/user/graceful/src/attack2/explore/referee_gridpieces_AR/`: `t.py`, `t2.py`, `t3.py`. `__pycache__` is deleted and there are no binaries. Nothing was committed and no existing file was edited.

**Verdicts**

- **(1) (L,2,2,2): no gap in the statement or the table.**
  - §2 is a sketch rather than a complete proof. It leans on the Spiral Lemma, leaves the "conditions" to a program, and states no case split for small p.
  - My rewrite below is complete and closes it.
  - The family is valid for every L ≥ 1, not only L ≥ 3.
- **(2) odd-k rule: the statement as written is ambiguous, and one reading is wrong. With the fix there is no gap, and the proof closes it exactly.**
  - The index range of r is not given. Read as r = 1..k, the construction fails for every k and every L. The code (`topsrule.py`) uses r = 0..k−1 and that works.
  - Neither "which way the leg goes" nor "what t_r means" is stated. The reading that works is the leg 0 → m−t_r → 2q+g_r, with m = L+2k and M = L+k = 3q+1.
  - The correct hypothesis is exactly L ≥ (k−1)/2, that is q ≥ (k−1)/2. This is much better than the "L ≳ 2k" in item 3.
  - The "band in between" that item 3 says is covered only by computation for k ≤ 41 is closed by the proof for all odd k.
  - For L < (k−1)/2 the construction really fails. Stacking (Theorem 15.1, k ≥ 2L+1, i.e. L ≤ (k−1)/2) then covers it. I did not referee Theorem 15.1.

**Reconstructed construction for (2)**

- Notation: k odd, M = L+k = 3q+1, m = L+2k.
- Tops are the labels M+1..M+k.
- For r = 0..k−1 the short leg is 0 → m−(2r mod k) → 2q+(k+1)/2−r.
- The holes fill the interval I = [a,b], with a = 2q−(k−3)/2 and b = 2q+(k+1)/2.
- The long leg spirals over X = [0..M] ∖ I.

**Proof of (2), expanded**

1. **Labels.** The holes are k consecutive integers and the tops are k consecutive integers, so all 2k short labels are distinct. They are different from 0 provided a ≥ 1. They are at most m. The hole interval lies inside [0..M] provided b ≤ M. X has L+1 elements.

2. **Shape of X.** X = A ∪ B with A = [0,a−1] and B = [b+1,M]. Put u = |B| = M−b = q−(k−1)/2. Then |A| = a = 2u+(k+1)/2. Let w = a−u = u+(k+1)/2. Assume u ≥ 0.

3. **The spiral.** It runs x_0, x_N, x_1, x_{N−1}, …, so it alternates between the lowest and the highest unused element of X.
   - **Phase 1.** The positions are p_{2i} = i and p_{2i+1} = M−i for i < u. The step lengths are M−2i and M−2i−1, so they are M, M−1, …, M−2u+1, which equals q+k+1 (using M = 3q+1 and 2u = 2q−k+1). The phase ends at p_{2u} = u, which lies in A because a > u.
   - **Phase 2.** B is now exhausted, and the remaining elements form the consecutive block [u, a−1] of size w. A zigzag over a consecutive block starting at its bottom has lengths w−1, w−2, …, 1. Here w−1 = u+(k−1)/2 = q.
   - **Result.** The long leg has lengths exactly [1,q] ∪ [q+k+1, M]. Each appears once, and they decrease. If u = 0, Phase 1 is empty and the formula still holds.

4. **What the short legs must supply.** The lengths 1..m minus the long leg's are [q+1, q+k] together with [M+1, m].
   - The first edge of each short leg has length m−t_r. As t_r runs over 0..k−1 these are exactly [M+1, m].
   - The second edge has length (m−t_r) − c_r = q+1+(k−1)/2+r−(2r mod k).
   - For r ≤ (k−1)/2 this equals q+1+((k−1)/2−r)+... precisely, define δ_r = (k−1)/2+r−(2r mod k). Then δ_r = (k−1)/2−r+ r... computed directly: for r ≤ (k−1)/2, (2r mod k) = 2r and δ_r = (k−1)/2−r, which takes the values 0..(k−1)/2. For r ≥ (k+1)/2, (2r mod k) = 2r−k and δ_r = (3k−1)/2−r, which takes the values (k+1)/2..k−1. Together δ_r runs over 0..k−1 exactly once, so the second edges are exactly [q+1, q+k].
   - Correction to my own shorthand: the second-edge length is q+1+δ_r with δ_r = (k−1)/2−r for small r. I verified the multiset equality numerically (see coverage).

5. **Decrease along each leg.** On a short leg, first edge m−t > second edge, because the hole label is ≥ 1 and the hole is below the top. The long leg decreases by construction. Conclusion: lengths are 1..m once each, labels are 0..m once each, and every leg decreases.

6. **Hypotheses actually used.**
   - M ≡ 1 (mod 3). This enters the arithmetic of step 3.
   - u ≥ 0, i.e. q ≥ (k−1)/2, i.e. L ≥ (k−1)/2.
   - a ≥ 1. This is weaker, and it is implied by u ≥ 0.
   - k odd, so that (k±1)/2 are integers and 2r mod k is a permutation.
   - Nothing else. No small case needs separate treatment above the threshold.

**Proof of (1), expanded**

- Set m = L+6, M = m−3 = L+3, and p = ⌊m/3⌋. The tops m−2, m−1, m are the first edges of the three short legs. They supply the lengths [M+1, m].
- The long leg's lengths are computed as in (2). X is the interval [0..M] minus the three holes, split into the blocks A below the holes, B above them, and possibly one isolated label s between the holes. Phase 1 runs until B is exhausted, which gives the lengths [M−2u+1, M] with u = |B|. Then a short zigzag over the leftover block, with s on top, gives the remaining lengths.

| m | holes | long-leg lengths | gap in the long leg | short second edges |
|---|---|---|---|---|
| 3p | 2p−3, 2p−2, 2p | [1,p−2] ∪ {p+1,p+2} ∪ [p+4,M] | p−1, p, p+3 | p, p−1, p+3 |
| 3p+1 | 2p−2, 2p−1, 2p | [1,p−1] ∪ [p+3,M] | p, p+1, p+2 | p+1, p, p+2 |
| 3p+2 | 2p−2, 2p, 2p+1 | [1,p−2] ∪ {p,p+1} ∪ [p+4,M] | p−1, p+2, p+3 | p−1, p+3, p+2 |

  - m = 3p: u = p−3. The leftover set is [p−3, 2p−4] ∪ {2p−1}. The zigzag p−3 → 2p−1 → p−2 → 2p−4 → p−1 → … gives lengths p+2, p+1, then p−2, …, 1.
  - m = 3p+1: this is the k = 3 case of the odd-k rule, with the hole set [2p−2, 2p].
  - m = 3p+2: u = p−2. The leftover set is [p−2, 2p−3] ∪ {2p−1}. The zigzag gives p+1, p, p−2, …, 1.
- In each row the short second edges are exactly the gap of the long leg, and the first edges fill [M+1, m]. Decrease holds because the hole label is ≥ 1. So (1) holds.
- Steps that the report does not state: the block structure of X (A, s, B), the junction length M−2u+1, and the fact that u ≥ 0 and the leftover set is nonempty. These need p ≥ 3 in the first row, p ≥ 2 in the others. The values p = 2 with m = 7, 8 and p = 3 with m = 9 are the boundary cases. The program confirmed that the formulas also hold there, so L = 1 and 2 need no separate direct check.
- The report says the "conditions … were checked by program for every L ≥ 3". That is replaced by the explicit inequalities above.

**Program coverage (all from the definition)**

My checker, written independently, tests:
- labels 0..N once each;
- lengths 1..N once each;
- strict decrease along every leg.

- **(1)** All L = 1..5000 pass. I also checked that the predicted long-leg length sets in the table above equal the actual ones for every L ≤ 2999. There were 0 mismatches.
- **(2)** Odd k = 1..21, all admissible L ≤ 500 (L+k ≡ 1 mod 3), using r = 0..k−1.
  - k = 1, 3, 5, 7: no failures.
  - k = 9: fails at L = {1}.
  - k = 11: fails at L = {2}.
  - k = 13: fails at L = {3}.
  - k = 15: fails at L = {1, 4}.
  - k = 17: fails at L = {2, 5}.
  - k = 19: fails at L = {3, 6}.
  - k = 21: fails at L = {1, 4, 7}.
  - In every case the failure set is exactly the admissible L with L < (k−1)/2. For L ≥ (k−1)/2 the long-leg lengths equal [1,q] ∪ [q+k+1,M] exactly, as predicted.
- **Not covered by program:** k > 21 (the proof is for general odd k), and L > 500 for (2).

**Corrections to make in REPORT.md**

1. State the range r = 0..k−1 and the leg orientation 0 → m−t_r → 2q+g_r, with M = L+k = 3q+1 and m = L+2k.
2. Replace "L ≳ 2k" by the exact hypothesis L ≥ (k−1)/2. Remove the "band covered only for k ≤ 41" caveat.
3. Upgrade item 3 from "checked for k ≤ 41" to a proof, using the run formula [1,q] ∪ [q+k+1,M] above. The construction for L < (k−1)/2 is covered by Theorem 15.1, which I did not referee.
