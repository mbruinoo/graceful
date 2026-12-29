# From rough to real, with numbers: three long stretches take their far end on every place

**Found.** Take three long [lobster](../../GLOSSARY.md#lobster) stretches at one node, at least 210,000 nodes in all,
none shorter than a tenth of the whole, each mixed and balanced between the two colours. Then there is an
[α-labelling](../../GLOSSARY.md#alpha-labelling) with the far end of any one of them on **every** place of its colour.
This rests on a lemma that turns a [rough labelling](LONG_ARMS_3.md#1-rough-labelling) into a real one with explicit
numbers (§1), so page three's sketch is no longer needed.

It also repairs page five. There the places near the two ends were left to page two, which needs a colour condition on
the other two stretches that page five did not state. §3 covers those places with two block orders and no such
condition.

**Status.** A written proof (§1, §4) on top of two computer certificates (§2, §3) and Statement D (README §43.4,
**Proved**, computer-assisted). No referee and no reader B yet. The certificates are each checked by a second program,
in floating-point linear programming.

![the two block orders that reach the end places](../../figures/long_arms7_ends.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, piece, cut edge | a path with its hairs; a piece is a segment of it; a cut edge joins two pieces, or a piece and a junction node | |
| block | a piece, or a junction node alone | 3 stretches cut in two and 1 junction: 7 blocks |
| line, boundary | blocks side by side in a chosen order, each as long as its share; a boundary is where two meet | |
| point of a cut edge | where each of its two end nodes is meant to sit, inside its block | |
| pinned, free, unused | a piece's end node at the bottom or top of its block; or anywhere inside; or on no cut edge (a tip) | |
| margin μ | every free point is at least μ inside its block | μ = 0.01: one hundredth of the whole line |
| place, depth | position among the nodes of one colour, counted from the bottom; from the top | |
| E | the colour imbalance: add up, over all blocks, the difference between its two colour counts (a junction counts 1) | |
| mixed | the middle letters are not all 1s and 3s, and not 0 and 2 in turn; no three 0s in a row | |

## 1. The lemma

**Rough labelling.** K blocks with lengths λ (0 for a junction) stacked on a line in some order; one cut edge for each
boundary, with its two ends on the two sides, such that the boundary is **exactly halfway** between the edge's two
points. Every free point is at least μ inside its block. Also:

1. an edge with both ends pinned joins neighbouring blocks, or two pieces with only one junction between them;
2. no piece has two free ends that are both on cut edges (so it has a pinned end, or an unused end that we can pin);
3. two pinned ends of one piece are at opposite ends of its block (one at the bottom, one at the top).

**Lemma.** Take a tree made of pieces and junctions joined by these cut edges, with each piece a mixed lobster stretch
of at least 26 nodes, its node count within Δ of Lλ. If

> **L μ ≥ 4KΔ + 2E + 20**

then the tree has an α-labelling. Moreover, let z be an unused tip in a piece whose other end is pinned, with rough
point τ at least μ inside the block. Then z can be given any one place t with |2t + 1 − Lτ| ≤ 1.

**Proof.** Label each block alone by an α-labelling and move its places of each colour up by the number of nodes of
that colour below it. Inside a block with N nodes below and n of its own, the edge sums are N, …, N + n − 2. So the
whole is an α-labelling exactly when the cut edge of the boundary with M nodes below it has sum **M − 1**.

For a node on place p of colour c in a block with N nodes below, let ζ = N + 2p + 1 (roughly its height in nodes). Let D
be (colour 0 minus colour 1) among the nodes below the block. Its place in the whole labelling is (ζ − 1 ± D)/2, sign
by colour. So the edge x–y has sum M − 1 exactly when

> ζ_x + ζ_y = 2M ∓ (D_x − D_y), and |D_x − D_y| ≤ E.

This is the rough condition "halfway", with an error. Let M and N be the real node counts and Lb, L·lo their rough
values; they differ by at most KΔ.

*Pinned and free.* Put the pinned end on place 1, or depth 1, from the pinned side. Then ζ_x is within 3 + (that
block's imbalance) of L times its rough point. The equation gives y's place q, an integer. Using y's rough point
w = 2b − u ≥ lo + μ:

ζ_y − N_y = 2M − ζ_x ∓ (D_x − D_y) − N_y ≥ Lμ − 4KΔ − 3 − 2E ≥ 11 ,

so q ≥ 5; the same count from the top gives q ≤ (size of the colour) − 6.

*Free and free.* First put x on the place nearest its rough point; then the same.

*Pinned and pinned.* The blocks are neighbours or have one junction between, and the sum condition reads
depth of the lower end + (−1, 0 or 1) = place of the upper end. Take both in {1, 2}; next to a junction both are 0.

*The unused tip.* t = q + (nodes of its colour below), and Lτ is inside the block by Lμ; the same count gives
5 ≤ q ≤ size − 6.

*Each piece* now has one end node within 4 of an end of its colour (place or depth 0 to 2), and the other, counted from
the same end, at least 5: either it is free (5 ≤ q ≤ size − 6), or pinned at the opposite end. Statement D labels it (a
mixed stretch is never excluded by its count mod 2). Unused ends with no role are given any allowed place. ∎

This is page three's lemma with the constants written in. The stacking is Kotzig's joining rule (1973, Lemma 5).

## 2. Inner positions (page five's certificate)

For all shares s, a, b of the three stretches, each at least 0.1, and every τ from 0.05 to 0.95, there is a rough
labelling with each stretch in two pieces and the tip of s at τ. It is page five's
[`c10.json`](longarms5/c10.json): 2,354 cells, 551 block orders. [`check.py`](longarms7/check.py) finds its margin:
**μ = 0.00156** (of the whole line), K = 7.

## 3. End positions (new)

For the same shares there is a rough labelling with a piece s0 of s, at least 0.06 long, **lowest on the line**, its
linked end pinned at its top. Its tip is then on no cut edge and sits in the bottom block, where nothing is below: it
can take **every** place from 0 up to (size of its colour in s0) − 6, directly by Statement D, with no error at all.

Two block orders are enough for all shares ([`bottom.py`](longarms7/bottom.py), 80 cells; [`bottom.json`](longarms7/bottom.json);
checked by `check.py`): **μ = 0.0109**, K ≤ 6. Naming a the shorter of the other two:

| | blocks, lowest first | pieces |
|---|---|---|
| order 1 | s0, u, a, b | no cut; needs a clearly shorter than b |
| order 2 | s0, s2, b2, u, b1, a | s and b cut in two |

Turning a labelling inside out (place ↔ depth) gives the top places.

## 4. What follows

**Theorem A (three stretches, every place).** Three mixed lobster stretches joined at a node u, n ≥ 210,000 nodes in
all, each at least n/10. Suppose every initial part of each stretch, read from u, has colour counts differing by at most
n/25,000, and no 50 letters in a row anywhere are all 1s and 3s, or 0 and 2 in turn. Then the far end of any one stretch
can be put on every place of its colour by an α-labelling.

*Proof.* L = n − 1, λ = node counts / L. Cut at a letter boundary: Δ ≤ 3. Then E ≤ n/2000, every piece has at least 300
nodes (so is mixed), and Lμ ≥ 4KΔ + 2E + 20 for both certificates. Let s be the chosen stretch and t the place. Places
with 2t + 1 between 0.05 L and 0.95 L: §2 at τ = (2t + 1)/L, and the lemma. Places below about 0.029 L: §3 directly.
Places near the top: §3 turned inside out. The ranges overlap. ∎

**Theorem B (page five's join, repaired).** Let Y be as in Theorem A, rooted at the far end of one stretch, X any tree
of three long arms ([page two](LONG_ARMS_2.md)) rooted at the end of one, and R a mixed stretch of at least 32 nodes.
Join a new node u to R, to the root of X and to the root of Y. Write r and o for a tree's node counts on its root's
colour and on the other. If o(X) ≤ r(Y) + 3, the tree has an α-labelling, and the far end of R can be given every place
up to about the size of its colour in R.

*Why.* Page five §2's order: R, then u with the start of X, then the rest of X, then Y, which asks Y for its root on
place o(X) − 4. Theorem A gives every place. X is asked only for what page two gives any three long arms. ∎

**Page six.** Its rough labellings meet conditions 1 to 3, so the lemma applies to them with their own μ and K.

## 5. Checks

`sh src/lobster/longarms7/run.sh`.

* `check.py`: both certificates, sharing no code with the programs that made them.
* [`make.py`](longarms7/make.py) and `build.cpp` build a real tree from the certificates, label it and test the labelling
  from the definition, including that the tip is on the asked place: 100 random trees of 20,000 nodes (random shares,
  random places, a third of them at or near the ends), 100 right; single cases of 40,000 nodes on places 0 and last;
  three of 210,000 nodes (places 0, middle, one below the top; about 3 minutes each, run once).
* **Controls that must fail** ([`control.py`](longarms7/control.py)), all of which do: order 1 searched at a = b; a
  certificate with two boundaries exchanged; a certificate asked for a place it was not made for.

The trees built have nearly balanced pieces (imbalance a few nodes); the bound on E was not stressed.

## 6. What this does not do

Stretches under a tenth; colour-biased stretches; bare legs; smaller n (210,000 comes from the worst margin of §2 and is
far from what the programs need). Junctions two deep with equal lengths stay open.

## 7. Prior work

Method: relaxation and joining as on pages three and five; pieces by README §43.4; the joining rule of Kotzig 1973.
Covering a parameter range by convex cells is routine. No new literature search.
