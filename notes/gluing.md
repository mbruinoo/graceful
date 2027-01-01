# Gluing at 0: one inequality that would give the whole conjecture (1 January 2027 UTC)

*Corrected after [referee A](../tools/meet/referee/gluing_A.md) (no counterexample; the implication is right). Read the inequality as two statements:*
1. ***Existence.*** *A root with two or more neighbours carries 0 unless the tree is an exceptional D(a,b). This is Van Bussel's 2004 conjecture, and it alone implies that every tree is graceful. The form with max(1, ·) below contains it outright.*
2. ***Product*** *(ours). If Z(T) ≥ 1 and Z(S) ≥ 1, then Z(T∨S) ≥ Z(T)·Z(S), outside the exceptional D(a,b). This is the step from parts to whole.*

*What the product alone gives: build a rooted tree from its limbs. It fails to give Z ≥ 1 only where a root has exactly two limbs and one of them is an exceptional D(a,b), planted one or more times (with three or more limbs, glue that one to another first). So **product + "a planted exceptional D(a,b) glued to any one limb has Z ≥ 1"** is an induction for the whole conjecture. The second part is open already when the other limb is one leaf ([one leaf](one_leaf.md)).*

For a tree T with a chosen node v (the root) let **Z(T)** be the number of graceful labellings with 0 on the root, copies counted separately. The single node has Z = 1. Glue two rooted trees T and S, each with at least 2 nodes, by making their roots one node: T∨S.

> **Gluing inequality (Conjecture).** Z(T∨S) ≥ max(1, Z(T)) · max(1, Z(S)), except when T∨S is a root joined to the middles of two stars and has no labelling with 0 on the root.

The exceptions are Van Bussel's trees D(a,b), known exactly by the divisor rule ([README §15](../README.md), "Which vertices can carry 0"). No others were found.

![a tree with 2 labellings and a tree with 1, glued at 0: 6 labellings; and the count against the product for all gluings with 8 and 9 nodes](../figures/gluing.png)

| what | status |
|---|---|
| the inequality, all pairs, glued tree of at most 15 nodes (203,073 pairs; below the product in 16, all with count 0 and all of the exceptional shape) | **Observation**, `src/glue/glue.cpp`; two programs to 14 nodes, one at 15 ([referee A](../tools/meet/referee/gluing_A.md), who also tried 54,701 pairs near the exceptions to 20 nodes, 50,584 pairs in which neither part has an α-labelling with 0 on the root, and about 7,380 random ones to 24 nodes: no failure, 28 random pairs unsettled) |
| it implies the Graceful Tree Conjecture and Van Bussel's 2004 conjecture on which nodes can carry 0 | argument below; referee A: right, and nearly immediate |
| S a single edge (one more leaf at the root), Z(T) ≥ 1 | argument: give the leaf the next number |
| everything else | open |

## Why it would be enough

**Planting.** If the root of R has one neighbour r, and R′ is R without its root, rooted at r, then Z(R) = Z(R′). (0 is on a leaf, so its arc is the longest, r has the top number; take 0 away and turn the numbers over. This is the *leaf peel* of README §15.)

**Claim.** If the inequality holds, every rooted tree has Z ≥ 1 except the exceptional D(a,b), and these with a bare path hung at the middle node and rooted at its far end. *By induction on the nodes.* Root with one neighbour: planting. Root with two or more: the tree is T∨S with both parts smaller, and the right side of the inequality is at least 1. ∎

**So every tree is graceful.** Trees of diameter at most 4 are (Classical). In a tree of diameter 5 or more take any node with at least two neighbours as the root: it is not the end of a path, and the tree is not a D(a,b), so Z ≥ 1. ∎

## Why this form

* The product compares a tree with its own parts, and says nothing that depends on n being large.
* There is room. For both parts with 3 nodes or more the glued count is usually many times the product (picture). It is exactly tight beside the exceptions, at every size: for odd a, D(a,a+2) has Z = a!·(a+2)!, the product of its two halves. So no factor above 1 can be added. Where neither part has an α-labelling with 0 on the root the least ratio seen was 34.5 (random pairs to 17 nodes).
* It came from [one number fixed](one_number_fixed.md) ("hanging one more leg on the centre never lowers Z", spiders to 17 nodes), which is the case S = a leg, T = a spider. For **all** rooted trees T with Z(T) ≥ 1 and all legs: a leg of 3 nodes or more at least doubles Z (T with 3 nodes or more, to 11 nodes); a leg of 2 nodes fails only at the exceptions.

## What is not known

No way is known to make a labelling of T∨S out of one of T and one of S. If one of the two has an α-labelling, Huang, Kotzig and Rosa (1982) give a graceful labelling of T∨S, but the shared node does not keep 0: both halves of D(2,1) have α-labellings with 0 on the root, and D(2,1) has Z = 0. [Two rules](gluing_cases.md) keep the 0 under a condition on the other part. The general case cannot keep both labellings as they are.

## Programs

`src/glue/glue.cpp N` lists every graceful labelling of every tree once, collects Z for all rooted trees and tests all pairs (14 nodes: about a minute). `src/glue/brute.py N` numbers each rooted tree node by node. Figure: `src/figs/gluing.py`.
