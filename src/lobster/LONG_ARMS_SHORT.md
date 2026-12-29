# The short start: three arms without the "long arm" condition

**Found.** Join three lobster stretches at one node. If each is mixed with at least 26 nodes, and one of them is still so
after its first 8 letters, the tree has an [α-labelling](../../GLOSSARY.md#alpha-labelling), so it is graceful. This
sharpens Theorems 1, 2 and 3 of [page two](LONG_ARMS_2.md): their "long arm", which had to be cut into two mixed parts, is
replaced by that one condition, arms may begin with two bare nodes, and the colour conditions are unchanged. The long
start of page two is replaced by at most 8 letters, labelled from a table of 608 rows.

**Status: Proved** (29 Dec 2026), in the sharper form of [reader B's file](../../notes/proofs/long_arms_short_B_29dec.md), which is the text to cite. It uses Statement D (README §43.4, **Proved**,
computer-assisted), the table [`starts.txt`](longarms_short/starts.txt) and four rows of page one's
[`utable.txt`](longarms/utable.txt).

![one row of the table as a linear diagram](../../figures/long_arms_short.png)

*One row of the table: the node u (red) and four letters of an arm, labelled on their own, u on place 4 and the last spine
node x (green) at depth 1. Grey and black are the two colours.*

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, letter | a lobster written along its spine: 0 = bare spine node (1 node), 1 = leaf (2 nodes), 2 = leg of 2 nodes (3), 3 = a node carrying two leaves (4); no three 0s in a row | 3 1 0: 7 nodes |
| mixed | the letters from the sixth to the fifth from the end are not all 1s and 3s, and are not 0 and 2 in turn | 1 1 2 1 as middle letters |
| good stretch | a mixed stretch with at least 26 nodes | |
| arm | a stretch hanging at a node u, read from u outwards | |
| good tail | the arm with its first 8 letters taken away is a good stretch | 1 1 … 1 2 1 … 1 1 has one if the 2 is at letter 14 or later (and not among the last four) |
| start, rest | the first 2 to 8 letters of an arm, as the table lists them; the other letters | start 0 2 1 3 |
| colour, place, depth | colour the tree in two colours; place = position on a node's own colour from the bottom; depth = (size of that colour) − 1 − place | colour of 5 nodes: place 1 is depth 3 |
| r(Z), o(Z) | the nodes of the part Z with the colour of its node next to u; the others | arm "1": r = 1, o = 1 |
| class P | trees with a chosen node that some α-labelling puts on depth e, for e = 0, 1 and 4 | every good stretch, at an end |

## 1. Results

**Theorem 1′.** Let G be in class P with chosen node g, of any size, X an arm with a good tail and Y a good stretch.
Join u to g and to the first nodes of X and Y. The tree has an α-labelling.

So **three good stretches at one node, one of them with a good tail**, give an α-labelled tree.

**Theorem 2′.** Let R be a good stretch, X an arm with a good tail, Y a good stretch with **o(X) ≤ r(Y) + 3**. Join u
to the first node of R, of X and of Y. Then the other end of R can be given every place from 0 to
K = (nodes of R on its colour) − 6, and so every such depth. If R has at least 29 nodes, the tree is in class P.

**Theorem 3′.** Call a tree of class M′ a good stretch, or a tree built by the join of Theorem 2′ from X, Y in M′ and a
good stretch R, where X's top stretch (read from X's root) has a good tail, and, with t = o(X) − 4 and
d = r(Y) − 1 − t, we have t ≥ 0, d ≥ 0, and (t ≤ K_Y or d ≤ K_Y). K_Y is the K of Y's top stretch (no limit if Y is a
single stretch). The root of a joined tree is the far end of its R. Every tree of M′ built by a join has an α-labelling
with its root on every place from 0 to K.

## 2. What is used

* **Statement D.** In a lobster stretch with at least 26 nodes the two end spine nodes can be put on places p and q, both
  counted from the bottom or both from the top, when min(p, q) ≤ 4, if the min is 0 the max is at least 5, p ≠ q on one
  colour, and the count mod 2 does not exclude the pair.
* **A mixed stretch is never excluded** (Lemma 1 of
  [`lobster_deg3_27dec.md`](../../notes/proofs/lobster_deg3_27dec.md) §2: an excluded pair needs the letters from the
  fourth to the fourth from the end to be all 1 or 3, or 0 and 2 in turn, and the window of "mixed" lies inside these).
* So in a good stretch one end can be put on **any** place. Each colour has at least 9 of its nodes (one colour has at
  most twice as many nodes as the other, plus one).
* **Stacking** (the joining rule, Kotzig 1973, **Classical**, for several pieces). Label the pieces alone and let them
  take consecutive places on both colours, lowest first. Give the k − 1 cut edges the levels 1, …, k − 1, one each. A cut
  edge from the a-th piece to the b-th may have level i, a ≤ i < b, if
  *depth of the lower end + (nodes of its colour in pieces a+1 … i) = place of the upper end + (nodes of the other colour
  in pieces i+1 … b−1)*. Then the whole is an α-labelling.
* **The table of starts** (by computer). Every word of 8 letters without 0 0 0 begins with a start P in the table, which
  gives an α-labelling of U = u followed by P, with **u on place 4** and the last spine node x of U at a **depth
  δ ≤ 3**. 608 rows, 60,705 words. U need not be a stretch (P may begin 0 0).

## 3. Proofs

Colour u with 0. The first nodes of the three parts have colour 1.

### Order II, for o(X) ≤ r(Y) + 3

Take the start P of X from the table, U = u + P, and X′ the rest of X, with first node b. X′ is a good stretch, since it
contains the good tail. Let w be the number of nodes of P on colour 0. Blocks, low to high: **G, U, X′, Y**.

* U carries its row of the table. u is on place 4 of the w + 1 nodes of colour 0, so at depth w − 4.
* X′: b on place δ, its other end on place 5 (a pair of D, since δ ≤ 3).
* G: g on depth 4.
* Y: its first node t on place o(X) − 4, its other end chosen (on 1 if t is on place 5 or more, else on 5). The place
  exists: o(X) ≥ 4, since the tail alone has 9 nodes of each colour, and o(X) − 4 ≤ r(Y) − 1.

| edge | level | needs | holds |
|---|---|---|---|
| g – u | 1 | depth of g = place of u | 4 = 4 |
| x – b | 2 | depth of x = place of b | δ = δ |
| u – t (passes X′) | 3 | depth of u + colour-0 nodes of X′ = place of t | (w − 4) + (o(X) − w) = o(X) − 4 |

The stacked labelling is an α-labelling. ∎

### Order I, for o(X) ≥ r(Y) + 4

This is page two's order I. U = u + the first letter of X, labelled by a one-letter row of `utable.txt`: u on a place
d ∈ {0, 1}, at depth p ∈ {0, 1}, x on depth 0. A = X without its first letter, a good stretch (it contains the tail).
Blocks **G, U, Y, A**: g on depth d, the first node of Y on place p, the first node a of A on place r(Y). A has at least
o(X) − 1 ≥ r(Y) + 3 nodes on a's colour, so that place exists. The three cut edges hold as on page two (x – a passes Y:
0 + r(Y) = r(Y)). ∎

The two orders cover every pair X, Y: **Theorem 1′**. ∎

### Theorem 2′

Order II with G = R. The first node of R is on depth 4 and its far end on any place q ≤ K: counted from the top they are
4 and at least 5, a pair of D. R is the lowest block, so the far end keeps place q in the whole tree. The complement turns
places into depths. If R has at least 29 nodes its far colour has at least 10, so K ≥ 4 and the depths 0, 1, 4 are there. ∎

### Theorem 3′

Induction on the number of nodes. Join X, Y and R by order II with G = R, as in Theorem 2′. It asks for a labelling of X′
with its root b on place δ ≤ 3, and of Y with its root on place t, or (turned inside out) at depth d. A single stretch
gives any place. If X is a joined tree, X′ is the same join with its top stretch shortened by the start: that stretch is
still good (it contains the good tail), the two children and their conditions are unchanged, so X′ is in M′, and its K is
at least 9 − 6 = 3 ≥ δ. Y gives place t or depth d by the condition. ∎

## 4. Checks

One command: `sh src/lobster/longarms_short/run.sh` (about three minutes on 4 cores).

| what | program | result |
|---|---|---|
| every row from the definition; every word of 8 letters has a start | [`check.py`](longarms_short/check.py), shares nothing with the finder | 608 rows right, 60,705 words |
| the table found again from nothing | [`find.cpp`](longarms_short/find.cpp) | 608 starts, no word uncovered |
| whole trees of Theorem 1′, built by the rule and tested from the definition | [`trees.py`](longarms_short/trees.py) | 1,000 right, 101 to 7,438 nodes, 246 with X beginning 0 0 |
| Theorem 2′, every far place 0 … K | same | 504 right |
| Theorem 3′ | same | 120 right, up to 4 levels, 135 to 3,374 nodes |

Long pieces come from the labeller of [`lib.h`](../../notes/proofs/check_lobster_every_B/lib.h); `trees.py` refuses any
piece that is not a case of Statement D. Machine-only: the table of starts, the four rows, and what Statement D rests on.
The referee's smaller table (u on place 1 or 4, starts of at most 6 letters,
[`smallU_table.txt`](../../tools/meet/referee/work_long_arms_2_A/smallU_table.txt), 210 rows) is also right by
`check.py`; it is not used here, because with u on place 1 order II would need o(X) ≤ r(Y).

## 5. What is not covered

Arms without a good tail as X (all three stretches short, or irregular only near u or near the far end); stretches that
are not mixed; bare paths; three bare spine nodes in a row; unlike composite branches, as on page two §4. Theorem 4
(README §43.8) has a condition of another kind and is not changed here. Not done: referee, Lean.

## 6. Prior work

Method: Kotzig's joining rule and the block stacking of README §§42, 43.5; long pieces by §43.4; the block orders are
pages [one](LONG_ARMS.md) and [two](LONG_ARMS_2.md). The nearest results found are those listed in the
[referee report on page two](../../tools/meet/referee/long_arms_2_onA.md); no new search.
