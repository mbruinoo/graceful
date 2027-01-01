# Gluing at 0: one inequality that would give the whole conjecture (1 January 2027 UTC)

For a tree T with a chosen node v (the root) let **Z(T)** be the number of graceful labellings with 0 on the root, copies counted separately. The single node has Z = 1. Glue two rooted trees T and S, each with at least 2 nodes, by making their roots one node: T∨S.

> **Gluing inequality (Conjecture).** Z(T∨S) ≥ max(1, Z(T)) · max(1, Z(S)), except when T∨S is a root joined to the middles of two stars and has no labelling with 0 on the root.

The exceptions are Van Bussel's trees D(a,b), known exactly by the divisor rule ([README §15](../README.md), "Which vertices can carry 0"). No others were found.

![a tree with 2 labellings and a tree with 1, glued at 0: 6 labellings; and the count against the product for all gluings with 8 and 9 nodes](../figures/gluing.png)

| what | status |
|---|---|
| the inequality, all pairs, glued tree of at most 14 nodes (74,708 pairs; below the product in 14, all with count 0 and all of the exceptional shape) | **Observation**, `src/glue/glue.cpp`; to 9 nodes by a second program with another method, `src/glue/brute.py` |
| it implies the Graceful Tree Conjecture and Van Bussel's 2004 conjecture on which nodes can carry 0 | argument below, unrefereed |
| S a single edge (one more leaf at the root), Z(T) ≥ 1 | argument: give the leaf the next number |
| everything else | open |

## Why it would be enough

**Planting.** If the root of R has one neighbour r, and R′ is R without its root, rooted at r, then Z(R) = Z(R′). (0 is on a leaf, so its arc is the longest, r has the top number; take 0 away and turn the numbers over. This is the *leaf peel* of README §15.)

**Claim.** If the inequality holds, every rooted tree has Z ≥ 1 except the exceptional D(a,b) and those with a bare path hung at their root and rooted at its end. *By induction on the nodes.* Root with one neighbour: planting. Root with two or more: the tree is T∨S with both parts smaller, and the right side of the inequality is at least 1. ∎

**So every tree is graceful.** Trees of diameter at most 4 are (Classical). In a tree of diameter 5 or more take any node with at least two neighbours as the root: it is not the end of a path, and the tree is not a D(a,b), so Z ≥ 1. ∎

## Why this form

* It compares a tree with its own parts, so it is an induction, and it says nothing that depends on n being large.
* There is room. For both parts with 3 nodes or more the glued count is usually many times the product (picture). It is tight only beside the exceptions: the root joined to a leaf's place of a star, glued to something very small.
* It came from [one number fixed](one_number_fixed.md) ("hanging one more leg on the centre never lowers Z", spiders to 17 nodes), which is the case S = a leg, T = a spider. For **all** rooted trees T with Z(T) ≥ 1 and all legs: a leg of 3 nodes or more at least doubles Z (T with 3 nodes or more, to 11 nodes); a leg of 2 nodes fails only at the exceptions.

## What is not known

No way is known to make a labelling of T∨S out of one of T and one of S. If one of the two is an α-labelling this is classical (Huang, Kotzig and Rosa 1982). The general case cannot keep both labellings as they are.

## Programs

`src/glue/glue.cpp N` lists every graceful labelling of every tree once, collects Z for all rooted trees and tests all pairs (14 nodes: about a minute). `src/glue/brute.py N` numbers each rooted tree node by node. Figure: `src/figs/gluing.py`.
