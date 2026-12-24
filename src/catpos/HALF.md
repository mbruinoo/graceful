# Lead: drop the condition on the sides

**Found (24 Dec 2026).** In [WIDE.md](WIDE.md) the marked nodes of one side may never get more than one ahead. That condition seems to be needed only by the method, and a different wish removes it from the method:

**Conjecture H.** *There is a number N such that for every [caterpillar](../../GLOSSARY.md#caterpillar) with n ≥ N nodes, at most 3 edges per node, and no three marked nodes in a row (marked: two-neighbour nodes of the inner path, its two ends aside), every node takes every place of its side in α-labellings; only if a tree has a single two-neighbour node, that node takes exactly the even places.*

Evidence so far is a random scan, below. Status **Conjecture**; nothing here is refereed.

## The idea

A tree is cut in two and the pieces are joined. The node at the cut must not land too far up its row in one piece, because the row it has to meet in the other piece may be shorter. So far the wish was "not on the last 5 places", and 5 is enough only if the two rows have nearly the same length; that is where the condition on the sides came from.

**New wish: "not on the last M places", M(Q) = ⌊Q/2⌋ + k** for a side with Q nodes (and the same for "not on the first").

1. *It passes to the pieces.* If the side has P nodes in x and P′ in y, then M(P + P′) − P′ ≤ M(P). So a wish on w follows from the same wish on x.
2. *The pieces fit if* ⌈Q_y / 2⌉ − k ≤ P_x: one row may be about twice as long as the other. As every step of the spine has at most one leaf, one side of any piece has at most twice as many nodes as the other, plus 1. So the fit no longer needs that marked nodes balance out.

## Coarse scan

**The wishes can be met** ([`half.cpp`](half.cpp), random words, runs of at most 2 bare nodes, random demands, search alone):

| nodes | k | met | impossible | open (search limit) |
|---|---|---|---|---|
| 24 | 0 | 15,990 | 10 | 0 |
| 30 | 0 | 15,999 | 0 | 1 |
| 36 | 0 | 15,975 | 0 | 25 |
| 26 | 2 | 11,749 | 249 | 2 |
| 30 | 2 | 11,947 | 44 | 9 |
| 34 | 2 | 11,982 | 8 | 10 |

With k = 1 and runs of up to 3 or 5 bare nodes: none impossible at 34 nodes among 12,000 each (9 and 26 open). With runs of any length 4 were impossible at 34 nodes; the one example printed has v at the end of a long bare tail.

**A cut exists** ([`halfcut.cpp`](halfcut.cpp), least k for which some cut meets U1, the new U2, U3, U4, U5):

| spine steps | words | needs k ≤ 1 | needs k = 2 or more |
|---|---|---|---|
| 18, 19, 20 | all without three bare nodes in a row (410,750) | all pairs | none |
| 60, 90 | 6,000 random each, pieces of 24 nodes or more | all pairs | none |

At 17 steps 12 pairs need k = 2. At 60 steps with pieces of 31 nodes or more a few pairs have no cut or need k = 3.

## What is missing

* **The base.** For k = 1: from which size on is every allowed demand met, without exception? `unify.cpp` has the new margin (HALF=1); first results at 25 and 26 nodes still have thousands of open pairs, so the base starts later than for the old class. There are also more words (growth 1.47 per node against 1.37).
* **The cut lemma for all sizes**, and Lemma 1 rewritten for the new wish (the exclusion rule and U3 to U5 look unchanged; to be checked).
* *What would end it:* impossible demands, outside the tight shapes, that keep appearing at 36 nodes and more.

## Words

| Handle | Plain meaning |
|---|---|
| bare step, zero | inner-path node without a leaf |
| wish | what is asked of the place of an end node of the inner path: a parity, and "not on the first M" or "not on the last M" places |
| demand, tight, U1 to U5 | as in [WIDE.md](WIDE.md) |
