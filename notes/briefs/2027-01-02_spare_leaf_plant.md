# Brief: prove rule 2 (plant), or find what it rests on

2 Jan 2027 UTC, acting helm. **Live target:** [`notes/spare_leaf.md`](../spare_leaf.md). Model: the stronger one (a proof with no known route). Up to three hours. Started at 01:03 UTC beside the [test](2027-01-02_spare_leaf_test.md): if that breaks the factor n, go on with item 3 (existence), which is enough for the induction together with rule 1.

**Aim.** *n·L(T↑) ≥ L(T).* A map from the labellings of "T and a leaf at v, v on 0" to those of "v between T and a leaf's neighbour", at most n to one. Both trees: n+1 and n+2 nodes.

1. Small: the exact counts refined by the spare leaf's number, T to 8 nodes. In T with the leaf on a: the other numbers are 1..n without a, the lengths the same set. In T↑ with the leaf on b: v on c, and the lengths of T are 1..n+1 without b and c. When b = n+1 or c = n+1, what remains? Which classes carry the inequality, which a can be reached from which (b, c)?
2. The star is exact for even n: the map must be n to one there. Write that map. Then the star with one leg, the star rooted at a leaf.
3. Existence only (L(T) > 0 gives L(T↑) > 0) is already enough with rule 1: try it separately, by a move that changes few numbers.
4. Rule 1 with S a single edge: L(T∨edge) ≥ 2·L(T). Two leaves at the root against one.
5. A fifth for your own lead.

Look first in [one leaf](../one_leaf.md) §4, [gluing cases](../gluing_cases.md), [every length spare](../every_length_spare.md) for dead ends.

**Ends the attempt:** the refined counts show that no map changing a bounded number of numbers can do it. Report `notes/spare_leaf_plant.md`, result first, picture, Words table.
