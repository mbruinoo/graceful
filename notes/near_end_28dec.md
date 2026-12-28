# A node near an end of the line: measurement and tournament (28 Dec 2026)

**Result: no candidate survives with a working step.** "Every node can be put within 3 of an end of the line" holds on
everything measured, but cutting one edge and using the joining rule cannot prove it: there is an infinite family of
(tree, node) pairs that no such cut reaches. The smallest is the middle node of a spider with 4 legs of 2 nodes.

![the pair the join cannot reach](../figures/near_end_wide.png)

**Why (all sizes; argued here, one unit, unrefereed).** Take v in the middle of a spider with k ≥ 4 legs of 2 nodes.
Cut any edge. The side that holds v still has at least k − 1 ≥ 3 whole legs, so it has diameter 4 and is not a
caterpillar. Such a tree has no α-labelling (**Classical**: Rosa 1967, printed proof Huang, Kotzig and Rosa 1982, Theorem
4.1; README §41). The joining rule needs exactly that side to be α-labelled. So the step fails for every c, for every
candidate whose step is this join. The statement itself is not in doubt for these trees (v takes 0).

**What this does not rule out.** Joining the other way, with v on the inner side and a tiny α piece outside: v's number
is then (size of the outer piece's low side) + (v's number in B). That asks one labelling of B to hold v and y both near
ends, and v drifts inward at every use. Not measured here (the brief's definition puts v on the α side).

## The decisive count

Share of pairs (tree, v) that **no** edge reaches. "some": the smaller tree B offers some number for y within c of an
end, and A must fit it. "every": A must fit every number 0 to c, which is what an induction from "within c" hands over.
**Observation**, all trees to 15 nodes.

| nodes | pairs | some, c=0 | some, c=1 | some, c=3 | every, c=1 | every, c=3 |
|---|---|---|---|---|---|---|
| 9 | 286 | 9.09% | 1.75% | 0.35% | 5.94% | 1.40% |
| 11 | 1,842 | 6.79% | 1.85% | 0.60% | 6.73% | 3.09% |
| 12 | 4,766 | 5.60% | 1.64% | 0.63% | 6.27% | 3.25% |
| 13 | 12,486 | 4.14% | 1.30% | 0.48% | 4.93% | 2.78% |
| 14 | 32,973 | 3.08% | 0.99% | 0.41% | 3.88% | 2.27% |
| 15 | 87,811 | 2.13% | 0.73% | 0.30% | 2.77% | 1.73% |

* The share falls, but the number of unreached pairs rises ("some", c=3: 1, 8, 11, 30, 60, 135, 260 at 9 to 15
  nodes), and an induction needs none.
* Two ways to be unreached ("some", c=3, at 15 nodes, 260 pairs). (i) **76: no cut leaves an α piece holding v within
  3.** All 76 have a node with 4 or more neighbours that are not leaves (the same at 13 and 14). (ii) **184: there is an
  α piece, but its depth at x and the numbers y can take near an end of B do not meet.**
* The helm's expectation (v with 3 or more large branches) is only part of it: at 14 nodes, "every", c=3, 612 of 750
  unreached pairs have a single branch of 3 or more nodes at v.

## How far from an end (item 1)

* Outside Van Bussel's class D′ every node takes 0: **Observation**, to 25 nodes, already measured by
  [`src/exhaust`](../src/exhaust/WRITEUP.md). So 3, 4 or 5 stars round v give end 0 there; not run beyond.
* All pairs to 15 nodes: end is 0 or 1, except one pair at 15 with end 2 (two stars, 9 and 3 leaves; as README §44).
* D′ with a path of 1 or more edges at the centre, v anywhere on the path, to 18 nodes: end at most 1. It does not grow.
* The share of pairs where v takes **every** number: 93.5% at 10 nodes, 98.1% at 15.

## Tournament (item 3)

Trees to 13 nodes, every v, complete search. "Within 3" means v's number is within 3 of an end of the line.

| candidate | outcome | smallest counterexample |
|---|---|---|
| (a) v within 3 | holds (to 15; end ≤ 1 outside one pair). **Step fails** | step: spider with 4 legs of 2, v in the middle (9 nodes) |
| (b) (a), longest edge at v or a neighbour | holds to 13; automatic when v is on 0. **Step fails** (same) | step: same |
| (c) (a), a farthest leaf within 3 of the other end | **Fails** | 8 nodes, `((())()()()()())` |
| (d) (a), a gap with all arcs above it but at most 1 | holds for all trees to 13; **Fails** at 15 | spider with 7 legs of 2 |
| (e) α trees: v within 3 of an end or of the gap | **Fails** | 11 nodes, v joined to the centres of two stars of 4 leaves, `((()()()())(()()()()))` |
| (f) (a), v's largest branch on at most two blocks of consecutive numbers | **Fails** | 12 nodes, `((()()()()())(()()()()))` |
| (g) own: v on 0 and x next to the gap | this is the column "some, c=0". **Step fails** (2.13% unreached at 15) | 6 nodes |

(d) with a larger fixed number: on spiders with k legs of 2 the least number of arcs not above the gap is 1 for k = 3 to
6 and 2 for k = 7 to 9. It is probably not bounded; 10 legs and more were not finished.

Random trees of 50 to 100 nodes, only (a)/(b): a labelling with v on 0 was found for 80 of 100; the other 20 are search
limit, not counterexamples (a simple growth search). No candidate has a working step, so none was pushed further.

## What the next step would have to do

Handle a **wide node** (many neighbours that are not leaves) by something other than one cut into an α piece and a
graceful piece: every pair of kind (i) has one. Kind (ii) is a supply question (which depths a piece offers) and would
remain.

## Words

| word | meaning | small example |
|---|---|---|
| line | a graceful labelling drawn with the nodes on the numbers 0 to n − 1 | path of 3 nodes: 0, 2, 1 |
| within c | v's number is at distance at most c from 0 or from n − 1 | on 12 nodes, numbers 1 and 10 are within 1 |
| end(T, v) | the least such distance over all graceful labellings | 0 for the end of a path |
| reached / reducible | some edge can be cut so that the joining rule gives the statement for (T, v) from the smaller tree | a leaf v whose neighbour takes 0 in the rest |
| A, B, x, y | the two sides of the cut edge xy; A holds v and x and must be α-labelled | picture above: A blue |
| depth of x | how many nodes of x's side lie between x and the gap | x next to the gap has depth 0 |
| D′ | centres of two stars joined through a node, with a path (perhaps empty) hung on that node | stars of 2 and 1 leaves |
| tree names | brackets, v outermost | `((())())`: v with a leg of 2 and a leaf |

## Run

`cd src/enddist && sh near_end.sh`. Expected results written first: [`near_end_expected.md`](../src/enddist/near_end_expected.md).
The expectation that the share does not fall in the "every" column was wrong. Table of numbers each node takes (graceful
to 15 nodes, α places to 14; 141,083 rows): scratch store, bulk file `enddist/places_15.jsonl.gz`, built by
`./near_end 15 dump`.
