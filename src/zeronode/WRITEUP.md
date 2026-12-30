# Which edges of a tree can be the longest one? (30 Dec 2026, helm, live with the author)

**Found (Observation).** Take an edge whose two ends both have further neighbours. In every tree of at most 14 nodes it can be the longest edge of a graceful labelling, **except** when
the odd-even law below forbids it, or when the tree is one of two small shapes (diameter at most 5). In 30,756 such edges of random trees with 16, 19, 26 and 37 nodes only the law ever forbade one (57 times).

![a 12-node tree, the edge the law forbids, and a labelling with another edge longest](../../figures/longest_edge.png)

**Why it matters.** 0 can sit on node v exactly when some edge at v can be the longest (the longest edge joins 0 and n - 1; replace every number x by n - 1 - x to swap its ends). So "which nodes can carry 0" (Van Bussel's question) becomes
a question about edges, with a nearly empty list of exceptions. **Conjecture (longest edge):** in a tree of diameter at least 6, an edge between two non-leaf nodes can be the longest unless the odd-even law forbids it. It implies the Graceful Tree Conjecture
(a tree of diameter at least 6 has at least four edges between non-leaf nodes and the law forbids at most one of them; diameter at most 5 is Classical, Hrnciar and Haviar 2001).
It does not yet give an induction step: a leaf hung on the edge takes over as the longest edge.

## The odd-even law (argued here, not refereed)
*If n is even and exactly two nodes have an even number of edges, and they are neighbours, the edge between them is not the longest in any graceful labelling.*
Add up the lengths 1 + ... + (n-1). Modulo 2 a length |x - y| is x + y, so the sum is, modulo 2, the sum over the nodes of (number of edges) times (number). It is also the sum of all numbers 0 + ... + (n-1), the same amount. Subtract: the numbers on the nodes with an
even number of edges add up to an even number. If those are just the two ends of the longest edge, their numbers are 0 and n - 1, and n - 1 is odd. Contradiction. (The count is that of Anick 2016, Lemma 2 and Theorem 3, who used it for one node of even degree.)

## Leaf edges
An edge to a leaf l at v can be the longest exactly when v can carry 0 in the tree without l (delete l, or hang it with number n). So leaf edges are settled by smaller trees.

## Counts (edges between non-leaf nodes, up to symmetry)
| n | edges | forbidden by the law | two stars joined by a path, centres at most 3 edges apart | a star against a node with two legs of 2 | anything else |
|---|---|---|---|---|---|
| 8 | 48 | 7 | 2 | 1 | 0 |
| 10 | 336 | 18 | 2 | 1 | 0 |
| 11 | 888 | 0 | 6 | 0 | 0 |
| 12 | 2,393 | 55 | 5 | 1 | 0 |
| 13 | 6,419 | 0 | 7 | 0 | 0 |
| 14 | 17,376 | 158 | 7 | 1 | 0 |
| 16, 19, 26, 37 (random) | 12,385; 10,759; 5,326; 2,286 | 56; 0; 1; 0 | 0 | 0 | 0 |

One program for the "no" answers (`all.cpp`, exact search); every "yes" at 16 nodes and up is a labelling checked in the program (`big.cpp`, longest length first; 29 stubborn edges by CP-SAT, `settle.py`).
**Symmetric trees, chosen to be awkward** (`nasty.py`: a centre with one or two groups of equal branches, stars direct or on stems; 3,389 trees of 15 to 40 nodes): 8,841 edges, 74 forbidden by the law, every other one can be the longest
(the last 70 by CP-SAT). Tried because a star-slicing rule that held to 16 nodes broke on exactly such a tree at 29.

**Not done:** a second program for the "no" answers, a referee for the law, a written reason for the two small shapes, a literature search under this wording.

## Run
`python3 gen.py 12 > D/t12; ./all < D/t12 > D/q12.aa.o; python3 nonleaf.py D 12` (seconds; 14 nodes about two minutes on 4 cores). Random: `python3 rnd.py 37 150 4 | ./big > D/nl37`.
