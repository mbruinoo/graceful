# The path has the fewest graceful labellings (1 January 2027 UTC)

## Result of the unit (1 January 2027 UTC; one worker, no referee)

**P held in every case tried, and a stronger form of it did too.** P: from 7 nodes on, no tree has fewer graceful labellings (copies counted separately) than the path. P was not found in print. No proof of P; one small weaker statement has an argument (below).

![path, second-lowest tree and star on 12 nodes, each with a linear diagram; the ratio to the path; a leg cut in two](../figures/path_fewest.png)

| what | status |
|---|---|
| the table and the 6-node failure further down | my own count (a different program, tree by tree) **agrees in every cell** to 12 nodes; brute force over all numberings agrees to 8 |
| P, all trees of 7 to 16 nodes | **Observation** |
| P, all trees of 17 nodes | **Observation** (48,629 trees, 16 runs; none below) |
| P, every three-leg spider and every path with two extra leaves, to 18 nodes | **Observation** |
| **Stronger:** for every k, the path has the fewest numberings 0..n−1 that give at least k different lengths (k = n−1 is P) | **Observation**, all trees of 7 to 11 nodes; **Fails** at 6 (k = 5) |
| **Splitting:** cut one leg of a spider in two at the centre; the count does not go down | **Observation**, all spiders to 16 nodes (the least factor seen is 1.067, at 7 and 8 nodes) |
| Of the other trees, the lowest is the path with its end leaf moved one in | true at 9, 10, 12 to 15; **Fails** at 7 (legs 1,2,3), 8 (1,1,2,2), 11 (1,1,1,1) |

**How far above the path the next tree is** (7 to 15 nodes): 1.12, 1.60, 1.27, 1.30, 1.48, 1.54, 1.70, 1.39, 1.46 times. No steady growth. A proof of P therefore has little room near the path.

**What splitting would give.** Undoing splits one at a time turns any spider into the path, so splitting alone implies that **every spider is graceful**. Take it as a warning about how hard P is: general spiders are open as far as the one recent page seen says ([Shan and Zhong 2026](https://arxiv.org/abs/2605.14295), first page only).

### Repairing the shift rule (all trees to 14 nodes)

* A shift lowers the count rarely: 222 of the 23,985 pairs of trees joined by a shift at 14 nodes. Moving one bare leg is not safe: 169 of 9,237 such pairs lower it.
* **A shift whose two ends carry only bare legs never lowers it** (Observation to 14). This contains splitting.
* A path of 3 or more edges between the two ends is not safe: 10 of 7,852 such shifts lower it at 14.
* Trees that no shift reaches without lowering: 6 nodes 2, 8 nodes 3, 11 nodes 1, 12 nodes 1, none at 7, 9, 10, 13, 14. So **at 13 and 14 every tree is reached from the path by steps that never lower the count.** 15 was not done.
* Second move tried: move one leaf anywhere. Alone it leaves stuck trees at every size from 8 to 14. Together with shifts it clears 2 of the 3 bad ones at 8 nodes and nothing more: 2 stuck at 8, 1 at 11, 1 at 12. The 11-node one is the path with two leaves at each end (960): every neighbour by either move has a larger count, and the path itself is not a neighbour. The 12-node one has three forks (a node with two leaves) around one central node. **No condition found that covers every size.**

### A reason (weaker statements)

**(a) Argument, unrefereed: the path has the most equal lengths on average.** Put 0..n−1 on the nodes at random, each once, n ≥ 4. The expected number of pairs of edges with equal length is strictly largest on the path.

*Argument.* Let S be the whole part of (n−1)²/4. Two edges sharing a node have equal length with probability a = 2S / (n(n−1)(n−2)): the middle number v has min(v, n−1−v) choices of a distance, with two orders of the ends. Two edges sharing no node: b = 4(n(n−1)(n−2)/3 − 2S) / (n(n−1)(n−2)(n−3)), counting for each length d the (n−d)(n−d−1) ordered pairs of slots of that length, less the 2·max(0, n−2d) that share an end. b > a says 4n(n−1)(n−2)/3 > 2S(n+1), and S ≤ (n−1)²/4 reduces it to 5n² − 16n + 3 > 0. So the expectation is b·(number of pairs of edges) − (b − a)·Σ C(degree, 2). Each node has C(degree, 2) ≥ degree − 1, with equality only for degree 1 or 2, so the sum is least, n − 2, exactly on the path. ∎

This points the same way as P (more collisions, fewer perfect labellings). It does not imply P or anything about graceful labellings existing. With repeated numbers allowed the direction reverses (a ≥ b by the Cauchy–Schwarz inequality), so the injectivity matters. The second moment was not done. Formulas checked against brute force to 8 nodes (`equalpairs.py`). Not searched in the literature.

**(b)** The stronger row of the table: the number of different lengths on any tree seems to dominate that on the path at every level. It implies that the path has the smallest average number of different lengths, which looks like the first thing to try to prove.

**(c) Matching across one shift: not local.** Smallest number of nodes whose numbers must change so that the labellings of one tree go one-to-one into those of the larger tree across a shift: 3 to 5 at 7 nodes, 3 to 5 at 8, 3 to 6 at 9, 4 to 7 at 10, 5 to 7 at 11; from the path 4, 4 to 5, 5 to 6, 6, 6 to 7. It grows with the tree, as for [one leaf](partners.md). Pairs with very many labellings (star-like ones first) were skipped: about 80 of 414 at 10, most at 11.

### Literature (30 minutes; not found is not absent)

* **Nearest:** D. Anick, [Counting graceful labelings of trees](https://doi.org/10.1016/j.dam.2015.05.031) (2016; **passages** read again today, from the author's copy). All trees to 17 nodes. He saw that trees with one long path and at most one leaf on it have unusually few labellings for their number of symmetries, and did not state a minimum. He counts labellings without copies, where the fewest are the star and other caterpillars.
* Path counts: [OEIS A006967](https://oeis.org/A006967) (page read); they match mine. Lower bounds (5/3)ⁿ, [Aldred, Širáň, Širáň](https://oro.open.ac.uk/8089) (search summary only), and (2.37)ⁿ, [Adamaszek](https://arxiv.org/abs/math/0608513) (search summary only). With P, every tree would have at least that many.
* [Li, arXiv:2610.34877](https://arxiv.org/abs/2610.34877) (abstract; the text searched for per-tree words, nothing): the total over all trees, not one tree.
* Csikvári, On a poset of trees I (Combinatorica 30, 2010) and [II](https://doi.org/10.1002/jgt.21693): **not read**, search summaries only. No use of the shift on graceful labellings turned up. Whitty and Spence were not looked at.

### Guess written before running, and how it went

1. The table agrees in every cell (right). 2. P holds to 15, probably 17 (right). 3. Second lowest is not always the end leaf moved one in (right). 4. The ratio stays between 1.2 and 4 with no steady growth (1.12 at 7; otherwise right). 5. The path is not lowest for every number of different lengths (**wrong**). 6. No clean shift condition removes all exceptions (right so far).

### Programs (all in [`src/shiftorder`](../src/shiftorder))

`pathmin.cpp` (count for one tree), `trees.py`; `check12.py pathmin 14 N14.json` (table and counts, 4 minutes); `kill.py pathmin 16 1.25 i 8` (P by chunks, under 2 minutes each; 17 nodes `kill.py pathmin 17 1.00001 i 16`, 6 minutes each); `near.py pathmin 18`; `spiders.py pathmin 16`; `moves.py N14.json`; `far.py N14.json`; `spread.py spread 11`; `equalpairs.py`; `shiftmatch.py 10 1500 6000`. The counts are not stored; `check12.py` rebuilds them.

---

## The acting helm's note, as it stood before the unit


**Observation (7 to 12 nodes, all trees).** Count graceful labellings with identical copies counted separately: N(T). **Among all trees with n nodes the path has the smallest N.** Fails at 6 nodes: the path has 24, two others have 12 and 16. If it holds from 7 nodes on, the Graceful Tree Conjecture follows, since a path always has a graceful labelling (Rosa).

**Why it may be provable: a route that never changes the number of nodes.** The *tree shift* (Csikvári, *On a poset of trees*, Combinatorica 30 (2010) 125–137, and [part II](https://doi.org/10.1002/jgt.21693)): take x and y joined by a path with nothing hanging inside; move every other branch of y to x. Every tree is reached from the path by shifts, and the star is at the top. Several counts are known to go one way along every shift.

![a chain of shifts on seven nodes from the path to the star](../figures/shift_order.png)

| nodes | trees | shifts | N goes down | trees with no shift into them that keeps or raises N (path apart) | path N |
|---|---|---|---|---|---|
| 7 | 11 | 20 | 0 | 0 | 32 |
| 8 | 23 | 57 | 8 | 3 | 40 |
| 9 | 47 | 157 | 5 | 0 | 120 |
| 10 | 106 | 435 | 21 | 0 | 296 |
| 11 | 235 | 1,184 | 18 | 1 | 648 |
| 12 | 551 | 3,233 | 72 | 1 | 1,328 |

So "every shift raises N" **Fails** (8 nodes), and "some shift into each tree does" **Fails** too (8, 11, 12 nodes), each time for very few trees. The statement about the path is not touched by these.

One program, [`shift.cpp`](../src/shiftorder/shift.cpp) (`g++ -O2 -std=c++17`, `./shift 12 1`, under two minutes); it lists every graceful tree by one place for each length. Path counts agree with [the stocktake](rules_stocktake.md). Counted as drawings (copies once) the statement fails: the star has 2. No proof. Two quick web searches found nothing about the path; a proper search is in the [next unit](briefs/2027-01-01_path_fewest.md).
