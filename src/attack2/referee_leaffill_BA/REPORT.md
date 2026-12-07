<!-- Helper hand-back, saved verbatim by the coordinator. -->

optional example formula for p in Step 2 is wrong. Two wording points are also worth fixing (below). Nothing was committed.

**Re-derivation**

- **Reduction (*): correct.** The leg labels F ∪ S and the leaf labels X together make up exactly [m+1, m+N]. The lengths are X ∪ F ∪ D. So lengths = [m+1, m+N] exactly when D = S as multisets. (*) does not include the order condition |f−s| < f, which stays a separate requirement. The report's sentence "the block condition reduces to (*)" says slightly too much, but the condition is stated one line above it and the constructions all have f > s.
- **"Only if": correct, including the arithmetic.** Sum of |differences| over a perfect matching ≤ (sum of the top b) − (sum of the bottom b). The bottom b leg labels sum to at least B = b(m+1) + b(b−1)/2, and so does ΣS. Then 2m+b+1 ≤ m+a+2b−(b−1)/2 gives a ≥ m−(b−1)/2, i.e. 2a+b ≥ 2m+1. When b is even, 2a+b is even, so it rises to 2m+2. The bound covers legs with s > f too.
- **Step 2: correct.** Here b = 2j+1 and 0 ≤ j ≤ m−1.
  - S = [m+1, m+2j+1] and F = [2m+2+j, 2m+2+3j].
  - F lies above S because m+1 > j.
  - The leaves are m−j in number, and the top label is 2m+3j+2 = m+N.
  - At j = m−1 there is exactly one leaf, label 3m.
- **Step 3: correct.** Here b = 2j+2 and 0 ≤ j ≤ m−1.
  - F = [2m+2+j, 2m+4+3j] minus the hole 2m+3+2j, which lies inside that range.
  - F lies above S because m > j.
  - Leaves: m−j−1 in the gap plus the hole, so m−j in all. The top label is m+N.
- **Coverage: correct.** The least a is m−j for both b = 2j+1 ≤ 2m−1 and b = 2j+2 ≤ 2m, and 0 for b ≥ 2m+1. b = 2m+1 is Step 1 (j = m), b = 2m is Step 3 with j = m−1, and m = 1 needs only j = 0. Step 0 adds a leaf at the new top label m+N+1, which is a new label and a new length. Theorem 15.1 gives b ≥ 2m+1 with a = 0, matching the README.
- **CP citations: correct, and the sum sets match exactly.**
  - CP(j,0): n = 2j+1, c = 2j+2, sums [j+2, 3j+2]. Shifting both index and value down by 1 subtracts 2 from each sum, giving [j, 3j].
  - CP(j+1,1): n = 2j+2, c = 2j+3, band [j+2, 3j+4] minus the comb {2j+3}, which shifts to [j, 3j+2] minus {2j+1}.
  - Both satisfy the band theorem's hypotheses, h ≥ 1 and 0 ≤ s ≤ h+1. The j = 0 cases (identity, and CP(1,1) = identity) also check out.
- **Optional formula in Step 2: wrong.** p(i) = (j + i(j+1)) mod (2j+1) fails for every j from 1 to 29 (all tested). At j = 1 it gives p = (1,0,2), whose sums are 1, 1, 4.
  - Correct replacement: p(i) = (j+i) mod (2j+1). Its sums are j, j+2, …, 3j for i ≤ j and j+1, …, 3j−1 for i > j.
  - Another that works: p(i) = (j + ij) mod (2j+1).
  - A matching closed form for Step 3 (n = 2j+2): p(i) = 2j−2i for i ≤ j, and 4j+3−2i for i > j. Its sums cover [j, 3j+2] minus {2j+1}.
- **Corollary: correct.** The block's labels and lengths are m+1…m+N, hung at v = 0, so they are disjoint from the old 0…m and 1…m and the result is graceful. The case a = 0 gives Corollary 15.5, and b = 1 gives a ≥ m. Minor: the Corollary should say m ≥ 1 and b ≥ 1, as the theorem does.

**Own checker** (in `/home/user/graceful/src/attack2/referee_leaffill_BA/`; binaries and `__pycache__` removed)

- **`brute.cpp`, mode 0.** Searches every second-label set S, every bijection onto the differences, and both signs f = s ± d, then re-checks each block it finds from the definition. Run for every m ≤ 6, 1 ≤ b ≤ 2m+3, 0 ≤ a ≤ m+2: 425 cases, 0 disagreements with the inequality.
- **`brute.cpp`, mode 1.** Does not use (*): it searches directly over disjoint (f,s) pairs with distinct lengths. Run for m ≤ 5 with N ≤ 22: 245 cases, 0 disagreements. Every case where the inequality says no block exists has N ≤ 4m ≤ 20, so all of them for m ≤ 5 were checked without relying on (*).
- **`construct.py`.**
  - Builds the Step 2 and Step 3 blocks for the least a and the two values above it. It uses my closed-form CP solutions, first checked in the README's own 1..n convention against the band-minus-comb definition, and for m ≤ 14 also my own CP search solver. j = 0 uses the identity.
  - Every block was checked from the definition: 44,508 blocks for m ≤ 120, all valid.
  - It also confirms the report's optional formula fails, and lists the affine formulas that work.
- Run with `g++ -O2 -o brute brute.cpp && ./brute 6 0 && ./brute 5 1 22`, then `python3 construct.py 120 14`.

**Corrections to make in REPORT.md**

1. Step 2: replace the example with p(i) = (j+i) mod (2j+1).
2. Optionally add the Step 3 closed form above.
3. Optionally say "(*) together with |f−s| < f".
4. Optionally state m ≥ 1 and b ≥ 1 in the Corollary.
