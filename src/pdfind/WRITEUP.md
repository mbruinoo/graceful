# PD at 30, 50 and 100 nodes: a finder, and an exact procedure that can say NO

**PD.** *For every tree T and every node v of largest degree there is a graceful line with v on slot 0 from which every leaf, up to symmetries fixing v, comes off, alone or in a true pair, leaving a graceful line.*

**What was found.**

1. **PD survives, and nothing on record is undecided any more.** All 814 undecided pairs of [`glue_B.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/glue_B.md) (806 different ones), the five trees of [`glue_A.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/glue_A.md),
   the open thin trees of [`src/bigpar`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/bigpar/WRITEUP.md) and the three-legged spiders of [`src/thin`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/thin/WRITEUP.md) to 100 nodes have a line (§3).
2. **PD: Observation**, all trees on 6 to 20 nodes, every node of largest degree (the record was 18). 508,427 pairs at 19 nodes and 1,319,530 at 20, a checked line for every one (§5).
3. **At 30 nodes: 319 of 319** attack trees of 15 kinds have a line. At 40: 319 of 327. At 50: 286 of 330. At 70: 84 of 171. At 100: 34 of 171, nearly all thin trees and spiders. The rest is *open*: the search stopped. No tree is refuted (§4).
4. **The exact procedure** can say NO with a proof that a separate small program checks. It gives the recorded failure counts at 6 to 14 nodes exactly (§1).
5. **Sorted pairs are not enough.** If the two leaves of a pair may only come off without two brackets changing places in length, PD **fails** at 10 nodes. An induction for PD has to carry the block "02" of the pair rule (§1).
6. **Up to 50 nodes, what is hard is v in the middle of several big branches**, not long bare paths and not the degree of v. In that shape all 27,697 pairs of the complete lists on 19 and 20 nodes have a line and the number of good lines grows; of 480 random trees with four or five such branches on 24 to 40 nodes, 451 have a line and 29 are open, all at 32 and 40 nodes (§5).
7. **Group size: pairs become the rule, and three is never needed.** At a node of largest degree the share of trees that need a pair rises from 25% at 5 nodes to 56% at 13 (all trees) and 57%, 68%, 70% and at least 62% in samples at 14, 16, 18, 20 nodes. No tree to 20 nodes needs a group of three there. At other nodes groups of 3 and 4 are needed, from 8 nodes on (§8).

Every line counted passes [`check.py`](check.py), which shares no code with the searches. Nothing here is refereed. Expected results, written first: [`expected.md`](expected.md).

---


## 1. The exact procedure

[`exact.py`](exact.py) turns "T has a line with v on slot 0 that serves every leaf class" into a yes/no formula. A SAT solver either gives the line or ends with an exhaustive NO.

* *The line.* Which node is on which slot; for each length L, on which slot the bracket of that length starts; which edge has length L.
* *A leaf comes off.* Take off a leaf y (and maybe a partner z). Every bracket left loses as many units as it passed over leaves taken off: 0, 1 or 2. The rest is graceful iff no two of the new lengths agree
  (there are as many brackets left as lengths allowed, and none can become 0 or too long). Two brackets of old lengths L < M can only agree afterwards if M − L is 1 or 2. So it is enough to look at neighbours in length:

```
   one leaf:   length L not over y, length L+1 over y                 → both become L        forbidden
   two leaves: L loses k, L+1 loses k+1  (k = 0, 1)                    → equal                forbidden
               L loses 0, L+2 loses 2                                  → equal                forbidden
```

  This is complete, because it is just "no two lengths agree" (argued here, not refereed; the counts below test it).
* *True pair.* Both leaves are also required not to come off alone. *Classes:* leaves alike under symmetries of T that fix v. One leaf of each class is enough.

What the rule says about a pair, longest bracket first (this is T4 of [README §24](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)): brackets longer than both pass over both, shorter than both over neither,
and in between each passes over exactly one, except that two neighbours in length may instead pass over both and over neither, the longer one over both (the block "02"). Call a pair *sorted* if there is no such block.

| nodes | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|
| rooted trees | 20 | 48 | 115 | 286 | 719 | 1,842 | 4,766 | 12,486 | 32,973 |
| exact procedure says NO | 1 | 1 | 5 | 6 | 14 | 16 | 34 | 44 | 83 |
| of these, v of largest degree | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

The NO row is the row on record in [`glue_A.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/glue_A.md), number by number. Every YES line passes [`check.py`](check.py), written from the definition.

*Certificates.* [`cert.py`](cert.py) solves a NO case with a second solver that writes a proof, and [`rup.cpp`](rup.cpp), about 40 lines, checks every step of it. The check covers the formula, not the translation; the table above covers the translation.

**Sorted pairs are not enough.** PD with sorted pairs only **fails** at 10 nodes, on `((())(()())(()(())))`, and again at 13 on `(()(())(()((((()(()))))))`; both NOs have a checked proof. With the block 02 allowed both have lines.
At 10 to 13 nodes these are the only two exceptions among all 3,264 pairs. So an induction for PD must keep the block 02. It also matters for the search: see §2.

## 2. The finder

[`beam.cpp`](beam.cpp) draws brackets longest first. For every leaf it knows, at every moment, whether that leaf can still come off:

```
   core  = slots that every bracket so far passes over.   A leaf can be the longer one of a pair, or come off alone, only if it is put into the core.
   alone = no shorter bracket has passed over it since.
   cand  = slots where a partner would still work: each new bracket must pass over exactly one of leaf and partner (or make the block 02).
```

A drawing in which some leaf class has lost its last chance is thrown away at once. So the search never finishes a line only to find a leaf unserved. 

What made the difference, in this order:

1. *Backing up.* Keep the dead ends that got furthest, take back a random number of brackets, go on from there with a handful (2 to 32) of drawings side by side.
2. *The right length sum.* If every bracket still to come passed over the core, the lengths still needed would have to add up to a number read off the drawing. Prefer drawings where this nearly fits.
3. *The block 02.* Of 70 three-armed trees on 24 to 30 nodes (§5), 13 stood open after 8 s a tree without it. With it 67 fall within 4 s and the other 3 in the next 30 s.

The finder never says NO.


## 3. The undecided cases on record

| list | pairs | line found | hardest |
|---|---|---|---|
| `glue_A`: two combs on 24 nodes, S(3,4,5,6,10) bare, with two spares, with two leaves on the last tip | 5 | 5 | 19 s, a 24-node comb |
| `glue_B`: undecided.txt, 814 lines, 806 different | 806 | 806 | all but 25 within 1 s, the last 4 within 20 s |
| `src/bigpar`: all 429 trees with two spares and two bare legs on 26, 27, 28 nodes (the 25 open ones are among them) | 429 | 429 | 2 s |
| `src/bigpar`: killer trees with two spares, to 40 nodes, 92 lines (the 3 open ones are among them) | 90 | 90 | 2 s |
| `src/thin`: three-legged spiders, centre on the end, 60, 80, 100 nodes | 36 | 36 | 10 s |
| S(5,9,11,24), 50 nodes | 1 | 1 | 1.3 s |

The two `bigpar` rows are for its form G: v has two spares, whatever its degree. Times are from the version of the finder in use that day; the last version is faster.

## 4. The attack

Fifteen kinds of tree ([`fam.py`](fam.py)), 24 of each at 30, 40, 50 nodes and 12 of each at 70 and 100 (fewer where the kind has fewer trees), v a random node of largest degree.
Time allowed, on one core: 2 + 10 + 40 s a tree to 50 nodes, 5 + 30 s at 70 and 100. Entries: found of tried.

| kind | 30 | 40 | 50 | 70 | 100 |
|---|---|---|---|---|---|
| uniform | 24 of 24 | 24 of 24 | 23 of 24 | 8 of 12 | 0 of 12 |
| attach | 24 of 24 | 20 of 24 | 10 of 24 | 0 of 12 | 0 of 12 |
| deg3 | 24 of 24 | 24 of 24 | 22 of 24 | 6 of 12 | 0 of 12 |
| deg4 | 24 of 24 | 22 of 24 | 13 of 24 | 0 of 12 | 0 of 12 |
| deg5 | 24 of 24 | 22 of 24 | 16 of 24 | 0 of 12 | 0 of 12 |
| cubic | 24 of 24 | 24 of 24 | 23 of 24 | 8 of 12 | 0 of 12 |
| reg4 | 24 of 24 | 24 of 24 | 24 of 24 | 6 of 12 | 0 of 12 |
| classes | 24 of 24 | 24 of 24 | 23 of 24 | 8 of 12 | 2 of 12 |
| lobster | 24 of 24 | 24 of 24 | 23 of 24 | 9 of 12 | 2 of 12 |
| comb | 24 of 24 | 24 of 24 | 24 of 24 | 4 of 12 | 1 of 12 |
| comb2 | 4 of 4 | 12 of 12 | 11 of 15 | 0 of 12 | 0 of 12 |
| spider | 24 of 24 | 24 of 24 | 24 of 24 | 11 of 12 | 7 of 12 |
| spiderlong | 3 of 3 | 3 of 3 | 2 of 3 | 0 of 3 | 0 of 3 |
| thin6 | 24 of 24 | 24 of 24 | 24 of 24 | 12 of 12 | 12 of 12 |
| thin10 | 24 of 24 | 24 of 24 | 24 of 24 | 12 of 12 | 10 of 12 |

*classes*: cubic trees picked for many leaf classes, up to 14, 20, 23, 31, 42 of them at 30, 40, 50, 70, 100 nodes. *comb2*: every tooth 2 edges. *thin6*, *thin10*: 6 and 10 leaves. *deg3* to *deg5*: random with that largest degree. *spiderlong*: legs 1, 2, 3, … and one long one.

So at 50 nodes the question is no longer limited by the search except for random trees with many leaves (*attach*, *deg4*, *deg5*). At 100 nodes it still is, for everything bushy.

## 5. What makes a case hard, and where a counterexample would hide

Rank correlation of the search time with features of (T, v), at fixed size (open counts as longest; more than 0: slower):

| rank correlation with the search time | 30 (319) | 40 (327) | 50 (330) | 70 (171) | 100 (171) |
|---|---|---|---|---|---|
| leaf classes | +0.13 | +0.19 | +0.39 | +0.51 | +0.60 |
| longest bare path | +0.07 | -0.07 | -0.22 | -0.34 | -0.58 |
| degree of v | +0.28 | +0.22 | +0.17 | -0.05 | -0.04 |
| leaves on v | -0.33 | -0.25 | -0.21 | -0.13 | +0.19 |
| leaves | +0.00 | +0.10 | +0.27 | +0.37 | +0.58 |
| nodes of degree 2 | +0.09 | -0.02 | -0.19 | -0.30 | -0.55 |
| branches of v with 3 or more nodes | +0.47 | +0.38 | +0.27 | +0.09 | -0.21 |
| Strahler number | +0.13 | +0.19 | +0.29 | +0.30 | +0.54 |
| leaf-bearing nodes | +0.14 | +0.23 | +0.40 | +0.49 | +0.60 |
| depth from v | -0.51 | -0.54 | -0.63 | -0.64 | -0.63 |

* *Up to 50 nodes the shape around v decides.* Slow: v with several branches of 3 or more nodes, few leaves on v, everything near v. Fast: v at the end of something long, however bare.
* *From 70 nodes on the number of leaf classes takes over*, as far as these times can tell: most entries there are open.
* The degree of v matters little; the longest bare path helps, if anything.

So I aimed at that shape: no branch of v with fewer than 3 nodes ([`heavy.py`](heavy.py)). Complete lists:

| nodes, branches of v | 19, three | 19, four | 20, five |
|---|---|---|---|
| pairs | 20,533 | 6,115 | 1,049 |
| found | 20,533 | 6,115 | 1,049 |
| after 1 s | 20,529 | 6,111 | 1,049 |

*All trees.* At 20 nodes 18 of the 1,319,530 pairs needed more than 5 s, the slowest 12.94 s more. At 19 nodes only two pairs of all 508,427 needed more than 5 s: `(((((())()))())(((()))())((())())(()))` and `(((((())))(())())((())())(()()())(()))`, found after 1.43 s and 3.74 s of the 20 s round. Both have four branches, of 7, 5, 4, 2 and 8, 4, 4, 2 nodes: nearly this shape, with no leaf on v.

*Hard to find is not scarce.* Exact counts for the same shape (complete lists, referee B's `plines.cpp`):

| nodes, branches | 13, three | 14, three | 15, three | 14, four | 15, four |
|---|---|---|---|---|---|
| pairs | 79 | 213 | 537 | 16 | 62 |
| fewest good lines | 15 | 7 | 25 | 40 | 53 |
| median | 48 | 78 | 123 | 156 | 342 |
| mean number of graceful lines | 1,760 | 6,009 | 22,026 | 4,211 | 19,566 |

The median of the good lines grows by about 1.6 a node with three branches, that of graceful lines by about 3.5. The share falls, the number grows: the same picture referee A had for many leaf classes. This is an **Observation** on small sizes; nothing shows that it goes on.

*Three arms.* v with three arms, each a path with one leaf on every node and two on the last ([`arms.py`](arms.py)): 70 trees on 24 to 30 nodes. Without the block 02 the finder left 13 open after 8 s (1, 2, 4, 6 of them at 24, 26, 28, 30 nodes). With it: 67 found within 4 s, the other 3 within the next 30 s; 70 lines checked.

*Four or five similar branches, no leaf on v* (kinds `heavy4`, `heavy5` of [`fam.py`](fam.py)): 60 random trees of each kind and size, 5 + 20 + 60 s a tree, then 300 s for the two smallest left open.

| nodes | 24 | 28 | 32 | 40 |
|---|---|---|---|---|
| four branches, found of 60 | 60 | 60 | 60 | 53 |
| five branches, found of 60 | 60 | 60 | 57 | 41 |

One tree with five branches at 24 nodes and one at 28 took the 300 s round (found after 25 s and 30 s of it). The 29 others are open. All 451 lines pass [`check.py`](check.py).
So this shape is slower than anything else of its size and still gives no failure. A counterexample to PD, if there is one, is beyond what this finder can reach at five branches and 32 nodes or more.

## 6. Some leaf on slot 0

*Some leaf l can stand on slot 0 of a graceful line from which every other leaf, up to symmetries fixing l, comes off* ([README §29](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)). Four trees of each kind of §4 (three *spiderlong*); all leaf classes may be tried, tips of long bare legs first, at most 8 at 2 s each, then all at 10 s ([`ul.py`](ul.py)).

| nodes | trees | a leaf found | first leaf tried was good |
|---|---|---|---|
| 30 | 59 | 59 | 59 |
| 50 | 59 | 59 | 44 |
| 100 | 59 | 15, rest open | 10 of the 12 found in the first round |

At 100 nodes I stopped the second round early; the 44 others are open, not refuted. All 133 lines pass [`check.py`](check.py), which checks the whole line with the leaf on slot 0.
So where the finder can decide PD at all, this form holds as well, and the tip of the longest bare leg is usually the leaf.

## 8. Group size (added at the helm's request)

*The author's prediction:* PD will need larger and larger groups, first pairs, then 3, 4, 5 leaves together, without bound.

g(T, v) = the least g such that some graceful line with v on slot 0 gives every leaf class a leaf in a *clean set* of at most g leaves (clean: taking the set off leaves a graceful line).
gB: any clean set. gA: only leaves on the leaf's own node. [`gsize.cpp`](gsize.cpp) goes through every graceful line; [`gcheck.py`](gcheck.py) recomputes all of 6 to 9 nodes from the definition, no difference.

**At a node of largest degree, all trees** (gB):

| nodes | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|
| pairs (T, v) | 4 | 7 | 14 | 29 | 63 | 145 | 338 | 811 | 1,970 |
| g = 1 | 3 | 5 | 12 | 21 | 39 | 87 | 185 | 399 | 866 |
| g = 2 | 1 | 2 | 2 | 8 | 24 | 58 | 153 | 412 | 1,104 |
| g = 3 or more | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| share needing a pair | 25% | 29% | 14% | 28% | 38% | 40% | 45% | 51% | 56% |

**Larger sizes, random samples of all (T, v) with v of largest degree.** g = 1 is decided exactly by [`exact.py -alone`](exact.py) (which agrees with the table at 10 and 12 nodes); g at most 2 is known for every tree to 20 nodes from §5.

| nodes | 14 | 16 | 18 | 20 |
|---|---|---|---|---|
| sampled | 400 | 400 | 200 | 45 |
| g = 1 | 170 | 127 | 57 | 12 |
| needs a pair (g = 2) | 230 | 272 | 140 | 28 |
| undecided after 300 s (1 or 2) | 0 | 1 | 3 | 5 |
| share needing a pair, at least | 57% | 68% | 70% | 62% |

At 20 nodes I stopped the run after the first 45 of 100 sampled trees; with the 5 undecided the share there is between 62% and 73%.

* **The share needing a pair rises with size**, as the author predicted for the first step. **Observation**, all trees to 13 nodes, samples to 20.
* **The second step does not show**: no (T, v) with v of largest degree needs three, all trees to 20 nodes. That is PD itself, so this half of the prediction and PD cannot both hold; to 20 nodes the data side with PD.
* *The smallest tree needing a pair* is the path on 5 nodes with v in the middle, `((())(()))`: the two end leaves are one class, and in neither graceful line with v on slot 0 does an end leaf come off alone; together they do.
* *What decides it is the number of leaf classes.* At 13 nodes a pair is needed by 3 of 103 trees with 2 classes, 153 of 566 with 3, 574 of 888 with 4, 347 of 378 with 5, 27 of 28 with 6. Trees with many classes are the rule at large sizes, so I expect the share to go on rising (not shown).
* *Lines found at 30 to 100 nodes* ([`gline.py`](gline.py)): of 1,042 lines, 1 uses no pair; 74% to 79% of the leaf classes are served by a pair. The finder does not look for few pairs, so this is an upper bound.

**Away from largest degree groups do grow.** All rooted trees, v not of largest degree:

| nodes | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|
| pairs (T, v) | 13 | 34 | 86 | 223 | 574 | 1,504 | 3,955 | 10,516 |
| g = 1 | 11 | 24 | 57 | 138 | 323 | 775 | 1,863 | 4,553 |
| g = 2 | 1 | 9 | 24 | 79 | 237 | 713 | 2,060 | 5,924 |
| g = 3 | 0 | 0 | 2 | 3 | 9 | 10 | 20 | 27 |
| g = 4 | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 2 |
| no line with sets of at most 6 | 1 | 1 | 3 | 3 | 4 | 5 | 10 | 10 |

Smallest with g = 3: `((()()())((())))` and `(()((())(()())))`, 8 nodes. Smallest with g = 4: `((())(()(()()()())))`, 10 nodes. `((())(()()))`, 6 nodes, has no line at all.
The cases with g of 3 or more are among those where the exact procedure of §1 says NO; a few NO cases have g = 2 here, because a clean set of two need not be a true pair.
So the author's picture of growing groups is what happens when v is badly placed, and v of largest degree is what stops it at two, as far as checked.

**Sets on one node only (gA) are not enough.** At a node of largest degree, 13 nodes: g = 1 for 866 pairs, 2 for 149, 3 for 2, and 953 have no line with sets of at most 6. A leaf that is alone on its node has no partner there. Smallest failure: the path on 5 nodes again.
The first tree needing three on one node is `(()()()((()()())((()))))`, 12 nodes (with partners from anywhere it needs 2).

## 9. Commands

```sh
pip install python-sat networkx; cd src/pdfind; mkdir -p out; g++ -O3 -march=native -pthread -o beam beam.cpp; g++ -O2 -o out/rup rup.cpp
B=../../tools/meet/referee/work_glue_B; for p in trees plines; do g++ -O3 -march=native -pthread -o out/$p $B/$p.cpp; done
for n in $(seq 6 14); do python3 trees.py $n all > out/a$n; python3 trees.py $n max > out/d$n; ./par.sh out/a$n 4 python3 exact.py; grep -c ' NO' out/a$n.r; grep ' NO' out/a$n.r | cut -d' ' -f1 | grep -cxFf - out/d$n; python3 check.py < out/a$n.r; done   # §1; 14: about 30 min
for n in 6 8 10 12 13; do grep ' NO' out/a$n.r | head -2; done | python3 cert.py out/c1                                    # checked proofs
(echo '((())(()())(()(())))'; echo '(()(())(()((((()(()))))))') | python3 cert.py out/c2 -sorted                         # sorted pairs only
for n in $(seq 6 13); do ./beam 5 < out/d$n | python3 check.py; done                                                      # finder on all pairs
cut -d' ' -f2 $B/undecided.txt > out/gB; python3 open.py gA > out/gA; for n in 26 27 28; do python3 ../bigpar/legs.py $n 2; done > out/leg      # §3
(cd ../bigpar; python3 killers.py 40) | python3 open.py kill > out/kill; python3 ../thin/s3.py; cat out/s3_60.txt out/s3_80.txt out/s3_100.txt > out/s100
for f in gA gB leg kill s100; do ./rounds.sh out/$f 1 5 20 60; python3 check.py < out/$f.r; done
for n in 30 40 50 70 100; do python3 fam.py all $n 24 1 > out/f$n; done; for n in 30 40 50; do ./rounds.sh out/f$n 2 10 40; python3 table.py out/f$n out/f$n.r; done          # §4 (35 min)
for n in 70 100; do awk 'c[$2]++<12' out/f$n > out/e$n; ./rounds.sh out/e$n 5 30; python3 table.py out/e$n out/e$n.r; done       # 45 min
python3 hard.py out/f30.r out/f40.r out/f50.r out/e70.r out/e100.r                                                        # §5
for a in "19 3" "19 4" "20 5"; do set -- $a; python3 heavy.py $1 $2 3 > out/h$1.$2; ./rounds.sh out/h$1.$2 1 10 60; python3 check.py < out/h$1.$2.r; done
for a in "13 3" "14 3" "15 3" "14 4" "15 4"; do python3 heavy.py $a 3 | ./out/plines; done                                # exact counts: column 4 = good lines
python3 arms.py 30 3 24 > out/armh; ./rounds.sh out/armh 4 30; python3 check.py < out/armh.r
for n in 24 28 32 40; do for k in heavy4 heavy5; do python3 fam.py $k $n 60 1; done; done > out/hv; ./rounds.sh out/hv 5 20 60; python3 check.py < out/hv.r
awk 'length($1)<=56' out/hv.open > out/hvs; ./rounds.sh out/hvs 300; python3 check.py < out/hvs.r
for n in 19 20; do ./out/trees $n D | awk '{print $NF}' > out/d$n; ./chain2.sh $n; done                                   # all trees; 19: 10 min, 20: 80 min on 4 cores; counts in out/dN.done, out/dNb.log
./chain3.sh                                                                                                              # §6
g++ -O3 -march=native -o out/gsize gsize.cpp; python3 trees.py 5 all | ./out/gsize 6 > out/g5; for n in $(seq 6 13); do ./out/gsize 6 < out/a$n > out/g$n; done   # §8; columns: tree nodes top gA gB lines; 13: 25 min on 4 cores
for n in 6 7 8 9; do python3 gcheck.py < out/g$n; done; for n in 10 12; do python3 exact.py -alone < out/d$n | awk '{print $3}' | sort | uniq -c; done
for n in 16 18; do ./out/trees $n D | awk '{print $NF}' > out/d$n; done; python3 -c "
import random
for n,k in ((14,400),(16,400),(18,200),(20,100)):
    L=open(f'out/d{n}').read().split();random.Random(n).shuffle(L);open(f'out/q{n}','w').write('\\n'.join(L[:k])+'\\n')"
for n in 14 16 18 20; do ./par.sh out/q$n 4 python3 exact.py -alone -solver glucose4 -t 300; awk '{print $3}' out/q$n.r | sort | uniq -c; done        # NO = needs a pair
python3 gline.py out/f30.r out/f40.r out/f50.r out/e70.r out/e100.r
```

The searches stop on a clock, so one run may leave a few more open. `show.py` prints a line bracket by bracket with the role of each leaf; `tune.py`, `tst.sh`, `cmp.sh` were used to set the finder's weights (`LOG=`, `FIXW=`).
