# Referee A: the few-bearers part of `paper/cordial/draft_gadget_unrefereed.md` (30 Dec 2026, Sonnet)

**Verdict: stands. No gap found.** Read: §5 case B with what it uses (§2 Hall, EGZ, swap lemma; Lemma 1; Lemma 3, δ = 2).
Not read: case A, Lemma 2, §6, the appendix.

## Attacked by hand
* Counting: |X| ≤ 2b, degree sum ≤ 5b, not deep ≤ 12b; bottom deep nodes ≥ 3i/20; the five-node paths are disjoint.
* H is a tree; the three affine conditions are solvable, hence probability ≥ 1/k³; variances 4w and w + 2; the means of A, B.
* Lemma 3: the four values; Θ moves by 4h / 0; parity after the k gadgets and the two more (s₀ = 0 included); the last
  gadget sends τ to 0 for both signs; 9 / 12 / 60 / 20; excess bound, swap lemma, patterns of the rest add to 0.
* EGZ for a general finite abelian group (the step from a subgroup and its quotient).
* Constants: 200 ≤ μ < q/k, 4μ + 2 ≤ w/160 hold for w ≥ 10⁸L.

## Program ([`work_section4/s4.py`](work_section4/s4.py), written for this; nothing imported from `paper/cordial/check`)
Groups Z₄, Z₆, Z₂², Z₂×Z₄, Z₃², Z₁₂, sums and differences. It runs the argument **as rewritten** in
[`section4_gadget.md`](../../../paper/cordial/section4_gadget.md) (same steps as the draft, other proportions).
* `finish` (gadgets and finish alone, on real five-node paths, at the section's thresholds: 12 gadgets and
  ⌈3.5D + 196⌉ singles per pattern, counts up to D off flat): **0 failures in 1440 runs** (D = 1, 60, 300).
* `trees` (the whole section, recounted from the tree): **48 of 48** trees, about 97,000 to 194,000 nodes.
* Controls: without the last gadget τ ≠ 0 is left (all groups except Z₃², where 2τ = 0 forces τ = 0). Without the
  gadget with −e, differences fail in Z₆, Z₃², Z₁₂; no failure for sums or where 4A = 0 (Z₄, Z₂², Z₂×Z₄), as expected.
**Not run:** the theorem's own size (w ≥ 2.5·10⁶; the trees have w = 16,000 or 24,000), and the random numbering is
steered there: the leaf conditions and (Φ) are solved for, not waited for.

## Remarks
* The draft's proportions (half gadgets, half singles) do not fit under the paper's 4·10⁵: with them the excess bound
  exceeds the supply. With ⌈i/40⌉ singles and ⌈i/250⌉ gadgets it fits, since only 12 gadgets of a pattern are used.
