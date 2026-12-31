# One even plan: fix the inner nodes near the ends, split only the leaves (31 Dec 2026, a scan)

**Found.** Give the inner nodes of a tree fixed numbers at the two ends of 0..n−1, with their own edge lengths in solid blocks, and let each leaf be shared out in fractions among the numbers in between. On 36 random inner trees with uneven leaf counts this comes out **exactly** (every number once, every length once, in fractions): **Observation**, n = 243 to 527, inner trees of 8 to 17 nodes. And an exact split in fractions gives a real numbering with error at most of order (log n)² (section 3, argument written here, unrefereed), however many inner nodes there are.
If the split could be **proved** to exist, every such tree would have a numbering within a few multiples of (log n)² of graceful. It is not proved, and it is not true of every shape or placement (section 4).

![](../../figures/one_plan.png)

*Left: the plan. Right: a tree of 17 nodes numbered that way, exactly gracefully ([script](../figs/one_plan.py) re-checks it).*

## 1. The plan with no condition is empty

Give every node of one colour the number x, spread evenly over [0, 1], and every node of the other colour 1−x (scale 0..n−1 to [0,1]). Every number is used evenly, and every edge has length |1−2x|, also spread evenly. This holds for **every** tree. So "slots and tags have the same law" alone says nothing; some narrowness must be asked for. (Narrow only *relative to n* is not enough either: the proved [4√n bound](../../notes/proofs/every_tree_B_31dec.md) already gives every tree widths going to 0.)

## 2. The condition scanned

An **anchored plan**: a set of nodes, the *core* (here the inner nodes), has width 0; each other node, a leaf, has any spread; numbers and lengths are each used once in total. It is a finite linear program (a fractional matching of leaves to numbers), so no grid is involved.

The core is **solid** when, numbering it gracefully in itself by 0..|core|−1 and cutting at some p, every edge across the cut is longer than every edge on one side of it; then the part below p stays at 0..p−1 and the part from p moves to the top of 0..n−1. The free numbers are one block in the middle.

*No expected answer was written down before the first run; the brief asked for one.*

## 3. What an exact split is worth (by hand, unrefereed)

Let the core be placed with the free numbers one block, and let x[h,b] ≥ 0 be the share of number b that is a leaf of core node h: Σ_b x[h,b] = c_h (its number of leaves), Σ_h x[h,b] = 1 for every free b, and F = Σ_ℓ |(edges of length ℓ, counted in fractions, core edges included) − 1|.
**Then the tree has a numbering with error at most F + 8(M+1)² + 1, M = ⌈log₂ n⌉.** (Error: |#(edges of length ≤ t) − t|, largest over t.)

*Argument* (Beck–Fiala, as in Lemma 5 of [below_half_B](../../notes/proofs/below_half_B_31dec.md)). Unknowns x[h,b]; rows: each h (sum c_h), and the sum over each dyadic interval of numbers and of lengths. Each unknown is in at most Δ = 2(M+1) dyadic rows. Hold an h-row while it has a fractional unknown (then it has two) and a dyadic row while its fractional unknowns weigh more than 2Δ. With f fractional unknowns there are at most f/2 of the first and fewer than f/2 of the second, so one can move along a line until another unknown is 0 or 1. A released row then moves by at most 2Δ. A prefix is at most M+1 dyadic intervals, so every prefix count of numbers and of lengths ends within ρ = 4(M+1)² of its start. Every h has exactly c_h leaves. Numbers may be hit twice or not at all: hand the free numbers out in the order of the numbers hit; no leaf moves more than ρ+1, so length counts move by at most another ρ+1. ∎

Tried on 7 exact splits, n = 90 to 440: real numberings with error 3 to 9 where √n is 9 to 21 ([script](one_plan_round.py), [output](one_plan_round.out)). One small case had no exact split (path of 20 with 20 leaves placed at random).

## 4. Which shapes have it

"Misses" = F, the total amount by which lengths are absent or doubled in the best split. All by linear programming.

| shape (n about 100 to 1900) | core | misses |
|---|---|---|
| random inner trees of 8–17 nodes, ~30 leaves per node, equal, random or very uneven counts, not all on one side ([script](one_plan4.py), [output](one_plan4.out)) | solid | **0** in 36 of 36 |
| path of 30–200 with leaves on every node, 1 or more per node ([3](one_plan3.out), [5](one_plan5.out), [9](one_plan9.out)) | solid | **0**, except the one case above |
| random inner trees of 14, exactly 1 or 3 leaves on each | solid | **0** in 8 of 8 |
| N equal pieces (stars), N = 3–50; random sizes ([script](one_plan.py), [output](one_plan.out)) | all lengths different | 0 or 2 |
| one star of 500 beside 20 of 3; sizes 1, 2, 4, …, 256 | all lengths different | 7; 5 |
| pieces of pieces (3×3 to 10×10, and random leaf counts) | all lengths different | 1 to 5 |
| pieces of pieces 3×3, 4×4; two nodes with 6 pieces each ([output](one_plan8.out)) | solid | 2, 4; 7 |
| spider, 200 legs of 2 nodes | all lengths different | 2 |
| huge star beside a path: star on the node numbered next to the middle block | solid | **0** |
| the same, star on the node numbered 0 | solid | about the path's size (18 for 20, 38 for 40) |
| leaves only on one side of a long core ([output](one_plan9.out)) | solid | grows with the core (16, 30, 58 for 30, 60, 120) |
| fewer leaves than core nodes (1 per 4) | solid | about a third of the core or less (18 of 60, 38 of 200) |

So the failures are about **where** things sit: a very heavy node must be numbered next to the free block, and both ends should carry leaves. The small shortfalls on the two-layer shapes, where many inner nodes have no leaf, are not explained.

Three more measurements:
* **The core's lengths matter.** Same paths, core lengths only all different and not in blocks: 6 to 24 missed, against 0 ([output](one_plan3.out)).
* **A flaw passes through without growing:** swapping core numbers so that core lengths are off by 8, 12, 32, 50 gives misses 4, 6, 16, 25, half each time ([output](one_plan6.out); one path, one seed each).
* **The core need not be at the ends** when leaf counts are equal (spread evenly over 0..n−1: still 0); with uneven counts a spread core misses up to 99 ([output](one_plan7.out)).

Bounding how much a leaf may concentrate (at most C times an even spread) makes the split miss more, about in proportion to the number of pieces at C = 2 ([output](one_plan.out)). The rounding does not need that bound.

## 5. What is missing, and what it would not give

* **The lemma:** *for a solid core and enough leaves, suitably placed, an exact (or polylog) split exists.* "Suitably" is not yet a condition; finding it is the next step. By sums, F = 0 needs a relation between the leaf numbers used by the two ends which fails if one end carries nothing and is far off in offsets.
* **It is one layer.** It treats trees whose core can be numbered solidly by hand or search, plus leaves. Big branches that are themselves deep are not leaves. Repeating it layer by layer does **not** follow: the numbering it produces is not solid. A spread core would allow repeating, and fails there for uneven counts.
* Prior work on adding leaves to a graceful tree was not searched in this unit.

## Words

| word | plain meaning | example |
|---|---|---|
| core | the nodes whose numbers are fixed first | blue in the figure |
| solid | core lengths form full blocks, long ones across the two ends | core 0, 16, 1, 15, 2 has lengths 16, 15, 14, 13 |
| split | a leaf shared among numbers in fractions | half on 7, half on 9 |
| misses, F | length absent or doubled, in total | exact = 0 |
| one side | the leaves hang only on core nodes at one end | |
