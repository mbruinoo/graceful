# Partners for the counting rule: the distance needed keeps growing

**Answer.** Giving every graceful labelling of T − y its own labelling of T is possible with few changes on small
trees, but the number of changes needed grows with the tree in every version tried, so no step for the counting
rule came out of it and no injection for paths was attempted. **Observation** (paths to 16 nodes, all trees to
12): on paths the smallest number of differing nodes that works is 6 at 16 nodes. The trouble is not that
labellings compete for partners: some labellings of the smaller tree have no near partner at all. At 16 nodes
there is a labelling of the 15-node path from which **every** labelling of the 16-node path differs in at least
6 nodes.

Brief: [counting_by_partners](briefs/2027-01-01_counting_by_partners.md). Programs: [`src/partners`](../src/partners/run.sh).

![six labellings of a 5-node tree, each with its own partner on the 6-node tree](../figures/partners.png)

## What was measured

f is a graceful labelling of T − y (numbers 0..n−2), g one of T (0..n−1). To compare them, pick a number p, move
every number of f from p up by one, and count the nodes of T − y where g, or its mirror image (x to n−1−x),
disagrees. Best p and mirror are taken. **k(T, y)** is the smallest k for which all f get different g at distance
at most k (maximum matching, so exact); **k(T)** is the least over leaves y. Every run reported was exact
(the cap on stored partners never mattered). Where T has symmetries that keep y in place, both sides are counted
up to them, which does not change whether a matching exists.

## Paths

| nodes of T | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| labellings of T − y / of T | 8/24 | 24/32 | 32/40 | 40/120 | 120/296 | 296/648 | 648/1328 | 1328/3200 | 3200/9912 | 9912/25592 | 25592/55920 |
| **k** | 0 | 2 | 3 | 3 | 4 | 4 | 4 | 5 | 5 | 5 | 6 |
| largest distance to the nearest labelling | 0 | 2 | 2 | 2 | 4 | 4 | 4 | 5 | 4 | 5 | 6 |
| k with p forced to be y's number | 0 | 3 | 4 | 3 | 4 | 4 | 5 | 5 | 5 | 6 | not run |
| differing nodes inside a connected part of k nodes | 0 | 4 | 5 | 4 | 5 | 6 | 7 | 9 | 9 | 10 | not run |
| edges whose length changes | 2 | 3 | 5 | 4 | 5 | 6 | 6 | 7 | 7 | 8 | not run |

The share of labellings of the smaller path that can be matched with **no** change falls: 52, 36, 25, 24, 28, 24,
18 per cent at 10 to 16 nodes. With at most 2 changed nodes: 88, 82, 74, 70, 75, 70, 59 per cent.

## All trees (largest k(T) over the trees of each size)

| nodes of T | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|
| nodes (best leaf) | 0 | 0 | 1 | 2 | 4 | 3 | 4 | 4 | 5 |
| p forced | 0 | 0 | 3 | 3 | 4 | 4 | 5 | | |
| connected part | 0 | 0 | 1 | 4 | 5 | 5 | 6 | | |
| edge lengths | 2 | 2 | 3 | 3 | 5 | 4 | 5 | | |
| all leaves pooled | 0 | 1 | 3 | 2 | 4 | 4 | 4 | | |

* At 12 nodes 269 trees have k(T) = 3, 225 have 4, three have 5. The star was too big to list there; it has k = 0
  (centre on 0, give the new leaf n−1).
* Pooled: the labellings of T − y for all leaves y together, each labelling of T used at most (number of leaves)
  times. This would also prove the rule for some leaf. It does not lower the largest k (compared to 10 nodes; at 9
  nodes 46 of 47 trees and at 10 nodes 100 of 106 finished).
* Random trees: 16 of 17 tried at 13 nodes finished, k(T) = 3 once and 4 fifteen times; at 14 nodes only 1 of 17
  finished in the time (k(T) = 4). This is a thin sample.

## Is there a pattern to the partners?

The one that fits in a sentence is distance 0: *open a number p, put the new leaf on it, move nothing else.*
The picture shows it in four of its six rows (reading the partner's mirror image where needed). It covers a falling
share of paths. Since k reaches 6 on paths, no rule that moves a fixed number of nodes up to 5 can work at 16
nodes, and "the end of the longest edge moves" is such a rule.

## Expected against found ([written first](../src/partners/expected.md))

| expected | found |
|---|---|
| largest k(T) to 10 nodes: 4 or 5 | 4 |
| grows about 1 per 2 nodes, trees 8 to 13 | grows more slowly: 4, 3, 4, 4, 5 at 8 to 12 |
| paths 6, 8, …, 16: 2, 3, 4, 5, 6, 7 | 0, 3, 4, 4, 5, 6 |
| the obstacle is isolated f, not sharing | yes: of 3021 runs (tree and leaf, to 12 nodes) k equals the largest nearest distance in 2877, is one more in 142, two more in 2 |
| connected part: close to n − 2 | 10 at 15 nodes: much worse than nodes, less bad than expected |
| edge lengths: about 1 per 2 nodes | yes |
| pooling leaves: same k or one less | no gain in the largest k |
| no sayable pattern beyond distance 0 | none found |

## Where this stops

The brief ends the attempt if k grows at about one per two nodes in every version. Edge lengths and connected
parts grow at that rate or faster. The node count grows more slowly, about one per three nodes on paths, and
sizes to 16 cannot separate that from something slower still; a bound is not ruled out by this, but nothing seen
points to one. The counting rule itself is untouched: it is still true on everything checked, and a proof of it
should not be looked for as a local repair of one labelling.
