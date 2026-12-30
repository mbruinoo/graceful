# A lopsided junction inside a balanced tree

**Found.** Take any tree of [page eight](../../notes/proofs/long_arms_8_B_29dec.md)'s theorem (long lobster stretches
joined three at a time, to any height) and let some of its junctions be **lopsided**: one branch a single stretch S, the
other a junction over two much longer stretches. The tree still has an [α-labelling](../../GLOSSARY.md#alpha-labelling),
**with no bound on how many times the big branch outweighs S**. The reason is that page eight never asks *which* places
a branch's root can take, only how much length is missing; a lopsided junction misses at most 16 parent stretches.

**Status:** §§1-3 **Proved** (computer-assisted through Statement D; README §43.10; the text to cite is
[reader B's file](../../notes/proofs/long_arms_15_B_29dec.md)). §4 is a lead (measured, not proved).

![a lopsided junction inside a tree of balanced ones](../../figures/long_arms15.png)

It rests on page eight (§§ cited as [8]), the three-piece stretch of
[page twelve](../../notes/proofs/long_arms_12_B_29dec.md) and, for the new order, the picture on
[page thirteen](../../figures/long_arms13.png). §§1-3 below do not rely on [page fourteen](LONG_ARMS_14.md): the rows
are redone here for any parent stretches.

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, junction, branch, parent stretch, root, height, rough labelling, (a)-(d), root on top at z, root free | as in [8] §§0-2 | |
| N, lopsided | a junction whose branches are a single end stretch S and a junction B over two end stretches | |
| X, Y | B's two stretches, X the longer; also their lengths | |
| w, v | lengths of N's and of B's parent stretch (v ≥ 8 w by condition 2) | 6,080 and 48,640 |
| m(N), μ | [8]'s margins; here m(N) ≤ w/5 | |
| M | 1.4 v | |
| σ | S + w, the room an insertion takes | |
| row | one order of stacking two branches | "B first, S above" |
| β(N) | the length of [0, \|N\|] where the root cannot be put | |

## 1. Theorem

Let T be as in [8] §1, or three such branches joined at one node ([top node](../../notes/proofs/top_junction_B_29dec.md)),
except that at some junctions N = (S, B), B = (X, Y), with all of S, X, Y end stretches, condition 3 (the 2.9) is **not**
asked at N, and instead, with v the nodes on B's parent stretch,

> 2 S + 6 v ≤ X − Y ≤ Y − 2 S − 6 v.

Conditions 1, 2, 4, 5 are unchanged; S counts among the end stretches in ℓ. Above N, condition 3 is asked
as usual, with |N| counted as in [8]: the nodes on all of N's stretches. **Then T has an α-labelling.**

**The ratio is free.** S is bounded below only (S ≥ ℓ ≥ 100·8^H W). Y may be a million times S, and X = 1.5 Y. So
|B| / S has no upper bound, although ℓ counts S: ℓ is a *fewest*, and nothing asks another stretch to be near it.

## 2. The rows of N

N has height 2. We show β(N) ≤ 16 v with all of [8]'s (a)-(d) and margin m(N).

**2.1 An end stretch s with room σ** (σ = 0: no room asked). Root on top at t; used whole, in two pieces ([8] §2.2) or
in three (page twelve; the root's piece has length M). It is then the first branch of a join with parent stretch v, after
which its cut edge must still be able to move by σ.

| shape | pieces from the bottom | used for t in | depth of the free point after both moves |
|---|---|---|---|
| two, low | t, s − t | [M, (s − σ − M)/2] | ≥ s − 2t − v − σ ≥ M − v |
| two, high | s − t, t | [(s + M)/2, s − v − σ − M] | ≥ s − t − v − σ ≥ M |
| three | t − M, M, s − t | [3M + v + σ, s − 2M − v − σ] | ≥ M |

With σ = 0 read [M, (s − M)/2], [(s + M)/2, s − M], [3M, s − 2M]. For s long against σ and v the three ranges overlap,
so they give **every t in [M, s − M − v − σ]** (σ = 0: in [M, s − M], and t = s). All depths are at least
M − v = 0.4 v ≥ 3.2 w, more than the m(N) + w ≤ 1.2 w that B must keep.

**2.2 B with room σ.** B is [8]'s join (§2.4) of P (§2.1, root on top at t) and F set free at q: F's line above P's
(root of B at z = t + v, q = P + v − t) or below (z = t + v + F, q = F − t). The edges crossing the gap just above B's
parent stretch R_B are P's (one) and, if F is above, the edge from the junction to F's root.

| row | P, F | F goes | z covered | q lies in |
|---|---|---|---|---|
| b1 | Y, X | below | [X + v + M, X + Y − σ − M] | [X − Y, X − M] |
| b2 | Y, X | above | [M + v, Y − σ − M] | [2v + σ + M, Y + v − M] |
| b3 | X, Y | above | [X − Y + 2v + σ + M, X − σ − M] | [2v + σ + M, Y − σ − M] |
| b4 | X, Y | below | [Y + v + M, 2Y + v − M] | [M, Y − M] |

In each row t is in the range of §2.1 and q is at least M from both rims of F; where F is above (b2, b3), q ≤ F − σ − M,
so F's free point can move up by σ too. The rows overlap: b2 meets b3 because X − Y ≤ Y − 2S − 6v; b4 starts before b3
ends because X − Y ≥ 2S + 6v, and ends after b1 starts because X − Y ≤ Y − 2M; b1 ends at |B| − v − σ − M, where
|B| = X + Y + v. Hence:

* with σ = S + w: B's root on top at **every z in U = [M + v, |B| − σ − v − M]**, with room σ;
* with σ = 0: at **every z in U₀ = [M + v, |B| − v − M]**, and at z = |B| (Y whole, X free below at q = X − Y).

**2.3 N, three rows.**

**S inside B** (new). Take z_B ∈ U and B as above with room σ; take S in two pieces with its root on top at t = v/2.
Put into the gap just above R_B, from the bottom: S's root piece A (length v/2), the junction u, N's parent stretch R,
S's other piece C. Join A's top to u, u to R's bottom, and u to B's root, now set free inside R_B.

* A–u and u–R have two pinned ends and join a junction to its neighbour: (b).
* u–(B's root) is centred on the top of R_B; u is v/2 above it, so the free point is v/2 below it, the middle of R_B.
  R_B's lower end stays pinned at its bottom (the edge to B's junction): (c), (d).
* S's cut edge (A's bottom to C) takes the boundary above R. Its free end moves up by w; its depth stays
  ≥ S − v − w.
* B's edges that cross the insertion: P's cut edge takes the boundary at the top of C, so its free end moves up by σ
  inside its own piece; the edge to F (if above) keeps its boundary at the top of P's line, which has moved up by σ, so
  F's free point moves up by σ. This is the room of §2.2. A three-piece P has a second cut edge whose boundary is below
  the insertion; its free end moves down by σ, and §2.1's three-piece range leaves depth ≥ M there.
* Five new or re-placed boundaries (above R_B, A, u, R, C) receive five edges (u–B's root, A–u, u–R, S's, P's). Every
  edge crossing a boundary above R has a free end: (a).

The root is at z = z_B + v/2 + w: **every z in [M + 1.5 v + w, |B| − S − M − v/2]**.

**B first, S above** ([8] §2.4). z = z_B + w with z_B ∈ U₀; S is one block, free at q = |B| + 2 w − z:
**every z in [|B| − S + 2 w + m(N), |B| − v − M + w]**.

**S first, B below** ([8] §2.4). S has its root on top at t ∈ [1.2 w, S − 1.2 w] and z = |B| + w + t (§2.1's three
shapes with σ = 0, and w, the parent stretch of this join, in the place of v). B is free at q = |B| − t inside R_B: B
with its root on top at some z_B just above q, and the root's point moved down to q ([8] §2.3: the root is on no edge). For t ≤ v/2 take B at z = |B|; for t ≥ 3v take it at q + v/2 ∈ U₀. So **every z in
[|B| + w + 3v, |N| − 1.2 w]** (and in [|B| + 2.2 w, |B| + w + v/2]).

**2.4 Count of the loss.** Missed at most: [0, 4v], (|B| − S − 2v, |B| − S + v), (|B| − 3v, |B| + 4v), (|N| − 2v, |N|].
**β(N) ≤ 16 v.** ∎

**2.5 Into page eight's recursion.** [8] §2.5 bounds β on branches of height h by b_h ≤ 8^(h+1) W − 3W, W the most
nodes on a parent stretch, and needs of a branch only β and, for a free root, c ≤ β + w/2. For N, of height 2,
b_2 = 509 W; we have 16 v ≤ 16 W, and N's free root is obtained as in [8] §2.3 (B and S need no new case). The margins
agree: by condition 2 the parent stretches above N add to at most w/7, so m(N) ≤ w/20 + w/7 < w/5. So every step above N
is page eight's (or the top node's) unchanged, with any number of lopsided junctions, side by side. ∎

(Lengths versus nodes, junctions counting 0 or 1: X, Y, S, v are stretches, counted exactly; the rest is [8] §2.1.)

## 3. From rough to nodes

[8] §3 applies word for word: cut at letter boundaries, stack, give the end nodes their places, label each piece by
Statement D. It needs three things of the rough labelling.

* **Free points at least μ from their rims, pieces at least μ long:** §2 (the shortest piece is A or M, at least v/2).
* **The count.** N has at most 11 blocks: X or Y as first branch in up to three pieces, the other one, S in up to three,
  and four junction and parent blocks. [8] counts a branch of height 2 as up to 14. So K < 4·2^H and E ≤ K(2e + 1) are
  unchanged (at the top node: N has 11 ≤ b(2) = 12, [top node](../../notes/proofs/top_junction_B_29dec.md) §3).
* **Cuts.** A stretch in three pieces is cut twice, each cut within 2 nodes of the rough place; a piece's length is
  off by at most 4 and the number of nodes below any boundary by at most 2K, as used in [8] §3.
* **Ends.** In the new order no piece gets two free ends or two pinned ends at the same rim: A is pinned at both rims,
  R at the bottom and at the root, R_B has its lower end pinned and its root free. So the places asked of Statement D
  are of [8]'s kinds. ∎

## 4. Lead: with S very short, no condition on X − Y (measured, not proved)

If S ≤ ℓ′/(100·8^H), where ℓ′ is the fewest nodes on the *other* end stretches, then a loss of a few S is as harmless
as a loss of a few W. With X and Y only comparable (X/Y from 1 to 2.9), the union of the ranges of the same rows misses
at most 2.2 (S + w) on 400 random sizes ([`measure.py`](longarms15/measure.py); 1,200 of 1,200 sampled points of the
union built). If so, the condition of §1 can be traded for "S tiny". The interval argument is not written.

**B any branch** (several lopsided junctions, one above another) is **open**. Where it sticks: when F is itself a
junction, its free root sits in its parent stretch, which is far shorter than S, so it cannot move by σ; rows with such
an F above are lost. Under "S tiny" what must be shown is that B, with room σ, still misses little.

## 5. Checks

`sh src/lobster/longarms15/run.sh` (about 3 minutes).

| what | result |
|---|---|
| the rows of §2.3, exact fractions, (a)-(d) re-checked; v/w = 8 to 1,000; 300 junctions | 13,941 of 13,941 places outside the four holes built ([`rows15.py`](longarms15/rows15.py)) |
| control: X − Y = S/2 | 131 places of 1,399 missed |
| control: X = 3 Y | 159 of 1,400 missed |
| N = (64, (620, 420)) at v = 8 w, one root place for each row; real trees | 100,176, 100,174 and 100,186 nodes, exact α-labellings tested from the definition |
| control: two cut edges' boundaries exchanged | not realized |
| a lopsided junction under another junction ([page fourteen](LONG_ARMS_14.md) §5) | 125,854 nodes, exact α-labelling |

**Not tested at the theorem's own sizes.** The smallest such tree with a lopsided junction has S of at least 311 million
nodes (condition 4 gives w ≥ 6,080, v ≥ 8 w, and condition 1 S ≥ 6,400 v), far past 60 million. The trees above use
the parent ratio v = 8 w of condition 2 (page fourteen's tree does not) but end stretches far below condition 1.

## Method and prior work

Kotzig 1973, Lemma 5, for stacking; labelling the pieces by Statement D (README §43.4); putting one branch inside the
other was suggested in the helm's brief. Prior work as on [page six](LONG_ARMS_6.md#7-prior-work); no new search.
