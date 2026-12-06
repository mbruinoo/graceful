# Referee KK: gadget2 and jumps2 arguments

## Verdicts

(A) gadget2/REPORT.md
- Theorem 1 ({a,a+1} gadget): no gap found. Minor wording gap in the "Picture" remark (see below).
- Corollary, halving ({2^j a, 2^j(a+1)}): no gap found.
- Corollary, Theorem 22.21 without certificates: no gap found, as worded (conditional on the O' decomposition).
- Lemma 3 (F-split): no gap found.
- Lemma 4 (design form): no gap found.
- Section 3, trivial cases (p=0; q=p; q=p+1): no gap found.
- Section 3, multiplication by 3, both moduli: no gap found for all q >= 1. Wording repair advised: the text does not say which modulus goes with which t.
- Section 3, q=1, p=2k+2: no gap found for all k >= 0.
- Section 3, q=1, p=2k+1, k >= 1: no gap found. The restriction k >= 1 is necessary: for k = 0 the formula is not a map (3k+2 = 2 collides with the block x -> N+2-x on [2,2]).
- Section 3, p=2q-2 hole chain: no gap found for all q >= 1.
- "{1,b} is a gadget for every odd b": no gap found. Cases used: b=2m+1, F(m,1) + F(0,m+1). m=0 and m=1 are trivial cases; m >= 2 are the q=1 cases.

(B) jumps2/REPORT.md
- Lemma I: no gap found. Minor repair: "every Lemma 21.11 shape arises this way" is false for shapes with a row crossed by no column (width 0). Such a row gives a jump 0 and corresponds to an empty interval.
- Glue lemma: no gap found.
- Proposition L3: repair needed (two points).
- Corollary U: gap in the proof for M = 1 (p_2 = 0). The conclusion is still true there. Repair needed.

## Exact repairs

1. **Theorem 1, Picture paragraph.** "which is zero only for b=a+1, r=1" is wrong.
   - The change in heights is -{b, a-r+1} + {b-r, a+1}, which is zero iff b = a+1.
   - It holds for every r with 1 <= r <= a, not only r = 1.
   - For b = a+1 this gives extra Ferrers splits. All were verified for a <= 12 (kk_move.py).
   - Suggested wording: "zero iff b = a+1 (any row length r <= a)".
   - The theorem itself uses r = 1 and is unaffected.

2. **Section 3, multiplication by 3.** Say explicitly:
   - "x -> 3x mod (3t+1) with t = 2q gives F(2q, q); x -> 3x mod (3t+2) with t = 2q-1 gives F(2q-1, q)."
   - With the other pairing of modulus and t the jump multiset is 2P_t ∪ R_t or 2P_t ∪ R_{t+1}, which is not F.

3. **Lemma 3 remark.** "When both are even, halving already reduces {a,b} to {a/2,b/2}" is a reduction to a gadget question about {a/2,b/2}. That pair may have mixed parity, where nothing is proved. Suggested wording: "When both are even, halving gives {a,b} from {a/2,b/2}; Lemma 3 still applies and is new in general."

4. **Lemma I, last sentence.** Replace "Every Lemma 21.11 shape arises this way" by: "Every Lemma 21.11 shape in which every row meets some column arises this way, and then the family is a family of nonempty intervals. A shape with a row of width 0 gives the same family together with one empty interval, and contributes a jump 0, which can be dropped." The same applies to the converse step 4.

5. **Proposition L3.** Two repairs.
   - (a) The constraint mu_i + mu_{i+1} <= x_i must be required for i = 0..alpha, so that it forces mu_1 = mu_alpha = 0. Without i = 0 and i = alpha the "if" direction fails. Example: P = {1,2}, (q1,q2,q3) = (0,0,1), where data exist but no skew realisation does. 167 such mismatches among 1,346 sum-zero cases with alpha <= 4.
   - (b) Add the hypothesis sum(P) = q1 + 2 q2 + 3 q3 (the sum-zero condition), or add the data condition sum_i (x_i - mu_i - mu_{i+1}) = q2. Without it the "if" direction is false.
     - Smallest example: P = {1}, (q1,q2,q3) = (1,1,0). The data x = (0,0), u_1 = 1 exist, but no shape does.
     - 20 such cases with alpha <= 2.
   - With sum(P) = q1+2q2+3q3 the identity sum A_i = q2 follows from sum h_i = 2 sum x_i - q3 + q1.

6. **Corollary U, step 1.** If M = 1 then p_2 = 0 and b = min(p_2-1, ...) = -1, so step 1 breaks.
   - The hypothesis can hold with M = 1. Smallest case: X = {1^9, (-1)^2, (-2)^2, -3} (14 elements). Here p_1 = 9, p_2 = 0, A = 3, and 8 - 2 = 6 >= 6.
   - Hypothesis cases with M = 1: 9 of the 131-type cases at size <= 18 in each orientation (18 in total), when the "min(M,m) >= 3" restriction is dropped to m >= 3.
   - The conclusion is true there, because for M = 1 the mirror of Theorem 21.12 applies directly: positives in {1}, negatives with value set [1,m].
   - Repair: "Assume M >= 2 (for M = 1 the statement is the mirror of Theorem 21.12)". The proof is then complete.
   - The claim "131 of 12,752" is independent of this repair, since those cases have min(M,m) >= 3.

## What my code checked

All code is in src/attack2/referee_gadget2_KK/, written from the text only. The helpers' scripts were not used.

Part A.
- kk_gadget.py, kk_cases.py: permutations built from the formulas and jumps compared exactly (Counter equality) with the target.
  - Theorem 1: perm of 2Q(a,a+1), a = 1..100, 100 of 100.
  - Each Section 3 construction, tested separately over its stated parameter range up to 150:
    - x3 mod (3t+1), t = 2q: 150 of 150.
    - x3 mod (3t+2), t = 2q-1: 150 of 150.
    - q=1 even (k = 0..150): 151 of 151.
    - q=1 odd (k = 1..150): 150 of 150.
    - hole chain (q = 1..150): 150 of 150.
    - q = p (p = 1..150): 150 of 150.
    - q = p+1 (p = 0..150): 151 of 151.
    - p = 0: 150 of 150.
  - k = 0 for the odd q=1 case: the formula fails, as noted above.
  - All proved-case F(p,q) with p <= 100, q <= 100 together: 0 failures. 9,555 pairs in that range are not covered by any proved case. The smallest are (p,q) = (1,3), (1,4), (1,5), (2,4).
- kk_lemmas.py:
  - Lemma 3 identity Q(a,b) = F + F, equal sizes, all same-parity pairs with a,b <= 200: 20,000 pairs, 0 failures. The identity P_n = R_{2⌈n/2⌉} ∪ 2P_{⌊n/2⌋} for n < 300.
  - The gadget permutation (interleave of two F-perms) for 182 same-parity pairs a <= b <= 120 whose two F's are covered by proved cases: 182 of 182 jump-multiset equal 2Q(a,b).
  - {1,b}, b odd <= 399: 200 of 200.
  - Halving with {2^j a, 2^j(a+1)}, j <= 4, 101 pairs: 101 of 101. Built as interleave(concatenated reversals, gadget(O/2)).
  - Lemma 4: exhaustive search over all (sigma, S) for every (p,q) with p+q <= 7. 985 designs found, every one turned into rho by the stated recipe and checked: 985 of 985 have jumps exactly F(p,q). Every (p,q) with p+q <= 7 has at least one design.
- kk_move.py: the "r = 1 only" remark is false (see repair 1). For b = a+1 every r in 1..a works, a <= 12.

Part B.
- kk_lemmaI.py:
  - Lemma I forward: all 19,031 multisets of at most 5 nonempty intervals in [0,alpha), alpha <= 5. Of these 10,009 are non-nesting. For each, the shape (b,c) from the proof gives a permutation (own Lemma 21.11 implementation) with exactly the stated jumps: 0 failures.
  - Lemma I converse: all 36,093 shapes with alpha <= 5, beta <= 5. 26,084 have an empty row. Every other shape yields a non-nesting family with matching heights and widths: 0 failures.
  - Glue lemma: 20,000 random pairs of non-nesting families. The glued family is non-nesting, and its jump multiset and the Lemma 21.11 permutation match (Y-{a}) ∪ (Z-{b}) ∪ {a+b}: 0 failures.
- kk_L3.py, kk_L3b.py: brute force over all skew shapes against brute force over all orders and levels for Proposition L3.
  - Zero-sum multisets with alpha <= 4, P values <= 5, q_i <= 6: 1,346 cases, 0 mismatches (constraint range i = 0..alpha).
  - alpha = 5, P values <= 4, at most 7 rows: 443 cases, 0 mismatches.
  - Constraint range i = 1..alpha-1 only: 167 mismatches.
  - Without the sum hypothesis: mismatches (repair 5).
- kk_corU.py, kk_corU2.py, kk_corU3.py, kk_jm.cpp:
  - Enumerated all 13,797 interval-support zero-free sum-zero multisets with at most 18 elements. 12,752 have min(M,m) >= 3. 131 satisfy the Corollary U hypothesis in some orientation (100 in the first orientation only). Both counts agree with the report.
  - For all 131 cases and both orientations (200 instances), X, Y and Z were decided by my own exact backtracking decider, giving YES in all 600 runs.
  - For every instance the stated a, b satisfy 0 <= a <= p_1-1 and b >= 0, except when M = 1 (18 instances, the gap above). Z's sum is 0, Y has positives with value set exactly [1,M], and Y's negatives lie in {-1,-2}.
  - 150 random larger cases with M = 2..6, m = 3..5 and up to 30 elements in Y and Z: Y and Z both YES (300 of 300).
  - Not checked: Theorem 21.12 itself beyond these instances, and the helper's 300 random cases of about 660 elements.
