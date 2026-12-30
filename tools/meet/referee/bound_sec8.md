# Referee A: BOUND.md sections 8 and 9 (30 Dec 2026)

First referee pass (Sonnet), attack by reading and by own programs. `check_hall.py` was read only after my programs had run.

**Verdict: stands with small repairs.** No gap found in Theorem A or Theorem B. One measured number in section 9 is not reproduced.

## Checked and found right
* Definitions match step B section 1: n = m + 1, length = top minus bottom, wanted counts those of 0..m and 1..m, either colouring.
* **Theorem A.** Adding k nodes and k edges raises each wanted count by exactly 1. Hall (1952) is stated and applied correctly: it needs Σc = 0, and Σ x(p_i) = 0 gives it for either colour.
* **Theorem B, base.** At least n/9 leaves, so the commoner colour has q ≥ n/18; no two of them are adjacent; N and M each add to q; edges inside R form a forest, so their lengths are independent and uniform.
* Step 1: Bernstein gives exponent at least 3q/(28ck) ≥ q/(10ck). Right.
* Step 3: the displayed condition is step B's (C) with δ = 1 (I re-derived it); probability ≥ 1/k; no divisibility case for δ = 1.
* Steps 4 and 5: β ≤ 2Δ + 2. Chatterjee's Proposition 1.1 is quoted correctly (entries in [0, 1], tail 2 exp(−t²/(4EX + 2t))). EX ≤ β; t = β + 6 ln 4k gives exponent ≥ ln 4k; the union over k values is ≤ 1/2.
* 2β + 6 ln 4k ≤ q/(2k) holds for n/k ≥ 7·10⁴ L (about 6.3·10⁴ L is already enough).
* Step 6: the rest has ks nodes; node remainders and lengths are both accounted for; the sum is 0 by (C) (the s's cancel). Erdős–Ginzburg–Ziv splits it into s zero-sum blocks, the last automatically. Composite k is fine.
* Constants: 4.3·10⁶ (k = 8) and 6.4·10⁶ (k = 11) are right. The c-term is 180ck ln(8k²); at c = k − 1 it is of order k² ln k, as said.

## Small repairs
1. **Step 2, the Chernoff range.** The form 2exp(−Δ²/(3μ)) needs Δ ≤ μ, where μ = |R|/k or (m − q)/k. With c near k, |R| can be about n/k, and then μ ≈ n/k² can be smaller than Δ. The conclusion holds: with μ ≤ n/k and n ≥ 3kL, Bernstein gives exp(−Δ²/(2(μ + Δ/3))) ≤ exp(−9L/8) above, and exp(−Δ²/(2μ)) below. Say that.
2. **Theorem A, the signs.** c_i = x(p_i) serves both colours (top p: the length is x(p) − y, so apply Hall to y and minus the length). With c_i = −x(p_i) the leaf gets minus Hall's y. Harmless, but the sentence "with c_i = x(p_i), or −x(p_i)" does not say which letter is negated.
3. **Section 9, same difference h.** Hall needs the first numbers z₁ of the group to add to 0, which the text does not say. For odd k it follows from Σ(z₁ + z₂) = 0; for even k it does not. Example: h = 0, one node (k/2, k/2), the rest (0, 0): the pair condition holds and there is no solution (run for k = 2, 4, 6, 8). The count of about 2k² left over (up to 2k − 2 per class, by Erdős–Ginzburg–Ziv on z₁) is right once blocks are chosen that way.
4. **Section 9, "26 of 20,000 at k = 11".** I get 3 of 20,000 (C++, uniform groups with sum 0) and 2 of 20,000 (second program in Python, another seed). No program in `src/gracious/` that I saw produces the 26. Replace the number, or record the program and the sampling rule. The conclusion (rarer as k grows) holds from k = 4 on: exhaustive 0.25, 0.37, 0.42, 0.33 for k = 2..5; sampled 2188, 168, 3, 0 of 20,000 for k = 7, 9, 11, 13.

## Remarks (no change needed)
* Theorem B's proof never uses c < k; only the bound 180ck ln(8k²) depends on c.
* The section title "k·ln k for these" holds for bounded c only; the text says so.
* The counterexample k = 3, (0,0), (0,0), (1,2) is right, by hand and by program.

## Programs (`work_bound_sec8/`)
* `thmA.py`: random trees to 8 nodes, k ≤ 6. 1636 good multisets all extend and recount; 1490 with a bad sum have no extension. Control with mixed colours: 11 do not extend.
* `thm.py` (`python3 thm.py 3 4 6`): carries out Theorem B **at the theorem's own size**, 679,286 to 2,960,689 nodes, k = 2, 3, 4, 6, c = 1 and k − 1, path cores and leaf-heavy random cores (some with c ≥ k). Every case finished and was recounted; the only failed draws were on (C).
* `two.cpp`, `two11.py`: section 9.

The proof of section 8 uses no computation.
