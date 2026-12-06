<!-- Helper hand-back, saved verbatim by the coordinator. -->

I found no gap in any of the main proofs in either report. Two proofs need a stated hypothesis added (Proposition L3, Corollary U), and two side remarks need rewording (the Theorem 1 "Picture" remark, the Lemma I converse). The only failed proof step is in Corollary U at M = 1, and the statement itself is still true there.

I could not write `src/attack2/referee_gadget2_JJ/REPORT.md`: the harness refused report files, so this text is the report. My scripts are in `/home/user/graceful/src/attack2/referee_gadget2_JJ/` (`jj_lib.py`, `jj_gadget.py`, `jj_gadget_extra.py`, `jj_jumps.py`, `jj_L3.py`, `jj_corU.py`). I wrote them from the README and report text only and ran the helper's script only afterwards to compare. Nothing outside that directory was edited, and nothing was committed.

**Verdicts**

**(A) `src/attack2/explore/gadget2/REPORT.md`**

- **Theorem 1 ({a, a+1} is a gadget, a ≥ 1): no gap found.**
  - The "Picture" remark needs a repair. It says moving a row of length r from δ_b to δ_a balances the column heights "only for b = a+1, r = 1". That is false.
  - The change in column heights is −{b, a−r+1} + {b−r, a+1}, which is zero for b = a+1 and every r. Every 1 ≤ r ≤ a gives an equal split. Example: a = 2, b = 3, r = 2 gives λ = (3,1), μ = (2,2,1). With r = a+1 the move only swaps the two staircases, so the sizes stay unequal.
  - Suggested wording: "which is zero only for b = a+1; every row length 1 ≤ r ≤ a then works (r = 1 is the choice used)." The proof does not use this sentence.
- **Corollary, halving ({2^j a, 2^j(a+1)}): no gap found.**
- **Corollary, Theorem 22.21 needs no certificate when O′ is cut into proved gadget pairs, plus the window {b} when z ≥ 1: no gap found.** The step is a union of jump multisets, as in the proof of Theorem 22.21. The excluded cases (α) and (β) are not affected, since they have z = 0 and |O′| = 1.
- **Lemma 3 (F-split): no gap found.**
- **Lemma 4 (design form): no gap found.** The odd targets are {2σ(c)−1} and the even targets are {2n+2−2σ(c)}; the mirror negates each jump.
- **§3, trivial cases (p = 0; q = p; q = p+1): no gap found.**
- **§3, multiplication by 3, both moduli: no gap found for every t ≥ 1.**
  - Modulus 3t+1: the middle block is [t+1, 2t] and gives R_t.
  - Modulus 3t+2: the middle block is [t+1, 2t+1] and gives R_{t+1}.
  - q = 1 (t = 1 and t = 2) works.
- **§3, q = 1 with p = 2k+2: no gap found.** It is valid from k = 0 (N = 6: the pairs (2,6), (3,1), (4,5)).
- **§3, q = 1 with p = 2k+1, k ≥ 1: no gap found.**
  - The seven domain blocks partition [1, 4k+4], and so do the image blocks.
  - The jumps are exactly the evens ±2..±(4k+2) and ±1.
  - k = 1 works; there the block [2k+3, 2k+1] is empty.
  - The exclusion k ≥ 1 is needed, and the report states it: at k = 0 the formula assigns position 2 twice. That case (p = q = 1) is covered by the trivial case q = p.
- **§3, p = 2q−2 (hole chain): no gap found.** It is valid from q = 1, where it is the swap (1,2) = R_2.
- **"{1, b} is a gadget for every odd b": no gap found.** It is F((b−1)/2, 1) ⊔ R_{b+1}, and q = 1 is covered for every p.
- **No small-parameter exceptions are missing from any §3 statement.**
- **The count of 164 pairs with b ≤ 60 is reproduced.** The split 59 / 29 / 76 comes out when halving is applied before the F-split; with the F-split first it is 59 / 32 / 73.

**(B) `src/attack2/explore/jumps2/REPORT.md`**

- **Lemma I: no gap found in the forward direction.**
  - The converse sentence "Every Lemma 21.11 shape arises this way" needs a repair. Lemma 21.11 allows empty rows (w_y = 0), which become the empty interval [l, l), but Lemma I requires nonempty intervals.
  - Suggested wording: "Every Lemma 21.11 shape with no empty row arises this way (empty rows only add zeros)."
- **Glue lemma: no gap found.** This covers both the interval statement and the jump form (Y − {a}) ∪ (Z − {b}) ∪ {a+b}. The row version follows by transposing the shape, which is the inverse permutation.
- **Proposition L3: no gap found in either direction, but the statement needs a hypothesis added.**
  - The level data never mention q₂, so the "if" direction holds only when ΣX = 0. Then q₂ = ΣA_i is forced, because Σh_i = 2Σx_i + q₁ − q₃ and ΣA_i = Σx_i − 2q₃.
  - Without ΣX = 0 the statement is false. Example: P = {2}, q₁ = 2, q₂ = 5, q₃ = 0. Level data exist (α = 1, u₁ = 2), but {2, −1, −1, (−2)^5} has nonzero sum.
  - Suggested wording: add "with ΣX = 0", or equivalently "with q₂ = Σ_i (x_i − μ_i − μ_{i+1})".
  - The rest of the argument is correct:
    - the conditions at i = 0 and i = α force μ₁ = μ_α = 0;
    - width-3 rows centred at i and at i+1 both cross boundary i;
    - with widths ≤ 3, the only possible nesting is a width-1 row in the middle cell of a width-3 row, which is u_i·μ_i ≠ 0;
    - each cell's height is x_{i−1} + x_i − μ_i + u_i.
- **Corollary U: gap at small parameters. The statement is true; the proof needs a repair.**
  - Interval support (support ∪ {0} is an interval) and m ≥ 3 still allow M = 1. The hypothesis then reads p₁ ≥ A + 6.
  - With M = 1 we have p₂ = 0. Step 1 then sets b = min(p₂−1, ⌊(A+3)/2⌋) = −1, so Z is not defined. Step 3 ("Y keeps a 1, a 2") fails too.
  - Smallest case where the proof fails: X = {1^9, (−1)^2, (−2)^2, −3} (14 elements), which gives b = −1, a = 8.
  - The statement still holds when M = 1: every positive element is 1, so X is directly in the mirror class of Theorem 21.12. My exact decider confirms that this X is a jump multiset.
  - Suggested wording: add "M ≥ 2" (and "m ≥ 2" in the mirrored statement), or add the sentence "If M = 1, X is covered by the mirror of Theorem 21.12."
  - The helper's `corU.py` never meets this case, because it skips every X with max(X) ≤ 2.
  - For M ≥ 2 every step checks:
    - 0 ≤ a ≤ p₁−1;
    - Z has sum 0, positives in {1, 2}, and negative values exactly [1, m];
    - Y has positive values exactly [1, M], negatives in {−1, −2} (q₁, q₂ ≥ 1 since m ≥ 3), and sum 0.
  - The README §21 summary of this result also omits "m ≥ 3". That is harmless: if m ≤ 2, Theorem 21.12 applies directly.

**What my code checked**

- **`jj_gadget.py 120`:**
  - Theorem 1: built from the two Ferrers diagrams via Lemma 21.11 and interleaved, for a = 1..120. Every result has jumps exactly 2Q(a, a+1).
  - Halving: 349 pairs {2^j a, 2^j(a+1)} with entries ≤ 480, all built and checked.
  - §3, each case separately, every parameter from its smallest value:
    - trivial cases: 360;
    - multiplication by 3 with modulus 3t+1 (p = 2q): 120;
    - multiplication by 3 with modulus 3t+2 (p = 2q−1): 120;
    - hole chain, q = 1..120: 120;
    - q = 1, even p, k = 0..119: 120;
    - q = 1, odd p, k = 1..119: 119;
    - the odd-p formula at k = 0 is confirmed not to be a map.
  - Multiplication by 3 for every t = 1..359, both moduli.
  - Lemma 3 multiset identity and equal sizes: all same-parity pairs a < b < 200.
  - {1, b} for odd b = 3..239: built and checked.
  - All 164 pairs a < b ≤ 60 that the proved formulas cover: built and checked.
- **`jj_gadget_extra.py`:**
  - The category counts above.
  - The Picture remark: 55 valid (a, b, r) with b < 12, all with b = a+1, including r ≠ 1.
  - Lemma 4 exhaustively: every σ in S_n and every column set S, for n ≤ 7, gave 985 designs. Each was turned into ρ by the stated rule, and each ρ is a permutation with jumps exactly F(p, q).
- **`jj_jumps.py`:**
  - Lemma I: all 113,828 non-nesting interval multisets with α ≤ 6 and |F| ≤ 6. In each, the proof's Lemma 21.11 permutation has exactly the claimed jumps. Those with at most 9 elements also lie in the set of jump multisets of all permutations of [1, D], D ≤ 9.
  - Converse: all 36,093 Lemma 21.11 shapes with α, β ≤ 5. The rows form a non-nesting family with the same multiset; 26,084 of these shapes contain an empty row, which is the caveat above.
  - For sizes ≤ 9, the zero-free multisets from shapes and from families are the same 657.
  - Glue lemma: 3,000 random glued pairs; each union is non-nesting and its jumps are as predicted.
- **`jj_L3.py 5 8`:**
  - All zero-free Lemma 21.11 shapes with α ≤ 5, β ≤ 8 and widths ≤ 3: 54,010 shapes, 3,597 distinct multisets.
  - All L3 level data in the same box: 54,010. Each was built into an interval family, its non-nesting, heights and permutation checked.
  - The two sets of multisets are equal, so both directions hold in this box. At (4, 7) the counts are 6,038 on each side.
  - The identity Σh = q₁ + 2q₂ + 3q₃, with q₂ = ΣA_i, was asserted on every datum.
- **`jj_corU.py`:** 1,707 parameter vectors that satisfy the hypothesis.
  - Ranges: M ≤ 4 with m ∈ {3, 4} and multiplicities 1..6; M = 5, 6 with m = 3 and multiplicities 1..3; M = 1 with p₁ ≤ 30.
  - 738 vectors pass steps 1–3, with Y and Z checked against the Theorem 21.12 hypotheses. In 336 of them Y and Z have at most 12 elements, and both were decided exactly as jump multisets.
  - Step 1 fails in 969 vectors, all with M = 1; the smallest is the one given above.
- **Comparison with the helper:** its `gadget2.py 60` reports 655 F(p, q) built, 164 pairs split 59 / 29 / 76, and 0 failures, which agrees with my counts.
