# Referee A: the gluing inequality ([notes/gluing.md](../../../notes/gluing.md)), 1 January 2027 UTC

## Verdict

**No counterexample found. The implication is correct. But it is immediate, not an induction, and two sentences of the note are wrong.** The inequality stays a Conjecture.

1. **The implication holds, and almost all of it is assumed.** Because the right side is `max(1, ..)·max(1, ..)`, it is always at least 1. So the inequality says outright that every node with two or more neighbours carries 0, except in the `D(a,b)` case. By the reduction already Proved in [README §15](../../../README.md) ("Which vertices can carry 0"), that *is* Van Bussel's conjecture. The inequality is therefore **Van Bussel's conjecture plus a lower bound on the count**. The sentence "It compares a tree with its own parts, so it is an induction" should go: the only induction used is the leaf peel.
2. **"If one of the two is an α-labelling this is classical" is wrong for `Z`.** Huang, Kotzig and Rosa give a graceful labelling of the glued tree, but the shared node gets the α-labelling's boundary number, not 0. Smallest clean example: `D(2,1)` is two planted stars (a path of 2 nodes from the root to the middle of a star with 2 leaves, and with 1 leaf). **Both** parts have α-labellings with 0 on the root (2 and 1 of them), and the glued tree has `Z = 0`. Anyone using "one side is α, so 0 stays on the root" as a building rule should check this.
3. **"It is tight only beside the exceptions ... glued to something very small" is wrong.** For every odd `a`, `D(a,a+2)` has `Z = a!·(a+2)!`, exactly the product, with both parts as large as you like. Reason: `Z(D(a,b))` is `a!·b!` times the number of solutions in README's divisor rule, and here the only one is `d = 2, j = 0` (for `a ≥ 5`, `m = 2a+4 > 12`: any `3 ≤ d ≤ m/3` has `m/d + d − 3 < a`, and `d = m/2` allows neither `a` nor `a+2`; `a = 1, 3` checked by hand). Found by program at (5,7), (7,9), (9,11). So **no bound with a binomial factor, or any factor above 1, can hold** for all pairs.

## The implication, line by line

| step | finding |
|---|---|
| Planting, `Z(R) = Z(R′)` | Right. 0 on a leaf forces `m` on its neighbour; `x → m − x` is a bijection back. Holds for `R` a single edge (`R′` one node, `Z = 1`). |
| Claim, root with one neighbour | Right. If `R′` is exceptional or planted-exceptional, `R` is planted-exceptional, which the claim excludes. |
| Claim, root with two or more | Right: one branch is `T`, the rest `S`, both with at least 2 nodes. Needs only "right side ≥ 1". |
| Wording of the exceptions | "and those with a bare path hung at their root and rooted at its end" reads as if *any* tree. Meant: an exceptional `D(a,b)` with a bare path hung at `w`, rooted at its far end. |
| Every tree graceful | Right, and shorter than written: diameter ≥ 5 has a node with two neighbours, which is not in a tree of diameter ≤ 4, so the inequality applies to it directly. Diameter ≤ 4 is Classical. |
| Van Bussel's conjecture | Follows (leaves by planting). |
| A factor equal to 0 | Then the inequality says only "at least the other factor". The plain product `Z(T∨S) ≥ Z(T)·Z(S)` would say nothing there. |
| `S` a single edge, `Z(T) ≥ 1` | Right. Repeating it: a star glued at its middle, with `k` leaves, gives at least `k!·Z(T)`, which is the product. |

**Suggested repair of the framing.** State two things apart: (i) Van Bussel's conjecture for nodes with two or more neighbours (known conjecture); (ii) new: `Z(T∨S) ≥ Z(T)·Z(S)` outside `D(a,b)`. Only (ii) is a step from parts to whole, and it works only at a split where both parts have `Z ≥ 1`. Whether every tree has such a split was not looked at here.

## Trying to break it

Own program, written without reading `src/glue/` (`gluing_check/z.cpp`: numbers the nodes from the root down, identical sibling branches taken in order and multiplied back). It reproduces 74,708 pairs to 14 nodes with 14 below the product, all exceptional with count 0, and README's counts of exceptional rooted trees (1, 1, 3, 3, 4, 5, 9, 9, 14).

| run | pairs that hold | failures | left unsettled |
|---|---|---|---|
| all pairs, glued tree ≤ 14 nodes, exact | 74,694 + 14 exceptional | 0 | 0 |
| all pairs, glued tree of 15 nodes | 128,363 + 2 exceptional | 0 | 0 |
| families near the exceptions (planted `D(a,b)`, stars, stars of stars, double stars, paths, spiders) with each other and with all trees to 7 nodes, to 20 nodes | 54,663 + 38 exceptional | 0 | 0; 3,315 with product over 3·10⁷ were skipped |
| random pairs, glued 14 to 24 nodes | about 7,380 | 0 | 30 (node limit), of which 2 follow from the single-edge argument; 31 more had a part too slow to count and 7 a product over 10¹⁷ |
| **neither part has an α-labelling with 0 on the root**: all pairs with parts ≤ 12 nodes, glued ≤ 18 | 41,066 | 0 | 0 |
| the same kind: part of glued size 19, and random to 22 nodes | 6,853 + 2,665 | 0 | 0 |

The 28 unsettled random pairs had a nonzero count still below the product when the search stopped. That is not evidence either way. No second method was needed, since nothing failed.

**The α-free pairs are not where it is tight.** Their least ratio (glued count / product) in the random runs (exact to 17 nodes) was 34.5, rising with the smaller part (5 nodes: 34.5; 9 nodes: 1,194). This was a sample, not a minimum over all such pairs.

**Least ratio by size of the smaller part** (all pairs to 14 nodes, nonzero counts): 1 for 2 to 6 nodes, 3 for 7 (only because 14 nodes is too few; `D(5,7)` has 15). When one factor is 0 the count is well above 1 (6 and up, growing with size).

**The note's remarks on legs** (rooted trees `T` of 3 to 11 nodes with `Z ≥ 1`): a leg adding 3 or 4 nodes at least doubles `Z`, no exception; adding 2 nodes, `Z` drops below `Z(T)` only in 4 cases, all exceptional with `Z = 0`; adding 1 node, never.

## Literature (half an hour, public search only)

| source | read? | what it gives |
|---|---|---|
| Superdock, [*The graceful tree conjecture: a class of graceful diameter-6 trees*](https://arxiv.org/abs/1403.1564) | the sections on constructions (§2) | Stanton–Zarnke Δ-constructions (copies of one tree); Chung–Hwang: Δ of two 0-rotatable trees is 0-rotatable; Huang–Kotzig–Rosa Theorems 2.33, 2.34 (identify at the nodes numbered 0; the shared node does not keep 0) |
| Chung, Hwang, *Rotatable graceful graphs*, Ars Combin. 11 (1981) | **not read**, no copy found | known here only through the above |
| Van Bussel 2004 (*0-centred and 0-ubiquitously graceful trees*) and 2002 (relaxed labellings) | **not read**, search summaries only | the conjecture and the `D(a,b)` trees |
| [arXiv 2312.16235](https://arxiv.org/abs/2312.16235) (0-rotatability of rooted symmetric trees) | introduction only | survey of partial results |
| [arXiv 2610.34877](https://arxiv.org/abs/2610.34877) (count of graceful labellings of all trees) | abstract and introduction | total counts over all trees; nothing on a fixed node or on gluing seen in what was read |

No inequality between `Z` of a one-point union and `Z` of its parts was found in what was read. The searches were short.

## Rerun

`sh tools/meet/referee/gluing_check/run.sh` (about 50 minutes, one thread; logs go to a temporary folder). The table's counts come from these steps as first run; the family run was made with the lower skip limit of 3·10⁷, which the script has since raised to 10¹⁷.
