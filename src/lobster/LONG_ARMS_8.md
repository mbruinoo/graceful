# Junctions on junctions to any height: the theorem for real trees

**Found.** A family of trees with [lobster](../../GLOSSARY.md#lobster) stretches branching to **any height** has an
[α-labelling](../../GLOSSARY.md#alpha-labelling), so is graceful: every parent stretch much shorter than the stretches
below it, sibling branches of comparable size, all stretches long, mixed and balanced between the two colours. The sizes
needed are explicit (§1).

**Status: Proved**, computer-assisted (29 Dec 2026; README §43.10). The clean proof is
[`long_arms_8_B_29dec.md`](../../notes/proofs/long_arms_8_B_29dec.md); it closes one step of §2 below and rests only on
Statement D (README §43.4). It replaces the sketched steps of pages
[three](LONG_ARMS_3.md#2-from-rough-to-exact) and [six](LONG_ARMS_6.md). The joining rule is Kotzig 1973, Lemma 5.

![the rule that joins two branches](../../figures/long_arms6_rule.png)

## Words

| Handle | Plain meaning |
|---|---|
| stretch, letter | a lobster read along its spine: 0 bare spine node, 1 with a leaf, 2 with a leg of 2 nodes, 3 with a node carrying two leaves |
| junction | a single node joined to the end spine nodes of three stretches |
| branch, parent stretch | a branch is one *end stretch* (its other end free), or a junction u with its parent stretch R and two branches below it; R runs from u towards the root of the tree |
| height | 0 for an end stretch; a junction is one more than the taller branch |
| \|N\|, w(N) | nodes on the stretches of the branch N (junctions not counted); nodes of its parent stretch |
| piece, block, cut edge | a stretch or one of two parts of it; a block is a piece or a junction; a cut edge is a tree edge between two blocks |
| line, boundary | the blocks placed side by side in an order, each as long as its number of nodes (0 for a junction); a boundary is where two neighbours meet |
| pinned, free, unused | an end node meant for the bottom or top of its block; for anywhere inside; on no cut edge |
| root on top at t, open gap | the branch's root (far end of its parent stretch) is the top of its block, at position t; every cut edge across the gap just above that block has a free end |
| place, depth | position among the nodes of one colour, from the bottom; from the top |

## 1. Theorem

Let T be built from one branch of height H ≥ 1, let ℓ be the fewest nodes on an end stretch, and let e ≥ 1. Suppose

1. every parent stretch has at most ℓ / (100·8^H) nodes;
2. if a branch of a junction is itself a junction, its parent stretch has at least 8 times as many nodes as the one above;
3. at every junction the two branches satisfy |bigger| ≤ 2.9 |smaller|;
4. every parent stretch has at least 2^H (320 e + 1200) nodes;
5. no stretch has three bare spine nodes in a row, or 15 letters in a row all 1 and 3, or 0 and 2 in turn; and in every
   initial part of every stretch the two colours differ by at most e.

**Then T has an α-labelling.** (With H = 3 and e = 5 the parent stretches have at least 22,400 nodes and the end
stretches are of the order of 10^11 nodes. No attempt was made to lower this.)

## 2. A rough labelling

A **rough labelling** puts the blocks of the tree on the line in some order and gives **each boundary its own cut
edge**, with the edge's two blocks on the two sides of it, and the boundary **exactly halfway** between the edge's two
points. A pinned point is the bottom or top of its block; a free point is inside its block; a junction's point is its
own position.

Lengths are the node counts. Let w_min and W be the fewest and most nodes on a parent stretch, μ = w_min / 20, and for a
branch N let m(N) = μ + (sum of w over the junctions above N). Pos(N) is the set of t in [0, |N|] for which N has a rough
labelling with root on top at t, such that

* (a) the gap above the root's block is open;
* (b) every pinned–pinned edge joins a junction to the block next to it;
* (c) no piece has two free ends on cut edges, and two pinned ends of one piece are at opposite rims;
* (d) every free point is at least m(N) inside its block, and every piece is at least μ long.

**End stretch**, length s. For t = s use one piece. Otherwise cut it into A = [0, t], with the root on its top, and
B = [t, s], joined across the boundary t.
If t > s/2, B's cut end is pinned at s and A's cut end is free at its mirror image 2t − s. If t < s/2, A's cut end is
pinned at 0 and B's cut end is free at its mirror image 2t. B's other end is unused. (a)–(c) hold; (d) holds unless t is
within m of 0, s/2 or s. So the part of [0, s] missing from Pos has length β ≤ 4m.

**Junction** u with parent stretch R (length w) and branches P, F. Take P with root on top at t ∈ Pos(P), in block A.
Take F with its root free at a point x (below). Insert u (length 0) and then R just above A, and put the whole line of F
above the line of P, or below it. New edges:

* A–u and u–R: all points are at t, on the boundaries. Pinned–pinned, neighbouring blocks.
* u–(root of F), on the boundary between P's line and F's: u pinned, F's end free at the mirror image of u, which is
  x = |P| − t + w (F above) or x = |F| − t (F below).

The old edges of P across the gap above A now cross a gap widened by w. Each has a free end (a), which moves by at most
w. Its boundary stays, or goes above R if it was that gap. No other edge moves relative to its boundary. So every
boundary has one edge, centred.

The new root is the unused far end of R, on top of R, at z = t + w (F above) or |F| + t + w (F below).

* (a) across the gap above R are the old edges, with free ends, and, if F is above, u–(root of F), whose F end is free.
* (b) the two new pinned–pinned edges are as stated; later insertions go above the root's block, so never between them;
  F's line is never inserted into.
* (c) A: its end on u is pinned at the top, and its other end is free, or pinned at the bottom (end stretch with
  t < s/2, or A a parent stretch), or unused. R: near end pinned at the bottom, far end unused now. F's root block: the
  root end is free and the other end is pinned or unused.
* (d) each free point of P moved by at most w, and m(P) = m(Z) + w, where Z is the new branch. Those of F did not move.

**The free root of F.** If F is an end stretch, take it as one piece; its other end is unused, and x can be any point at
least m(F) from the ends. If F has a junction and t' ∈ Pos(F), take x = t' − w(F)/2: the middle of the root's block,
whose near end is pinned. By 1 and 2, m(F) ≤ w(F)/20 + w(F)/7 < w(F)/2.

**Pos is never empty.** Let S ≤ B be the lengths |X|, |Y| of the two branches, so |Z| = B + S + w.

| P | F goes | z | x | z covers |
|---|---|---|---|---|
| small | above | t + w | S − t + w, in the big one | (w, S + w) |
| big | below | S + t + w | S − t, in the small one | (S + w, 2S + w) |
| big | above | t + w | B − t + w, in the small one | (B − S + 2w, B + w) |
| small | below | B + t + w | B − t, in the big one | (B + w, B + S + w) |

Rows 1 and 2 give (w, 2S + w), rows 3 and 4 give (B − S + 2w, |Z|), and these overlap since B ≤ 2.9 S and w < 0.1 S. A
z above w is lost only if in its row t or x is not available, and t and x are z shifted or reflected. So

β(Z) ≤ 4 (β(X) + β(Y)) + 2 (c(X) + c(Y)) + 3W,

where c is the length of [0, |F|] with no free root: c ≤ 2m(F) for an end stretch and c ≤ β(F) + w(F) for a junction,
the β(F) being counted in the first term (4 β covers it: each branch is P in two rows and F in two rows). By 1,
m ≤ 1.2 W on every branch, so c ≤ 3W beyond β, and β ≤ 5W for end stretches. Hence at height h,
β ≤ 8·β(height h − 1) + 19 W, so β ≤ 8^(h+1) W ≤ 0.08 ℓ. ∎ (of: the whole tree has a rough labelling with (a)–(d).)

## 3. From rough to real

**Cut.** Cut each end stretch that is in two pieces at the letter boundary nearest to the rough cut. Every block then
has n_b nodes with |n_b − λ_b| ≤ 2 (junction: n = 1, λ = 0). With K blocks, the nodes below any boundary, M, differ from
its rough position by at most 2K.

**Stacking.** Label every block alone by an α-labelling and move its places of each colour up by the number of nodes of
that colour in the blocks below. A block with N nodes below and n of its own then uses the edge sums N, …, N + n − 2. So
the whole is an α-labelling **exactly when the cut edge of the boundary with M nodes below has sum M − 1**.

**The sum condition.** For a node on place p of its colour in a block with N nodes below, let ζ = N + 2p + 1, and let D
be colour 0 minus colour 1 among the nodes below the block. Its final place is (ζ − 1 ± D)/2, the sign by its colour.
The two ends of an edge have different colours, so the edge x–y has sum M − 1 exactly when

> ζ_x + ζ_y = 2M ∓ (D_x − D_y).

|D_x − D_y| counts only blocks between x and y, **however many the edge skips**, and is at most E = the sum over all
blocks of |colour 0 − colour 1|.

**Choosing the end places.** Every cut edge has a pinned end.

* *Pinned–pinned* (b): a junction and the neighbouring block. The junction is on place 0 of its colour, and the sum
  condition reads *depth of the lower end = place of the upper end*. So the other node takes depth 0 (if below) or
  place 0 (if above).
* *Pinned–free*: give the pinned end place 1, or depth 1, from its rim (a junction: place 0). Then ζ is within
  3 + (that block's colour difference) of the rough pinned point v. The condition gives the other end's place q. The
  rough free point is 2b − v, at least μ above the bottom lo of its block, so

  ζ_y − N_y = 2M ∓ (D_x − D_y) − ζ_x − N_y ≥ μ − 8K − 3 − 2E.

  This is at least 11 because μ ≥ 8K + 2E + 20 (below), so q ≥ 5. The same count from the top gives q ≤ (size of the
  colour) − 6.
* *Unused ends*: in a piece whose other end has its place, place or depth 1 from the far rim; otherwise any.

**Each piece now meets Statement D.** By (c) and the choices, one of its two end spine nodes is on place or depth 0 or 1,
and the other, counted from the same end, is at least 5 (it is free, or pinned at the opposite rim, or unused). So the
smaller is at most 4, if it is 0 the larger is at least 5, and two on one colour differ. Its colour difference is at most
2e (a piece is the difference of two initial parts). It has at least μ − 2 ≥ 100 nodes, so by 5 it is mixed, and a mixed
stretch is never excluded by D's count mod 2. So D labels it.

**The numbers.** A tree of height H has K < 4·2^H blocks, and E ≤ K (2e + 1). So
8K + 2E + 20 < 4·2^H (4e + 10) + 20 ≤ 2^H (16 e + 60), and by 4, μ = w_min/20 ≥ 2^H (16 e + 60). ∎

## 4. Checks

`sh src/lobster/longarms8/run.sh`. They test the steps, not the theorem at full size (too large to label).

* [`places.py`](longarms8/places.py): trees at the theorem's sizes (up to 10^12 nodes, heights 1 to 3), rough
  labelling by the rule, rounded cuts, random colour splits up to the bound: every cut edge's end places solved in
  integers, 0 of 12,980 out of range, pinned–pinned edges exact. **Control:** with pieces of one colour only, hundreds are
  out of range, as they must be. (200 times the bound does not fail: typical margins are far above the worst case.)
* [`ride.py`](longarms6/ride.py) builds and checks the rough labellings to height 6.
* [`realize.cpp`](longarms6/realize.cpp): whole real trees labelled and tested at heights 2 and 3, with parent
  stretches larger than condition 1 allows.

## 5. Not covered

Parent stretches of comparable length to what is below (condition 1); lopsided junctions; junctions of four or more
paths; bare or colour-biased stretches. **Prior work:** as on page six; not found in what we have read.
