# One number fixed: it works for every spider (1 January 2027 UTC)

**Result.** Yes, one number does it, for all spiders, and the smallest case is a much simpler statement.

Take a spider. Take off any leg B and hang it on the end of a **longest** leg A. Let y be the first node of B.

> **Fixed-number comparison.** For every number w, at least as many graceful labellings have w on y before the joining as after it.

**Observation**, every spider, every B, every w, 12 to 16 nodes: 1,177 joinings, no failure. **Fails** at 7 to 11 nodes. Joining leg after leg ends at the path. So if it holds from 12 nodes on, no spider has fewer labellings than the path, and every spider is graceful.

> **The case w = 0, B one leaf, says exactly this** (argument below): let Z(legs) be the number of graceful labellings with 0 on the centre. **Hanging one more leg on the centre never lowers Z.**

**Observation**, all spiders to 17 nodes, **no exception at any size**. It is known for a leg of one node. In general it would show that every spider is graceful with 0 on its centre.

No proof of either. What is missing is stated exactly below.

![a spider before and after joining, with the same number on y; counts for every w; which node to fix](../figures/one_number_fixed.png)

| what | status |
|---|---|
| **1.** Fixed-number comparison on y, A a longest leg | **Observation**, all spiders, 12 to 16 nodes (second program to 13); **Fails** at 7 to 11 |
| **2.** The same with any single node of B, or of any other leg, in place of y | **Observation**, same range; **Fails** at 7 to 11 |
| **3.** The same when A is not a longest leg | **Fails** at every size tried, rarely (7 of 1,462 joinings at 16 nodes); at 13 to 16 nodes each failing spider has at least four legs of one node |
| **4.** Number fixed on the centre, or on the old end of A | **Fails** for most joinings (97 % and 90 % at 15 nodes) |
| **5.** 0 on the end of a bare leg forces the whole leg (lemma below) | argument, unrefereed; checked on all trees to 8 nodes |
| **6.** Hanging one more leg on the centre never lowers Z | **Observation**, all spiders, 2 to 17 nodes |
| **7.** Joining two legs never raises Z, any two legs | **Observation**, 7 to 17 nodes (second program to 13); **Fails** at 6 nodes only: legs 1, 1, 3 (Z = 4; 5 and 6 after joining) |
| **8.** Item 7 for two bare legs at the root of *any* tree | **Fails**, 8 to 11 nodes, rarely (8 of 1,404 joinings at 11) |
| **9.** Parity explains the joinings that raise the count in general trees | **Fails** |

---

## A leaf anywhere on a path

This is the case where the joined tree is the path: S has three legs. Fixed on y there is no failure at 8 nodes and from 12 to 16, **whichever leg is called A** (98 joinings at 16 nodes). It **Fails** at 7, 9, 10 and 11 nodes.

## The case w = 0

**Lemma.** Let a tree T have a bare leg of a nodes at v. The graceful labellings of T with 0 on the end of the leg are as many as those of T without the leg with 0 on v.

*Proof.* Let T have n nodes. The length n−1 needs the arc 0 to n−1, so the neighbour of the end has n−1. The length n−2 needs 0 to n−2 or 1 to n−1. The number 0 sits on a leaf and is used up, so it is 1 to n−1. Take away the node with 0. What is left has the numbers 1 to n−1, all lengths to n−2, and its top number n−1 on the next node. Turned over (x to n−1−x) this is a graceful labelling with 0 on that node. This can be undone. Repeat a times. ∎ (A forced zigzag; the path case is classical.)

**Reduction.** Let B be one leaf with the number 0. Its arc must be the longest, so its neighbour has n−1.
* *Before:* the centre has n−1. Take the leaf away and turn over: **Z(all legs but B)**.
* *After:* the end of A has n−1. Take the leaf away and turn over: 0 is on the end of A. By the lemma: **Z(all legs but A and B)**.

So the claim at w = 0 is Z(G) ≥ Z(G without A), for the spider G = S without B.

**What is proved of it.** If the added leg is one node, give it the next number: Z grows at least by the factor (number of one-node legs after adding). If G has two legs, Z(G without A) = 1 and the claim is that 0 can be on any node of a path (Classical; Rosa 1977, cited from memory, not re-read).

**What it would give.** Start from one leg, where Z = 1, and add legs. So item 6 implies: every spider is graceful with 0 on the centre. Item 7 gives the same from the other side (its one failure still has Z = 4).

There is room: for 9 to 16 nodes a joining leaves Z at least 1.2 times larger before than after, and in most cases far more.

## The exact missing step

Call the numbers 1, …, m on bare paths a *full set of paths* if the first numbers of the paths together with the lengths of the arcs inside them are 1, …, m, once each. That is a graceful labelling with 0 on the centre, with the 0 taken away. Now take paths A, B and others for which the first number y of B is not counted, and exactly one length, ℓ, is missing. Then item 7 says

**#{y = ℓ} ≥ #{|y − e| = ℓ}**, e the last number of A.

In words: the missing length is the distance of y from 0 at least as often as its distance from e. I found no way to change a set of the second kind into one of the first. Induction by removing the longest arc does not close: it puts the top number on the first node of some leg, and that turns the question into one about 0 on a node *next to* the centre.

For general w the same holds with the centre's number in place of 0, so no simpler inequality than the claim came out there.

## Own lead: fix 0 and let the node vary

Every labelling has a 0 somewhere. So N(S) ≥ N(S′) splits over the node that carries 0. For A a longest leg, from 12 to 16 nodes:

| 0 is on | before ≥ after |
|---|---|
| each node of B, each node of the other legs | always |
| the centre (item 7) | always, for any A |
| the centre or the old end of A, together | always (any A, 11 to 16 nodes) |
| the centre or any node of A, together | always (any A, 11 to 16 nodes) |
| a single inner node of A | often not |

The first and fourth rows together are the whole claim for spiders. Only the group on leg A has to be handled as one.

## Why joinings fail in general trees

Parity: the numbers on the nodes of odd degree have a sum of the parity of n(n−1)/2. (The midpoint rule mod 4 gives the same condition, nothing new: σ² is 0 or 1 mod 4, and how often it is 1 is fixed by the lengths.)

For random numbers the chance p of the right parity is between 0.43 and 0.56, apart from trees with all degrees odd. At 8 and 10 nodes it never favours the other tree, and favours the joined tree in 6 of 9 and 20 of 28 raising cases. But at 9 and 11 nodes it favours both sides, and dividing by p removes only 3 of 9, 0 of 4, 6 of 28 and 2 of 19 failures (8 to 11 nodes). So parity helps the failures at even sizes and does not explain them.

In the lists to 10 nodes the trees that fail mostly have a second branch node with several leaves beside the one where the legs are joined. A spider has none. I did not test this as a rule.

## What would reopen it

* A way to hang a leg of **two** nodes on the centre without losing labellings with 0 there (item 6, leg 2). That is the first open case, and the smallest.
* Or a reason why y prefers the centre's number to the number on the end of a longest leg.

## Guess and result

1. y is the right node: right. From about 12 nodes on: right. Only when the *moved* leg is the longest: wrong, it is the leg that *receives* it. 2. No proof: right; but a simpler inequality did come out. 3. Parity explains most failures: wrong.

## Words

| handle | plain meaning | example |
|---|---|---|
| A, B | the leg that receives, the leg that is moved | picture |
| y, w | first node of B, and the number on it | 2 in the picture |
| joining | B is taken off the centre and hung on the end of A | legs 4, 3, 2 to legs 7, 2 |
| Z(legs) | graceful labellings with 0 on the centre, copies counted | Z(1, 1, 3) = 4 |
| G | the spider without the leaf that carries 0 | |

## Literature (one search, summaries)

Van Bussel (2000 thesis, 2002 paper; unread) asks which trees have a graceful labelling with 0 on the centre; the exceptions found are some trees of diameter 4. Recent papers give 0 on the centre for some families of spiders: [one long leg and legs of at most two nodes](https://arxiv.org/abs/2605.14295), [legs of three](https://arxiv.org/abs/2605.02303) (summaries only). Nothing found that compares the *number* of such labellings when a leg is added.

## Programs ([`src/shiftorder/fixed`](../src/shiftorder/fixed), `sh run.sh DIR`, about 4 minutes)

`spfix.cpp` (items 1 to 4, own lead), `check.cpp` (second program, other search: tree by tree, number by number; items 1, 2, 7), `zero.cpp` (items 6, 7), `roots.cpp` (item 8), `endofleg.py` (item 5), `parity.py` with a copy of `merge.cpp` made at run time (item 9). Item 6 has one program only. Figure: `src/figs/one_number_fixed.py`.
