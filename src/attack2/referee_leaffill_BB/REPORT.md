<!-- Helper hand-back, saved verbatim by the coordinator. -->

Verdict: no gap found in Theorem F or its Corollary. No corrections are needed to the statements or proofs.

**"Only if", re-derived.**
- The matching bound is right: the differences of a perfect matching of 2b distinct labels sum to at most (sum of the largest b) − (sum of the smallest b).
- The inequality chain is right: smallest-b sum ≥ B and ΣS ≥ B, so B ≤ ΣD ≤ U − B, i.e. 2B ≤ U.
- Dividing by b with N = a+2b gives a + (b−1)/2 ≥ m, i.e. 2a+b ≥ 2m+1.
- For even b the left side is even, so the bound becomes 2m+2.
- Reduction to (*): the length multiset is leaves ∪ F ∪ D and the label set is leaves ∪ F ∪ S, so D = S. This holds in either orientation of a leg.

**"If", re-derived.**
- Step 0: the new leaf at m+N+1 has a fresh label and a fresh length, so more leaves are free.
- Step 2 (b=2j+1, j ≤ m−1):
  - Differences are m+1+p(i), which cover S = [m+1, m+2j+1].
  - F = [2m+2+j, 2m+2+3j] lies above S, since 2m+2+j > m+2j+1 iff j < m+1.
  - There are m−j leaves between S and F, and the top label is 2m+2+3j = m+N.
  - The shift of CP(j,0) from 1..n to 0..n−1 is correct: n = 2j+1, c = 2j+2, band [j+2, 3j+2] → [j, 3j] after subtracting 2.
- Step 3 (b=2j+2): CP(h,s) with h = j+1 and s = 1 gives n = 2h+1−s = 2j+2 and c = 2j+3. Its sums are [j+2, 3j+4] minus {2j+3}, which shifts to [j, 3j+2] minus {2j+1}. This matches the README's CP definition and the theorem's range (h ≥ 1, 0 ≤ s ≤ h+1).
  - The hole 2m+2j+3 is not in S and lies inside [min F, max F].
  - Leaves are the (m−j−1) cells plus the hole, which gives m−j. The top label is 2m+3j+4 = m+N.
- Least a: m − ⌊(b−1)/2⌋ = m−j for both parities (odd b=2j+1: 2a ≥ 2m−2j; even b=2j+2: 2a ≥ 2m−2j).
- b ≥ 2m+1 with a = 0 is Theorem 15.1, whose statement (every m ≥ 1, k ≥ 2m+1) matches what Step 1 uses.
- Boundary cases checked by hand:
  - m=1: b=1 has a=1; b=2 has a=1 (j=0, CP(1,1) is the identity); b=3 has a=0.
  - General b=1: a=m, and the single leg has f = 2s.
  - b=2m: a=1 (j=m−1, so the hole leaf is the only leaf and the (m−j−1)-cell run is empty).
  - b=2m+1: a=0.
  - Least a is attained exactly at the inequality boundary. For j = m−1 the leaf range [m+2j+2, 2m+1+j] is a single cell in Step 2 and empty in Step 3, which is consistent.

**Corollary.** It is correct. The block uses only labels and lengths above m, and T uses labels 0..m and lengths 1..m. The a=0 case is Corollary 15.5, and the b=1 case needs a ≥ m, as stated.

**Own checkers**, in `/home/user/graceful/src/attack2/referee_leaffill_BB/` (`bf.cpp`, `build.py`; written from scratch, not reusing the leaffill files):
- `bf.cpp` is a DFS on the definition: labels and lengths each exactly m+1..m+N, both leg orientations allowed, with the requirement |f−s| < f.
  - It ran for m ≤ 4, 1 ≤ b ≤ 2m+3, 0 ≤ a ≤ m+2: 186 cases, 146 with a block, 0 disagreements with the inequality (including the "no block" side).
  - The m=5 run did not finish, so I stopped it; the range is m ≤ 4.
- `build.py` builds the Step 2 and Step 3 blocks with its own permutation DFS (no explicit CP rule). It uses the least a and two more via Step 0, then checks the labels and lengths from the definition.
  - It ran for every m ≤ 20, 1 ≤ b ≤ 2m: 1260 blocks, all valid.
  - It also confirmed that the inequality fails at least a minus 1.
  - Step 1 (a=0, b ≥ 2m+1) is not rebuilt here; it rests on Theorem 15.1.

**Minor wording only, no error.**
- REPORT.md Step 2 contains the stray text "p(i) = (j + i·(j+1)) mod (2j+1)… any solution will do". I did not verify that formula. It is not used and is not needed for the proof, but I would drop it or check it.
- In the report's "Checks" section, `build.py 9` should be read as covering m ≤ 9 only. My independent run covers m ≤ 20.

`__pycache__` and the binary are deleted. Nothing is committed.
