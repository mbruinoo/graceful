<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Referee Z: no gap found, for both tables.** The even table (k ≡ 6 mod 8) tiles symbolically for every v ≥ 4, and the odd table (k ≡ 2 mod 8) for every v ≥ 7. Both reach the claimed starts (k ≥ 38 and k ≥ 58). The report's "valid range" sentence is imprecise for u even (item 3). Everything below was checked symbolically, not just numerically.

Files are in `src/attack2/referee_stems_Z/`: `zp.py`, `ztree.py`, `sym.py`, `show.py`, `small.py`, `run2.py`, `cmp.py`.

## 1. Lower half (general k ≡ 2 mod 4, k ≥ 10)

- **Straight hubs.** Hubs k+a, a ∈ [1,k−2] minus {k/2+3}, go to leaf k−a. They use hubs [k+1,2k−2] minus p = 3k/2+3, leaves [2,k−1] minus {k/2−3}, and lengths 2a, which are the even numbers 2..2k−4 except k+6.
- **Hub 2k+1, first use.** It goes to leaf 1, length 2k. Leaf 1 is not a straight leaf, since that would need a = k−1.
- **Hub 2k+1, second use.** It goes to leaf k/2−3, length 3k/2+4, which is odd because k/2 is odd. That leaf is exactly the one the straight hubs skipped. So the leaves used are [1,k−1], each once.
- **Hub p.** It goes to 7k/2+1 = 3k+1+k/2, which is upper leaf j = k/2, length 2k−2.
- **Hub 2k+1 overall.** It is used exactly twice, because the upper hubs 3k+1−i with i ∈ [1,k−2] are [2k+3,3k].
- **Lengths used.** Even 2..2k−4 minus {k+6}, plus 2k−2 and 2k, and the odd length 3k/2+4. These are all distinct.

## 2. Reduction of the upper half

- **Mirrored coordinates are right.** Upper hub 3k+1−i with leaf 3k+1+j has length i+j. Leaf j = 0 gives 3k+1, and j ∈ [2,k−1] gives [3k+3,4k], as P(k) needs. Hubs are i ∈ [1,k−2].
- **Required sums.** Required lengths minus the lower half's lengths give {odd [1,2k−3] minus {3, 3k/2+4}} ∪ {k+6}. That is k−2 values, matching the k−2 hubs.
- **The top block is forced, and I proved it** (the report only asserts it). Write sum 2k−3−2t with hub k−2−a and leaf k−1−b, so a+b = 2t. Induction gives a = b = t, because the hubs and leaves with a < t or b < t are already used. This runs while the sum is required, that is down to 3k/2+6. That is exactly i ≥ N+1 with 2N+3 = 3k/2+6 and N = 3(k+2)/4.
- **p's leaf.** "2k−2 can only come from p" is a design choice made in the lower half, not a forcing. It is harmless, since only existence matters.
- **R(u) is exactly what is left.** Removing the top block leaves hubs [1,N] and leaves {0} ∪ [2,N+1] minus {m}. Here m = k/2 ≤ N+1, and the top block takes leaves [N+2,k−1]. The sums are {1} ∪ odd [5,2N−1] ∪ {k+6}, since 2N+1 = 3k/2+4 is the removed sum. Counts are N, N and N. ✓

## 3. Tables row by row

I checked the tilings with a symbolic certificate in `sym.py`. Each row gives an interval of hubs, an interval of leaves [i+d] and sums 2i+d. In t = (s+1)/2 coordinates the odd sums are intervals, and the single even row is treated separately. For each of the three tilings I checked three things:
- consecutive intervals satisfy hi+1 ≡ lo′ as affine identities in v (or jump exactly the one target hole);
- every row has hi ≥ lo−1 for all v ≥ v0;
- the ends match the target.

That is a proof for all v ≥ v0, with no reliance on sampling. Every d is odd except the one row that gives k+6, and that row checks: 2·6v+(4−4v) = 8v+4 = k+6 (u even) and 2(4v+2)+4 = 8v+8 = k+6 (u odd).

**u even, k = 8v−2.** Hubs tile [1,8v−4] by the 20 rows in order. The sorted leaf tiling is:
0, 2, [3,v+1], v+2, v+3, [v+4,2v+1], 2v+2, 2v+3, 2v+4, [2v+5,3v], 3v+1, [3v+2,4v−2], (hole 4v−1 = m), 4v, 4v+1, [4v+2,5v], 5v+1, 5v+2, [5v+3,6v], 6v+1, [6v+2,8v−3].

Leaf 2v+4 is the k+6 row. The sums are 1, [5,2v+1], 2v+3, [2v+5,4v−1], 4v+1, 4v+3, 4v+5, [4v+7,6v−3], 6v−1, 6v+1, 6v+3, [6v+5,8v−3], 8v−1, 8v+1, 8v+3, [8v+5,10v+1], 10v+3, [10v+5,12v−1], (hole 12v+1 = 3k/2+4), [12v+3,16v−7].
- The only rows that can be empty are [v+1,2v−2] (v ≥ 3) and [2v+2,3v−3] (empty at v = 4, which is allowed).
- The tiling holds for all v ≥ 4 (k ≥ 30), and it fails at v = 3.

**u odd, k = 8v+2.** Hubs tile [1,8v] by the 24 rows. The leaves are:
0, 2, [3,v+1], [v+2,2v−2], 2v−1, [2v,3v−4], 3v−3, [3v−2,3v−1], 3v, [3v+1,3v+3], 3v+4, [3v+5,4v−3], 4v−2, 4v−1, 4v, (hole 4v+1 = m), [4v+2,4v+4], 4v+5, 4v+6, 4v+7, [4v+8,5v+2], [5v+3,5v+5], 5v+6, [5v+7,6v+4], [6v+5,8v+1].

The sums (leaf 4v+6 is the k+6 row) are 1, [5,2v+1], [2v+3,4v−3] in pieces, and so on up to [12v+9,16v+1]. The hole is 12v+7 = 3k/2+4. The tiling holds for all v ≥ 7 (k ≥ 58). The row [3v+4,4v−4] is empty exactly at v = 7, which is allowed.

**Smaller v.**
- u odd, v = 5 and 6 (k = 42, 50) fail, for the hubs, leaves and lengths. The symbolic certificate also fails there, because rows get too short.
- u even, v ≤ 3 (k = 6, 14, 22) fail.
- All odd-table k ≤ 34 fail.
- The report's "fail at k = 6, 10, …, 34" wrongly includes k = 30, which works (v = 4, even table). The class is k ≡ 6 mod 8, k ≥ 30; k = 30 is covered by Family II anyway.

**Report vs my tilings.** The report's interval lists agree with mine. The u even leaf and sum lists match term by term. The u odd leaf list matches. The u odd sum list is stated vaguely ("the odd numbers [5,12v+5], and 8v+8 … interleave"), though correct.

## 4. Gluing

- **Odd lengths.** The lower half gives 3k/2+4, R gives 1 and odd [5,2N−1], and the top block gives odd [3k/2+6,2k−3]. Together that is odd [1,2k−3] minus {3}, each once. No odd length appears twice, because 3k/2+4 = 2N+1 is exactly the sum R does not use.
- **Even lengths.** The straight hubs give 2..2k−4 minus {k+6}, R gives k+6, p gives 2k−2, and hub 2k+1 gives 2k. That is all evens in [2,2k], each once.
- **Leaves.** The lower half gives [1,k−1]. The upper half gives {3k+1} ∪ [3k+3,4k], with m taken by p.
- **Hubs.** [k+1,2k−2], 2k+1 twice, and [2k+3,3k].
- **Result.** Every hub, leaf and length of P(k) is used exactly once. ∎

## Numerical checks (my code, written from the report text, not from `pk4.py`)

- **P(k) coverage.** All k in the two classes up to 20000, 4989 values: no failures. Hubs with multiplicity, leaves and lengths were checked, and all three tests passed.
- **Trees.** I built S(J,4,M) from the README skeleton (r, w, cross and special leaves, k even) plus my P(k), and applied Lemma 22.1 with q = 2 and extra leaves at b4+δ+Jt.
  - The checks were: labels are a bijection onto 0..m; edge lengths are exactly 1..m; the degree sequence is that of S(J,4,M); the growth property (each edge, longest first, has exactly one foot already used); and strict decrease along every path from 0.
  - 300 trees passed: every k in the classes with 38 ≤ k < 330 at M = 2, 3, 4, 7. This includes k = 38 and k = 58, and the pairs 38/46/54/62/70/78/86/94 and 58/66/74/82/90/98 at M = 2, 3, 5. It also includes k = 502, 506, 1002, 1006, 1498, 1502, 2002 and 2006 at M = 2 and 5.
- **Negative control.** Swapping two leaves of P(k) was rejected in 100 of 100 cases.
- **Comparison with `pk4.py`.** My P(k) from the report tables equals `pk4.pairs(k)` for all 1489 class k below 6000. So the report text and the code agree. Note that `pk4.py` generates the pairs from window pairs plus stretches (`DES`), not directly from the printed tables. The printed tables were checked here against it for k < 6000, and the symbolic tiling above covers all v.

## Imprecisions (none fatal)

1. **"Checking two values of v of each parity proves every v".** This is not valid as stated. Affine sign patterns need a slope or threshold argument, and there is no parity dependence in v. The tables are affine in v only, so the claim should read: "all end-point order relations and the identities hi+1 = lo′ are constant for v ≥ 4 (even) and v ≥ 7 (odd)". My `sym.py` certificate does exactly this, so the proof holds, but the report's justification is incomplete.
2. **Valid range.** For u even the true range is v ≥ 4, not 5 (harmless). For u odd v ≥ 7 is sharp. The report does not say why smaller v fail: rows run out of room (the row [3v+4,4v−4] needs v ≥ 7 to be non-negative in length; u even needs v ≥ 4).
3. **"Forced" for p's leaf** is a design choice, not a forcing (see section 2).
4. **The "forced hub-sum identity (pk/REPORT.md)"** is not needed for correctness, and I did not check it.
5. **The u odd sum listing** is vague. The coverage argument as printed does not show the u odd tiling; it asserts it. My list in section 3 supplies it.

## Statements stronger than argued

- "Solved … if the argument holds, closes the last open case" is conditional and fine. The mod-3 claim holds: no mod-3 condition is used.
- The reduction to k ≡ 10 mod 12, k ≥ 46 is right. k = 46 is the even table at v = 6, and k = 58 is the odd table at v = 7, the sharp edge. The next cases are 70 (even table), 82 (odd table, v = 10), and so on.
- The "stored cores cover k ≤ 40" step is outside what I checked.
