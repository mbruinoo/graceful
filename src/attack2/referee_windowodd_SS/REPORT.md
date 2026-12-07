<!-- Helper hand-back, saved verbatim by the coordinator. -->

The argument works for any solution σ of CP(m−1, v+3), not only the stored one.
**Family T1(m), m even: No gap found.**

## Frame lemma, checked by hand
- **Label count.** X = [m+1, B] has t labels. The region is B+[1, R] = [m+t+1, m+4t+6]. Together they are exactly [m+1, m+2k], with k = 2t+3. There are k legs: 2t from P plus 3 gadget legs.
- **Leg labels, relative to B.**
  - Difference legs give P and D.
  - Sum legs give inner β(p)+B+R+1−p = B+μ(D(p)), so μD, with the outer β(p) in X.
  - Gadget legs give {a, b, c} and {a+b+B, b+c+B, c+a+B}.
  - The hypothesis "Γ, P, D, μD tile [1, R]" (sizes 6+3t = R) makes all labels distinct and in range. It also forces the D's to be distinct and ≥ 1, and the gadget labels to be distinct and inside [1, R]. So the gadget cannot collide with anything, because that is part of the hypothesis.
- **Inners and d's.** The d's of the difference legs are all of X, since β is a bijection. The d's of the sum legs are μP, which equals P because P is μ-symmetric. The gadget d's are b, c, a. The inners are D, μD and the three gadget sums. This is the same tiled set.
- **Inequalities.**
  - Difference leg: d = β(p) ≤ B < B+D(p).
  - Sum leg and gadget leg: inner = outer + d > d, and |inner − outer| = d.
- **The condition a+b+c = 2t+7−m.** It gives b+c+B = R+1−a = μ(a), and the same for the other two, so Γ is μ-symmetric. Strictly, the proof never uses it; the tiling hypothesis alone suffices. It is the natural way to make that hypothesis satisfiable.
- **Orientation of the sum legs.** The written legs (outer β(p), d = B+μ(p), inner = sum) match the definition, which only constrains inner and d. They also match the code's (inner, outer) tuples, including the gadget's (a+b, a).

## Family G, checked by hand
- **Parameters.**
  - t = 2m+v, B = 3m+v, R = 6m+3v+6.
  - a+b+c = 1+(m+1)+(2m+2v+5) = 3m+2v+7 = 2t+7−m.
  - Γ = {1, m+1, 2m+2v+5, 4m+v+2, 5m+3v+6, R}, and it is μ-closed.
- **Bottom wing.** D = 2+i, which is [2, v+3]. X-image [m+1, m+v+2]. P = {m+3, m+5, …, m+2v+5}, step 2.
- **Top wing.** μ(m+3+2i) = 5m+3v+4−2i. D = 2m+2v+4−i, which is [2m+v+3, 2m+2v+4]. X-image [3m−1, 3m+v].
- **Core.**
  - P = [2m+2v+6, 4m+v+1], which is μ-symmetric.
  - X-image [3m−1−n, 3m−2] = [m+v+3, 3m−2].
  - D = (i+σ(i)) + 2v+6−m.
- **CP parameters.** For CP(m−1, v+3): n = 2m−v−4 matches, and c = 2m−v−3.
  - The sum interval [m−v−2, 3m−v−4] shifts to [v+4, 2m+v+2].
  - The comb {2m−2v−5, …, 2m−1} shifts to {m+1, m+3, …, m+2v+5}, which is Γ's m+1 together with the bottom teeth.
  - Range: h = m−1 ≥ 2 and s = v+3 ≤ m = h+1, both exactly because v ≤ m−3, and s ≥ 3 ≥ 0. Also n ≥ m−1 ≥ 2.
- **Tiling.**
  - L = [1, 2m+2v+5] has size 3 + 3(v+2) + n = 2m+2v+5, as required.
  - The middle block is the core P, which is non-empty.
  - μL = [4m+v+2, R].
  - Every D lies in L. The teeth lie in L, and their mirrors (the top-wing P) lie in μL.
- **Sizes.** |P| = 2(v+2) + n = t. The X-images have sizes v+2, n, v+2 and cover [m+1, B].
- **Edge cases.**
  - v = 0 and v = m−3 are fine: at v = m−3 the core image is [2m, 3m−2] with n = m−1.
  - m = 3 (v = 0): CP(2,3) is the identity case.
- **Independence from σ.** Nothing uses σ beyond the CP property.
- **Coverage.** k = 4m+3+2v for 0 ≤ v ≤ m−3 gives 4m+3, …, 6m−3, as claimed.

## Family T1, checked by hand
- **Parameters.**
  - t = 3m−2, k = 6m−1, B = 4m−2, R = 9m.
  - Gadget sum: 1+(m+2)+4m = 5m+3 = 2t+7−m.
  - Γ = {1, m+2, 4m, 5m+1, 8m−1, 9m}, which is μ-closed.
- **Bottom wing.** D = [2, m+1]. X-image [m+1, 2m]. P = the odd numbers m+3..3m+1, odd because m is even.
- **Core.** D = m+2+2i = {m+4, …, 3m−2}. X-image [2m+1, 3m−2]. P = [4m+2, 5m−1], with μ(4m+2) = 5m−1.
- **Top wing.**
  - The D values are the odd numbers 3m+3..4m+1 (these are 4m+1−2j, odd for even m) and the even numbers 3m..4m−2.
  - The X-images are the odd and even parts of [3m−1, 4m−2].
  - The P values are ≡ 2 (mod 4) and ≡ 0 (mod 4), together the even numbers 6m..8m−2. That is μ of the teeth: μ(m+3+2i) = 8m−2−2i.
- **Covering.**
  - X is covered: [m+1, 2m] ∪ [2m+1, 3m−2] ∪ [3m−1, 4m−2] = [m+1, B].
  - |P| = m + (m−2) + m = t.
  - L = [1, 4m+1] has size 3 + (3m−2) + m. Every interval and parity claim in the report checks out.
- **m = 2, worked by hand.** The core is empty, "m+4..3m−2" is empty, 3m = 6 is a top-wing D, and 4m = 8 is in Γ; tiling L = [1, 9] works. m = 4 also checks.

## Code versus the written construction
I rebuilt both families from the report text alone, without importing the builders. As multisets of (inner, outer) they are identical to `G_legs` and `T1_legs` for every case run: 0 mismatches. `famg.py` calls `cp_solve(m-1, v+3)`, which matches the written parameters.

## Corrections (wording only, no effect on the proofs)
1. **Frame lemma, last bullet.** "b+c+B = R is the top label" holds only when a = 1. In general b+c+B = μ(a). Both families have a = 1, so they are unaffected.
2. **Frame lemma, scope.** It should say that the frame lemma does not need a+b+c = 2t+7−m: the tiling hypothesis alone implies everything, including that the gadget labels do not collide. The condition only makes Γ μ-symmetric, which the tiling forces anyway.
3. **Family G notation.** The teeth "{m+3, …, m+2v+5}" should say "step 2". The tiling paragraph implies it, but it is not stated.

## What I ran
Everything is in `/home/user/graceful/src/attack2/referee_windowodd_SS/ref.py`, run as `python3 ref.py 300 9`. It has its own checker written from the definition: leg count, labels = [m+1, m+2k] once each, inners and d's = [m+1, m+2k] once each, |inner − outer| = d, and d < inner.

| Run | Range | Blocks | Failures | Mismatches with the code |
|---|---|---|---|---|
| G with the stored σ | 3 ≤ m ≤ 300, all v | 44,551 | 0 | 0 |
| T1 | even 2 ≤ m ≤ 300 | 150 | 0 | 0 |
| G with other CP(m−1, v+3) solutions | m ≤ 9, all v | 29,379 | 0 | — |

The last run used every CP solution found by backtracking, capped at 20,000 per cell. The cap was hit only at m = 9, v = 0; elsewhere all solutions were tried, e.g. 2,020 at m = 8, v = 0. This agrees with the hand finding that the proof is independent of σ.

No __pycache__ is left anywhere under `src/attack2`. I wrote no files outside the referee folder.
