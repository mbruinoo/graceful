<!-- Helper hand-back, saved verbatim by the coordinator. -->

Referee T report. I found no gap in any of the three layers. I did not edit README.md, INTUITION.md or web/. My files are in src/attack2/referee_stems_T/ (`chk.py`, `more.py`), and I did not read `referee_stems_S`.

**Layer 1: README §22, Lemma 22.1 — no gap found.**
- I used it only for its hypotheses and coordinates, and I did not re-referee it.
- I checked every skeleton below against (T), (B), (S), (K), (P) and (O).
- The tree-level check at the end checks the lemma's conclusion directly.

**Layer 2: even-J skeleton and reduction — no gap found.**
I wrote out the arithmetic for general k = J/2, both parities.
- **(T):** u1 = c fills [0,J−1] and u3 = J+c fills [J,2J−1]. So T = 2J, B = 4J, s = 2J, K = 4J.
- **(K):** the four co-lengths are c, J+r(c), 2J+r(c) and 3J+w(c). r and w are permutations of [0,J−1], so the four layers are full.
  - r = (J−1, 0, J−2, …, 1). For c ≥ 2, b2 = 2J−2c.
  - w swaps the values on stems k−2, k−1, k, which sends the defaults k+1, k, k−1 to k, k−1, k+1.
- **Hubs:** the b4 values are the odd numbers in [J+1, 3J−1] with 2J−1 and 2J+3 replaced by 2J and 2J+2. Stems k−2, k−1, k carry hubs 2J+2, 2J, 2J+1.
- **(P):** δ = 2J+1+c fills [2J+1, 3J], and b4+δ = 4J+1+w(c) fills [4J+1, 5J].
- **(O):** u3−u1 = J, and b4−b2 = J+w−r ≥ 1. There are no opposite leaves.
- **(B):**
  - Evens: B2 gives [2, 2J−4]. The leaf set gives 2J−2, then 2J and 2J+2 come from the hubs, then the leaf set gives [2J+4, 4J].
  - Odds: the leaf set gives [1, J−3], B2 gives J−1, the hubs give the odds of [J+1, 3J−1] except 2J−1 (B2) and 2J+3 (leaf set), and the leaf set gives [3J+1, 4J−1].
  - These partition [1, 4J].
- **(S):** the cross leaves, special leaves and residual leaves partition F, and their lengths partition [1, 2J].
  - Cross lengths: lower hubs give odd J+3..2J−1, upper hubs give odd 5..J−1.
  - Special lengths: {1, 3, 6, J+1, 2J−2} for k even, {1, 2, 3, J+1, 2J−2} for k odd.
  - Residual lengths are 2·([1,J] minus {3, J−1}) for k even and 2·([1,J] minus {1, J−1}) for k odd.
  - Together these are all odds in [1, 2J−1] and all evens in [2, 2J].
- **Hubs and leaves of P(k):** halving cell 2t−1 ↦ t gives exactly the P(k) of `resP.data`. I checked this for both parities, including the doubled hub 2k+1 and the omitted hubs 2k−1, 2k, 2k+2 (k even) and 2k+2, 2k+4 (k odd).
- **Remaining checks:** the k odd special hub 2J+7 lies in the upper cross range for J ≥ 8. `construct.py` matches the REPORT text.
- **Limits:** the argument covers J ≥ 8, and the skeleton alone is valid there. P(k) has no solution for k = 3, 5, 6, as the REPORT says.

**Layer 3: tables — no gap found.**
I did the endpoint, parity and residue arithmetic block by block. I derived the constants c in "leaf = c − h" from the table ranges, so they are independent of `pk.py`.
- **Family I (k = 4n, k ≥ 8):**
  - **Leaves:** A, B, C give [1, k−1]; E and F give 3k+1 and 3k+3; D gives [3k+4, 7k/2+2]; G (even) and H (odd) give [7k/2+3, 4k].
  - **Hubs:** hub 2k+1 is doubled by F and H; H needs k ≥ 8. 5k/2 is even, and C's hub 5k/2−1 is odd.
  - **Lengths:** the odd lengths are 1, 5..k+1 and k+3..2k−3, which is everything except 3 and 2k−1. The even lengths are 2..k, k+2, [k+4, 2k−2] (G is ≡ 0 mod 4, H is ≡ 2 mod 4) and 2k.
- **Family II (k = 12x+2 or 12x+6, so h₀ = 4x+3 and x ≥ 1 exactly when k ≥ 14):**
  - **Hubs:** [5k/2, 3k] is covered by D, E, F and C, with D's two holes filled by E and F. The removed hubs lie in D's range because h₀ ≤ k/2+1.
  - **Leaves:** the E and F leaves are the two evens 7k/2+2x+1 and 7k/2+2x+3.
    - k ≡ 6: E takes 44x+22 and F takes 44x+24.
    - k ≡ 2: F takes 44x+8 and E takes 44x+10.
  - **Lengths:** H1, H2, G and I fill the evens of [k+4, 2k−2] by residue mod 4. G's length k+4x+2 fits the pattern. The smallest case k = 14 is non-degenerate: H2 is empty and I has one hub.
- **Family III (k = 16j+1 or 16j+9, k ≥ 17):**
  - **Hubs:** the class hubs ≡ q mod 4 are covered by F, G and J, and the other hubs by H. Hub (5k+5)/2 > q is excluded from H and taken by E. The doubled hub 2k+1 comes from B plus J, G or K.
  - **Leaves:** H and J cover b0 + [0, q−L], with b0 = (15k+17)/4, except for one hole. That hole is 4k−2 for k ≡ 9, filled by K. For k ≡ 1, K gives 4k.
  - **Lengths:** B, J and H (non-class hubs) give (3k+7)/2 + every even e up to the stated end. H for hubs above q gives odd [(k+1)/2, (3k+3)/2] minus k, which is F's length. D, E, F and K fill the rest. The evens come from A, G and C.
  - **Smallest cases:** k = 17 and k = 25 (J empty, G's hub equals 2k+1 at k = 17) are consistent.

**Numerical checks** (my own code, which does not import the helpers' verifiers).
- I built the tree from its definition: centre, J stems of 4 vertices, M leaves per hub.
- I labelled it from my own skeleton transcription plus my own tables, and checked four things:
  - the labels are a bijection onto [0, m];
  - the lengths are exactly [1, m] (graceful);
  - the degree and shape structure is correct;
  - lengths strictly decrease away from the label-0 root (growth, by Theorem 7).
- P(k) was checked against the stated data (hubs, leaves, lengths) for every class k ≤ 6000 (3245 values), and my tables equal `pk.py`'s pairings for every class k ≤ 1500.
- Full trees pass for every class k from 4 to 120 at M = 2, 3, 5.
  - That includes the smallest allowed k in each family: 8, 14, 17 and 18, and also 25 and 26.
- Full trees pass at M = 2, 3, 4, 9 for 26 sampled k, including 12, 16, 20, 25, 30, 33, 41, 42, 49, 50, 57, 66, 73, 89, 90, 105, 113, 122, 201, 258, 300.
- Large k: 1000, 1001, 1010, 1014 and 1017 pass at M = 2 and 5.
- Negative control: 200 random +/- perturbations of a coordinate were rejected 200/200.

**Minor presentation issues (no effect on validity).**
1. In the pk REPORT, Family III's block K column says leaf 4k and length 2k−3 for both residues. For k ≡ 9 the leaf is 4k−2, as the footnote and `pk.py` say; the length 2k−3 is right either way.
2. Family II says "A, B, C as in Family I". That is true for k ≡ 2 mod 4, but D now starts at 5k/2 (not 5k/2+1) and C's hub 5k/2−1 is even there. A reader must not copy Family I's D.
3. In Family III, "H's lengths up to 2k−7 or 2k−5" is correct only together with J's lengths. For k ≡ 1, J supplies 2k−5.
4. `construct.py` and the REPORT call the cross lengths "J+3..2J−1" for lower hubs, which is right. The "P(k) lengths" and the "halved" lengths are consistently doubled.

**Statements stronger than argued:**
- README §22 says the even-J reduction is "written, not refereed". My check covers the reduction and the tables, so that caveat can now be updated.
- The pk REPORT calls the pairings an Observation for k ≤ 5000. For these three families the block arithmetic holds symbolically for all k in the class, with the bounds above (k ≥ 8, 14, 17). So **Proved** is defensible for those classes, once this check is cited.
- I found nothing claimed beyond what is argued.
