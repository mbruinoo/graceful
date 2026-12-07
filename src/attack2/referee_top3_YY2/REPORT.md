<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee report: top blocks of legs of length 3 (`src/attack2/explore/top3/REPORT.md`)

Summary: all three claims stand. N3 has one step that is asserted rather than shown ("the other three types cannot be tight"). The repair is one line and is written out below. I found no errors in F2 or in HI. Two side notes: the plain-stacking window reduction is unconditional, and there is a smaller perfect ladder than the ones the report lists.

## N3 (lower bound k ≥ 2m+1, and the equality case)
**No gap found in the bound. Gap found in the equality case: one step is asserted, not proved. It is trivial, and the repair is below.**

**The identity.** On every leg L1 = x1, so the set {x1} equals the set {L1}. The complement of that set in [m+1, m+3k] is therefore both the multiset {x2, x3} and the multiset {L2, L3}. So Σ(x2+x3) = Σ(L2+L3), which gives Σ D = 0. Correct.

**The four direction types.** No two consecutive labels are equal, so up/down at each of the two steps gives exactly four types. The list is complete.
- **Up-up** (x1 < x2 < x3): D = x1 + x2. min = x1 and max = x3. D − (3x1 − x3) = x2 + x3 − 2x1 ≥ 3.
- **Up-down** (x2 > x1, x3 < x2): L3 < L2 means x2 − x3 < x2 − x1, so x3 > x1. Hence min = x1 and max = x2. D = x1 + 2x3 − x2, and D − (3x1 − x2) = 2(x3 − x1) ≥ 2. The use of L3 < L2 is correct.
- **Down-up** (x2 < x1, x3 > x2): L3 < L2 gives x3 < x1, so min = x2 and max = x1. D = 3x2 − x1 exactly. Strictly, the report's "D = 3·min − max" for this type also needs L3 < L2 (to know x1 is the max); it is implicit there.
- **Down-down** (x3 < x2 < x1): D = x2 + 2x3 − x1. min = x3 and max = x1. D − (3x3 − x1) = x2 − x3 ≥ 1. The inequality "≥ 3min − max" is right in both up-up and down-down.

**The sum.** The minima of the k legs are k distinct labels, so their sum is at least the sum of the k smallest labels, km + k(k+1)/2. The maxima are k distinct labels, so their sum is at most the sum of the k largest, km + k(5k+1)/2. Then 0 = ΣD ≥ 3(km + k(k+1)/2) − (km + k(5k+1)/2) = 2km + k − k². So k ≥ 2m+1. The arithmetic is correct.

**Equality, the missing step.** The report asserts "the other three types cannot be tight". Repair: at k = 2m+1 the chain reads 0 = ΣD ≥ Σ(3min − max) ≥ 2km + k − k² = 0, so every inequality in it is an equality.
- Per leg, D = 3min − max. The slacks above are ≥ 3, ≥ 2 and ≥ 1 for the other three types, so every leg is a down-up zigzag.
- The minima sum to the sum of the k smallest labels and are distinct, so the minima are exactly the bottom k labels. Likewise the maxima are exactly the top k.
- In a zigzag, min = x2 and max = x1. So {x2} = B = [m+1, 3m+1], {x1} = A = [5m+3, 7m+3], and {x3} = C = [3m+2, 5m+2].

**Lengths.** L3 = x3 − x2, so ΣL3 = ΣC − ΣB = k·k. Also ΣB = km + k(k+1)/2 = k². So ΣL3 is the least possible sum of k distinct values from B ∪ C, which forces {L3} = B and {L2} = C. Complete.

**Correspondence with pairs (σ, τ).** Index each leg by b = m+i. Set σ(i) = L3 − m and τ(i) = L2 − 3m − 1, so that c = 2m + i + σ(i) and a = 4m + 1 + i + τ(i).
- **Block to pair:** σ and τ are permutations of [1, 2m+1] because {L3} = B and {L2} = C. Since {c} = C and {a} = A, both sets of sums i + σ(i) and i + τ(i) are exactly [m+2, 3m+2]. That is CP(m,0): n = 2m+1, c = 2m+2, empty comb.
- **Pair to block:** the labels fill B, C and A once each, so all 3k labels are distinct. The lengths are L1 ∈ A, L2 ∈ C and L3 ∈ B, so all lengths are distinct and cover the range. L1 > L2 > L3 holds because A > C > B elementwise, and b < c < a holds as well.
- The map is injective, because legs are named by b. The correspondence is exact in both directions.

## F2 (k = 2m+2)
**No gap found.** I redid all of the interval bookkeeping by hand.
- **Labels:** B = [m+1, 3m+2]; C = {3m+3} ∪ [3m+5, 5m+4] ∪ {5m+6}; A = {3m+4, 5m+5} ∪ [5m+7, 7m+6]. These partition [m+1, 7m+6].
- **Third lengths L3:** S2 gives m+1, P2 gives [m+3, 2m+1], S3 gives 2m+2, P1 gives [2m+4, 3m+3], S1 gives 3m+5.
- **Second lengths L2:** the S legs give m+2, 2m+3 and 3m+6. P1 gives 3m+8, …, 5m+6 and P2 gives 3m+7, …, 5m+3, both in steps of 2, so together they cover [3m+7, 5m+4] ∪ {5m+6}.
- Together with A, the lengths are exactly [m+1, 7m+6].
- **Order:** both L2 > L3 and c < a reduce to 3i < 3m+5 on P1 and to 3j < 4m+3 on P2.
- **m = 1** (P2 is empty): the legs are (13,2,8), (12,3,11), (7,4,6), (10,5,9). Labels and lengths are both exactly 2..13. The interval [3m+7, 5m+4] is empty and P1's single L2 is 5m+6 = 11. Correct.
- **m = 2:** P2 is the single leg (19, 7, 12) with lengths 12 and 5. Correct.
- Machine check: valid for every m ≤ 500.

## HI (hole insertion, split bound, conditional reduction)
**No gap found.**

**Hole insertion, written out.**
- **Move:** each step after the first, written as max(u, v) = min(u, v) + L. The first step x1 = 0 + L1 is a single value that is both a label and a length, so it is automatically consistent.
- **Split T:** every move has as many summands above T as results above T. Since the result exceeds both summands, the only possible patterns are (0 summands, result ≤ T) and (1 summand, result > T).
- **Insertion:** apply f(v) = v + 3j for v > T and f(v) = v otherwise, to every label and every length of the block. f is strictly increasing, so it preserves:
  - the direction of every step;
  - L1 > L2 > L3, and in fact any order of lengths, so legs of any length work;
  - L1 = x1, because it is the same value;
  - every move: if the result is ≤ T nothing changes, and otherwise exactly one summand and the result both gain 3j.
- **The inserted block:** the old values now occupy [m+1, T] ∪ [T+3j+1, m+3k+3j]. A top block of j legs at offset T uses exactly [T+1, T+3j] as labels and as lengths, and its legs hang from 0. So the union is a block of k + j legs at offset m.
- **Leg lengths:** nothing in the argument uses length 3 except the "3j" (3j values per j legs).

**Split bound 2k ≤ 3(T − m).**
- Each of the 2k moves has a summand ≤ T, which is a value in [m+1, T].
- A value v occurs once as a label and once as a length.
  - **As a label:** x1 can be a summand only in move 2, x3 only in move 3, and x2 in both. So at most 2 times.
  - **As a length:** L2 or L3 can be a summand once. L1 cannot be a summand, and in that case v is the leg's own x1.
- So v is a summand at most 3 times. The counting is right.

**Reduction.** Strong induction on k over all offsets at once.
- If k > k_s(m) + 2T(m), let j = k − k_s. Then j ≥ 2T+1 and j < k, so a block of j legs at offset T exists by the induction hypothesis, and insertion finishes.
- The case k = k_s + 2T gives j = 2T, which is below the N3 bound at offset T. So the window's upper end k_s + 2T must be inclusive, as stated.
- **Window endpoints:**
  - Perfect ladder at h = m+2: k = 3m+6 and T = 3m+4, so the window ends at 9m+14.
  - Top split: T = m + 3(2m+1) = 7m+3, so the window ends at 2m+1 + 14m+6 = 16m+7.
  - Both are correct.

**Corrections (wording, not gaps):**
1. **The plain-stacking reduction is unconditional.** The top T = m+3k is always a split, and an explicit block at k = 2m+1 exists for every m: F1, or the N3 correspondence applied to any CP(m,0) solution. For example, σ(i) = 2m+2−2i for i ≤ m and σ(m+1+t) = 2m+1−2t; I checked this σ for m ≤ 300. So "every k ≥ 2m+1 at every offset ⇔ every k in [2m+1, 16m+7] at every offset" is Proved outright. The report's "no explicit split family is known for general m" should not be read as making that case conditional.
2. **A smaller perfect ladder exists.** At m = 1 there are perfect ladders with h = 2 (k = 6, T = 5, so k + 2T = 16). They are not zigzag, for example [(19,2,17), (18,5,15), (16,4,13), (14,3,11), (7,12,9), (6,10,8)] with split T = 5. The report's ladder list and its "least k + 2T is 20" are about zigzag blocks only, so they are not wrong. But the report should say the search was restricted to zigzag blocks, and that non-zigzag ladders give smaller windows.
3. **Cosmetic:**
   - The down-up case should cite L3 < L2 as the reason x1 is the leg's maximum.
   - The equality paragraph should cite the chain 0 = ΣD ≥ … ≥ 0 as the reason for tightness, with the slacks given above.

## What I ran (`/home/user/graceful/src/attack2/referee_top3_YY2/`)
- **`enum3.cpp`: exhaustive enumeration.**
  - **Method:** since L1 > L2 > L3, the largest unused length is always the L1 of a new leg. Whole legs are placed in decreasing order of L1, so each block is counted once.
  - **Checks:** for every block it tests zigzag shape, the bands and length bands at k = 2m+1, every split T with m < T < m+3k, and the split bound.
  - **No blocks found for k ≤ 2m:** m = 1, 2, 3, and m = 4 (k ≤ 8).
  - **Counts at k = 2m+1:** 4, 36 and 784 for m = 1, 2, 3, all zigzag, with no band or length-band violations. These equal #CP(m,0)² from `cpcount.py`, which brute-forces CP(m,0) and gets 2, 6, 28, 244 for m = 1..4.
  - **m = 4, k = 9 was not finished.** I stopped it after about 52 CPU-minutes.
  - **Splits found:** m = 1, k = 6 has 52 blocks with a nontrivial split (T = 5 or 7). m = 1, k = 7 has 12 (T = 8 or 9). m = 2, k ≤ 7 has none. The split bound was never violated.
- **`hi_test.py`: my own definition checker, plus these tests.**
  - F2 is valid for every m ≤ 500.
  - The N3 correspondence: all #CP² pairs give valid blocks for m ≤ 4 (4, 36, 784, 59536). Random pairs are valid for m = 5..9.
  - The explicit σ above gives a valid block for every m ≤ 300.
  - **Hole insertion:** 156 insertions, all valid. Each of the 64 split blocks of m = 1, k = 6 and k = 7 received both F2(T) and a block built from a CP(T,0) pair. Separately, I stacked onto F2 and CP blocks at the top split for m ≤ 7.
  - **Negative control:** inserting at each of the 16 non-split values of T broke the block every time.
- `m4.out` is the m = 4 log, and `split_m1k6.txt` and `split_m1k7.txt` are the split blocks the tests used. I deleted the compiled binary. Nothing was committed, no bytecode was written, and I did not read any `referee_top3_*` directory other than my own.
