# A rule for every skeleton in which each junction has one heavy stretch

**Found.** Take a tree whose [spine](../../GLOSSARY.md#spine) branches again and again, with lobster stretches
between the junctions, every stretch [rich](#words) with at least 75 nodes. Suppose each junction can be given one stretch
that has at least 22 nodes more than one of its other two branches; if the junctions at both ends are given the same
stretch, it must have at least as many nodes as their two smaller branches together, plus 44. Then
the tree has an [α-labelling](../../GLOSSARY.md#alpha-labelling), so it is graceful. The big stretch may point in any
direction, at each junction independently. There is no condition on colours. The labelling is written down by a rule,
block by block, with fixed margins: nothing grows with the number of junctions.

**This is not the general rule.** A junction where no stretch is 22 nodes bigger than one of the other two branches
(equal arms everywhere, for example), or two junctions that can only share a stretch too short for both, are still open,
apart from what [page two](LONG_ARMS_2.md) covers.

**Status: Proved** (README §43.8): clean proof in [`long_arms_4_B_29dec.md`](../../notes/proofs/long_arms_4_B_29dec.md); [referee A](../../tools/meet/referee/long_arms_4_onA.md). It uses Statement D (README §43.4, **Proved**,
computer-assisted), the table [`utable.txt`](longarms/utable.txt) and the joining step of [page one](LONG_ARMS.md).

![the chosen stretches and the two block orders](../../figures/long_arms4_orient.png)

*A shape drawing, not a labelled tree. Thick blue: the stretch a junction has chosen.*

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| junction, stretch | a spine node with three neighbours; a path with its hairs from a junction to the next junction or to a free end, written as letters 0 (bare node), 1 (leaf), 2 (leg of 2 nodes), 3 (two leaves) | letters 3 1 0: 7 nodes |
| branch at u | everything on the far side of u along one of its three directions; its size is its number of nodes | three legs at u: three branches |
| rich | no three 0s in a row, and no 8 letters in a row that are all 1 or 3, or 0 and 2 in turn | 1 1 2 1 1 3 1 1 … with a 0 or 2 at least every 8 |
| chosen stretch s(u), outweighed branch B(u) | at junction u, one of its stretches, and one of its branches in another direction | s(u) = the arm of 300 nodes, B(u) = the arm of 100 |
| place, depth, root on depth e | position counted on a node's own colour from the bottom; depth is counted from the top | colour of 5 nodes: place 1 is depth 3 |

## 1. The theorem

> **Theorem 4.** Let T be a tree of this kind with at least one junction, every stretch rich with at least 75 nodes.
> Suppose each junction u can be given a chosen stretch s(u) and an outweighed branch B(u) so that every stretch s has
> **nodes(s) ≥ sum of (nodes(B(u)) + 22)**, the sum over the junctions u (none, one or both of its ends) with s(u) = s.
> Then T has an α-labelling.

Example: an H. Two junctions joined by a stretch of 80 nodes, each with arms of 300 and 100 nodes. Both junctions
choose their long arm.

## 2. Proof

**A root exists.** A *free end* is an end of the spine, never a hair's leaf; in this paragraph drop the hairs (each
B(u) takes a hair exactly when it takes the hair's spine node). Call a free end of T *good* if it lies in no B(u). Two branches B(u), B(v) cannot together be all
of T: otherwise B(u) points to v and B(v) to u; then s(u) lies inside B(v) and s(v) inside B(u), so
nodes(B(v)) > nodes(s(u)) > nodes(B(u)) > nodes(s(v)) > nodes(B(v)). So the complements of the B's, which are
subtrees, meet two by two, hence all have a common part I (Helly property of subtrees). A node of I can lose only one
neighbour (to its own branch B(u)), so every end of I is a free end of T. Root T there. Now at every junction the
parent direction is not B(u): **each B(u) is a child branch**, and s(u) is the parent stretch or the other child
stretch.

**Cutting a stretch chosen from both ends.** Cut it between two letters into an upper piece of at least
nodes(B(upper junction)) + 22 nodes; the lower piece then has at least nodes(B(lower)) + 19. Both are rich and mixed
(page one's sense, read either way). The lower piece plays the part of the lower junction's parent stretch.

**Claim.** For a junction u with parent stretch R (the whole stretch or, if it was cut, its lower piece; in either case
rich, and in case (a) below with at least nodes(B(u)) + 18 nodes) and e ≤ 4, the tree made of R and
everything below it has an α-labelling with the far end of R on depth e. If u is in case (b), then with R removed it has
one with u on some place d ≤ 4 (only such junctions are ever asked for this). Induction from the bottom of the rooted tree. A child branch that is a single stretch is labelled by
Statement D with its end next to u on any depth e ≤ 4.

Blocks are stacked as on page one: cut edges between neighbouring blocks need *depth of the lower end = place of the
upper end*; the one edge that skips a block adds the skipped nodes of its colour.

**Case (a): s(u) = R.** Exactly page one's graft: the branch T' = the other child, B = B(u), S = R. It asks only that
T' and B have the property of the claim (B turned inside out) and that nodes(S) ≥ nodes(B) + 18.

**Case (b): s(u) = a child stretch.** Let S be that stretch (its upper piece, if cut), and Y whatever lies beyond it:
nothing, or the junction v at its end with its own branches and, if S was cut, the lower piece. Blocks, low to high:

| block | what | ends asked |
|---|---|---|
| 1 | R, the parent stretch | the end next to u on depth d; the far end on place e |
| 2 | U = u + first 1 or 2 letters of S | u on place d and depth p, last spine node on depth δ (the table) |
| 3 | B = B(u) | its root on place p |
| 4 | A = the rest of S | first node on place δ + β, β = nodes of B on the colour of U's last spine node |
| 5 | Y | if it has a lower piece: that piece's upper end on place 1; if not: v on the place d(v) ≤ 4 it came with |

* R–u and u–B join neighbouring blocks: depth d = place in U, and depth p = place p. The edge from U to A skips B and
  lands on place δ + β, as on page one.
* A to Y are neighbours: the last node of S in A goes on depth 1, or depth d(v). If Y is nothing, that node is free
  (take any depth from 0 to 4).
* A has room: the count of page one, with S in the place of page one's S (it uses only nodes(S) ≥ nodes(B) + 18).
* Every request to Statement D has its two places counted from one end, with the smaller at most 4 and the larger at
  least 5, on a mixed piece.

The far end of R is in the lowest block, so it keeps place e. Turn the whole labelling inside out: it is on depth e.
Without R (the second half of the claim), blocks 2 to 5 are the labelling and u is on place d. ∎

(Every piece has at least 75 nodes, so at least 19 letters; that is why rich pieces are mixed.)

At the root of T, apply the claim with R = the stretch that reaches the chosen free end.

## 3. What is new, what it adds to pages one to three

* [Page one](LONG_ARMS.md) is case (a) alone: all chosen stretches lead towards one root. Case (b) lets a junction
  choose a stretch that leads away from the root, with another junction beyond it.
* [Page two](LONG_ARMS_2.md) reaches some other directions under conditions on colour counts. Theorem 4 has none.
* [Page three](LONG_ARMS_3.md) finds labellings for some shapes outside Theorem 4 (for example `tri 10` with all
  stretches equal) by search, one certificate per shape.

**Struck (referee A).** A corollary letting [page two](LONG_ARMS_2.md)'s theorems stand in at end junctions was here. As
written it was not exact (the choice of the root, and a parent junction that chooses the stretch above, were not
covered).

**What is left.** *Balanced* junctions (no stretch there is 22 nodes bigger than one of the other two branches), and
stretches that two junctions must share but that are too short for both.

## 4. Check

One command: `sh src/lobster/longarms4/run.sh` (a few minutes on 4 cores). [`point.cpp`](longarms4/point.cpp) draws a
random shape, chooses the stretches at random (parent or child), picks lengths near the lower limits, labels the tree
by the block order of §2 and tests the whole tree from the definition, with its node count and the root's depth. It does not
search for the block order. It finds the small piece U by search (within the table's bounds) and takes the first m with
room, rather than reading the table and using the rule for m; [referee A's builder](../../tools/meet/referee/work_long_arms_4_A/build.py)
does both as written.

| trees | junctions | nodes | junctions in case (a) / (b) | stretches cut | result |
|---|---|---|---|---|---|
| 240 | 2 to 6 | 434 to 5,170 | 416 / 802 | 90 | 240 right |

## 5. A remark: one order for both colours is forced

The blocks of pages one to four are stacked in the same order in both colours. One could order the two colours
separately. For pieces with equal colours this gains nothing, in the large-scale limit. Let block b of size ℓ take an
interval of length ℓ/2 centred at x among the first colour's places, and one centred at y among the second's; its edge
sums then fill an interval of length ℓ centred at x + y. The first intervals fill [0, ½], so do the second, and the
sum intervals must fill [0, 1]. Adding up the squares over each of the three tilings gives Σ ℓ(x+y)² =
2 Σ ℓx² + 2 Σ ℓy². Since (x+y)² ≤ 2x² + 2y² with equality only if x = y, **every block has x = y**.

## 6. Why the rule does not carry over to bare paths

Kotzig (1973, Remark 13) conjectures that among all subdivisions of one tree only finitely many have no α-labelling.
The graft of §2 does not give a case of it, because a bare path's two ends are tied. In an α-labelled path the edge
sums 0 … n − 2 add up to twice all the places minus the two end places p and q. So p + q = s − 1 when n = 2s, and
p + q = s when n = 2s + 1. One end decides the other, while case (b) asks the piece A for a large first place **and** a
last node near the top. The lobster hairs are what free the second end. (His Lemma 8 is this passing of a depth along a
path. His Theorem 6 already covers one bare stretch much longer than the rest of a fixed tree, with no other condition.)

## 7. Not done

* The brief's leads 1 (which root positions a rooted skeleton can have), 2 (patterns in the certificates) and 4 (a
  better search) were not run. So nothing here says whether balanced junctions always have rough labellings.
* Lean. Stretches that are not rich, short stretches, bare legs.

## 8. Prior work

Method: the joining rule of Kotzig 1973 and page one's graft; pieces by README §43.4. The choice of the root uses the
Helly property of subtrees (classical). One long bare path in any tree: Kotzig 1973, Theorem 6. Trees with many long
arms of matched sizes: Barrientos and Minion 2016; Barrientos 2025
([the literature note](../../notes/literature_long_arms_29dec.md)). No new search was made for this page.
