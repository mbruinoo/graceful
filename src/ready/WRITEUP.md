# Where ready lines come from

> **Correction (23 Dec 2026).** Written before its referee reports ([`ready_A`](../../tools/meet/referee/ready_A.md), [`ready_B`](../../tools/meet/referee/ready_B.md)). §1, §2 and §4 are **Proved (computer-assisted)** with the referees' repairs; README §38. False below: the §3 sentence "asking for both is the same as asking for a line of T from which y and z each come off alone" (8-node line; smallest whole row 11 nodes). The argument of §4 for "why not one" rested on it and is rewritten in both reports. In Lemma 1 the copies go *immediately* beside the originals. That these trees are graceful is Classical.

**Question.** [Statement R](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#r) says: v of degree 3 or more on slot 0, p any inner node of T′ other than v; then some line of T′ is ready for a new leaf at p. Lines for bigger trees should come from lines of smaller ones. By which steps?

**What was found.**

1. **One line settles whole families of trees, with several big nodes growing at once.** Take leaves that can be lifted out together and leave a graceful line. A copy can then be put beside each of them ([clone lemma](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), README §29, **Proved**) and the line stays ready for the new leaf at p. This can be repeated for ever. So one line gives a [cone](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#leaf-cone) of leaf numbers, and R for *all* trees with a given [skeleton](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/GLOSSARY.md#skeleton) can become a finite check. (§1)
2. **With it, R holds for every tree T′ with at most 5 inner nodes, whatever the numbers of leaves.** *Computer-assisted, not refereed*: 824 lines, each checked from the definition, and a proof by z3 that their cones leave nothing out. With 6 inner nodes 43 of 75 skeletons are settled the same way. (§2)
3. **One step back is always a leaf or a pair.** For T′ on 12 to 15 nodes every row (T′, v, p) has a ready line from which a leaf or a pair can be lifted so that the smaller line is still ready at p. Exception at each size: the one row with no smaller legal tree. **Observation**, all 227,555 rows. On 6 to 11 nodes 15 more rows fail. (§3)
4. **A leaf alone is not enough, for ever.** In `((A)[()]())` no single leaf can be the step, for any size of A (argued). A pair on A always works (argued, two lines by hand). (§4)
5. **Building up from the smallest trees, changing 3 edges at a time is enough so far.** Every line on the way must be ready at p. If only leaves and pairs are put in, 977 of 5,829 rows at 12 nodes are out of reach; if at most 3 edges may also change at each step, none is lost to 13 nodes; with 2 edges a few are lost at each size. **Observation.** (§5)
6. **Dead end:** "any ready line of the smaller tree will do". The number of edges to change then grows with the size, to 9 at 13 nodes. (§5)

**Not found:** a proof of R for all trees. The cones remove the number of leaves from the problem, not the shape of the skeleton. That is the same limit as in [`src/f2`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/f2/WRITEUP.md) (its hypothesis SS₃), where cones of this kind were first used for two stars. No literature search was made; no claim of novelty.

## Words

The examples use the line of §1: v on 0, h on 6 with leaves on 1 and 5, a leaf of v on 2, p on 7 with leaves on 3 and 4. The leaf on 4 is y.

| handle | plain meaning | small example |
|---|---|---|
| T′, y, T | T′ is the tree we have, y the new leaf, T the tree with y put in | T′ has 7 nodes, T has 8 |
| v, p | v: the root, on slot 0, with 3 or more neighbours in T′. p: the node that gets the new leaf | v on 0, p on 7 |
| inner node | a node that is not a leaf | v, h and p |
| line | a graceful labelling of a tree, drawn: nodes on the number line, one edge of each length | edges 0–7, 0–6, 1–6, 3–7, 4–7, 0–2, 5–6: lengths 7 to 1 |
| slot, arc | a place on the number line; an edge drawn above it | slot 4; the arc 4–7 has length 3 |
| comes off alone | take the leaf and its edge out, close the empty slot, move nothing else: the rest is still graceful. The same as: every longer edge has the leaf under it, no shorter one has | y on 4: the edges of length 7, 6, 5, 4 have slot 4 under them, those of length 2 and 1 do not |
| ready at p | a line of T′ in which a new leaf can be put in at p, moving nothing else | take y out: 0–6, 0–5, 1–5, 3–6, 0–2, 4–5 is ready at p, now on 6 |
| clean set, clean pair | leaves that come off together, the slots closed, and leave a graceful line | leaves 1 and 5 of h |
| doubling | put a copy beside every leaf of a clean set, on the side away from its node | h goes from 2 leaves to 4, then 6 |
| row | one question for R: a tree T′ with v and p chosen | `(1(2)[1])` |
| tree name `(1(3)[1])` | v outermost, `[ ]` is p, a number after a bracket is that node's number of leaves. In a name without numbers, as in §3, `()` is a leaf; in a skeleton it is an inner node | v with 1 leaf, a node with 3 leaves, p with 1 leaf |
| skeleton | the tree without its leaves, v and p marked | `(()[])`: v joined to h and to p |
| cone | all leaf numbers that one line reaches by doubling | h with 2, 4, 6, … leaves |
| direction | what one doubling adds to the leaf numbers of the big nodes. In `tri.py` it is halved | (1, 1): one leaf more on each of two nodes |
| ray, place | a place is one choice of leaf numbers; a ray is places in a row going on for ever | (29, 31, 46), (31, 33, 50), … |
| settled | the cones of finitely many lines contain all leaf numbers of the skeleton, so R holds for all its trees | all 39 skeletons to 5 nodes |
| big node, hub | a node with many leaves | A in `((A)[()]())` |
| legal | a smaller tree that R still speaks about: v keeps 3 neighbours, p stays an inner node | in `(1(2)[1])` the leaf of p may not go: p would be a leaf |
| step | what is lifted out to come to a smaller tree: a leaf, a pair, a leg | the pair {1, 5} |
| pair | two leaves, of one node or of two nodes | leaves 1 and 5 of h |
| leg of 2 | a bare path of 2 nodes hanging at a node | `(())` hanging at v |
| base row | the one row of each size with no legal smaller tree | v with two leaves and a bare leg, p next to its end |
| re-numbering, k arcs change | the smaller line is changed as well: k of its edges get other ends | k = 3: three edges |
| gap (§5 only) | the number of edges that differ between the line we want and the line we were given | 0: nothing moves |
| tower | building up from the base rows one step at a time, p fixed, every line on the way ready at p | §5 |
| one piece | all ready lines of a row can be reached from each other by small changes | §5 |

## 1. Cones: a worked example

![one line gives every bigger hub](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/ready_cone.png?raw=true)

Left: `(1(2)[1])` with y. v is on 0, h on 6 with leaves 1 and 5, p on 7 with leaves 3 and y = 4.

```
 arc      0-7  0-6  1-6  3-7  4-7  0-2  5-6
 length    7    6    5    4    3    2    1
```

* y (length 3) comes off alone: the edges of length 7, 6, 5, 4 have slot 4 under them; those of length 2 and 1 do not.
* The pair {1, 5} of h is clean: the edges of length 7 and 6 have both slots under them, those of length 5, 4, 3, 2 exactly one, the edge of length 1 none.

Put a copy beside each of the two, away from h. All arcs move up in order, and y is still alone. h now has 4 leaves. Repeat: 6, 8, 10, …

**Lemma 1 (argued; it is the clone lemma read for this purpose).** *Take a line of T, v on 0, in which y comes off alone. Let D₁, …, D_r be clean sets of leaves, none containing y or a leaf of v or p. Let d_i(w) be the number of leaves of D_i on the node w. Then for all numbers m₁, …, m_r ≥ 0, R holds at p for the tree in which every node w has m₁d₁(w) + … + m_r d_r(w) more leaves.*

*Why.* Doubling D₁ gives a graceful line in which every clean set of the old line is clean again, D₁ and {y} included (clone lemma (b), (c)). So the doublings can be done one after another, in any number and order, also when the sets share leaves. Copies go in beside leaves on the side away from their node, never left of slot 0: that would need a leaf on the far side of v. So v stays on 0. ∎

Leaves on v and on p are free by [Lemma 1 of `src/count`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/WRITEUP.md) (**Proved**). So they are kept at their least numbers.

**The three kinds of steps all matter.** A clean leaf: +1. A clean pair on one node: +2. A clean pair on two nodes: +1 on both. Example, p with a node m below it and two big nodes B, C on m, v with two leaves. Three certified lines give all B, C of equal parity:

| line at (B, C) | clean sets used | gives |
|---|---|---|
| (1, 1) | one leaf of B with one of C | (k, k) |
| (1, 3) | the same | (k, k + 2) |
| (1, 5) | the same, and two leaves of C | (k, k + 4 + 2j) |

A set on two nodes at once is what makes this work: B and C grow together, and only their difference has to be hit by different lines.

## 2. R for all trees with a small skeleton

| inner nodes of T′ | skeletons (v, p marked) | settled for all leaf numbers | lines used |
|---|---|---|---|
| 2 | 1 | 1 | 1 |
| 3 | 3 | 3 | 6 |
| 4 | 9 | 9 | 66 |
| 5 | 26 | 26 | 699 + 52 |
| 6 | 75 | 43 | 5,817 |

**The hard one** was `(()()[()])`: v with two big nodes A, B and an arm p – C. Sets of 1 or 2 leaves do not cover the case A, B odd, C even. The last places missing lay on one ray, (a, a + 2, 2a − 12) for odd a ≥ 29. What helps is clean sets of 3 to 6 leaves on up to three nodes, and lines that catch only every third place of the ray: together they catch all. 32 lines do this case ([`cert/tri.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/cert/tri.txt), search [`tri.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/tri.py), separate check [`checktri.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/checktri.py)), 20 the other parities ([`checktri2.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/checktri2.py)).

* **What this says.** Let T have at most 5 inner nodes, v one of them of degree 3 or more, and y a leaf on another node p that has two more neighbours. Then T has a graceful line with v on 0 from which y comes off alone. Leaf numbers are free everywhere: the three nodes besides v and p may all be big. The one-hub statement of [`src/w3`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/WRITEUP.md) §6 allowed one more big node and at most 12 nodes in the rest; neither statement contains the other.
* **6 nodes, what is open.** 32 skeletons. When the search was stopped each of those looked at had one far place missing at a time, with only sets of 1 or 2 leaves tried. That is how `(()()[()])` looked before the larger sets came in, so more search may well close them; that is a guess. No counterexample was met.
* **Lines:** [`cert/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/src/ready/cert), one per row: tree with leaf numbers, then slot of each skeleton node with the slots of its leaves, last y.
* **Check:** [`check.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/check.py) shares no code with the search. It makes the list of skeletons afresh, checks every line and every clean set from the definition, and hands z3 the question "is there a choice of leaf numbers in no cone?". It also carries out random chains of doublings, arc by arc (500 each for 2, 3 and 4 nodes, 400 for 5, 200 for 6; 300 more in `checktri.py`), to 72 nodes: 0 wrong.
* **How the lines are found:** ask for the smallest leaf numbers not covered yet, search at random ([`gline.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/gline.cpp)), add the cones, repeat ([`skel.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/skel.py)). Four nodes take 16 seconds, five about three minutes.
* **Most rows have no line that serves every big node.** "y alone and every leafy node has a clean set of its own" holds for only 43 % of the rows at 12 nodes and 39 % at 13. It is not needed: cones of different lines fill each other's gaps.

**Conjecture (weak evidence: all 39 skeletons to 5 nodes, 43 of 75 with 6).** *Every skeleton is settled by finitely many lines.* This would not be a proof of R, since the skeletons are infinitely many. It says that a counterexample to R cannot hide in large leaf numbers.

## 3. One step back: the tournament

A step lifts out a set of nodes, closes the slots and moves nothing else. The smaller line must be graceful, legal and *ready at p*. Exact, all rows, number of rows **not** reached:

| nodes of T′ | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| rows | 19 | 64 | 205 | 636 | 1,937 | 5,829 | 17,399 | 51,644 | 152,683 |
| a leaf | 4 | 7 | 16 | 19 | 29 | 32 | 43 | 53 | 63 |
| a leaf that has a sibling leaf | 10 | 27 | 79 | 202 | 513 | 1,296 | 3,305 | 8,479 | |
| a leg of 2 | 16 | 49 | 135 | 365 | 955 | 2,316 | 5,573 | 13,388 | |
| a leg of 3 | 19 | 60 | 185 | 542 | 1,566 | 4,479 | 12,689 | 35,901 | |
| any branch of 2 or more nodes | 16 | 44 | 106 | 245 | 537 | 1,077 | 2,056 | 3,815 | |
| a leaf, or two leaves of one node | 3 | 5 | 11 | 7 | 11 | 3 | 5 | 3 | |
| **a leaf or any pair** | 3 | 2 | 7 | 3 | 4 | **1** | **1** | **1** | **1** |

* The last **1** is the row with no smaller legal tree: v with two leaves and one bare leg, p next to the leg's end. T is then a caterpillar. Its zigzag with v on 0 ends in the two leaves of p, and the one on the length-1 arc comes off alone (argued). So this row is always right.
* *Where a step is the only one of the table that works*, smallest tree. Leaf: `([(())]()())`, 6 nodes. Two leaves of one node: `((()())[()]())`, 7. Two leaves of two nodes: `(((()))(())[()])`, 8. Leg of 2: `(((())(()))[()]())`, 9. Three leaves: `([(()())(())]()())`, 9. Legs of 2 are never needed after 10 nodes, two leaves of one node are needed at every size tried.
* **The 15 rows that fail on 6 to 11 nodes** need a re-numbering (8 of them: no step in the table works), a leg of 2 (4), three leaves (2), or can use more than one of the longer steps (1). The largest are `([(()()()())(())]()())`, `((((())(())[()]))()())` and `([(((()())(())))]()())`, 11 nodes.
* **Legs of 2, blocks, gluing:** they are proved for all sizes elsewhere, but they are never what is missing here.

**A correction to how the 11-node tree was read.** [Referee B](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/r_B.md) §7 asked for a ready line from which another leaf comes off alone. That does not make the smaller line ready *at p*: by the survival rule (README §29) readiness can be lost. Asking for both is the same as asking for **a line of T from which y and z each come off alone** (argued: lifting out a clean leaf keeps the order of the other arcs). With that, single leaves fail for 28 legal rows at 11 nodes, not for 1.

**The 11-node tree `((()()())(())[(()())])`** is reached by a pair of leaves on two different nodes, and by three leaves; not by a leaf, a leg, a branch, or two leaves of one node.

**The ten exceptions of R\*** (p a tip; [`ten.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/ten.py)). There y never comes off. In all ten a leaf of the node with most leaves does, in 8 to 76 lines, so the last step is that leaf. That is the case of R with p an inner node.

**Larger trees.** 580 cases: 430 awkward ones on 18 to 100 nodes, 150 random ones on 30, 50 and 100. With the finder of `src/w3` and up to 25 lines for each, a leaf or a pair was seen for all but 12. For 9 of the 12 the finder showed no line at all (three equal big stars and the like), for 3 it showed lines without such a step. The 52 rows at 14 nodes without a leaf step were also made bigger, hub by hub, and searched exactly: 301 rows, a leaf or a pair in every one. No counterexample. *A sample, not all trees.*

## 4. Why a single leaf cannot be the step

**Lemma 2 (argued).** *T′ = `((A)[()]())`: v with one leaf, a node h with A leaves, and p with one leaf. For no A ≥ 2 does a ready line go to a ready line of a legal smaller tree by lifting out one leaf. By lifting out two leaves of h it does, for every A ≥ 3, for some line.*

*Why not one.* The leaf of v and the leaf of p may not go (legal). A leaf z of h would have to come off alone from the same line of T as y. T is v with two stars, on h and p, and a leaf on v. The two-stars lemma (README §29, **Proved**) says that leaves of the two stars never both come off alone.
*Why two.* A = 2: the line of §1. A = 3: v 0, its leaf 7, h 8 with 2, 3, 6, p 1 with 4 and y 5. In both, two leaves of h are clean. Doubling gives A = 2, 4, 6, … and A = 3, 5, 7, …; the last doubling is the step. ∎

So an induction for R has to put in pairs, or re-number, for ever.

## 5. Towers and distances

*Gap* between a line M of T′ and a line L of S = T′ − z, both ready at p: the number of arcs of M − z (z out, slots closed) that are not arcs of L.

**If someone else hands me L** (I choose z and M): how many arcs must change in the worst case?

| nodes of T′ | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|
| most common, when not 0 | 3 | 3 | 3 | 3 | 4 | 4 |
| largest over all rows | 5 | 5 | 7 | 8 | 9 | 9 |

It grows. So "take any line the hypothesis gives and repair it with a bounded step" has no support.

**Tower.** Start at the rows with no legal smaller tree. Step: a leaf or a pair goes in, at most k arcs change; then any number of changes of at most k arcs among the lines ready at p. Rows never reached:

| nodes of T′ | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|
| k = 0 | 39 | 120 | 343 | 977 | |
| k = 1 | 7 | 15 | 41 | 102 | |
| k = 2 | 0 | 1 | 2 | 3 | 2 |
| **k = 3** | **0** | **0** | **0** | **0** | **0** |
| k = 3, leaves only | 0 | 0 | 2 | 7 | |
| k = 4, leaves only | 0 | 0 | 0 | 4 | |

With k = 3 and pairs, 7,394,543 of the 7,423,360 ready lines at 13 nodes are reached. This is the size of step that the ring rule needs (README §34). The k = 1 row was run with k = 1 in the step only, no changes in between. Not tested on larger trees.

**One piece?** Join two lines ready at p when they differ in at most k arcs. For k = 3 only 37 of 1,937 rows at 11 nodes are in one piece, for k = 4 561, for k = 6 1,860. So the ready lines of one row do not hang together under small changes, and the tower works because many places feed it.

## 6. What this leaves for (A)

* **Shown** (computer-assisted): (A) for all trees with at most 5 inner nodes. A counterexample to R has at least 6 inner nodes.
* **A form an induction could take.** *If every skeleton with fewer nodes is settled by cones, so is this one.* Data to carry: not one line, but for each parity pattern of the big nodes one line with clean sets that point in enough directions. Going from s to s + 1 inner nodes means hanging a first leaf on a leaf. Cones say nothing about that step. It is the same gap as before (p without a leaf, [`src/w3`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/WRITEUP.md) §9), now without the hubs in the way.
* **Next.** (i) Look at how the cones of a skeleton with s + 1 nodes sit over those with s: is one of the lines always a small change of a line below? (ii) Prove leaf-or-pair for a class, for instance all rows with v, p and stars. (iii) Use larger clean sets and "every third place" lines for the open skeletons with 6 nodes.

## 7. Expected and found

[`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/ready/expected.md) was written before each run.

| expected | found |
|---|---|
| worst gap grows with the size | right |
| k = 3 tower without pairs first fails at 11 | right |
| leaf or pair will need a re-numbering again at 14 or 15 | wrong: not from 12 to 15 |
| ready lines in one piece for k = 3 | wrong: hardly ever |
| 80 % of the rows have a line serving every big node | wrong: 43 % at 12 |
| skeletons to 4 nodes settled, 5 not all | right with sets of 1 or 2 leaves (25 of 26); wrong with larger sets: all |

**Two program faults, both caught.** The first tower program counted empty lengths as equal and so allowed too many arcs; its numbers are not used. The first version of the line finder printed some wrong leaf slots; the checker refused them, and all lines were made again.

## 8. Commands

```sh
mkdir -p src/ready/out src/w3/out; for p in gap1 tower pieces step3 tour gline; do g++ -O3 -march=native -fopenmp -w -o src/ready/out/$p src/ready/$p.cpp; done
cd src/ready; out/gap1 13; for k in 0 1 2 3 4; do out/tower 12 $k 1; out/tower 12 $k 0; done; out/tower 13 3 1; for k in 1 2 3 4 5 6; do out/pieces 11 $k; done; out/tour 6 14; out/step3 14 15; cd ../..      # step3 at 15: about 12 minutes, shared
for s in 2 3 4 5 6; do python3 src/ready/check.py $s 500; done; python3 src/ready/checktri.py; python3 src/ready/checktri2.py      # the certificates; needs z3-solver. check.py leaves (()()[()]) open, the other two do it
for s in 2 3 4; do python3 src/ready/skel.py $s .5 12 6; done; TL=500 python3 src/ready/skel.py 5 .4 40 6; for s in 2 3 4 5; do python3 src/ready/certs.py $s; done; python3 src/ready/tri.py 1 60 450; python3 src/ready/tri2.py 2.5 300; python3 src/ready/tricert.py; python3 src/ready/checktri2.py write      # find them again (random: other lines)
g++ -O3 -march=native -w -pthread -o src/w3/out/w3beam src/w3/w3beam.cpp; g++ -O3 -march=native -fopenmp -o src/ready/out/find tools/meet/referee/work_r_A/find.cpp; g++ -O3 -march=native -w -o src/ready/out/jhub src/w3/jhub.cpp
src/ready/seeds.sh FILE .4 25                                                      # FILE: trees with y = [], from src/w3/adv.py and yall.py; larger trees
python3 src/ready/grow.py 1.5 2 < ROWS; python3 src/ready/ten.py; python3 src/figs/ready_cone.py
```
