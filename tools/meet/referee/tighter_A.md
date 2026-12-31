# Referee A on `src/blurred/TIGHTER_CONSTANT.md` (31 Dec 2026)

**Verdict: small repairs.** Theorem 3 (error at most (5/4)√(2n) + 3n^(1/3) + 8n^(1/6) + 20, every tree, n ≥ 3) holds: I found no gap in the construction or the lemmas, and no counterexample.

## Repairs

1. **§3, "half of the contacts are early, up to 1" is false: it is up to 3/2.** The left-over unit can hold two pieces (one with β ≥ 0, one with β < 0). "Each the way that brings D towards 0" can send both early (at D = 0: the first early with D = β₁ > 0, the second, β₂ < 0, early too). The unit can sit anywhere in the order, so halfway through a later pair early − contacts/2 = 3/2. Seen by program (maximum exactly 1.5). The allowances still cover it: stream s needs at most 3 + 3/(2s) above and 7/2 + 3/(2s) below, both ≤ 5; stream B's ranges −r−3 to 4 have the room. Fix the sentence and the range "−1−1/(2s) to 3/2+1/(2s)". "Last unit" also reads as if it comes last; say "left-over unit".
2. **Headline numbers are not those of the theorem's formula.** "The form in section 4 ... smaller ... for every n > 1,701, and smaller than 4√n for n > 361" (and 2,116 at 10⁶) come from §3's E⁻, E⁺ with the *best* s₀ (`bound(n)` in `tighter.py`). Recomputed, last n where not smaller:

   | bound | than √(10n)+3 | than 4√n | value at 10⁶ |
   |---|---|---|---|
   | §3, best s₀ | 1,701 | 361 | 2,116 |
   | §3, §4's s₀ | 2,666 | 596 | 2,124 |
   | the displayed formula of Theorem 3 | 5,528 | 1,232 | 2,168 |

3. **E⁻ by one.** Leftover σ−1, stream B r+10, "constants at most 4" add to σ + r + 13 + ..., against the stated r + 12. Either say the constants on the lower side are at most 3, or write 13. The closed form is unaffected (it comes from E⁺; E⁻ has the same main term and smaller lower terms).

## Attacked and standing

* **Colour claim** (§2): correct for any tie-breaking; a forced step is followed by a wanted one, except in the one-colour tail.
* **D in a stream** ≤ m between pairs and m+2 inside: correct in all sign cases. D* = h + s₀(s₀+5)/2 + 3 adds up.
* **Edges inside pieces:** slot ≤ tag, and slot < K does imply the parent was placed before time K (the child's index is at least the number of same-side nodes at the parent's time). So only open edges count: h−1 + s₀(s₀−1)/2.
* **Leftover edges,** including K < σ and K < σ/2: correct; tags are distinct child cut nodes.
* **Ideal count:** redone with the clipping. Both inequalities hold; the short overlap near K = n/2 costs at most about κ.
* **Lower-edge ordering in stream B:** iā−ā ≤ x ≤ iā+2h is right; the tag, early and late ranges check, also when the left-over unit has one piece.
* **§4 arithmetic:** 0.75s₀² + 6.75s₀ + 3h/(s₀+1) + 14.5, then 2.25c² + 6.75c + 14.5, then 2.84n^(1/3) + 7.6n^(1/6): correct. §4's choice stays below the closed form for all n to 200,000 and in 1% steps to about 10¹⁷; s₀ ≤ h always; n ≥ σ+D*+2 fails only up to n = 13, where the bound exceeds n.
* **Tijdeman 1980:** prefix error at most 1 − 1/(2k−2) < 1 for fixed shares, which is what is used (from memory; not reread). My program merges by earliest deadline instead and asserts error < 1 at every step.
* Not checked: §6 (the 1.42√n lead and the κ → 0 remark).

## Program (`work_tighter/check.py`, written from the text; `python3 check.py closed|small|big|controls`)

Errors and k-th lengths are recomputed from the finished numbering. The colour claim, D in every stream, D*, the merging and one-to-one are asserted.

* 40,000 random draws of small trees (3 to 60 nodes, random h, s₀ ≤ 5; those with no cut node skipped): no violation.
* 882 numberings at n = 1,000, 5,000, 20,000, 100,000, 1,000,000 (path, star, random, binary, blobs of size h or mixed sizes on a root, hubs or chain; several h and s₀, one setting at 10⁶): all within E⁻, E⁺; largest E-ratio 0.95; largest error with §4's h, s₀ about 1.41√n (`big.out`).
* Controls at n = 200,000 (`controls.out`): all contacts early breaks the bound (error 1,247 and 50,069 against 1,047); streams one after another instead of merged breaks it (49,928). Dropping the size balancing or putting all cut nodes low did not break it on the four trees tried, so those controls show nothing about need.
