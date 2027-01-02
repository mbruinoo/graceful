# One spare leaf: two inequalities that would prove the conjecture (2 January 2027 UTC)

> **Rule 2 Fails (2 Jan 2027).** Found by the [test](briefs/2027-01-02_spare_leaf_test.md), confirmed by the helm with a separate program ([`spare_twostars.cpp`](../src/glue/spare_twostars.cpp)). *Smallest found, 18 nodes:* the root joined to x, x joined to the middles of two stars with 6 and 8 leaves. L(T) = 51·6!·8!, L(T↑) = 2·6!·8!, and 18·2 = 36 < 51. With 8 and 10 leaves the ratio is 0.32, and it goes on falling, so no other power of n helps. *Why:* planted, x has to carry 0 between two stars without a spare leaf, beside Van Bussel's exceptions, where only a divisor decides and there are hardly any labellings. Every small check had passed. **Rule 1 stands** (Conjecture). Without rule 2 the induction below has only this in its place: "if L(T) > 0 then L(T↑) > 0", which is no longer a comparison of sizes and contains a case of Van Bussel's conjecture.

| leaves of the two stars | nodes n | L(T) / (a!·b!) | L(T↑) / (a!·b!) | n·L(T↑) / L(T) |
|---|---|---|---|---|
| 4, 4 | 12 | 28 | 4 | 1.71 |
| 6, 6 | 16 | 40 | 4 | 1.60 |
| **6, 8** | **18** | **51** | **2** | **0.71** |
| 8, 8 | 20 | 94 | 4 | 0.85 |
| 8, 10 | 22 | 139 | 2 | 0.32 |

*The rest of the page is as it was written before.*

**Found.** For a rooted tree T let **L(T)** be the number of graceful labellings of *T with one more leaf at the root*, 0 on the root (all nodes told apart). n is the number of nodes of T.

> **Conjecture, rule 1 (glue).** L(T∨S) ≥ L(T)·L(S), for rooted trees with at least 2 nodes each, glued at their roots.
>
> **Conjecture, rule 2 (plant).** n·L(T↑) ≥ L(T), where T↑ is T hung by its root under a new root.

**Together they imply the Graceful Tree Conjecture, by a real induction, with no exceptions.** *Claim: L(T) ≥ 1 for every rooted tree.* One node: L = 1. Root with one neighbour: T = T′↑, and L(T) ≥ L(T′)/(n−1) > 0. Root with more: T is two smaller trees glued, and the product is at least 1. Now take any tree with at least 2 nodes and a leaf of it; the rest, rooted at the leaf's neighbour, has L ≥ 1, and that is a graceful labelling of the tree. ∎

![the two rules on small trees, with counts and a labelling each](../figures/spare_leaf.png)

**Against the [product rule without the leaf](gluing.md).** There the two stars D(a,b) are exceptions, and Van Bussel's conjecture sat inside. The spare leaf removes the exceptions, and no term is replaced by 1. **A part of Van Bussel's conjecture is still inside rule 2** ([plant](spare_leaf_plant.md), argument unrefereed): if every node of T but the root has an odd number of neighbours and n is even, then L(T↑) = Z(T), the labellings of T itself with 0 on the root, so the rule needs Z(T) ≥ 1. His exceptions are not among these trees. That "every node next to a leaf can carry 0" has no known exception is an older remark here ([one leaf](one_leaf.md), statement S, true to 24 nodes; it follows from Van Bussel's conjecture). That page ends with "as an induction hypothesis it still lacks a step". The counts are the proposal for the step.

## Evidence

| what | result | program |
|---|---|---|
| rule 1, all pairs with T∨S to 13 nodes | 27,611 pairs, none below; least ratio 1, reached at every odd number of nodes of T∨S from 5 on | [`spare.cpp`](../src/glue/spare.cpp) |
| rule 2, all rooted trees to 12 nodes | 7,813, none below; least 1 or 2, always at the star on its middle | the same |
| both, small sizes (planted to 7, glued to 8 nodes) | the same least values | [`spare_brute.py`](../src/glue/spare_brute.py), another method |
| rule 2, a pile of k leaves and at most 3 other nodes, root anywhere, k = 6, 7, 12, 13, 24, 25, 36, 37 | none below; least 1 at the star and at the star rooted at a leaf's neighbour; next 1.03 (two leaves on a node next to the pile node), which seems to go to 1 | [`spare_pile.cpp`](../src/glue/spare_pile.cpp) |

**Both are sharp.** Star on its middle with n−1 leaves: L = n!, and L(T↑) = (n−1)! for n even, 2(n−1)! for n odd. So the factor n in rule 2 can not be lowered for even n. In rule 1 equality holds for one leaf and a star hung twice: T∨S = a leaf and the star's middle two steps below the root.

**What is argued for all sizes** ([plant](spare_leaf_plant.md), unrefereed): rule 2 for double stars rooted at a middle, where the ratio is 1 + i/(j+1) for n even, as near to 1 as you like; rule 1 when one of the two is a star on its middle. No map that moves a bounded number of nodes gives rule 2.

**Status: Conjecture,** with this evidence. Not searched in print yet.

## Words

| word | meaning | example |
|---|---|---|
| spare leaf | the added leaf at the root; it may take any number | grey in the picture |
| T∨S | T and S with their roots made one node | |
| T↑, planted | a new root joined to the old root | |
| L(T) | labellings of T with a spare leaf, 0 on the root | 2 for a single edge |
