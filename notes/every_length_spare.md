# One spare number, any node on 0, any length left out (1 Jan 2027 UTC)

## Answer first

**No counterexample. Observation: every tree to 18 nodes, every node v, every length b.** Statement: a tree with m
edges, 0 on v, different numbers from 1..m+1 on the other nodes, edge lengths all of 1..m+1 but b. Brief:
[`briefs/2027-01-01_every_length_spare.md`](briefs/2027-01-01_every_length_spare.md).

**Classes for all sizes** (arguments below; written by one worker, not refereed):

| Trees and node v | Lengths b | Rests on |
|---|---|---|
| rooted at v, no node has two children that have children (caterpillars with v at or next to an end of a longest path) | every b | own argument, one step |
| paths, any v | b = m+1 | Classical: a path has a graceful labelling with 0 on any node |
| paths, any v | b = 1 | Classical: an α-labelling with 0 on any node; the middle of the 5-node path by hand |
| paths, v with legs of p and q edges, p ≤ 2q+1 | b = q | Cattell 2007, as quoted |
| the same, p ≤ 2q−1 | b = q+1 | Cattell 2007, as quoted |
| any tree with an α-labelling with 0 on v | b = 1 | one line |

**Paths with every v and every b are not done by hand.** The other lengths for v inside a path are open here; all
found by program (every v and b to 45 nodes; samples to 201 nodes). Caterpillars with v inside are not done either.

**In print.** The statement, and its case b = m+1, were not found as a conjecture or for a class in what was read
(table below). The case b = m+1 is a nearly graceful labelling (Rosa's ρ̂, Frucht's name) with lengths exactly 1..m
and the node on 0 chosen in advance.

![A 6-node tree whose node v cannot be 0 in a graceful labelling, with lengths 1..5 and with lengths 2..6](../figures/every_length_spare.png)

**A nearby statement worth noticing.** "For every (T, v) some labelling leaves the same b out of the numbers and
out of the lengths" ([waiting pairs](waiting_pairs.md), Observation to 14 nodes) says that T rooted at v has a
*positive consistent labelling* with largest number at most its number of nodes (the span language of Slater). It
implies the conjecture: delete a leaf z, take v its neighbour, give z the number b. The repository of T. Choi
(28 Dec 2026, by its own statement AI-written) says the same, as a target. The statement of this page (every b,
numbers free) does not give that.

## 1. Literature (about half an hour)

| Source | What it says | Read |
|---|---|---|
| Gallian, survey DS6, 25th ed. (Dec 2022), §3.3, §3.4, paths paragraph | Rosa's ρ̂-labellings: numbers 0..q+1, lengths 1..q or with q+1 in place of q; Frucht's "nearly graceful"; range-relaxed labellings (Van Bussel: numbers to 2q − diameter) | passages |
| [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) (spiders), Lemma 2 | quotes the path results used above (Rosa 1977; Cattell 2007, Thm 3 and Cor. 1) | introduction, §1, start of §2 |
| Cattell, [Graceful labellings of paths](https://doi.org/10.1016/j.disc.2007.03.046), Discrete Math. 307 (2007) | end node of a q-node path can carry any i in an α-labelling, except q = 4k+1 and i = k or 3k | **not read** (as quoted) |
| Rosa, Labeling snakes, 1977 | α-labelling of a path with 0 on any node except the middle of 5 | **not read** (as quoted) |
| [Liu, arXiv:2612.24069](https://arxiv.org/abs/2612.24069) | every rooted tree has a positive consistent labelling of span at most 10^106·m | abstract and passages of the introduction |
| [T. Choi, repository](https://github.com/supertaejun544-cell/GracefulTreeConjecture-positive-consistent-labelings) | span 2^17·n; span n would give the conjecture | README only; proof not checked |
| Slater 2012, Problem 2c | how small can the span be | **not read** (host blocked; as quoted by Choi) |
| Van Bussel 2002 | range-relaxed, numbers to 2m − diameter | not re-read today; from `LITERATURE.md` |

Searches for a prescribed node 0 with one spare number, for "nearly graceful" trees, and through perfect systems
of differences gave nothing closer. "1-hypergraceful" turned up nothing. A short search, not a survey.

## 2. Trying to kill it

Guesses: [`expected.md`](../src/spare/expected.md), written before the runs. None was contradicted.

**A second program** ([`spare.cpp`](../src/spare/spare.cpp), shares no code with `src/pairs`): all rooted trees,
every b. Nodes 2..14 agree with the first program; new: 15, 16, 17, 18 (1,721,159 rooted trees and 30,980,862
cases at 18). No failure, nothing left unfinished.

| Family ([`kill.py`](../src/spare/kill.py)) | Cases | Found | Unsettled |
|---|---|---|---|
| the trees where 0 cannot go on v in a graceful labelling (two stars on a middle node w, a path hung at w, v its end; a+b ≤ 40), also with one leaf more or less | 71,733 | all | 0 |
| paths, 3 to 45 nodes, every v, every b | 15,959 | all | 0 |
| paths, 50 to 201 nodes, v near an end, at a quarter, a third, near the middle; every b to 101 nodes, 15 values of b above | 3,933 | all | 0 |
| stars of stars, to 71 nodes, v at the centre, a star centre, a leaf | 7,146 | all | 0 |
| random trees of 20 to 60 nodes, random v | 11,310 | all | 0 |
| random caterpillars to 90 nodes, random v | 5,005 | 4,525 | **480** |

The 480 are on 14 caterpillars of 69 to 90 nodes where the searches ran out of time; none is shown impossible.
Cases one search gave up on went to more restarts or to the SAT solver of `src/pairs` (so the family rows are not
all independent of the first program). A local search ([`local.cpp`](../src/spare/local.cpp)) was no use there.

## 3. Arguments

Throughout m is the number of edges and N = m+1. Numbers used: 0..N, one of them spare.

### 3.1 No node with two children that have children: every b

Root at v. Put 0 on v; the free numbers are the interval 1..N. Go down from v. At the current node x, whose number
is just below or just above the free interval, give its children the numbers at the **other end** of the interval,
one after another, the child that has children last; then move to that child. Its number is next to the free
interval again. If the free interval has s numbers, the next edge has length exactly s.

So the lengths come out as N, N−1, N−2, …. When length b is due (the free interval has b numbers), first throw away
the number at the far end of the interval from x. The next length is then b−1, and the walk goes on: the lengths
are N, …, b+1, b−1, …, down to where the m edges end, which is all of 1..N but b. For b = 1 nothing has to be
thrown away; for b = N it is done before the first edge, and the labelling is graceful. ∎

### 3.2 b = 1 from an α-labelling

Take an α-labelling (low numbers 0..k, high numbers k+1..m, every edge joins the two) with 0 on v. Add 1 to every
high number. Numbers stay in 0..m+1 and every length grows by 1: 2..m+1. ∎

For paths (Rosa; Cattell) this is every v but the middle of the 5-node path. There, reading along the path,
3, 5, **0**, 4, 1 has lengths 2, 5, 4, 3. ∎ For b = m+1 a graceful labelling with 0 on v is already one.

### 3.3 Paths: b = q and b = q+1

v has a leg of p edges and a leg of q ≥ 1 edges; N = p+q+1; l = ⌊p/2⌋.

1. On the leg of p edges zigzag from v: 0, N, 1, N−1, 2, …. It takes the lengths N, N−1, …, q+2 and leaves the
   interval I = l+1 .. l+q+1 free.
2. On the other leg, go from v straight to a number y in I: y = q+1 (for b = q) or y = q (for b = q+1). That edge
   has length y.
3. The remaining q−1 edges form a path of q nodes starting at y. Give it a graceful labelling on q consecutive
   numbers of I, lengths 1..q−1.

Lengths: q+2..N, then y, then 1..q−1. So b = q or b = q+1 is left out.

Step 3 needs an end label i = y − (first number of the window) in an α-labelling of a q-node path. y lies in I when
l ≤ q (b = q) or l ≤ q−1 (b = q+1); those are the conditions in the table. There are two windows, starting at l+1
or l+2, so two consecutive values of i, or one value which is 0 or q−1. Cattell's exception (q = 4k+1, i = k or 3k)
does not contain two consecutive numbers for k ≥ 1, nor 0, nor q−1 = 4k. So a window works. ∎

[`construct.py`](../src/spare/construct.py) checks 3.1 (56,392 labellings of 3,000 trees) and 3.3 (all 1,207 cases
with p ≤ 40, q ≤ 24; step 3 found by search, not by Cattell's recipe).

### 3.4 What was not found

For v inside a path and other b: the number N has to be next to v (the edge of length N joins 0 and N when b < N),
and after a zigzag on one leg the other leg starts outside the free interval. Step 2 above works only because the
first edge there has one of the two lengths next to the block already used, which leaves a plain graceful path.
Any other b leaves a path with two lengths missing and a prescribed start, and no result for that was found.

## 4. For the next unit

* The smallest open class with an argument in sight is paths with v inside and b away from the two leg lengths.
* The spare number made 3.1 a one-line change of the zigzag. It did not make v inside a caterpillar easier: b = m+1
  there is close to the open question which nodes of a caterpillar can carry 0, and no argument was found.
* Gluing two trees at v is not solved by this either (see [waiting pairs](waiting_pairs.md)).

## Words

| Handle | Meaning | Small example |
|---|---|---|
| spare number | the one number of 0..m+1 on no node | in the picture: 3 |
| b | the one length of 1..m+1 on no edge | picture, top row: 6 |
| leg | a bare path hanging at a node | a path with v in the middle is two legs at v |
| positive consistent labelling | 0 on v, other nodes different positive numbers; the edge lengths are the same set of numbers | one edge: 0 and 1 |

## Rebuild

`sh src/spare/run.sh` (builds in `/tmp/spare_build`; the family rows with unfinished cases need repeated SAT runs).
Picture: `python3 src/figs/every_length_spare.py`.
