<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee BE: window coin bound, leaf lemma, Theorem R (`unify/REPORT.md` §1, §4)

I was not allowed to write REPORT.md, so the full report is below. The test program is at `/home/user/graceful/src/attack2/explore/referee_window_BE/brute.cpp`; it is uncommitted and I edited nothing else.

**Verdicts.**
- **Window bound (§1.2): GAP, in an edge case only, plus WORDING.** The inequality is correct. The side condition `a ≥ J` fails when there are no legs of length ≥ 2. Smallest counterexample: `m = 1` with one leaf (label 2, length 2), where `J = 2 > a = 1`. Fix: assume `k′ ≥ 1`, or use `J = max(0, min(N, m+1) − k′)`. Once the fix and the expansions below are in, I find no gap.
- **Leaf lemma: NO GAP FOUND.**
- **Theorem R: NO GAP FOUND** (WORDING notes below).

## (a) Window bound

**§1.1** restates the README correctly. The leaf price `a ≥ ⌈(D(2m+1−k′) − E·O′)/(D+E)⌉` follows from the coin bound by substituting `k = a+k′` and `O = a+O′`. Its three special cases and the `m = 3` example (18 ≤ 4a − 6) check out.

**Step 1.** Labels are in `[m+1, m+N]`, so a non-first edge has length ≤ N−1. The step needs `N ≥ m+1`, and this holds whenever `k′ ≥ 1`: a leg of length ≥ 2 has a non-first length ≥ m+1, so N−1 ≥ m+1. In that case the top m+1 lengths `N … N+m` are first lengths, and since first length = first label, the labels `N … N+m` are first labels. In ranks these are `N−m … N`. Each first label lies on a different leg, so at least `J_t = max(0, min(N−t, m+1) − k′)` leaves have rank above t. The indexing is consistent. When `k′ = 0` and `a ≤ m`, `J_t` itself is still right, but `J_0 = a ≠ J`, which is the gap above.

**Step 2 (too compressed, but correct).** It should say:
- A leg of length ℓ has coin profile `f_ℓ(j) = min(4j, 2ℓ−1)` (README (ii)).
- Its increments are `4^{⌈ℓ/2⌉−1}` followed by `3` (ℓ even) or `1` (ℓ odd); a leaf has the single increment `1`.
- Ranks ≤ t hold exactly t labels. At most `a − J_t` of them are leaves, and each such leaf carries 1 coin.
- Each `f_ℓ` is concave, so the maximum of `Σ f_{ℓ_i}(j_i)` subject to `Σ j_i = t` is the sum of the t largest increments. That sum is `U_t`, and `W_t ≤ U_t` follows. ∎

**Step 3 (Abel summation).** `Σ_r c_r·r = Σ_{t<N}(2N−k−W_t)` and `m(N−k) = N(N+1)/2 − Σ c_r·r`. Correct.

**Step 4.** H = (N−k−E)/2 is the README ladder count; it is never defined in the report. P must be summed over ℓ ≥ 2 only: with ℓ = 1 included, each leaf would contribute −1. (`common.py` already sums over ℓ ≥ 2; only the statement in the report omits it.) With that reading, `P + k′ = Σ_{ℓ≥2} n_ℓ⌊ℓ/2⌋ = (N−k+E)/2`, so the sequence has length N. I checked both ranges:
- For `t ≤ N−m−1`, `J_t = J`, and `U_t` is a prefix of the sorted sequence `4^H 3^E 1^{O−J} 0^{P+k′}`.
- For `t = N−m−1+i`, `J_t = max(0, J−i)`, and `U_t = 4H+3E+O−J+min(i, J)`.

Both agree with the stated sequence. Moving J ones up by P places gives `Σg′r = Σgr + JP`, and the stated inequality follows. The sequence needs `O ≥ J`, which `a ≥ J_0` supplies.

## (b) Leaf lemma and Theorem R

**Leaf lemma.**
- *If:* put a leaf on each free label of `[m+1, m+a+N′]`.
- *Only if:* a leaf has label = length. The leaf set F is therefore removed from both the label set and the length set, so the remaining legs have label set = length set = the complement of F.

**Cone.** Fix the matching, the signs and the order. Then:
- the lengths are linear in the labels;
- matching a label to a length is a homogeneous linear equality;
- signs, strict decrease and strict order are homogeneous strict inequalities.

So the skeletons with that pattern are the integer points of a relatively open rational polyhedral cone C. Within this pattern the ratio is `x_top/x_bot`. On `cl C ∩ {x_bot = 1}` this polyhedron is pointed, because order plus `x_bot = 0` forces 0. So the LP minimum is attained at a rational vertex y.

**WORDING.** The proof should state the following:
- ρ is the minimum of these LP values over the finitely many patterns. Rational points are dense in C and the ratio is scale-free, so this minimum equals the infimum over skeletons. In particular ρ is rational and attained in the closure.
- The pattern chosen is one that attains ρ.
- Skeletons always exist: take zigzags `c_i·(ℓ, 1, ℓ−1, 2, …)` with fast-growing `c_i`. So ρ < ∞.

**ty + z.** Write `ty + z = (t+1)·(t/(t+1)·y + 1/(t+1)·z)`. The inner point lies in C, since a segment from the closure to the relative interior stays in the relative interior. Hence `ty + z ∈ C`. It is integral because `q | t`. Its least entry is `t + z_bot ≥ m+2`, because the order is weakly kept on the closure. Its largest entry is ≤ `(m+q)ρ + max z`, which gives `C_r = qρ + max z − N′`.

## (c) Independent test

`brute.cpp` is an exhaustive DFS written from the definition, for `m ≤ 3`, legs of lengths 1–4 including leaves, `N ≤ 14`.
- **Cases:** 960 count vectors; 775 have a block.
- **Window bound:** it excludes an existing block only in the 6 pure-leaf cases `k′ = 0, a ≤ m` (the gap above). There are no other violations, and the coin bound is never violated.
- **Closed form vs prefix-sum form:** they agree on every vector except those 6. My `J_t`-based prefix form accepts them.
- **Step 2 directly:** enumerating all 318,687 blocks (up to the order of equal legs), `W_t ≤ U_t` holds for every t.
- **Exceptions:** the window-bound exceptions found here are m=0: (0,2,0), (1,0,1) and m=1: (0,1,1), matching the report. At m=3, (2,0,2) has no block at the window price within `N ≤ 14`, which is consistent.
