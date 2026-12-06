<!-- Helper hand-back, saved verbatim by the coordinator. -->

**Referee P verdict: no gap found in section 1 (q = 2, A = 4, every odd J ≥ 5).** Every hypothesis of Lemma 22.1 holds with the stated formulas, in both sub-cases. Table R and Family 1 are valid pairings for every s. The report is terse in places; I wrote out the general arguments below. I found only wording issues, listed in section 3.

**1. Code**
- Everything is in `/home/user/graceful/src/attack2/referee_stems_P/`. `refP.py` holds my own generator (F1 from the README Family 1 table, R from the report), a hypothesis checker, the Lemma 22.1 construction and a direct tree checker. `run2.py` runs the batteries.
- I did not read any .py under the three forbidden directories. Nothing else was edited or committed, and `__pycache__` was removed.
- The tree checker tests: labels 0..m each once, lengths 1..m each once, connected, centre degree J, each branch a path of 4 edges ending in a hub with exactly M leaves, and lengths strictly decreasing away from 0 (stem edges, then leaf edges against the parent edge). It builds the tree from my own edge list built from the Lemma 22.1 formulas (path 0, m−u1, b2, m−u3, b4; core leaves; dealt leaves b4 + δ + Jt, t = 0..M−3).

Ranges checked (`python3 -B run2.py`, about 20 s):
- **Pairings.** F1 for every J ≡ 1 (mod 4), 5 ≤ J ≤ 2997. R for every J ≡ 3 (mod 4), 7 ≤ J ≤ 2999. For F1: hubs [k+1, 3k+1], leaves exactly [1, 4k+2] ∖ H, lengths 1..J once each. For R: hub J has 2 leaves, hub J+1 has none, every other hub has 1; leaves and lengths as claimed. All pass, including the degenerate J = 7 and J = 11 (J = 5 for F1). No failures.
- **Hypotheses (T, B, S, K, P, O, plus "exactly 2 core leaves per hub").** Every odd J from 5 to 4001. No failures.
- **Trees.** Every odd J from 5 to 401 with M ∈ {2..8, 13, 30}, and every odd J from 403 to 801 with M ∈ {2, 3, 7}. That is 2,391 trees, all passing the direct definition.
- **Corruption.** 1,451 randomly corrupted cores, using five corruption types, over J ∈ {5, 7, 9, 11, 13, 15, 19, 23, 27}: swapping u1 values, shifting a leaf, swapping δ, swapping b2 with b4, and shifting u3. The hypothesis checker and the tree checker both rejected all 1,451. Hypotheses held exactly when the tree was valid in every case, and no case had the hypotheses true but the tree invalid.
- J = 3 correctly fails the formulas (as expected; it is not claimed).

**2. Verdict per hypothesis**

Notation: J = 2k+1, hub index h = k+1+j for stem j, and b4 = J+1+2j = 2h exactly. This identity does most of the work.

- **T. No gap found.** u1 = J−1−j runs over [0, J−1]; u3 = 2J−1−j runs over [J, 2J−1]. So T = 2J and the top coordinates are [0, 2J−1].
- **K. No gap found.** The four co-lengths are:

  | co-length | formula | range |
  |---|---|---|
  | u1 | J−1−j | [0, J−1] |
  | u1 + b2 | J+j | [J, 2J−1] |
  | b2 + u3 | 2J+j | [2J, 3J−1] |
  | u3 + b4 | 3J+j | [3J, 4J−1] |

  Together they are exactly [0, 4J−1] = [0, K−1], since s = 2J and K = 6J − 2J = 4J.
- **P. No gap found.** δ = 3J−j runs over [2J+1, 3J] = [s+1, s+J]. b4 + δ = 4J+1+j runs over [4J+1, 5J] = [B+1, B+J], where B = 6J − T = 4J and the hub is at the bottom.
- **O. No gap found.** u3 − u1 = J > 0 and b4 − b2 = J > 0. There are no opposite leaves.
- **B. No gap found** (B = 4J). The pieces are:
  - b2 gives the odd numbers [1, 2J−1].
  - b4 = 2h gives the evens [J+1, 3J−1], using J+1 = 2k+2 and 3J−1 = 6k+2.
  - Odd leaves are the odd numbers [2J+1, 4J−1] provided the t values are exactly {0..J−1}. J ≡ 1: t = 2j (j ≤ k) gives the evens 0..2k, and t = 2j−J (j > k) gives the odds 1..J−2. J ≡ 3: j < k gives the odds 1..2k−1; j = k+1 gives {0, 2}; j ≥ k+2 gives 2(j−k), the evens 4..2k; hub k has none. The union is 0..2k = 0..J−1 once.
  - Even leaves are 2·([1,k] ∪ [3k+2, 4k+2]) = the evens in [2, J−1] ∪ [3J+1, 4J]. This uses 2(3k+2) = 3J+1 and 2(4k+2) = 4J.
  - The even leaves and b4 tile the evens [2, 4J] exactly, because J−1, J+1, 3J−1 and 3J+1 are consecutive evens. With the odds this gives [1, 4J].
  - For J ≡ 3 the even-leaf set [1, k] ∪ [3k+2, 4k+2] is the same as F1's, and I verified it from the R table below.
- **S, odd lengths. No gap found.** Lengths are measured from b4 = J+1+2j.
  - **J ≡ 1:** coordinate 2J+1+2t minus b4 gives J+2t−2j. For t = 2j that is J+2j, j ≤ k: the odds J..2J−1. For t = 2j−J that is 2j−J, j > k: the odds 1..J−2. Together the odds 1..2J−1 once each.
  - **J ≡ 3:**
    - j < k, t = 2j+1: length J+2+2j, the odds J+2..2J−1.
    - j = k+1: b4 = 2J+2. t = 0 gives length 1 (the leaf lies below its hub), and t = 2 gives length 3.
    - j ≥ k+2, t = 2(j−k): length 2j−J+2, the odds 5..J.
    - The union is {1, 3} ∪ [5, J] ∪ [J+2, 2J−1], i.e. the odds 1..2J−1 once each.
- **S, even lengths. No gap found.** An even leaf 2R(h) has length 2|h − R(h)|, because b4 = 2h. So the even lengths are twice the pairing lengths 1..J, which is exactly the evens 2..2J. Odd and even lengths are disjoint, so S holds with s = 2J.
- **Each hub has exactly two core leaves.** No gap found. J ≡ 1: one odd leaf and one F1 leaf per hub. J ≡ 3: hub k (that is, hub J) has no odd leaf but two R leaves; hub k+1 (that is, hub J+1) has two odd leaves but no R leaf; every other hub has one of each.

**General argument for Family 1.** The hypothesis I need is that H = [k+1, 3k+1] with k = 2s, and the leaf set is [1, k] ∪ [3k+2, 4k+2] with lengths 1..J once each. This is Theorem 20.8's own (i), (iii) and (iv). I re-derived the six blocks and the two used facts, and checked them numerically for every J ≡ 1 (mod 4) up to 2997. The slot part (ii) is irrelevant here, since δ is defined separately.

**General argument for table R** (J = 4s+3, k = 2s+1, s ≥ 1). Write r = R(h):
- **A,** h ∈ [k+1, k+s+1], r = 2k+1−h. The leaves are [s+1, k]. The lengths 2h−2k−1 are the odds 1..k.
- **B,** h = k+s+2, r = 3k+s+3. The length is 2k+1 = J.
- **C,** h ∈ [k+s+3, 2k], r = 2k+2−h. The leaves are [2, s]. The lengths 2h−2k−2 are the evens k+3..2k−2. C has s−1 hubs, so it is empty for s = 1.
- **D,** h = 2k+1, leaves 1 and 3k+2. The lengths are 2k and k+1.
- **E,** h ∈ [2k+3, 2k+s+2], r = 6k+5−h. The leaves are [3k+s+4, 4k+2]. The lengths 6k+5−2h are the odds k+2..2k−1.
- **G,** h ∈ [2k+s+3, 3k+1], r = 6k+4−h. The leaves are [3k+3, 3k+s+2]. The lengths 6k+4−2h are the evens 2..k−1.

Consequences:
- **Hub count.** Hubs: (s+1) + 1 + (s−1) + 1 + s + s = 4s+2 = J−1 (hub J+1 is skipped). Hub J has two leaves, so there are J leaves in total.
- **Lengths.** Odds: A gives 1..k, E gives k+2..2k−1, B gives 2k+1, and D gives k+1 (which is even, since k is odd). Evens: G gives 2..k−1, C gives k+3..2k−2, and D gives 2k. The list is 1..J once each: odds 1..k, then k+1 (D), then k+2..2k−1, then 2k (D), then 2k+1 (B). Every number is covered, so no gaps. Counts per class: A (s+1), G (s), E (s), C (s−1), B (1), D (2), total 4s+3 = J.
- **Leaves.** Left leaves: {1} ∪ [2, s] ∪ [s+1, 2s+1] = [1, k]. Right leaves: 3k+2, then G [3k+3, 3k+s+2], then B 3k+s+3, then E [3k+s+4, 4k+2]. That is [3k+2, 4k+2] exactly. Together this is [1, 4k+2] ∖ H.
- **Degenerate cases.** J = 7 (s = 1): C is empty, and every other block has one hub or is the single D. J = 11 (s = 2) is non-degenerate. Both were checked, along with every J up to 2999.

**3. Wording fixes**
1. For hub J+1 the report writes "lengths −1 and 3", which is a signed difference. State the lengths as 1 and 3, and say the t = 0 leaf (coordinate 2J+1) lies one below the hub at 2J+2.
2. "All pointing up" for the J ≡ 1 odd leaves holds because 2J+1+2t > b4. For J ≡ 3 the t = 0 leaf of hub J+1 points down, so scope that phrase to J ≡ 1.
3. State the identity b4 = 2h (h = k+1+j). It makes the even-leaf lengths 2·(pairing length) and the parity split in B and S immediate. It is implicit in the report.
4. "Odd lengths 1..2J−1 once each" would be clearer as a list of pieces. For J ≡ 3 give {1, 3}, 5..J and J+2..2J−1; for J ≡ 1 give J+2j (J..2J−1) and 2j−J (1..J−2).
5. "The leaves are exactly [1, k] ∪ [3k+2, 4k+2], and the lengths are 1..J once each" should be accompanied by the per-block leaf and length ranges given in section 2, since the report's table gives only the lengths.
6. The report says R "also works at J = 7". More precisely, block C is empty at J = 7 only; J = 7 is the only degenerate case (J = 5 for F1, where block F is empty).
7. Say explicitly that J = 3 is not covered by the formulas (they fail there), and that J ≥ 5 is needed. Since J = 3 is in the stored cores, this changes nothing in the result.
8. The report claims checks for odd J ≤ 5001 (hypotheses) and J ≤ 1001 (trees). I independently confirmed J ≤ 4001 (hypotheses) and J ≤ 801 (trees), with the M sets listed above.

**4. Status**
- The two pairings (F1, R) and all of K, T, P, O, B and S are proved above for general J. I have done the Lemma 22.1 reduction by hand for these formulas, and the direct tree check agrees on everything tested.
- I found no step that fails. The only gaps are terseness in the report, not mathematics.
