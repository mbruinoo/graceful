# Re-hanging a branch: the way out is short, the way back is not free

**What was found.**

1. **Most rigid requests are one or two moves from a line that is not rigid.** The move is a
   [re-hang](../../GLOSSARY.md#re-hang): lift one arc, put it down elsewhere at the same length, get a line of another
   tree of the same size. At 14 nodes with two pinned nodes, 77.1% of the rigid requests are one move away, 20.1% two,
   2.2% three. Of those one move away, 97% (13 nodes) escape because a leaf appears on a corner place.
2. **The induction fails on the way back.** To use the simpler tree T2 for T, the moved edge must return. That needs a line of
   T2 in which two chosen pairs of nodes are equally far apart, the
   [way-back condition](../../GLOSSARY.md#way-back-condition). A line of T2 does not give this for free: when the request on T2
   has 10 or more lines, on average only 13 to 16% of them lead back (13 nodes, best choice of T2), and in no case all of
   them. If the conditions are carried along instead, the most that are open at once grows with size: about
   2, 3, 5, 7, 10 and 12 at 12, 16, 20, 24, 28 and 30 nodes. So no fixed number of them was seen to be enough.
3. **A builder that works this way stops at about 20 nodes.** It built 60, 50, 40, 20, 20 and 10% of sampled true requests at 10, 12,
   14, 16, 18 and 20 nodes and none at 24, 30, 40 and 60. Without re-hangs it is worse: 35, 8, 0, 3, 0, 0%.
4. **Kotzig's conjecture fails if every labelling must keep a gap under all its arcs.** With 4 nodes on each side of the
   gap (8 nodes) there are 52 such labellings, in three separate groups of 48, 2 and 2. This says nothing against his conjecture itself,
   which is about all graceful labellings. The two small groups also give the smallest
   [stuck request](../../GLOSSARY.md#stuck-request), drawn below.
5. **Without the gap condition the way out is wide open; the way back is easier but still not free.** Take all graceful labellings, with a chosen node v on label
   0 (§8). Every (tree, v) that has a labelling is at most 3 moves from a caterpillar or a spider centred at v (all trees,
   7 to 12 nodes), and five of the 14 orders never fail, with or without the 3-edge limit. A labelling of the simpler tree leads back about half the time
   (48% at 12 nodes) instead of one time in seven. A greedy walk from a caterpillar to a given tree still dies out: 3% at 20 nodes.

**Status.** For labellings with a gap: "Rigid requests are reached by re-hanging downhill in some simple order" **Fails** for all 14 orders tried,
each at 8 nodes. The combined induction is not established: §5 names the missing step. Shares are **Observations** with
the bounds given. The three small facts of §1 are argued by one writer, not refereed. The slots Conjecture (README §41)
stays a **Conjecture**.

![the smallest stuck request](../../figures/gloss_stuck_request.png)

From the author's original idea ([`INTUITION.md`](../../INTUITION.md)) this uses the line, the brackets and above all piece 3,
sliding: the re-hang is a bracket jumping along its rail. The move on labelled trees is Kotzig's (1984; README §3).

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| line, side, place, sum, request, end pin, stalled, rigid | as in [`src/pair`](../pair/WRITEUP.md#words). A line is a labelling with a gap that has every arc above it. An arc between places i and j has sum i + j | [rigid line](../../figures/gloss_rigid_line.png) |
| rigid (here) | no leaf other than r on a corner place, and no clean split at r. The wider reading, "no clean split anywhere", is reported in the tables as A | — |
| re-hang, move | one arc lifted and put down at the same length, so that the picture is a tree before and after; all nodes keep their places | [picture](../../figures/gloss_re_hang.png) |
| escape | a move from a rigid line to one that is not rigid | same picture |
| T, T2 | the tree we want; the tree after the re-hang | — |
| way-back condition | the edge x–y of T was hung as x′–y′ in T2; a line of T2 gives one of T exactly when x, y are as far apart as x′, y′ | [picture](../../figures/gloss_way_back.png) |
| open condition | a way-back condition with a node whose place is not yet known: not peeled, not r, not pinned | — |
| family (§8) | trees where the way in ends: caterpillars with v anywhere, spiders with v at the centre | a path, a star |
| stuck request | all its lines are rigid and moves never lead out | [picture](../../figures/gloss_stuck_request.png) |

## 1. What one move can and cannot do (argued, all sizes, one writer, not refereed)

* **Both ends move.** Places i and j of a moved arc must keep the same sum, so if one end changes, so does the other. A
  leaf has only one arc, and that arc cannot move: the leaf would be left alone. So a single leaf is never re-hung by one
  move. What moves is a branch with at least two nodes, and it is then held by a different one of its nodes. ∎
* **The longest arc and the arc of length 1 never move.** Sum 0 is only possible as 0 + 0, and sum n − 2 only as last place + last place. Kotzig's
  Theorem 7 (the edge of length 1 can always be exchanged) therefore takes the line out of the gap picture, with one exception: if
  the gap itself moves by one place, the node it passes had only the arc of length 1, so it was a corner leaf. A rigid
  line has none (except possibly r). ∎
* **The side sizes never change** while the gap stays. So lines with different side sizes are never connected. ∎

## 2. Step 1: how far to a line that is not rigid

[`dist.cpp`](dist.cpp) lists every line (all trees with at most 3 edges per node), every root r with at most 2 edges and every choice
of at most one pin per end. Moves keep r and the pins in place and stay within the same degree limits.
Exhaustive at 7 to 14 nodes; at 15 and 16 all lines were used but only every 4th and every 16th request was
counted ([table](tables/dist.txt)). Rigid requests with two pins:

| nodes | rigid requests | 1 move | 2 | 3 | 4 or more | not within 10 |
|---|---|---|---|---|---|---|
| 12 | 32,025 | 76.9% | 19.4% | 2.0% | 0.5% | 1.3% |
| 13 | 113,493 | 75.9% | 20.5% | 2.6% | 0.3% | 0.6% |
| 14 | 390,114 | 77.1% | 20.1% | 2.2% | 0.3% | 0.2% |
| 16 (sample) | 250,432 | 80.9% | 17.2% | 1.6% | 0.2% | 0.1% |

I expected more than 90% at one move. That holds only without pins (90.6% at 14 nodes) or with looser rules: if a
node may carry more than 3 edges on the way and r is left free, one move is enough for 89.8% of the two-pin requests at 13 nodes, two
for 10.0%, and none is stuck at 9 to 13 nodes ([table](tables/never.txt)). So the 3-edge limit costs something, but the 8-node request
above is stuck even without it.

*Which arc?* Among requests one move away with two pins, the second-longest or the second-shortest arc is enough for 53% (12 and 13 nodes), the third from
an end is first needed for 20 to 21%, and the rest need one deeper ([table](tables/back.txt)). *Which nodes?*
With two pins, 40 to 42% have an escape that leaves both pinned nodes alone; with one pin, 76 to 79%. In 94% some
escape leaves r alone ([table](tables/touch.txt)).

## 3. Step 2: orders

[`order.cpp`](order.cpp) asks, for every rigid request: is there a direct escape, or else a move that makes F smaller?
Requests with no such move at 12 nodes, out of 48,907 ([all 14 orders, 7 to 12 nodes](tables/orders.txt)):

| F goes down when | moves within 3 edges per node | any number of edges, r free |
|---|---|---|
| there are more leaves | 13.9% | 5.3% |
| there are fewer leaves | 4.1% | 1.0% |
| the longest path is longer | 3.5% | 0.7% |
| the tree is closer to a caterpillar | 8.6% | 2.2% |
| the sum of all distances is larger (more like a path) | 2.8% | 0.35% |
| the corner nodes are nearer to leaves | 12.5% | 6.0% |
| the arc moves towards one outer end | 3.3% | 0.6% |

Every one **Fails** at 8 nodes, the first size with a stuck request. Orders towards a path do best, orders towards a
star or caterpillar worse. The order turned out not to be the main problem: after one move and one peel the tree has
fewer nodes, so for three quarters of the requests no order is needed. The way back is the problem.

## 4. The way back

Take a rigid request on T and an escape to T2. [`back.cpp`](back.cpp) counts, among *all* lines of the T2 request, those from
which a move leads back to the request on T, and keeps the best T2 ([table](tables/back.txt)):

| pins | mean best share at 9, 10, 11, 12, 13 nodes | same, T2 with 10 or more lines, 13 nodes |
|---|---|---|
| 0 | 0.84, 0.77, 0.65, 0.52, 0.43 | 0.16 (524 requests) |
| 1 | 0.90, 0.88, 0.80, 0.73, 0.65 | 0.13 (7,298) |
| 2 | 0.96, 0.95, 0.89, 0.87, 0.82 | 0.14 (1,929) |

The high values come from T2 requests with only a few lines, and they fall with size. Among T2 requests with 10 or more
lines, "every line leads back" happened 12 times at 12 nodes and never at 13. So "T2 has a line, hence T has one" is not
something the re-hang supplies.

![a line that leads back and one that does not](../../figures/gloss_way_back.png)

**Carrying the condition along.** The condition is one equation between the places of four nodes. It can be passed to
the smaller tree and is settled when all four places are known. If a bounded number of open conditions were enough, "r on t, one pin
per end, at most k open conditions" would be a class closed under the moves. [`width.cpp`](width.cpp)
takes random true requests, finds up to 10 lines for each, takes each apart 100 times at random and keeps the least value found for the
most conditions open at once (25 requests per size, the same effort at every size; [table](tables/debts.txt)):

| nodes | 12 | 16 | 20 | 24 | 28 | 30 |
|---|---|---|---|---|---|---|
| open conditions, mean of the least found | 2.0 | 3.4 | 4.6 | 6.6 | 10.2 | 12.1 |

These are upper bounds from a random search, so growth here does not show that every method must grow. At 20 nodes, 1,000 tries instead of 30
moved the mean only from 4.3 to 4.1.

## 5. Step 3: the induction as far as it goes

> *Combined induction (not established).* Let Q be a true request on T: r on place t, at most one pin per end. If some line has a corner leaf other than r
> or a clean split at r, use the smaller tree or trees. Otherwise take a branch off a corner node x (the edge x–y) and hang it elsewhere (the
> edge x′–y′) so that x becomes a leaf on its corner; peel x; use the smaller tree.

The shrinking half is the end-pin bookkeeping of [`src/pair`](../pair/WRITEUP.md#3-step-2-does-the-chain-close). **The missing step**, exactly:

> For every large enough true request whose lines are all rigid there are x′, y′ such that the smaller request has a line **in which
> x–y and x′–y′ would be equally long**: p(x) + p(y) = p(x′) + p(y′).

"The smaller request has a line" is what the induction gives. The equation is not part of it, and adding it to the
hypothesis adds one more equation at each rigid step, with no bound seen (§4). Also 23% of rigid two-pin requests at 14 nodes need
more than one move, which gives more than one equation.

**The builder.** [`build.cpp`](build.cpp) runs exactly this, without being shown a finished line: peel, or re-hang and peel, build the smaller tree, test the
equation, try again if it fails. It does not use clean splits. Requests are random with u at the outer end, and true (the exact solver found a line first).
Every line it builds is checked from the definition. About 1 second per request, 2 seconds at 60 nodes ([table](tables/build.txt)):

| nodes | 10 | 12 | 14 | 16 | 18 | 20 | 24 | 30 | 40 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|
| requests | 40 | 40 | 30 | 30 | 20 | 20 | 15 | 20 | 8 | 8 |
| built, peeling only | 14 | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| built, with re-hangs | 24 | 20 | 12 | 6 | 4 | 2 | 0 | 0 | 0 | 0 |

The equation held in about one try in ten. The number of rigid steps grows with size (in the runs of §4 about 6 at 20 nodes, 20 at 30),
so the chance that all of them fit drops off quickly. Unbuilt means "not within the time", not "impossible".

## 6. By-product: Kotzig's Conjecture 1 for labellings with a gap

[`conn.cpp`](conn.cpp), exhaustive ([table](tables/connected.txt)). Here the side sizes are fixed, since moves keep them.

* **Any number of edges per node** (6 to 14 nodes). **Fails** first at 8 nodes, sides 4 + 4: groups of 48, 2 and 2. Also not connected: 4 + 7, 6 + 6, 5 + 8, 4 + 10,
  5 + 9, 6 + 8, 7 + 7. The largest group always holds at least 92.3% of the lines, and at 12 to 14 nodes at least 99.8%.
* **At most 3 edges per node** (6 to 16 nodes). **Fails** at 8 nodes too (4 + 4: 42, 2, 2). For balanced sides the largest group is nearly
  everything (8 + 8: 1,212,928 of 1,213,072). For the most uneven sides it falls apart completely: at 3 + 7, 4 + 9 and 5 + 11 no line
  has any move (14, 102 and 2,546 lines).
* **Diameter of the largest group**, at most 3 edges per node: 7 at 8 nodes (4 + 4), 12 at 10 (5 + 5), 15 at 12 (6 + 6), exact; at
  least 18 and 22 at 14 and 16. Uneven sides are longer (34 at 5 + 10).

Observation D (README §3), over all graceful labellings, is not touched: there the groups are joined through labellings without a gap.

## 7. The smallest stuck request

8 nodes, tree `((((()(()))())))` with r at the root end on place 2, and u, the node above the deepest leaf, at the outer end (picture at the top). It has one line up to flipping.
One arc can move, to one place, and from there only back. Both lines are rigid, however many edges a node may carry. No request at 7 nodes is stuck. Without pins the
first stuck requests are at 10 nodes, and only under the 3-edge limit.

## 8. The same census without the gap

The conjecture itself needs only graceful labellings, so [`free.cpp`](free.cpp) repeats the census for **all** of them, with one demand:
node v on label 0. Labels stay on their nodes when an arc moves, so v stays on 0 by itself. The graph with v pinned is therefore
exactly Kotzig's graph, and pinning costs nothing. "Family" means a caterpillar with v anywhere, or a spider (stars and paths included) with v
at the centre. Exhaustive at 7 to 12 nodes ([table](tables/free.txt)).

| | with a gap (§2 to §6) | all graceful labellings, v on 0 |
|---|---|---|
| what is asked | r on place t, up to one pin per end | v on label 0 only |
| one arc moves | both its ends change; longest and shortest arc frozen | one end may stay, so a leaf can be re-hung; only the longest arc is frozen |
| connected, all trees | **Fails** at 8 nodes | **Observation**: yes at 7 to 12 nodes (known to 14, README §3) |
| connected, at most 3 edges per node | **Fails** at 8 nodes | **Fails** at 9 nodes (2,156 + 1 + 1), 11 and 12; connected at 7, 8, 10 |
| diameter, all trees, at 7, 8, 9, 10 nodes | 5, 7, 12, 12 (largest group of any side sizes) | 9, 12, 14, 17; at least 17 and 20 at 11 and 12 |
| target of the escape | a line that is not rigid | a tree in the family |
| one move is enough, 12 nodes | 76.9% of rigid two-pin requests | 90.8% of the 2,417 pairs (tree, v) outside the family |
| more | two 19.4%, some never | two 8.7%, three 0.5% (12 pairs), never none |
| orders without a failure | none of 14 | 7 of 14 for all trees; 5 of 14 with at most 3 edges per node |
| way back, simpler tree with 10 or more labellings | 13 to 16% (13 nodes) | 48% (all trees), 41% (at most 3 edges), 12 nodes |

The two columns ask different questions (rigid requests against pairs outside a family), so compare them for size, not digit by digit.

**Orders.** Read: for every pair (tree, v) outside the family, *some* labelling with v on 0 has a move after which F is smaller. Without a gap
there are no corner nodes, so the corner orders use the nodes on the two end labels. **Observation**, 7 to 12 nodes, all
trees and also at most 3 edges per node, no failure:
*fewer leaves; a longer longest path; closer to a caterpillar (with or without the tie-break); a larger sum of all distances.* For all trees
also *a smaller sum of all distances* and *the arc moves towards label 0*, but both of these fail with at most 3 edges per node (first at 9 nodes).

This is weaker than it sounds. Opposite orders survive together, because a tree has many labellings and only one needs to have the move. The
strong form, "*every* labelling outside the family has a downhill move", **Fails** for all 14 by 9 nodes. The best order, larger sum
of distances, has 1,859 labellings without one out of 647,170 (0.3%) at 12 nodes.

**Way back.** Best T2 nearer to the family: 48% of its labellings lead back on average, at 9, 10, 11 and 12 nodes 0.45, 0.50, 0.50, 0.48 (T2 with 10 or
more labellings, all trees); all of them lead back for only 6 of 2,417 pairs. With at most 3 edges per node: 0.46, 0.46, 0.45, 0.41. So there is no clear fall with size for all trees, unlike the gap census,
but the missing step is the same: a labelling of T2 in which two chosen pairs of nodes are equally far apart.

**The reverse walk.** [`walk.cpp`](walk.cpp) starts at a labelling with v on 0 and walks greedily to a random target (tree, v), 200 targets
per size, each labelled tree equally likely. The guide is the number of branches, seen from v and weighted by size, that do not match the target. "Look 2" tries all
pairs of moves when no single move helps ([table](tables/walk.txt)):

| nodes | 8 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|
| look 1, any of 10 random caterpillar starts | 73% | 18.5% | 6% | 5.5% | 0.5% | 0.5% |
| look 2, any of 5 caterpillar starts | 70.5% | 33% | 17.5% | 11% | 6% | 3% |
| look 2, one caterpillar start | 34% | 10% | 5% | 2% | 1% | 0.5% |
| look 2, from the star centred at v | 9% | 1.5% | 0% | 0% | 0% | 0% |

With at most 3 edges per node the numbers are similar (3% at 20 nodes for look 2, five starts). Allowing sideways moves did not help at 18 and 20 nodes. So the graph is
connected and short, but this guide does not find the way. Only one guide was tried; a target with no labelling at all
(the known exceptions, README §38) counts as a miss.

## 9. Checks

* Line counts: [`brute_check.py`](brute_check.py) (every choice of arcs, no pruning) agrees with `grid.h` at 8, 9 and 10 nodes.
* [`stuck.py`](stuck.py), separate code in Python, gives the same numbers of rigid and stuck requests as the C++ at 7, 8, 9 and 10 nodes
  (104 / 0, 373 / 60, 1,315 / 61, 4,341 / 191).
* `free.cpp`: the numbers of labellings at 7 to 12 nodes equal README §4, and the pairs (tree, v) without a labelling number 3, 3, 4, 5, 9 at 8 to 12 nodes, as in the A373721 count (ledger row 194).
* Requests are compared through 64-bit keys; two different requests with one key are possible in principle and were not looked for.

## 10. Not checked

* Whether a false T often has a true T2. That would measure directly how much a re-hang says about truth.
* §8: whether the five surviving orders hold beyond 12 nodes, or can be argued; other guides for the walk; whether every member of the family has a rule (none is needed here, since only actual labellings are counted).
* With a gap: two arcs moved at once, and moves through labellings without a gap (where the 8-node groups do connect).
* The least number of open conditions exactly, or over all lines of a request. A lower bound for all methods is not known.
* The builder with clean splits, or with more time per request.
* Requests with no line at 15 and 16 nodes beyond the samples; diameters marked "at least".
* Literature beyond Kotzig 1984 as recorded in README §3: whether the gap version of his conjecture was treated before was not searched. No novelty is claimed.
  No Lean.

## Commands

```sh
cd src/rehang; mkdir -p out; for p in count dist back never conn order width build touch; do g++ -O3 -march=native -std=c++17 -o out/$p $p.cpp; done
python3 brute_check.py 9 99; out/count 9 99               # line counts two ways
for n in 7 8 9 10 11 12 13 14; do out/dist $n 3; done; out/dist 15 3 4; out/dist 16 3 16     # section 2 (16 nodes: 70 s)
out/never 13 3 0; out/never 13 99 1; out/touch 13 3 2     # looser rules; pinned nodes
out/order 12 3 0; out/order 12 99 1                       # section 3
out/back 13 3 2                                           # section 4, last number = pins
for n in 12 16 20 24 28 30; do out/width $n 25 10 100 2; done
out/build 12 40 0.6 1 1                                   # nodes, requests, seconds each, seed, 1 = with re-hangs (timed: counts vary a little)
out/conn 14 99; out/conn 16 3                             # section 6
g++ -O3 -march=native -std=c++17 -fopenmp -o out/free free.cpp; g++ -O3 -march=native -std=c++17 -fopenmp -o out/walk walk.cpp
out/free 12 99; out/free 12 3; out/walk 16 200 99 1       # section 8
python3 stuck.py 8                                        # section 7
cd ../.. && python3 src/figs/rehang_figs.py               # figures (needs matplotlib)
```
