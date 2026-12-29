# Balanced junctions: one end of three stretches can be put anywhere

*29 Dec 2026: §2 is superseded by [page seven](LONG_ARMS_7.md) §3 and §4, which repair a gap: the end positions there need a colour condition this page does not state.*

**Found.** Take three long [lobster](../../GLOSSARY.md#lobster) stretches at one node, none shorter than a tenth of the
whole. The far end of one of them can be put **anywhere** along the labelling, not only near its bottom or top. This is
shown in the large-scale form of [page three](LONG_ARMS_3.md) by a finite list of 551 block orders that covers every
ratio of the three lengths and every position. With page two it joins two such three-stretch trees of **any two sizes**
under a third stretch (one of them needs no condition on its lengths' ratios), which pages one, two and four could not do when the sizes are unlike.

**Status.** §1 is a computer certificate, checked by two programs that share no code, with floating-point linear
programs. §2 is an argument resting on page three's lemma and page two's joining step, **neither refereed**. Nothing here
is Proved. Balanced junctions two or more levels deep are still open.

![three labellings with the asked end at 0.2, 0.5 and 0.8](../../figures/long_arms5_three.png)

*Rough labellings, not labelled trees: coloured boxes are blocks of places, lowest at the left.*

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, piece, cut edge | a path with its hairs; here each stretch is cut into two pieces by removing one edge | 3 stretches: 6 pieces, plus the node: 7 blocks, 6 cut edges |
| rough labelling | page three §1: blocks in an order on a line, one cut edge per boundary, the boundary halfway between its two ends | the picture |
| three-stretch tree | three stretches joined at one node, rooted at the far end of one of them (s) | a spider with three lobster legs |
| position of the root | how far along the line the far end of s lands, from 0 (bottom) to 1 (top) | 0.5: the middle |
| type | a block order, which boundary each cut edge takes, and which end of each piece is at the rim of its block | 551 types |

## 1. The certificate

> Let s, a, b be the three lengths, adding to 1, each at least 0.1, and let t be between 0.05 and 0.95. There is a
> rough labelling, each stretch cut in two, with the far end of s at position t, strictly inside its block (3% of the
> block from either rim).

Page three's other conditions hold as written (free ends 8% inside their blocks); every block is at least 0.004 long.

**Why a finite list is enough.** For a fixed type every condition is linear in the block lengths, the free points, s, a
and t. So the set of (s, a, t) a type handles is convex: a tetrahedron whose four corners it handles is handled
throughout. [`cover.py`](longarms5/cover.py) cuts the range into tetrahedra until each has such a type (types found by
the search [`root.cpp`](longarms5/root.cpp), corners decided by a linear program). Result: 2,354 tetrahedra, 551 types,
saved in [`c10.json`](longarms5/c10.json). [`check.py`](longarms5/check.py) re-checks every corner with its own linear
program and checks that the volumes add up to the whole range (they do, and the cells come from halving, so they do not
overlap). With each length at least a quarter, 67 types are enough ([`c25.json`](longarms5/c25.json)).

One piece per stretch never suffices in the equal-length cases tried; two do.

## 2. What it gives for trees

**Three-stretch trees (page three's lemma).** There are a length L and a small ε such that: three mixed lobster
stretches, each of at least L nodes and at least a tenth of the total, with every piece's two colours equal within a
fraction ε, have an [α-labelling](../../GLOSSARY.md#alpha-labelling) with the far end of s on any asked place from 7% to
93% of its colour. L and ε are one pair for all ratios, because the list of types is finite. Neither is worked out.

**The join.** Let Y be such a three-stretch tree, and X any tree of three long arms ([page two](LONG_ARMS_2.md)'s
sense; no condition on their ratios) rooted at the end of one. Let R be a mixed stretch of at least 32 nodes, and join a
new node u to R, to the root of X and to the root of Y. Suppose o(X) ≤ r(Y) + 3 (page two's colour condition; r and o
are a tree's node counts on its root's colour and on the other). Then the tree has an α-labelling, and the far end of R
can take every place up to about the size of R's colour.

*Why.* Page two's order: R, then u with the start of X, then the rest of X, then Y. It asks Y for its root on place
t = o(X) − 4, and X only for what page two's Theorem 1 gives any three long arms. If t is near either end of Y's colour, page two's Theorem 2
does it as before. Otherwise t lies between 7% and 93%, and the certificate does it. ∎

So the condition of page two that the two branches be **nearly the same size** (within half of a top stretch) is gone,
for branches of this kind. The result has the property page one needs, so it can be hung further.

## 3. Deeper trees: what the search says (lead 1)

The induction would close if every rooted skeleton could put its root anywhere. [`survey.py`](longarms5/survey.py)
asked for positions 0.02 to 0.5, which by turning inside out also covers the upper half (results in [`survey.txt`](longarms5/survey.txt); they are by random search, so "not
found" means only that).

| stretches | what happened |
|---|---|
| 3 | every position found with 2 or 3 pieces; 1 piece almost never |
| 7, equal and short root stretch | every position found with 2 pieces |
| 7, random lengths 1 to 6 | a few misses in the first run; every one of the three sets run again was complete with more tries |
| 15 | most positions found in a longer run with 2 pieces (6 of 8); the search is at its limit here even with no root asked |

**No position was shown impossible.**

## 4. Why blocks of whole branches cannot close the induction

Pages one, two and four give each child branch one unbroken block of places. Then the pieces of the parent's own
stretches lie at sums of branch sizes, give or take the stretches themselves. So a short parent stretch cannot end in
the middle of a branch, and "the root can go anywhere" cannot be passed up this way. The solutions of §1 and §3 are
interleaved. A proof for deeper trees must cut into the branches.

## 5. Not done

* Seven stretches as a certificate: the same method, but the range has 7 dimensions instead of 3. Not tried.
* Three stretches with one below a tenth; branches whose colours fail page two's condition in both orders.
* Referee, reader B. The constants L and ε.

## 6. Prior work

Method: page three's relaxation, page two's join, pieces by README §43.4; covering a parameter range by convex cells is
routine. No new literature search was made for this page.
