# Some end junctions need no heavy stretch

**Found.** In [Theorem 4](../../notes/proofs/long_arms_4_B_29dec.md) every junction needs one stretch that is heavier than
another of its branches. An **end junction**, with two arms running to the ends of the
[spine](../../GLOSSARY.md#spine), can be let off: its two arms may be equal. One of them must be long (160 nodes or more),
and there must still be a spine end left to start from. **One such junction is always allowed**; several are allowed when
that spine end exists. The tree then has an [α-labelling](../../GLOSSARY.md#alpha-labelling), so it is graceful.

**Status: Proved** (29 Dec 2026), in the sharper form of [reader B's file](../../notes/proofs/long_arms_short_B_29dec.md), which is the text to cite. It rests on Statement D (README §43.4, **Proved**,
computer-assisted) and on §2 to §5 of the Theorem 4 proof (README §43.8, **Proved**).

![an end junction, and the two block orders](../../figures/long_arms4_ends.png)

*A shape drawing, not a labelled tree.*

## Words

The words of the [Theorem 4 proof](../../notes/proofs/long_arms_4_B_29dec.md) §0 (stretch, rich, branch, side, place,
depth, chosen stretch s(w), outweighed branch B(w)), and:

| Handle | Plain meaning | Small example |
|---|---|---|
| end junction u, its arms X, Y and stretch R | a junction with two stretches X, Y that run to spine ends; R is the third; X and Y are read from u outwards | a node with three legs: any one can be R |
| exempt | an end junction that is given no chosen stretch | |
| E | the set of exempt junctions; W = all other junctions | |
| o(X), r(Y) | colour u with 0, so the arms' first nodes have colour 1; o(X) = nodes of X on u's colour; r(Y) = nodes of Y on the colour of its first node | arm "1": r = 1, o = 1 |

## 1. The theorem

> Let T be a tree as in Theorem 4 (at most 3 edges per node, every stretch rich with at least 75 nodes), with at least
> one junction, and E a set of end junctions such that:
>
> 1. each u in E has arms X, Y with **X of at least 160 nodes, not beginning 0 0**;
> 2. each w in W is given s(w), B(w), and every stretch s chosen by some w has nodes(s) ≥ sum of (nodes(B(w)) + 22);
> 3. if the R of some u in E is chosen by the junction w at its other end, then **nodes(R) ≥ nodes(B(w)) + 100**;
> 4. if E has two or more junctions: some spine end lies in no B(w) and on no arm X, Y of a junction in E.
>
> Then T has an α-labelling.

*Example.* A spine with two junctions: u with arms of 300 and 300 nodes, w with arms of 300 and 100, between them 80
nodes. Theorem 4 does not apply (u has no heavy stretch: 300 < 300 + 22, and the branch through w is larger still).
Here u is exempt and w chooses its long arm.

## 2. Proof

**A root.** For w in W let C(w) be T without B(w); for u in E let C(u) be T without the two arms of u. These are
subtrees, and they meet two by two:
* C(w), C(w′): as in §4.1 of the Theorem 4 proof;
* C(u), C(u′): both contain u (and u′);
* C(u), C(w): if not, B(w), X and Y are together all of T. But s(w) is not in B(w) (it is on another side of w) and is
  neither X nor Y (they are stretches at u, and w ≠ u). Contradiction.

So (Helly) they have a common part I; restrict it to the spine. A node y of I loses a neighbour only through its own
C(y): a junction of W loses at most one of three, an exempt junction at most two (it keeps the one on R), other nodes
none. So every node of I keeps a neighbour in I, hence I has at least two spine nodes, hence at least two ends. An end
of I is a spine end of T or a junction of E. **If E has only one junction, one end of I is a spine end**, so condition 4
holds by itself; with more junctions it is condition 4. Root T at a spine end r of I. Then every B(w) is a child branch
of w, and at every u in E the arms are its child stretches and R is its parent stretch.

**Cuts.** A stretch chosen from both ends is cut as in §4.2. **In addition**, if the parent junction w of some u in E
chose R, cut R in the same way: the upper piece is the shortest beginning, read from w, with at least nodes(B(w)) + 22
nodes; it has at most nodes(B(w)) + 25, so the lower piece has at least 75 nodes (condition 3).

**The induction** is that of §4.3, with its two statements (P) and (Q). At junctions of W nothing changes. (Q) is asked
of a junction v only when its parent stretch was not cut and was chosen from above; by the extra cut this never happens
for v in E. So it remains to prove (P) for u in E: *for every e ≤ 4 the tree made of R (the whole stretch or its lower
piece), u, X and Y has an α-labelling with the upper end of R at depth e.*

**Three facts used.** Every piece G = R, Y, X′ below is rich with at least 75 nodes, so D excludes no pair (§2 of the
Theorem 4 proof) and each side has at least 22 nodes.
* *R:* its end next to u at any depth c ∈ {0, 1, 4} and its upper end on place e (so at depth at least 5).
* *One end anywhere:* the node next to u can be put on any place t. Take for the far end: the top of its side if t ≤ 4;
  place 0 if t is within 4 of the top; place 1 otherwise. Each is a request D allows.

**Order II, if o(X) ≤ r(Y) + 3.** Let U be u followed by the first 20 letters of X, x its last spine node, X′ the rest of
X, b its first node, and w the number of nodes of those 20 letters on u's colour (w ≥ 10: every second spine node).
U has at least 27 nodes (no three 0s, since X does not begin 0 0) and at most 81; X′ has at least 160 − 80 = 80. The
inner letters of U include at least 8 letters in a row of X, so D excludes no pair for U. Label U with **u on place 4**
(depth w − 4 ≥ 5) and **x at depth 1**. Blocks, low to high: **R, U, X′, Y**.

| edge | §3 asks | holds |
|---|---|---|
| R's end – u | depth of the end = place of u | 4 = 4 |
| x – b | depth of x = place of b | 1 = 1 |
| u – t, t the first node of Y (skips X′) | place of t = depth of u + nodes of X′ on u's colour | (w − 4) + (o(X) − w) = o(X) − 4 |

The place o(X) − 4 exists on t's side, as o(X) − 4 ≤ r(Y) − 1.

**Order I, if o(X) ≥ r(Y) + 4.** Let U be u followed by the first letter of X, A the rest, a its first node. The table (§5
of the Theorem 4 proof, m = 1) has u on a place d ∈ {0, 1} and at depth p ∈ {0, 1}, and x at depth 0. Blocks:
**R, U, Y, A**. R's end at depth d; Y's first node on place p; a on place r(Y) (the edge x – a skips Y, §3: place = 0 +
nodes of Y on x's colour). a has u's colour, and A has at least o(X) − 1 ≥ r(Y) + 3 nodes of it, so the place exists.
A is rich with at least 156 nodes.

In both orders R is the lowest block, so its upper end keeps place e. Turn the whole labelling inside out: it is at
depth e. That is (P). The conclusion is §4.4: the stretch at the root has a junction at one end only,
so it was not cut. ∎

**Machine-only:** nothing beyond Statement D.

## 3. Check

One command: `sh src/lobster/longarms4ends/run.sh`. [`ends.py`](longarms4ends/ends.py) makes random shapes, a random set
E, lengths at or near the limits (arms of the exempt junctions often equal or nearly), roots, cuts and stacks exactly as
in §2, and tests every whole tree from the definition and against the intended tree. It grew out of
[referee A's builder for Theorem 4](../../tools/meet/referee/work_long_arms_4_A/build.py); long pieces are labelled by
reader B's [`lib.h`](../../notes/proofs/check_lobster_every_B/lib.h).

| seeds, shape | trees | junctions | nodes |
|---|---|---|---|
| 11 to 14, random | 1,600 | 1 to 13 | 311 to 6,947 |
| 21 to 24, a row of junctions | 240 | 6 to 30 | 1,425 to 10,286 |

All 1,840 right. Both orders occur hundreds of times, and so do the extra cuts. Shapes where condition 4 fails were
skipped; the root argument for one exempt junction never failed.

## 4. What it sharpens, and what is left

* The struck corollary of the first write-up is replaced by this. Compared with the form in
  [referee A's report](../../tools/meet/referee/long_arms_4_onA.md): only one arm need be long, and one exempt junction
  needs no condition on the root.
* The two block orders are those of [page two](LONG_ARMS_2.md) Theorem 1. Page two asks both arms to be long; the split
  into cases uses only X.
* Left: two exempt junctions that block every root (for example four equal arms and a short middle); balanced junctions
  that are not end junctions; arms under 160 nodes at an exempt junction; arms that both begin 0 0.
* Not done: a fresh reader, Lean.

## 5. Prior work

As for Theorem 4: Kotzig's joining rule (1973) and Statement D. No new search was made.
