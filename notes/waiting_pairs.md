# Waiting pairs as an induction hypothesis (1 Jan 2027 UTC)

## Answer first

**P(T, v) does not work as an induction hypothesis: it says nothing about joining two trees at the root.** This is the
brief's second end condition.

* **P is not enough for a join, even a join with one leaf.** **Fails**, smallest at 8 nodes in all: two trees of 7
  nodes have the same P (43 pairs), and with one more leaf at v they get different P (56 and 57 pairs; they differ at
  (6, 8)).
* **What would be enough is about as large as the tree.** Joining a tree of m2 edges needs, by definition, the labellings
  of the other tree with m2 + 1 spares. Already with two spares, the pairs of sets together with P are different for
  every rooted tree to 9 nodes (286 trees at 9; P alone takes 215 values).
* **One property is worth keeping: every length can be the one left over.** **Observation** (all rooted trees to 14
  nodes): for every b in 1..m+1 there are different numbers from 1..m+1 on the nodes other than v (v on 0) whose edge
  lengths are all different and none is b. At b = m+1 this says: lengths exactly 1..m, numbers at most m+1, and v
  chosen in advance. Also seen on 16 trees each at 20 and 30 nodes, and at 50 nodes on 16 trees except two lengths of
  the path (the solver gave up). Its relation to the literature on nearly graceful labellings was not searched.
  It passes a new leaf at v, not a new root above v, and nothing was found for a join.

![A tree with a waiting pair, its linear diagram, and grids P](../figures/waiting_pairs.png)

## Words

| Handle | Meaning | Small example |
|---|---|---|
| labelling with one spare | v on 0, other nodes different numbers from 1..m+1, edges different lengths from 1..m+1 (m edges) | one edge: number 1 or 2 |
| waiting pair (a, b) | the number a and the length b left over | one edge: (2, 2) or (1, 1) |
| P(T, v) | all waiting pairs that occur | one edge: {(1,1), (2,2)} |
| column b | some pair has second entry b | star: column b holds only (b, b) |
| odd family | every node other than v has an odd number of neighbours | star at its centre |

## 1. Coarse scan (all rooted trees to 12 nodes, exhaustive)

Guesses are in [`expected.md`](../src/pairs/expected.md). Wrong: the path from an end is not nearly full (53 of 100
pairs at 10 nodes). Right: the star has exactly the diagonal, m+1 pairs.

* The fewest pairs is always the star. In the odd family a = b mod 2 in every pair (parity of the sum of the lengths).
  Outside it the share still goes low: v, one node, one node, 7 leaves has 21 of 100.
* From 6 nodes on, **no pair belongs to every rooted tree**.

## 2. Tournament (all rooted trees to 12 nodes)

| Property of P, with N = m+1 | Result | Smallest failure |
|---|---|---|
| every column b | **Observation**, to 14 nodes | none |
| some (b, b) (one leaf at v finishes) | **Observation**, to 14 | none; for each size from 5 to 12 some tree has only one |
| some pair with a = 1 | **Observation**, to 14 | none |
| some pair with b = 1; with b = N | **Observation**, to 14 (part of "every column") | none |
| at least N pairs | **Observation**, to 14 (follows from "every column") | none |
| every row a | **Fails** | path of 5 nodes, v the middle (a = 3). Besides a = N (which is graceful with v on 0) a row is missing only there and at v with two children of 1 and 7 leaves, 11 nodes |
| a full matching of a with b | **Fails** | 5 nodes |
| (N, N), graceful with v on 0 | **Fails** (known), 26 trees | 6 nodes |
| every (b, b) | **Fails** | 3 nodes |
| all pairs with a = b mod 2 | **Fails** | 3 nodes |
| a pair with a + b = N+1 | **Fails** | 2 nodes |
| at least half the grid; share tending to 1 | **Fails** (stars) | 3 nodes |
| column b with a <= b; with a >= b; with a = b mod 2 | **Fails** | 3 nodes |
| column b with two a; one row that is full | **Fails** | 2 nodes |

## 3. The three moves

The first two are argued here, not refereed, and both give only **inclusions**: the new P is usually larger.

* **New root above v** (numbers x to m+2−x, then 0 below): each (a, b) in P(T) gives (m+2−a, b). The new row and column
  m+2 are not supplied.
* **A leaf at v:** the leaf takes the new top, which keeps every (a, b). If some (b, b) is in P(T), the leaf takes b
  instead and the new tree is graceful, (m+2, m+2).

| Survivor | leaf at v | new root above v |
|---|---|---|
| every column b, together with some (b, b) | passes | no: the new column (lengths 1..m') is missing |
| some (b, b) | passes (the new tree is graceful) | needs a + b = m+2 in P(T), which fails for some trees |
| a = 1 | passes | needs T graceful with v on 0 |
| b = 1 | passes | passes |
| b = N | passes, given some (b, b) | no |

**Join** ([`join.py`](../src/pairs/join.py), all splits of all rooted trees to 12 nodes: 44,798): 1,236 splits disagree
with an earlier split that has equal sizes and equal sets. P(T1) is not inside P(T1 joined T2) in general: smallest,
T1 one edge and T2 a path of 3 nodes hung by an end, where (2, 2) is lost. A property that every tree seen so far has
passes a join trivially on the data, so the data gives no rule for any survivor, and I found no argument for one.

## 4. Larger trees

[`big.py`](../src/pairs/big.py): star, path from an end, spider with legs of 2, brooms, complete binary, two stars under
v, six random, three of the odd family. SAT, every labelling found is re-checked from the definition. Every column and a
pair a = 1 and a pair (b, b) at 20 and 30 nodes. At 50 the same except columns 1 and 2 of the path, not decided in 20 s.

**Earlier, different:** [README §19](../README.md#one-spare-label-srcattack2spare) (S1) has one spare number with lengths
decreasing away from the root; [`src/attack2/stems`](../src/attack2/stems/LOG.md) builds particular families.

## Reproduce

`sh src/pairs/run.sh` (networkx, python-sat); figure `python3 src/figs/waiting_pairs.py`.
