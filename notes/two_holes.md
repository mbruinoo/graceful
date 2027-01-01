# Two holes at two nodes (1 January 2027)

Brief: [two holes](briefs/2027-01-01_two_holes.md), follow-up of [large rules](large_rules.md) §4. One worker; **nothing here is refereed**. Programs: [`src/two_holes/`](../src/two_holes).

## Result first

* **Two small holes are no harder than one** (**Observation**, all trees P to p = 11 edges, v with 3 or more neighbours). Two one-edge holes: no failure in 64,493 requests at p = 11. Two two-edge holes: 0.13% fail at p = 11, against 1.7% for one four-edge hole. At every fixed pair of sizes tried, failures thin out as p grows.
* **But two holes can never both be a fixed share of a large tree.** Holes of t₁ and t₂ edges at two joints need p ≥ t₁t₂ − max(t₁, t₂); for equal sizes, p ≥ t(t − 1). This is arithmetic (§1), not a search limit. So the second cut of [large rules](large_rules.md), again a quarter of the tree, does not exist for large trees, and no constant C in candidate H (p ≥ C·t) repairs it.
* **What is left of the road:** one large hole and one bounded one (t₂ ≤ a constant). Not tested as an induction.
* **The brief's end conditions:** failures at fixed size do thin out (not met); the list of requests that no cut reduces grows with the number of trees (§5, **met**).

![one blue part with two holes; small trees put into them, then swapped](../figures/two_holes.png)

([script](../src/figs/two_holes.py); it re-checks both labellings. The blue nodes and their numbers are the same in both rows. Orange has its lengths stretched 3 times, green once, so the lengths 3, 6 and 1, 2 do not collide.)

## Literature (one short search; search summaries only unless marked read)

* **Closest, read:** Koh, Rogers and Tan, Products of graceful trees, 1980, Theorem 5 ([our notes](papers_read_5.md)): copies are numbered so that only the m − 1 lengths of a host tree are missing, and any host tree with those lengths joins them. The mirror image of several holes: there the known parts are the many and the unknown is the host.
* **Holey α-labelling** (Eshghi, Utilitas Math. 64, 2003), as summarised in [Gallian's survey](https://www.combinatorics.org/files/Surveys/ds6/ds6v16-2013.pdf): an α-labelling with one length k left out; results for 2-regular graphs. Our one-edge hole, with the α condition. Unread.
* **Extended and hooked Skolem and Langford sequences:** pairings with one position left out ([D. Morgan's thesis](https://research.library.mun.ca/1278/1/Morgan_David.pdf) uses Skolem sequences for graceful trees). Unread here.
* **Range-relaxed labellings** ([Van Bussel 2002](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v9i1r4)): unused numbers, but no prescribed set. Unread.
* Nothing on holes of the form c + k, …, c + tk at two nodes of a tree was found.

## Words

| word | plain meaning | example |
|---|---|---|
| request | (P, v, w₁, t₁, w₂, t₂): number P with v on 0 leaving both holes | the picture: t₁ = t₂ = 2 |
| hole at w | numbers c ± kx and lengths kx, x = 1 … t, not used by P; w is on c | w1 on 11, k = 3: numbers 8, 5, lengths 3, 6 |
| stretch | the k of a hole | orange 3, green 1 |
| cut | a union of branches at a node w, away from v, taken off P | |
| no cut reduces | no cut leaves two smaller requests that §1 allows, with at most two holes | |

## 1. The arithmetic limit

The two holes use the lengths k₁·{1 … t₁} and k₂·{1 … t₂}, which must not meet. Write k₁ : k₂ = a : b in lowest terms. The smallest common multiple of k₁ and k₂ is b·k₁ = a·k₂. So the two sets are disjoint exactly when b > t₁ or a > t₂. In the first case k₂ ≥ b ≥ t₁ + 1, and hole 2 has a length k₂t₂ ≥ (t₁ + 1)t₂. The longest length there is equals p + t₁ + t₂, so p ≥ t₁(t₂ − 1). In the second case p ≥ t₂(t₁ − 1). Either way p ≥ t₁t₂ − max(t₁, t₂). ∎ (An argument of a few lines; not refereed.)

* It concerns holes of this shape: one stretch for each unknown tree. That shape is what a fixed rule for *every* graceful labelling of the unknown tree gives when it is y ↦ c ± ky ([large rules](large_rules.md) §5 argues in words that unequal offsets do not work; not written out).
* If both unknown trees hang at the same node, join them into one and use one hole.
* A tree of n edges with two unknown parts of n/4 edges each has p = n/2, and would need p ≥ (n/4)(n/4 − 1): impossible once n > 12.
* j holes of size t need j stretches with disjoint multiples, so p grows at least like t².

## 2. Exhaustive: share of requests with **no** hole (%)

All trees P with p edges, v with 3 or more neighbours, all w₁, w₂ (equal or not, either may be v), each hole with its own k, c and direction. `-` not run.

| holes | p = 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|
| 1,1 | 0 | 0 | 0 | 0 | 0 | 0 |
| one of 2 | 3.6 | 1.2 | 0.83 | 0.21 | 0.07 | 0.03 |
| 1,2 | 0.98 | 0.48 | 0.14 | 0.04 | 0.02 | 0.007 |
| one of 3 | 39 | 20 | 11 | 2.1 | 0.76 | 0.17 |
| 2,2 | 40 | 23 | 7.6 | 1.6 | 0.40 | 0.13 |
| 1,3 | 17 | 9.4 | 1.4 | 0.52 | - | - |
| one of 4 | 61 | 58 | 36 | 23 | 7.9 | 1.7 |
| 2,3 | 90 | 68 | 47 | 24 | 6.7 | - |
| one of 5 | 66 | 67 | 65 | 52 | 35 | 15 |
| 3,3 | 97 | 97 | 97 | 79 | 56 | - |
| one of 6 | 66 | 69 | 68 | 65 | 57 | 48 |

* 3,3 needs p ≥ 6 by §1 and is still hard just above it: when w₁, w₂ and v are three different nodes, none is solved up to p = 9.
* **Which fail.** 1,2 at p = 11: 8 failures, all in trees with exactly 3 nodes that are not leaves. 2,2 at p = 11: 82 failures, 75 in trees where one node holds more than half of the leaves.
* **v with fewer neighbours** (p = 9; listed apart): 1,1 fails for 0.1% (v a leaf, or v with 2 neighbours); 2,2 for 22% (leaf) and 5.0% (2 neighbours).
* **Three holes** (p = 9): sizes 1,1,1 no failure; 1,1,2 0.01%; 1,2,2 0.23%; 2,2,2 4.3% (40% at p = 7, 17% at p = 8).

## 3. Bigger trees, sampled

Random labelled trees, random v with 3 or more neighbours, two different random nodes. A weighted local search (`ls.cpp`) instead of SAT, which was too slow here. It only finds holes, so the rest are **open**, not refuted; each solution is re-checked. 20 requests per cell, 90 seconds each.

| open of 20 | 1,1 | 2,2 | 3,3 | 2,3 | 4,4 | 1,6 |
|---|---|---|---|---|---|---|
| p = 20 | 0 | 0 | 0 | 0 | 0 | 0 |
| p = 30 | 0 | 0 | 0 | 1 | 2 | 0 |
| p = 40 | 1 | 1 | 3 | 2 | 3 | 2 |

At p = 40 the search is near its limit: even 1,1, which is just a graceful labelling of P plus two leaves, has one open request. At p = 40 the sizes 2,3, 3,3, 4,4 and 1,6 were given 40 seconds, not 90.

## 4. One hole: the clause "no node holding most of the leaves"

One hole at w, v with 3 or more neighbours, all P to p = 11.

* **t = 2** (**Observation**): every failure at p = 7 to 11 (16 in all) is a tree with **exactly 3 nodes that are not leaves**. So: "a P without exactly three non-leaf nodes has a two-edge hole", p = 7 … 11. (At p = 6 the two failures have 4.) The clause "no node holds more than half of the leaves" also has no failure at p = 9 to 11, but **Fails** at p = 8.
* **t = 3:** "no node holds more than half of the leaves" **Fails** (3 of the 20 failures at p = 11). "No node has two leaves" holds at p = 9, 10, 11, but not at p = 8.
* **t = 4: no plain condition found.** "No node has two leaves" **Fails** (4 failures at p = 11, 32 at p = 10). Degree at most 3, radius at least 4, many non-leaf nodes: each still has failures.
* So for t = 3, 4 the failures at these sizes look like the effect of p being close to t, not like one bad shape. **No sentence for all t was found.**

## 5. The bottom

Two-hole requests that no cut reduces (`bottom.py`). A cut may only be one that absorbs a hole (otherwise there are three), each part must be smaller, have at least as many edges as its holes, and obey §1.

| p | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|
| 1,1: stuck requests | 25 | 108 | 245 | 918 | 2,150 | 7,570 | 18,537 |
| share | 1.2% | 1.7% | 1.2% | 1.4% | 1.1% | 1.2% | 1.0% |
| 2,2: share | 8.0% | 9.8% | 5.4% | 6.3% | 4.1% | 4.6% | 3.3% |
| 3,3: share | 100% | 100% | 100% | 100% | 89% | 90% | 86% |

The list is not short: it grows like the number of requests (there are 7,741 trees of 15 nodes), with the share falling only slowly. With 3,3 almost nothing can be cut, by §1.

## 6. Expected, and what happened

Written first: [`expected.md`](../src/two_holes/expected.md). E1 was **wrong**: two holes are easier than one of the same total size, not harder (2,2 solves 99.87% at p = 11, not 85%); 3,3 was about as guessed (44% at p = 10). E2 held. E3 held at p = 20, 30. E4 held. E5 held in part. The limit of §1 was not foreseen.

## 7. Checks, runs, and what is not checked

* `glue2.py`: for solved requests it re-checks P's numbers and lengths and puts every graceful tree of the hole's size into each hole: 117,891 whole trees, all graceful.
* The one-hole counts for t = 2, 3, 4 at p = 8 to 11 agree with [large rules](large_rules.md) §2 (a separate program, `holes.cpp`). The two-hole counts come from **one program** (two versions of its search order agree at p = 9); no second program.
* Build outside the repository: `g++ -O3 -std=c++17 holes2.cpp`, `ls.cpp`. `PMIN=11 holes2 11 2,2 3 r M` (r-th of M shares; the p = 11 runs need 3 to 9 shares to stay under 9 minutes), `LIST=1` prints failures. `ls 30 2,2 20 90 1`. `python3 bottom.py 14` (9 minutes). `python3 glue2.py <holes2 binary>`.
* Not run: 1,3 beyond p = 9, 2,3 and 3,3 at p = 11. The §4 conditions were tried from a short list of my own; others may do better.

## 8. A lead, not followed

§1 allows one large hole beside a bounded one (2 needs only p ≥ t, 3 needs p ≥ 2t). An induction would then need every tree to have, besides the large cut, a second cut of bounded size in the right places. Also not tried: an unknown tree that has an α-labelling can be placed with a shift added to its lengths, which escapes §1, but not every tree has one.
