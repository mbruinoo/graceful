# Three long arms of any lengths

**Now Proved** (README §43.9): clean proof in [`long_arms_B_29dec.md`](../../notes/proofs/long_arms_B_29dec.md). Status lines below were written before.

**Found.** Join three long lobster stretches at one node. The tree has an [α-labelling](../../GLOSSARY.md#alpha-labelling),
so it is graceful, **whatever the three lengths are**, as long as each arm is *long* in the sense of [Words](#words) (a condition on its letters, not only on its length). One of the three can be replaced by any tree whose joining node
can take [depths](#words) 0, 1 and 4, of any size. So the condition "the next stretch has 18 more nodes than the arm" of
[`LONG_ARMS.md`](LONG_ARMS.md) is not needed at one meeting node, and at many deeper ones.

**Status: an argument; referee A: stands with wording repairs** ([report](../../tools/meet/referee/long_arms_2_onA.md), 29 Dec 2026), no reader B. It uses Statement D (README §43.4, **Proved**, computer-assisted)
and four of the small labellings of [`utable.txt`](longarms/utable.txt).

![the two block orders](../../figures/long_arms2_orders.png)

*A shape drawing: each box is a block of consecutive places, lowest at the left. No new table is needed for order II.*

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, letter | a lobster written along its spine: 0 = bare spine node (1 node), 1 = leaf (2 nodes), 2 = leg of 2 nodes (3), 3 = a node carrying two leaves (4); no three 0s in a row | 3 1 0: 7 nodes |
| mixed | as in LONG_ARMS.md: the middle letters (from the sixth to the fifth from the end) are not all 1s and 3s, and not 0 and 2 in turn; a mixed stretch has no three 0s in a row | 1 1 2 1 as middle letters |
| meeting node u | a node with three neighbours, where three parts meet | a star with three legs has one |
| arm | a stretch hanging at u, read from u outwards | |
| long arm | can be cut into a **start** (an even number of letters, at least 12, at least 25 nodes, still a mixed stretch with a 0 put in front, so it does not begin 0 0) and a **rest** (at least 32 nodes, mixed) | any arm of 96 or more nodes that does not begin 0 0 and has no three letters in a row all 1/3 or 0 and 2 in turn. A run of 1s with a single 2 in it is not long at any length |
| r(Z), o(Z) | colour the tree in two colours; r(Z) = nodes of the part Z with the colour of its node next to u, o(Z) = the others | arm "1": r = 1, o = 1 |
| place, depth | position counted on the own colour from the bottom; depth = (size of that colour) − 1 − place | |
| class P | trees with a chosen node that some α-labelling puts on depth e, for e = 0, 1, 4 | every mixed stretch of 32 or more nodes, at an end; every tree of LONG_ARMS.md |

## 1. Results

**Theorem 1.** Let G be in class P with chosen node g, of any size, and X, Y long arms. Join u to g and to the first
nodes of X and Y. The tree has an α-labelling.

In particular (G = a third arm): **three long arms at one node, any lengths.**

**Theorem 2 (the meeting can be hung further).** Let R be a mixed stretch of at least 32 nodes, X a long arm, Y a mixed
stretch of at least 32 nodes with **o(X) ≤ r(Y) + 3**. Join u to the first node of R, of X and of Y. Then the other end
of R can be given **every** place from 0 to K = (nodes of R on its colour) − 6, and so every such depth. So the tree is
in class P.

So a tree with two meeting nodes, a mixed stretch of at least 32 nodes between them and four long arms has an α-labelling if, on one of its two sides, the two arms satisfy
o(X) ≤ r(Y) + 3 in one of the two orders; or (LONG_ARMS.md, then Theorem 1) if the middle stretch has 18 more nodes
than one of the arms. What is left: both sides heavy on the far colour **and** a short middle.

**Theorem 3 (meetings inside meetings).** Call a tree of class M a mixed stretch of at least 32 nodes, or a tree built by the
join of Theorem 2 from X, Y in M and a mixed stretch R of at least 32 nodes, where X's top stretch (read from X's root)
is a long arm, and, with t = o(X) − 4 and d = r(Y) − 1 − t,
we have t ≥ 0, d ≥ 0, and (t ≤ K_Y or d ≤ K_Y). Here K_Y is the K of Y's top stretch (no limit if Y is a single
stretch). Every tree of M built by a join has an α-labelling with its root on every place 0..K.

For a balanced binary shape the condition reads: Y's colours and X's colours nearly match, o(X) − 3 ≤ r(Y), and the
two differ by at most about half of Y's top stretch. In the random test with balanced letters, 60 of the pairs
tried were refused and 1,506 joins were labelled.

## 2. Proof

**What is used.** Statement D: in a mixed stretch of at least 26 nodes, the two end spine nodes can be put on places p
and q when both are counted from the bottom (or both from the top) with min ≤ 4, if the min is 0 the max is at least
5, and p ≠ q on one colour. So **one end can be put on any place** (choose the other end near an extreme), and each
colour has at least 8 nodes. The joining rule (Kotzig 1973, **Classical**) with stacking, as in LONG_ARMS.md §2: blocks
take consecutive places on both colours; an edge between neighbouring blocks needs *depth of the lower end = place of
the upper end*; an edge skipping one block adds the skipped block's nodes of the lower end's colour to the depth.

Colour u with 0. The first nodes of the arms then have colour 1.

### Theorem 1, order II: o(X) ≤ r(Y) + 3

Let U be u followed by the start of X, with last spine node x, and let X' be the rest of X, with first node b. Let w be
the number of start nodes with colour 0, so w ≥ 6. Blocks, low to high: **G, U, X', Y**.

* U is a mixed stretch of at least 26 nodes with ends u and x. By D: u on place 4 (depth w − 4) and x on depth 1.
* X' has b on place 1; G has g on depth 4; Y has its first node t on place o(X) − 4. This place exists because
  o(X) − 4 ≤ r(Y) − 1.

The four edges:

| edge | needs | holds |
|---|---|---|
| g – u (neighbours) | depth of g = place of u | 4 = 4 |
| x – b (neighbours) | depth of x = place of b | 1 = 1 |
| u – t (skips X') | depth of u + colour-0 nodes of X' = place of t | (w − 4) + (o(X) − w) = o(X) − 4 |
| u – first node of X | inside U | |

∎

### Theorem 1, order I: o(X) ≥ r(Y) + 4

This is the graft of LONG_ARMS.md with S = X, without asking anything of the far end of X. U = u + the first letter of
X, A = the rest of X. Blocks: **G, U, Y, A**. The table gives U with u on a place d ∈ {0, 1}, at depth p ∈ {0, 1}, and
x on depth 0. G has g on depth d, Y has its first node on place p. The edge x – a skips Y, so a goes on place r(Y).
A has at least o(X) − 1 ≥ r(Y) + 3 nodes on a's colour, so that place exists. ∎

The two cases cover everything, so no condition on sizes is left.

### Theorem 2

Order II with G = R. R has its first node on depth 4 and its far end on any place q ≤ K: in D both are counted from
the top, the first as 4, the far end as at least 5. R is the lowest block, so the far end keeps place q in the whole
tree. Turning a labelling inside out (complement) turns places into depths. ∎

### Theorem 3

The same order II, by induction, G = R. X' is X with the start cut off its top stretch: again a tree of M, with a
shorter top stretch, and by induction its root can be on place 1. Its own condition does not involve that stretch. Y
needs its root on place t, or, turned inside out, on depth d. ∎

## 3. Checks

One command: `sh src/lobster/longarms2/run.sh` (about half a minute on 4 cores).
[`meet.cpp`](longarms2/meet.cpp) builds random trees, labels them **by the rule above** (long pieces by the labeller of
[`lib.h`](../../notes/proofs/check_lobster_every_B/lib.h)), and tests each whole tree from the definition, with its node
count.

| trees | how made | nodes | result |
|---|---|---|---|
| 240 | three arms, random lengths 40 to 900, letters also heavy on one colour | 262 to 1,804 | 240 right |
| 240 | a two-meeting tree (Theorem 2) plus two arms | 491 to 1,634 | 240 right |
| 240 | balanced binary shapes, up to 15 meeting nodes (Theorem 3) | 295 to 3,593 | 240 right |

One run of the first version stopped on a 29-node piece whose search budget was too small; the labelling exists and the
budget was raised.

## 4. What is left (the wall)

At a meeting node below the last one, both branches can be big composite trees. Then order II needs Y's root on place
about o(X), and a composite Y offers only places (and depths) up to K_Y, about half its top stretch. So the join fails
when

* **the colours are wrong:** r(Y) < o(X) − 3 in both orders, and the stretch above has not 18 more nodes than a branch; or
* **the branches are too unlike:** r(Y) − o(X) is more than K_Y and the other order fails too.

Not found: a tree that has no labelling. Nothing here says these trees are not graceful. Also not covered, as before:
stretches that are not mixed, short arms, arms that begin 0 0 in the role of X (the referee's report has a way), bare legs, three bare spine nodes in a row. Not done: reader B,
Lean.

## 5. Prior work

Method: Kotzig's joining rule and the block stacking of README §§42, 43.5; pieces by §43.4; the first block order is
[`LONG_ARMS.md`](LONG_ARMS.md). No new literature search beyond LONG_ARMS.md §5.
