# Referee A on `src/blurred/EVEN_BRANCHES.md` (31 Dec 2026)

**Verdict: stands, with small repairs.** I found no gap in the theorem, in its consequences, in the α-labelling of section 6, or in the
statement of the exceptions. The argument is not delicate (one rounding lemma and bookkeeping): a stronger-model reader B is not needed.
B should write out the two repairs below and re-check the step from whole to real `u` in section 3.

## Checked by hand

* **Statement.** Proved with `176h(log₂ n + 2)³`; the `+3` form is weaker, so also true. Empty at testable sizes, as the file says.
* **Spine order**, `d·log₂ n` open edges: correct (smallest subtree first; `m ≤ d·log₂(m+1)` for `0 ≤ m ≤ d`).
* **Fluid**: `(1−ρ)(n−y) ≥` unwalked spine, `n−s_i ≥ 1`, (1), the formula for π, and section 1's evenness: correct.
* **Beck–Fiala** as proved in the file (bound `B`, 0/1 rounding): correct.
* **Rounds**: column sum `4·2·(M+1)`; per round `8(M+1)²` on `[0,u)`; `E = 8(M+1)³`; then `E+2` at every real `y`, `u`: correct.
* **Section 4**: `δ = 4h(E+2)+1`, the errors `δ`, `2δ`, `4δ+2`, the identity for `e(t)`, the final sum `≤ 22hE`: correct.
* **What follows / exceptions**: correct. `h = 2` means "at most `d` non-leaf children"; the example with legs of 2 nodes needs `h = 3` (covered by "a fixed h").
* **Section 6, pairs**: the slots are `K, …, K+4c` once each, the joining edge `K+4c+1`; α-labelling: correct (the number of hubs is even, as written).

## Small repairs (the first is the first gap in the text)

1. **Section 2 does not say which colour the walked spine has.** "σ is the speed of low spine nodes" needs: while the walk is between `i` and `i+1` units it counts with
   the colour of `v_i`. Without that, "the same holds for low nodes against P(y)" in section 4 is not determined. With it, correct.
2. **"and afterwards ρ = 1" is false.** After the last spine node is placed ρ stays a constant below 1, and the walked spine reaches its full length only at `y = n`
   (in the program ρ ends at 0.97 to 0.997). Only `ρ ≤ 1` is used, so nothing depends on it. The comment in `even.py` repeats it.
3. Trivial: for `t = n−1` (`K = 0`) the displayed formula for `e(t)` has a spurious `−1`; there `e(t) = 0`.

## Program ([`work_even/ref.py`](work_even/ref.py), output `ref.out`; written from the text)

Every later inequality is checked with the **measured** rounding error in place of `E`, so the checks are not empty. Three roundings: the proof's (threshold = largest
column sum, not above `8(M+1)`), "hold as many sums as possible", and coin flips.

* Beck–Fiala on 400 random real matrices: bound holds (worst 0.81 of it).
* All rooted parent lists to 7 nodes, every `h`, three roundings (5,039 each), and 17 trees of 30 to 466 nodes at several `h`: fit, (1), π, P equal to spine plus light,
  mixture, variation ≤ 2, column sum, `E+2`, `δ`, the places, `4δ+2`, open and straddling edges, the identity for every `t`, the final bound: no failure.
* Controls, each shows a step is used: largest child first gives 60 open spine edges against the bound 16.5 (largest error 34 against 15);
  π replaced by ½ on a root with 150 paths of 2 nodes moves low nodes 74 numbers off the plan against 0, error 36 against 5.
* Section 6 built exactly: 1,758 paths of pairs, all graceful with a threshold; control with one hub after the other (c = 10): not graceful, error 5 = c/2.
* The counts quoted in section 5 (57 cases, 52 at most 4, worst 19, 53) match `even_check.out`. `even.py` itself was not re-run; Lead 2, Lead 3 and `smooth_plan.py` were not refereed.

## Prior work on the pairs family (about 10 minutes)

**The family is very likely a short consequence of classical joining; it should not be offered as new.** In a block (`A_j`, `B_j` with `c` legs each) the labelling puts `A_j` on 0 and
`B_j` on λ+1, so the chain is "join λ+1 of one α-tree to 0 of the next by an edge" (my check of the numbers; the notebook credits the joining rule to Kotzig 1973, Lemma 5: **not re-read by me**).
A block is two equal copies of a spider joined at their centres, a shape of the doubling rules of Stanton–Zarnke and Koh–Rogers–Tan (**not read**; that they give α here is not checked).
No source seen states this family.

| source | mark |
|---|---|
| Barrientos, [Utilitas Math. 123 (2025) 195–204](https://doi.org/10.61091/um123-15): equal α-trees joined at their 0 nodes, on paths | notebook's note of an earlier full read. A spider with 3 or more legs of 2 nodes has no α-labelling, so not directly this |
| Ghosh, [arXiv:1306.2932](https://arxiv.org/abs/1306.2932): joining rules, classes of lobsters | **abstract** (a search summary says "pairwise balanced lobsters" are α: **snippet**, not checked; B or the writer should look at this one) |
| Zhu, [Zenodo 24082641](https://zenodo.org/records/24082641): explicit α-labellings of uniform lobsters | **abstract**; family list not seen |
| Barrientos, Minion, α-trees from paths of equal size joined in sequence ([core.ac.uk copy](https://core.ac.uk/download/229150452.pdf)) | **snippet**; host not reachable from here |
| Three web searches for the family by description | nothing states it |
