# Three exhaustive checks: root on 0, R*, W3

> **Status (23 Dec 2026).** The "exactly one labelling" argument of item 6 has one independent referee, no gap ([`three_C`](../../tools/meet/referee/three_C.md)); not marked Proved.

**Question.** Three statements carry the present plan of proof ([README §38](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)). How far do they hold with no case left out? Is there a counterexample?

**What was found.**

1. **No counterexample to any of the three.**
2. **Root on 0.** *Every node v of degree 3 or more, in every tree on at most 26 nodes, can carry 0 in a graceful labelling.* **Observation**, 1,729,924,110 pairs (tree, v) at 26 nodes alone. (§1)
3. **Degree 1 and 2.** The only nodes that cannot carry 0 are the ones Van Bussel named: v between two stars, and a path hung on that v. **Observation**, all trees on at most 25 nodes. This is his Conjecture 6; the public count ([OEIS A373721](https://oeis.org/A373721)) stops at 14 nodes. When the number of edges is a prime from 5 on, *every* such pair of stars fails (**Proved**, from the divisor rule of README §29). (§2)
4. **R\*** holds for every row with T′ on at most 20 nodes: 35,551,533 rows at 20. Before: 17. (§3)
5. **W3** holds for every tree on at most 21 nodes and every v of degree 3 or more. Before: 15 directly, 18 by way of referee B's run of R\* at 17. (§4)
6. **The scarcest trees have one shape, and only one labelling.** v with a leaves, then one bare node, then a hub with b leaves. If b > a there is exactly **one** labelling with v on 0, at every size (argued, not refereed). So no proof can work by showing that there are many. (§5)

**What this is not.** A check to some size is not a proof. The statements stay **Observations**.

## Words

| word | meaning | small example |
|---|---|---|
| line | a graceful labelling, drawn: nodes on slots 0 to N, one edge of each length 1 to N | path of 3 nodes on 0, 2, 1: lengths 2, 1 |
| pair (tree, v) | the same as a rooted tree. Two nodes of one tree that look alike count once | the path of 3 nodes has 2: end, middle |
| T, y, T′, p | y is a leaf of T, p its node, T′ = T without y | |
| y comes off alone | take y out, close its slot: still graceful | |
| row | one question of R\*: T′ with v (degree 3 or more, on 0) and p (not v) | |
| zero | a row or pair with no line at all | |
| tree name | brackets, v outermost; `[]` is y; A, B are numbers of leaves | `((A)([])(()))` |

## 1. Root on 0, degree 3 or more

| nodes | pairs with deg v ≥ 3 | no line | time, 4 cores |
|---|---|---|---|
| 18 | 500,094 | 0 | 1 s |
| 19 | 1,369,939 | 0 | 2 s |
| 20 | 3,766,831 | 0 | 6 s |
| 21 | 10,391,722 | 0 | 16 s |
| 22 | 28,756,022 | 0 | 44 s |
| 23 | 79,794,407 | 0 | 2 min |
| 24 | 221,987,348 | 0 | 7 min |
| 25 | 619,019,808 | 0 | 22 min |
| 26 | 1,729,924,110 | 0 | 69 min |

Sizes 4 to 17 were run as well, no exception. For every pair a line was found and tested from the definition.

## 2. Root on 0, degree 1 and 2

*Degree 1 needs no search.* A leaf v carries 0 exactly when its neighbour carries 0 in the tree without v (leaf peel, **Proved**, README §29). So the failures at n nodes are the new ones of degree 2, plus all those of n − 1 nodes with one more node hung on v.

*Degree 2 was searched in full.* Every tree with no line is v between two stars, with a and b leaves, `((a)(b))`:

| nodes | edges N | pairs with deg v = 2 | fail, (a, b) | all failing pairs, degree 1 and 2 |
|---|---|---|---|---|
| 6 | 5 | 6 | **all 1** | 1 |
| 7 | 6 | 16 | none | 1 |
| 8 | 7 | 37 | **all 2** | 3 |
| 9 | 8 | 96 | none | 3 |
| 10 | 9 | 239 | (5, 2) | 4 |
| 11 | 10 | 622 | (7, 1) | 5 |
| 12 | 11 | 1,607 | **all 4** | 9 |
| 13 | 12 | 4,235 | none | 9 |
| 14 | 13 | 11,185 | **all 5** | 14 |
| 15 | 14 | 29,862 | (9, 3) (11, 1) | 16 |
| 16 | 15 | 80,070 | (7, 6) (9, 4) (11, 2) | 19 |
| 17 | 16 | 216,176 | none | 19 |
| 18 | 17 | 586,218 | **all 7** | 26 |
| 19 | 18 | 1,597,578 | none | 26 |
| 20 | 19 | 4,370,721 | **all 8** | 34 |
| 21 | 20 | 12,003,882 | none | 34 |
| 22 | 21 | 33,077,327 | (10, 9) (11, 8) (13, 6) (15, 4) (17, 2) | 39 |
| 23 | 22 | 91,433,267 | (13, 7) (15, 5) (17, 3) (19, 1) | 43 |
| 24 | 23 | 253,454,781 | **all 10** | 53 |
| 25 | 24 | 704,429,853 | none | 53 |

* The list equals, size by size, what arithmetic gives for two stars ([`stars.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/exhaust/stars.py), no tree search) and so Van Bussel's divisor rule. No other tree fails.
* The last column to 14 nodes is A373721; there it counts trees, and each failing tree has one failing kind of node. The 15-node value was in README §29. The rest I did not find anywhere (weak search).
* *Why primes are bad.* The rule needs a divisor d of N with d ≤ N/2 and a star with N/d − 2 + j leaves, 0 ≤ j ≤ d − 1, j even if d is odd. For a prime N only d = 1 is left, which asks for N − 2 leaves on one star. There are N − 2 leaves in all, and each star has at least one. ∎

## 3. R*

T has one node more than T′. Rows are split in three: p not a leaf of T′ (this is R); p a leaf of T′ and no node but v has two leaves; and the exception of R\* (p a leaf of T′, some node other than v with two or more leaves).

| nodes of T′ | p not a leaf | p a leaf, allowed | no line in these | rows in the exception | no line there |
|---|---|---|---|---|---|
| 13 | 17,399 | 3,317 | 0 | 10,144 | 1 |
| 14 | 51,644 | 8,265 | 0 | 30,315 | 1 |
| 15 | 152,683 | 20,665 | 0 | 90,046 | 2 |
| 16 | 450,113 | 51,821 | 0 | 266,411 | 0 |
| 17 | 1,324,173 | 130,283 | 0 | 785,632 | 4 |
| 18 | 3,889,596 | 328,247 | 0 | 2,311,307 | 2 |
| 19 | 11,412,287 | 828,593 | 0 | 6,786,869 | 3 |
| 20 | 33,456,415 | 2,095,118 | 0 | 19,900,148 | 1 |

To 17 nodes the counts are those of [referee B](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/r_B.md). No use of Lemma 1.

**All zeros in the exception:**

| nodes of T′ | T, y marked |
|---|---|
| 8 | `(((()()))([])(()))` |
| 9 | `((B4)([])(()))` |
| 10 | `(((()()))((()()))([]))` |
| 11 | `((B6)([])(()))` |
| 12 | `((([]))(B6)(()))` `((([]))(B4)(B3))` |
| 13 | `((B8)([])(()))` |
| 14 | `((([]))(B8)(()))` |
| 15 | `((B10)([])(()))` `((B8)(B3)([]))` |
| 17 | `((((B5)(B5)))([])())` `((B12)([])(()))` `((B10)(B3)([]))` `((B7)(B6)([]))` |
| 18 | `((([]))(B12)(()))` `((([]))(B10)(B3))` |
| 19 | `((B14)([])(()))` `((B12)(B3)([]))` `((B9)(B6)([]))` |
| 20 | `((([]))(B14)(()))` |

* The first shape is `((A)(B)([]))`: in T, v has two stars and a leg v, p, y. The second has one more bare node before p: `((A)(B)(([])))`.
* One zero is of a new kind: `((((B5)(B5)))([])())` (17 nodes), v with a leaf, two stars of 5 leaves on one node, two steps away. Here deg v = 3 as always; no zero has v of degree 4 or more.
* Each zero was found by my complete search and again by referee B's program [`find.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_r_B/find.cpp).

## 4. W3

| nodes | trees with deg v ≥ 3, no star at v | no line |
|---|---|---|
| 15 | 24,975 | 0 |
| 16 | 67,499 | 0 |
| 17 | 183,289 | 0 |
| 18 | 500,093 | 0 |
| 19 | 1,369,938 | 0 |
| 20 | 3,766,830 | 0 |
| 21 | 10,391,721 | 0 |

Found directly, a line for each tree with a leaf y that comes off alone. It also follows from §3 at one node less (R\* gives W3, **Proved**); the two runs share the searcher, so this is not an independent check.

## 5. The hard cases

**Fewest lines** (all lines counted, `rows.cpp` of `src/count`; deg v ≥ 3; the star at v, which always has one, left out):

| nodes | least | trees that have it | median over all trees |
|---|---|---|---|
| 11 | 1 | `(((B6))()())` `(((B5))B3)` | 116 |
| 12 | 1 | `(((B7))()())` `(((B6))B3)` `(((B5))B4)` | 315 |
| 13 | 1 | `(((B8))()())` `(((B7))B3)` `(((B6))B4)` | 927 |
| 14 | 1 | `(((B9))()())` `(((B8))B3)` `(((B7))B4)` `(((B6))B5)` `((B8)(())(()))` | 2,906 |

All but the last are one shape: v with a leaves, a bare node u, a hub h with b leaves, b > a.

**Statement (argued, not refereed).** *For b > a ≥ 1 this tree has exactly one graceful labelling with v on 0: h on 1, its leaves on 2 to b + 1, u on b + 2, the leaves of v on b + 3 to N.*

*Why.* N = a + b + 2. The edges at v have length = slot. So the other edges must have as lengths the slots of the other nodes: h and its leaves. Those edges all end at h, so a node on s gives |h − s|. Call that s → |h − s|. It must send {u, leaves of h} one-to-one onto {h, leaves of h}.

* Slots below h are swapped in pairs s, h − s. A slot above h goes down by h. So a leaf of h above h that is not a multiple of h would come down into a pair, and two slots would have the same length. Not allowed. The same goes for u.
* u is not hit by anything, so it is not in a pair. It lies above h, on k·h with k ≥ 2, and 2h, 3h, …, (k − 1)h are leaves of h. That is k − 2 leaves. The others are below h: at most h − 1.
* So b ≤ k + h − 3. And k·h ≤ N = a + b + 2 ≤ 2b + 1. Together (k − 2)(h − 2) ≤ −1. With k ≥ 2 this leaves only h = 1. Then nothing is below h, k = b + 2, and all is fixed. ∎

The count for all a, b that comes out of this argument agrees with a direct count for every tree of this shape to 16 nodes ([`uniq.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/exhaust/uniq.py)).

**Fewest ready lines** (R, p not a leaf): one line in `(()()[(B9)])`, `(B4[(B7)])`, `((B8)(())[()])` at 14 nodes of T′. The first two are the shape above with u = p; the third is the one-line family of [`src/w3` §5](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/WRITEUP.md). So for the proof search: v with few leaves, a bare node or a short leg, and **one big hub two steps away**.

**Hard to find is something else.** The trees that cost the searcher most have two or three branch nodes above each other and small stars everywhere, such as `(((((()())B5)()))([]()())()())` at 19 nodes. They are not the scarce ones: the slowest tree for W3 at 16 nodes, `((((()())())()())(B3)()())`, has 8,978 labellings with v on 0 if symmetric copies count apart (`out/exact 20000000000 count`). It has 48 symmetries, so at least 187 different ones.

## 6. How it was done, and why to trust it

* **All trees.** Rooted trees are made one by one (Beyer and Hedetniemi 1980). Separate code tests that each name is in standard form and that the names strictly go down, so none comes twice. The number must equal the known count of rooted trees, the number with that degree at v and the number of rows; these come from formulas ([`table.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/exhaust/table.py)). All agree.
* **Quick search.** Longest edge first, always joined to what is placed. The next edge is chosen at random, leaves first; short tries, then start again. This settles nearly all.
* **Complete search** for the rest: every edge may go anywhere. It says "no line" only when nothing is left to try. It agrees with `rows.cpp`, which goes through all labellings, on every rooted tree with 5 to 12 nodes.
* **Every line** is tested by [`check.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/exhaust/check.cpp), which shares no code with the search. A wrong line would stop the run. None did.
* **Not done:** no second person has read this. The lines are not stored, only the counts; a run makes the same lines again (fixed random numbers). The zeros at degree 2 and in R\* rest on the complete search and, for each one, on a second method (arithmetic or `find.cpp`).

## 7. What is in print

* Van Bussel 2004 (Discrete Math. 277, 193–218): Conjecture 6, and the check to 14 nodes (18 for a weaker form), as quoted in [LITERATURE.md](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/LITERATURE.md). This notebook had 15.
* [OEIS A373721](https://oeis.org/A373721) (M. Arnold, June 2024): to 14 nodes.
* Fang, [arXiv:1003.3045](https://arxiv.org/abs/1003.3045): all trees to 35 nodes are graceful. It does not ask for 0 at a given node.
* Arnold and Vitor 2026 (named in [`lit9`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/lit9.md)) searched rooted trees; not opened, so its bound is not known to me. **It could go further than mine.**
* Anick: not reached. arXiv 1408.0949 is an astronomy paper.
* Two web searches only. No claim of novelty.

## 8. Expected and found

| expected ([`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/exhaust/expected.md)) | found |
|---|---|
| root on 0 holds at degree 3 or more | held |
| degree 2: a bare leg of 2 at v and a star with an even number of leaves | too narrow: any two stars that miss the divisor rule |
| 1 to 5 new failures per size | wrong: none at some sizes, 8 at 20 nodes; the divisors of N decide |
| R\* and W3 hold | held |
| zeros in the exception: 1 to 4 per size | 0 to 4 |
| hardest: v of degree 3, two short legs and a big star | nearly: the big star sits behind a bare node, v has leaves |
| 20 microseconds a tree | about 10 for root on 0 |

## 9. Commands

```sh
cd src/exhaust; ./run.sh        # everything, in order; resumes; summary in out/log
python3 table.py                # results per size, with the completeness checks
out/zero 24 3 99                # one size: root on 0, degree 3 or more (2 2 = degree 2)
out/ready R 20; out/ready W 20  # R* with T on 20 nodes (T' on 19); W3 on 20 nodes
python3 stars.py 45; python3 twohub.py 17; python3 uniq.py 16
g++ -O3 -march=native -fopenmp -w -o out/rows ../count/rows.cpp; python3 xcheck.py 12; python3 hardest.py 11 12 13 14
g++ -std=c++17 -O3 -march=native -pthread -w -o out/find ../../tools/meet/referee/work_r_B/find.cpp; cut -d' ' -f1 out/r20.open | out/find   # zeros again
```

Run times (4 cores, wall clock, partly side by side with small tests): root on 0 as in §1; degree 2: 23 nodes 3 min, 24 nodes 8 min, 25 nodes 25 min; R with T′ on 18 nodes 94 s, 19 nodes 5 min, 20 nodes 16 min; W3: 19 nodes 2 min, 20 nodes 40 s, 21 nodes 2 min.
R to T′ = 17 and W3 to 19 nodes were run with 20 quick tries before the complete search, the rest with 60. This changes the time only.
Where it stopped and why: after about three hours, by choice, not at a wall. Each further node costs about three times as much: root on 0 at 27 nodes would take over three hours by itself, R\* at T′ = 21 about 50 minutes, W3 at 22 about 7 minutes. Degree 2 was not run at 26 nodes. The run at 26 nodes was stopped once by a time limit and went on from its checkpoint; its time is from start to end.
Scratch store: kind `exhaust`, one row per finished size (the first 43 rows were sent twice).
