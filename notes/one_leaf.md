# One leaf is enough (1 January 2027 UTC)

Brief: [one leaf](briefs/2027-01-01_one_leaf.md). The statement: **S**. For every tree T and node v, T, or T with one
new leaf at v, is graceful with v on 0.

## Answer first

**No counterexample. S says exactly: every node next to a leaf can be 0.** So it sits between two statements we
already know: Van Bussel's Conjecture 6 (Discrete Math. 277, 2004, 193–218) implies it, and it implies
the Graceful Tree Conjecture. It had also been checked further than the brief knew.

* **S is the same statement as S\*:** if v has a leaf neighbour, the tree is graceful with v on 0. Argument in §1,
  three lines.
* **Van Bussel's conjecture implies S.** It says the only nodes that cannot be 0 are in his class D′ (two stars on a
  middle node, a path hung there, v at its far end). No such v has a leaf neighbour. This is why "no exceptional
  trees are known" for S.
* **Observation: S holds for every tree on at most 24 nodes**, from earlier searches for every node on 0
  ([recount](../tools/meet/referee/oeis_recount.md), all nodes to 24; [`src/exhaust`](../src/exhaust/WRITEUP.md), to
  25 and 26). At 24 it rests on `src/exhaust` alone for the added leaf. Today's direct program agrees on all rooted
  trees to 20 nodes (§2).
* **For all sizes:** S holds for every tree of diameter at most 4 and every node, **except one family not settled
  here**: D′ with a path of 2 edges (adding the leaf takes it to diameter 5). The rest is **Classical**, Van Bussel 2004
  (§3). Nothing new for all sizes was found for larger caterpillars, lobsters, spiders or α trees.
* **A smallest counterexample** has no leaf next to v. If v is a leaf, a bare path leads from v to a branch node
  that itself cannot be 0 in the smaller tree (§4).

![A 6-node tree whose node v cannot be 0, and the same tree with one leaf at v, with its linear diagram](../figures/one_leaf.png)

([script](../src/figs/one_leaf.py); it tries every labelling of both trees.)

## 1. S and S\* are the same

Let v have a leaf neighbour z in U, and T = U without z. S for (T, v) gives one of two things. Either U (T with one
leaf at v) is graceful with v on 0, which is what S\* asks. Or T is graceful with v on 0; then give z the next number
up: its edge has that new length, so U is graceful with v on 0. So S gives S\*. The other way, T with one new leaf at
v has a leaf next to v. ∎

S\* gives the conjecture with no induction: every tree with an edge has a leaf, and S\* labels it from the leaf's
neighbour.

## 2. Trying to break it

Guess written first: [`one_leaf_expected.md`](../src/spare/one_leaf_expected.md). Not contradicted.

[`oneleaf.cpp`](../src/spare/oneleaf.cpp) uses the two searches of `spare.cpp` with the number b and the length b both
left out (so it is not an independent third program). All rooted trees, 2 to 20 nodes (12,826,228 at 20): no failure,
nothing unfinished. The (T, v) for which no labelling without the leaf exists are, at every size, exactly those in D′:
1, 1, 3, 3, 4, 5, 9, 9, 14, 16, 19, 19, 26, 26, 34 at 6 to 20 nodes (the terms of [A373721](https://oeis.org/A373721)).

Family: D′ with the leaf at v, 559 trees (two stars up to 20 leaves together, path of up to 12 edges): all found.
README §29 already records the same family to 28 nodes (535 of 535). No tree with very large stars was run.

## 3. Classes for all sizes (step 2)

| Trees and node v | Is the leaf needed? | Status and source |
|---|---|---|
| diameter at most 4, every v, outside D′ | no | **Classical**: Van Bussel 2004, Theorem 7 and the diameter-3 statement; as recorded in [our reading](papers_read_1.md), paper not re-opened |
| D′ with a path of 0 or 1 edges | yes, and it repairs: the new tree has diameter 4 and is outside D′ | **Classical**, the same theorem |
| D′ with a path of 2 or more edges | yes; found in every case tried (§2) | **Observation**; no proof here for all sizes |
| caterpillars, diameter 5 and 6 | no | **Classical**: Luiz, Campos, Richter 2020 ([our reading](papers_read_4.md)) |
| paths | no | **Classical**: Rosa 1977 |
| caterpillars, v at or next to an end of a longest path | no | [zigzag](every_length_spare.md) §3.1 (unrefereed) |
| caterpillars of [README §42](../README.md#42-every-place-of-every-node-classes-of-caterpillars) (at most 3 edges per node, no three bare spine nodes in a row, side or size conditions) | no | **Proved** there |
| caterpillars with a perfect matching | no | **Classical**: Luiz et al. 2020, Theorem 16 |
| other caterpillars of diameter 7 or more, v inside the spine with no leaf | open | S for them is a weaker form of Luiz Conjecture 2 ("all are 0-rotatable") |

* **Caterpillars: where v cannot be 0, the leaf repairs it.** Every case known is in the second row (D′ trees with
  a path of 2 or more edges are not caterpillars). The leaf gave no new labelling method: by §1, a leaf at v is only a
  free choice when v has none, and that is the case left open.
* **Lobsters.** The D′ trees with a path of L ≥ 2 are lobsters with v at the far end. S for them is the **first family
  where the leaf is needed and no proof for all sizes is known to us** (observed as above). README §43 is about
  α-labellings of the two spine ends; its exceptions are about α, and say nothing against S.
* **Spiders, v anywhere.** No spider in D′ has a path of 1 or more edges at the middle node (that would need one leaf
  on each star, and equal stars are never in D′). So the spiders known to need the leaf have diameter 4. Nothing new
  for other spiders.
* **α trees whose slot set misses v.** Not examined separately. The data of §2 covers them: outside D′ no leaf is
  needed.

## 4. What a smallest counterexample cannot contain (step 3)

(T, v) is a counterexample to S with T as small as possible. Written by one worker, not refereed.

1. **No leaf next to v.** If y is such a leaf, S holds for (T − y, v), and by §1 that makes T graceful with v on 0.
2. **If v is a leaf, T is a bare path from v to a branch node w.** Leaf peel (**Proved**, README §29): a leaf v
   carries 0 in T exactly when its neighbour u carries 0 in T − v. Walk down while the neighbour has degree 2: at
   every step "cannot be 0" passes to the smaller tree. The walk ends at a node w with two or more further neighbours
   (a path is graceful from any node, Classical). In the subtree S at w, w cannot be 0, and by 1 applied to (S, w),
   which is smaller, w has no leaf neighbour in S. So w is of the other kind: at least two neighbours, none a leaf.
3. **If the diameter is 4 or less, (T, v) is D′ with a path of 2 edges** (first two rows of §3; Classical).
4. **A cut that the joining rule forbids** (the rule is **Classical**, [README §44](../README.md#44-graceful-trees-obtained-by-joining-at-a-chosen-node)).
   T is not X and Y joined by an edge p–u where v is in X, X has an α-labelling with v on 0 in which p has the largest
   number on v's side, and u has a leaf neighbour in Y. Proof: Y is smaller, so by 1 it is graceful with u on 0, hence
   also with u on its largest number; put Y's numbers in the gap of X. v stays on 0. The same holds for *any* graceful
   Y with u on 0 whose number of nodes equals the number of nodes on v's side of X, with p = v.

**Smallest piece cut off:** one leaf at v (item 1), or one bare path of any length ending at v (item 2, which moves
the problem and does not remove it).

**Not excluded, and why.**

* *Two leaves with one parent elsewhere.* Deleting one gives a labelling of the smaller tree with v on 0, but with no
  control over the parent's number, which is what putting the leaf back needs.
* *v with one neighbour.* T − v need not have u on 0. With the leaf z: either z takes the top number (then T itself
  is graceful with v on 0), or u does, and T − v needs number a and length b left over with a + b = m + 2 (m the edges
  of T − v), as the brief says.
* *A branch at v that is a caterpillar ending at v.* Joining two pieces at v moves v off 0, unless the branch is a
  star centred at v, which item 1 already covers.

## 5. For the next unit

* S is not a new hypothesis beside Van Bussel's: it is the part of his conjecture that mentions no exceptions. As an
  induction hypothesis it still lacks a step: S for a tree gives nothing about where the parent of a new leaf stands.
* A small target with a clear end: S for the lobsters D′ with the leaf, path of 2 or more edges, all sizes. It is two
  numbers of leaves and a length. The joining rule did not give it (the stars' sizes do not fit the places of w).
* **Not done:** no new literature search. Slater 2012 not read. T. Choi's repository not re-opened. Nothing was
  downloaded or run from outside.

## Words

| Handle | Meaning | Small example |
|---|---|---|
| S | T, or T with one new leaf at v, is graceful with v on 0 | picture: the leaf is needed |
| S\* | a node next to a leaf can be 0 | picture, right tree |
| D′ | two stars on a middle node, a bare path hung there, v its far end, star sizes failing a divisor rule | picture, left: stars of 2 and 1 leaves, path of 0 edges |
| side | colour nodes in two colours so every edge joins two colours; one colour | a path alternates sides |

## Rebuild

`g++ -O3 -march=native -o /tmp/oneleaf src/spare/oneleaf.cpp`, then `/tmp/oneleaf n 0 1` (n to 19, about 3 minutes at
19), `/tmp/oneleaf 20 0 2` and `20 1 2` (about 5 minutes each), `/tmp/oneleaf fam 20` (1 minute). Picture:
`python3 src/figs/one_leaf.py`.
