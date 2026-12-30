# Referee: sections 0, 4, 5 of `notes/proofs/constant_B_30dec.md` (30 Dec 2026, Sonnet, by reading and program)

**Verdict: stands with small repairs** (wording only; no gap found in §0, §4, §5, for differences or for sums).

Scope: §0, §4, §5 and the definitions they cite. §1–§3 (balanced copies, the load bound μ, the pattern supply) were
taken as given. The check programs in `notes/proofs/check_constant_B` were not opened.

## Checked by hand
* §0: necessity of (C) for both signs; the swap of colours (M_l to M_−l turns ε = −1 into ε = +1); Φ; the values of c_a
  (merged single −8, merged gadget −12, leaf −1 or −3; all 0 for merged nodes with sums); g* = 1 in case B; the counts
  10L, 9 and n/36; the five-node paths are disjoint. Corollary 1 is consistent.
* §4: the four lengths; Θ = 0 at the start and its change 4h (differences) and 0 (sums); |O| even and ΣO in 2G;
  ΣF − ΣG = s₀; the parity of B after the k gadgets and after the two more, including s₀ = 0; 2τ = 0; the last gadget
  leaves B even and sends τ to 0; the bounds 9, 60, 20, 12.
* §5: τ = 0 in case A; Lemma B; the pattern equation; the excess patterns add to Σ_I′ z, so the rest add to 0;
  Erdős–Ginzburg–Ziv block by block; Hall inside a block; the final counts are A_y and δ·B̂_l.
* Groups with many elements of order 2: there 2G is small or 0, so s₀ = 0 in Z₂^r and e, τ can be any element of
  order at most 2. No step divides by 2 where it is not allowed: e with 2e = s₀ exists because s₀ is in 2G.

## Small repairs
1. Corollary 2: say that it is for **sums** (the usual A-cordial). The difference version also holds: after colouring
   so that I is top, the ε = −1 half of (C) is implied by necessity once ε = +1 holds; one sentence would cover it.
2. §6, last-but-one bullet: "Without the gadget with −e the finish fails" needs "for differences, when 4G ≠ 0".
   For sums, and for groups of exponent dividing 4, that gadget is not needed (Θ does not move by it). This agrees
   with the program below. The proof itself is right as written.

## Program
[`work_gadget/gadget.py`](work_gadget/gadget.py): §4 alone, on actual five-node paths v–u₁–m–u₂–w. Random wanted
counts with Θ = 0 (τ random among all elements of order at most 2), random D/D′, F, e, g₀ and gadget values; Hall's
permutations by his chain argument. From the labels on the nodes it recounts numbers and lengths and checks: every
remaining length count even and nonnegative, totals, τ = 0, the bounds 60/20/12.

Groups: Z2, Z2², Z2³, Z2⁵, Z2⁷, Z2×Z4, Z4², Z2²×Z4, Z3, Z6, Z8, Z9, Z16, Z3², Z5², Z2×Z8, Z4×Z8, Z2³×Z3; differences
and sums. Raw output in `work_gadget/out_[a-d].txt`.

| run | failures / runs |
|---|---|
| §4 as written | **0 / 5710** |
| control: D = all of O | fails (odd length left) in every group tried with elements to split, never in Z2 |
| control: no last gadget | fails (τ ≠ 0) wherever τ ≠ 0 occurs |
| control: no gadget with −e | fails for differences in Z3, Z6, Z8, Z9, Z16, Z3², Z5², Z2×Z8, Z4×Z8, Z2³×Z3; never for sums or exponent dividing 4, as expected |

**Not tested by program:** §5, whole trees, the cut and the constant C.
