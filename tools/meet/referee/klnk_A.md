# Referee A on `src/alltrees/KLNK.md` (30 Dec 2026)

**Verdict: stands, with small repairs.** No gap found in the lemma, in Theorem 3 or in the minimal-counterexample step. The repairs are in what is said around them. The first one is the headline "order k·ln k" for every group (repair 1).

## The lemma (section 1): stands
| step | checked |
|---|---|
| patterns that are not open | their capacities add to less than (pairs used) + λk ≤ d + λk ≤ Q/100, and w ≤ c |
| θ | (Q/100 + Q/100)/(99Q/100) = 0.0202 ≤ 1/40 |
| expander mixing | the matrix ν(y − l) is a doubly stochastic circulant, other singular values \|ν̂(χ)\|; symmetry of ν is not needed |
| σ ≤ 0.01 | \|T\| < 10\|S\| would give \|S\| < 0.18\|S\|; so \|N(A)\| ≥ 10M\|S\| ≥ 5\|A\| |
| σ > 0.01 | \|U\| ≤ θ²k²/\|S\| ≤ k/16, so \|N(A)\| ≥ d − Mk/8 ≥ 7d/8 |
| length | at most ⌈log₅(Mk)⌉ + 2 new joins from each side, together λ |
| two searches | the l-copies N(A) and the backward set {l₀} ∪ partners(N(B)) each exceed d/2, so meet. Orientation is kept (new join y → l, pair l → y), so the walk contains a simple directed path |
| integrality | every augmentation is a whole-copy swap; a, l are exact; each pattern gains at most λ from c − λ or less |

## The deductions (section 2): stand
* What is taken from `smaller_B` is there: Theorem 1; the setting of its section 3 (colours, E, C1, C2, probability at least 1/k²), none of which uses its case assumption b > i/20; the tools EGZ and Hall. Flatness and spread are redone for i < Wk and are right: variance at most W + 1; Hoeffding even gives e^{−Q/(40000k)}, the text's weaker bound is enough.
* Supply: Δ + 2 ≤ W/360 holds, narrowly (0.00274W against 0.00278W); λ ≤ Δ holds. Both checked for 12508 pairs (k, g). λ ≤ Δ is asserted with no line of argument.
* s > 0, a and l in [M₀, 2M₀], leftover pattern sum 0, blocks: right, for sums and differences, even k included.
* Corollary: `alltrees_B` section 1 (put back k leaves) covers both A-cordial and k-gracious, so a smallest failing tree has at most k − 1 leaves per node, fewer than Wk inner nodes and fewer than 5Wk leaves.

## Repairs
1. **"O(k ln k)" is not uniform over groups.** W contains 400·g·ln(16gk⁴), and g can be log₂k (A = Z₂^g), so over all A the size 6Wk is O(k·ln²k). It is O(k ln k) for cyclic A and for any bounded number of factors. With these constants the g term takes over only near g = 1000, so this changes no size anyone will meet. Say "for cyclic A (or a bounded number of factors)" in the title, the Corollary and any report.
2. **Small k.** For k ≤ 5 the case i < Wk of Theorem 3 is empty (Σ min(t_r, k) ≤ ik < 5Wk), and 6Wk is larger than the (Wk + 4)k of `smaller_B` Theorem 2, which already gives all trees. The gain is from k = 6 on.
3. **Prior work is missing, and "where it was k²·ln k" needs it.** Hovey 1991, as quoted by [Driscoll, Krop and Nguyen](https://arxiv.org/abs/1604.02105), Theorem 2.9: if all trees and rooted forests with k vertices are k-cordial, then all trees are k-cordial. For sums mod k that is a finite check at order k, far smaller than 6Wk. It is a sufficient test only, so it does not say that a smallest non-cordial tree is small, which is what KLNK says. Cite it once (`lit_large_trees_30dec.md` and `bound_B` already do) and say that "was k²·ln k" refers to the bound on a smallest failing tree in this repository.
4. **Section 3 says "exactly as in the lemma".** `check_klnk.py` uses λ = 3, falls back to λ = 1, searches from all free y at once and takes every pattern with a free leaf and room. Its paths of 4 new joins exceed its own λ = 3, so capacities are not guaranteed there. Say "by augmenting paths, with a much smaller slack". The reported 215 of 216 was reproduced.

## My own runs
`sh tools/meet/referee/work_klnk/run.sh` (written and run before reading `check_klnk.py`; the commands were run one by one, the script itself not as a whole).

| run | result |
|---|---|
| whole trees **at the theorem's size**, strict lemma, recounted from the definition: k = 7, 8, 9 (Z₃×Z₃), 11; sums and differences; 1.8·10⁸ to 3.2·10⁸ nodes | 5 of 5 right |
| controls, must fail: no C2 (sums; differences); identity order in place of Hall | all 3 fail |
| the lemma alone at its own constants, k = 100003 and 1000003, patterns on a subgroup of index 2, 3, 6, random or block-shaped demands | 4 of 4 complete, paths at most 2 new joins (λ = 20, 22), capacities kept |
| control, must fail: capacities about twice the average demand (no supply) | fails after 100004 of 150004 pairs |

**What they do not show.** In the whole trees every augmenting path had length 1: for small k each pattern is plentiful, and the expansion is not exercised. In the lemma runs paths longer than 1 are rare (at most 18 of 1.5·10⁶). Long paths are covered by the written argument only. No computation is part of the proof.

## Prior work
Read: the rows of `LITERATURE.md` and `lit_large_trees_30dec.md` on cordial trees; Theorem 2.9 and Lemma 2.10 of Driscoll–Krop–Nguyen (passage). Snippet: one web search, which showed no bound on a smallest counterexample of order k ln k. `public_work_survey_26dec.md` has nothing on this. Unread: Hovey 1991.
