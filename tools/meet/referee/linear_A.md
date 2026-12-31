# Referee A on src/alltrees/LINEAR.md (31 Dec 2026)

**Verdict: small repairs.** Theorem 4 and its proof stand: I found no gap in the statement, the probability bounds, the constants or the finish. The first wrong sentence is in "In plain words" (the two examples of what is covered), and one run figure in section 4 does not reproduce.

## Repairs
1. **Example "each with between 10⁶ and k/ln k leaves, about 10⁶·k in all".** Q is then the number of leaves, and the theorem needs Q ≥ 10⁶·(i + k), that is Σ(t_r − 10⁶) ≥ 10⁶·k. With bunches near 10⁶ (or 10⁷ and exactly 10⁶·k leaves) it fails. Enough: each at least 2·10⁶ (and at least 500 ln k, at most k/ln k), and at least 2·10⁶·k leaves in all.
2. **The √k family.** "About √k nodes with √k leaves each" has about k leaves, so Q = k: **not covered**. The family meant (and run by `check_linear.py`) is C·√k nodes with √k leaves each. Then Q = C·k and i + k = k + C·√k, so **C = 10⁶ is not enough**: one needs C ≥ 10⁶·√k/(√k − 10⁶). Correct form: C ≥ 2·10⁶ and k ≥ 4·10¹². The 500 ln k threshold alone passes from k ≈ 8.4·10⁷ (√k ≥ 500 ln k). The other reading, √k nodes with C√k leaves each, also needs C slightly above 10⁶ (10⁶·(1 + k^(−1/2))); where C√k > k/ln k the cap applies and k must be larger still (about 10¹⁵ for C = 10⁶).
3. **Section 4, "One leaf each: 2 of 3 at k = 32, C = 3".** The committed program (seed 1) gives **0 of 3** there (one "no augmenting path", two "counts not reachable"). The √k figures reproduce: 23 of 24, paths at most 2.
4. Smaller. "2k such events" are 2(k − 1), harmless; 4k^(−0.3) < 1 needs k > 101. Section 3.1 "c(z) ≤ κ, a constant" holds for i = O(k) only (in general κ is of order i/k, up to order ln k or ln² k in the proof's range); the proof itself allows this. No sentence on prior work: add one before any status (Müyesser and Pokrovskiy for bounded degree is the nearest in `LITERATURE.md`; no search of mine beyond the repository).

## What was checked
| item | result |
|---|---|
| case i ≥ Wk, citation of `smaller_B` Theorem 1 | says what is used; W there includes g ≤ log₂ k, so k₀ is uniform over groups |
| cap: at most 2i/κ ≤ k/500 forbidden, any degrees | right; each number and inner edge sum used at most κ times; no ln k needed |
| spread: drift Q/499, steps 2w_r, Azuma Q²/(720000 Σw²), exponent ≥ 1.388 ln k | right; drift plus √2·Q/300 is 0.0068 Q < Q/100 |
| sums of j distinct elements | proof right; by program all 55 groups of order 10..40, and the binomial inequalities for k ≤ 600 |
| some one of n, n − 1 mod k is good; σ condition equals "leftover patterns add to 0" | right |
| lemma with the new supply condition, against `klnk_B` section 1 | right: closed patterns have use > 0.99c, weight ≤ Q/99, ν̂ ≤ 0.021 ≤ 1/40; the rest of that proof uses only d ≥ Mk and the margin λ |
| λ ≤ 2.49 ln k + 6, 100λ ≤ 500 ln k | right for large k (M₀ ≤ k, as κ = O(ln² k) at worst) |
| window, s ≥ 0, d ≤ (3κ + 6)k ≤ 3000i + 12k ≤ Q/100, d ≥ M₀k | right |
| Erdős–Ginzburg–Ziv for a general abelian group, Hall | hold as used |
| `klnk_B`, `smaller_B` cited as Proved | yes. `constant_B` is not used by the proof; only README 46.1 is pointed to |

Note: since w_r ≤ k/ln k, the hypothesis forces i ≥ 10⁶·ln k heavy nodes at least, which is what section 3.2 says in other words.

## Own program
`work_linear/own.py` (written before reading `check_linear.py`; small constants, several groups, not only cyclic): capped numbering, targets, augmenting paths, zero-sum blocks, Hall by his chain, every node and edge recounted. 48 of 54 trees cordial; the 6 failures are at 3 inner nodes (three patterns, so no spread). Controls that fail: no target adjustment (5 of 5), margin above every capacity (3 of 3), too few leaves; in `work_linear/nums.py`, patterns in a subgroup of index 2 with demands needing the other coset fail, and succeed with all patterns. Two controls in `own.py` do not discriminate and count for nothing (subgroup numbering with flat demands; uncapped numbering on a star). These runs test the steps, far below the theorem's sizes.
