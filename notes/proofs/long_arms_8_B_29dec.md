# Junctions on junctions to any height (reader B, one file: two theorems, the second in §7)

**Result.** Take long lobster stretches and join them three at a time, to **any height**, under the five conditions of
§1. The tree has an [α-labelling](../../GLOSSARY.md#alpha-labelling), so it is graceful. The stretches are cut into at
most two pieces each, labelled with their ends on asked places (README §43.4) and stacked by the joining rule of Kotzig
(1973, Lemma 5); a "rough" version of the stacking, in which only lengths matter, is written down by one rule that never
runs out of places.

**Reader B's check: passed** (29 Dec 2026; §6). Computer-assisted through Statement D only. **Status: Proved**
(set by the helm, 29 Dec 2026; README §43.10). This paragraph is about the first theorem (§§1–6). **Theorem 2** (§7, added
later): reader B's check passed (§8); **Proved**, computer-assisted through Statement D (set by the helm, 29 Dec 2026).

![the rule that joins two branches](../../figures/long_arms6_rule.png)

## 0. Words and named inputs

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, letter | a lobster written along its spine: 0 = bare spine node, 1 = with a leaf, 2 = with a leg of 2 nodes, 3 = with a node carrying two leaves; a letter x has x + 1 nodes | 3 1 0: 7 nodes |
| junction | one node joined to end spine nodes of three stretches | three paths at one node |
| branch, parent stretch | a branch is one **end stretch** (its other end free), or a junction u with its **parent stretch** R and two branches below it. R runs from u towards the root | u, R, and two end stretches |
| root | of a branch: the end spine node by which it hangs (end stretch: that end; otherwise the far end of R) | |
| height | 0 for an end stretch; a junction is 1 + the taller of its two branches | three paths at one node: 1 |
| \|N\|, w(N) | nodes on the stretches of the branch N (junctions not counted); nodes of its parent stretch | |
| colour, place, depth | two colours, every edge joins two different ones; places 0, 1, 2, … on each colour, from the bottom; depth = (nodes of the colour) − 1 − place | |
| α-labelling | places as above such that the n − 1 edge sums are 0, …, n − 2, once each | path a b c: a, c on 0, 1, b on 0 |
| piece, block, cut edge | a stretch or one of two parts of it; a block is a piece or a junction; a cut edge is a tree edge between blocks | |
| line, boundary | the blocks in an order, side by side, each as long as given (0 for a junction); a boundary is where two neighbours in the order meet | |
| pinned, free, unused end | an end spine node meant for the bottom or top rim of its block; for a point inside the block; on no cut edge. A junction counts as pinned | |
| crosses | an edge crosses a boundary if its two blocks are on the two sides of it | |

**Input 1, Statement D** (README §43.4, **Proved**, computer-assisted), quoted from
[`lobster_deg3_27dec.md`](lobster_deg3_27dec.md):

> Take a lobster in which every spine node, the two ends included, carries at most one branch, no node has more than 3 edges and no three bare spine nodes follow each other, with n ≥ 22
> nodes. Ask for the first spine node on place p of its side and the last one on place q of its side (two different places,
> if that is the same side), where the smaller of p, q is at most 4, and, if the smaller is 0, the larger is at least 5.
> Then some α-labelling does it, unless the count mod 2 with forcing (§2) excludes the pair, or the lobster is one of these
> two: [of 22 and 25 nodes]. […] The same holds if p and q are both counted from the top of their sides.

(A side is a colour. Every piece below has more than 100 nodes, so the two exceptions never occur.)

**Input 2, Lemma 1 of the same file** (proved there by hand):

> If a word of class D with at least 6 letters has an excluded pair, then its inner letters are all 1 or 3, in any order, or
> they are 0 and 2 in turn.

(An inner letter has at least 3 letters before it and 3 after it.)

Nothing else is used. The joining rule and the two counting facts are proved below.

## 1. Theorem

Let T be one branch of height H ≥ 1 (so T is a tree with nodes of at most 3 edges). Let ℓ be the fewest nodes on an end
stretch and e ≥ 1 a number. Suppose

1. every parent stretch has at most ℓ / (100·8^H) nodes;
2. if a branch of a junction is itself a junction, its parent stretch has at least 8 times as many nodes as the parent
   stretch of the junction above it;
3. at every junction the two branches N₁, N₂ satisfy max(|N₁|, |N₂|) ≤ 2.9 · min(|N₁|, |N₂|);
4. every parent stretch has at least 2^H (320 e + 1200) nodes;
5. in every stretch there are no three 0s in a row, no 15 letters in a row all from {1, 3}, no 15 letters in a row that
   are 0 and 2 in turn; and in every initial part of every stretch the numbers of nodes of the two colours differ by at
   most e.

**Then T has an α-labelling.**

(Such stretches exist: 2 1 1 repeated satisfies 5 with e = 1. With H = 3, e = 5 the parent stretches have at least
22,400 nodes and the end stretches about 10^11. No attempt was made to lower this.)

By 5 any run of consecutive letters of a stretch has colour difference at most 2e (it is the difference of two initial
parts).

Notation. w_min and W are the fewest and most nodes on a parent stretch, μ = w_min / 20, and for a branch N inside T,
**m(N) = μ + (sum of w over the parent stretches of the junctions above N)**. "Above" means on the way to the root of T.
By 2 those parent stretches shrink by a factor of 8 or more going up, so their sum is at most 8W/7, and
**m(N) ≤ W/20 + 8W/7 < 1.2 W**.

## 2. Rough labellings

### 2.1 What is asked

A **rough labelling** of a branch N puts its blocks on a line in some order, piece lengths being positive real numbers
adding to |N| (junctions have length 0), and gives **each boundary its own cut edge**, one that crosses it, such that the
boundary is **exactly halfway** between the edge's two points. A junction's point is its position; a pinned end's point
is a rim of its block; a free end's point is inside its block. The root of N is on no cut edge of N.

From here to the end of §2, and in §7, |N|, S and B are **lengths** (a junction counts 0; in nodes it counts 1). The two counts
differ by less than 2^H, and by condition 4 every w is at least 1520·2^H, so every inequality used below has room for it.

"**N with root on top at t**" means: the root is at the top rim of its block, at position t, and

* (a) every cut edge that crosses the boundary just above the root's block has a free end;
* (b) every cut edge with two pinned ends joins a junction to the block next to it in the order;
* (c) no piece has two free ends on cut edges, and if both ends of a piece are pinned, they are at opposite rims (the
  root counting as pinned at the top);
* (d) every free point is at least m(N) from both rims of its block, and every piece is at least μ long.

(If the root's block is the last one, (a) says nothing.)

### 2.2 An end stretch

Length s = |N|, root on top at t.

* t = s: one piece.
* Otherwise two pieces, A = [0, t] holding the root on its top, and B = [t, s] above it, with their cut edge on the
  boundary t. If **t > s/2**: B's cut end is pinned at s, A's cut end is free at 2t − s. If **t < s/2**: A's cut end is
  pinned at 0, B's cut end is free at 2t. The other end of B is unused.

The boundary is halfway in both cases. (a) the one edge has a free end; (b) there is no pinned–pinned edge; (c) holds.
(d): for t > s/2 it asks (s + m)/2 ≤ t ≤ s − m, for t < s/2 it asks m ≤ t ≤ (s − m)/2, where m = m(N); the pieces are
then at least m ≥ μ long. So the set **G(N)** of places reached contains [m, (s−m)/2], [(s+m)/2, s−m] and s, and the
part of [0, s] not reached has length at most **3m**.

### 2.3 A free root

For a branch F used as the second branch below we need F with its root **free** at a point x of its line, with (b), (c),
(d). Let **Fr(F)** ⊂ [0, |F|] be the set of x reached as follows, and c(F) the length of [0, |F|] not reached.

* F an end stretch: one piece, the root at x, any x ∈ [m(F), |F| − m(F)]. Its other end is unused. c(F) ≤ 2 m(F).
* F with a junction and parent stretch of length w = w(F): take F with root on top at x + w/2, for x + w/2 ∈ G(F) (G is
  defined in 2.4), and move the root's point from the top of its block to the middle. The root is on no edge of F, so
  nothing else changes. It is then w/2 from both rims, and w/2 > m(F): by 2 the parent stretches above F add up to at
  most w/7, and μ ≤ w/20. A point x of [0, |F|] is missed only if x + w/2 is above |F| or is missing from G(F). So
  c(F) ≤ (length missing from G(F)) + w/2.

### 2.4 A junction: the rule

N has junction u, parent stretch R of length w, and two branches; call one P and the other F. Take P with root on top at
t ∈ G(P), with root block A, and F with its root free at x ∈ Fr(F). Insert the junction u and then R just above A in
P's line, and put F's whole line **above** or **below** the line so obtained.

New boundaries and their edges:

* between A and u: the edge A–u. A's end (the root of P) is at the top of A, where u stands. Two pinned ends, neighbours.
* between u and R: the edge u–R. R's end is pinned at its bottom. Two pinned ends, neighbours.
* between the line with P and the line of F: the edge u–(root of F), u pinned and F's end free. With F above, the
  boundary is at |P| + w, u at t, the root of F at |P| + w + x: halfway exactly when **x = |P| + w − t**. With F below,
  the boundary is at |F|, u at |F| + t, the root of F at x: halfway exactly when **x = |F| − t**.

**The old edges.** P's boundary just above A, if there is one, becomes the boundary just above R; all other boundaries of
P and F stay between the same blocks, with the same edges. An edge of P that does not cross the boundary above A has both
blocks, and hence its boundary, on one side of the insertion, and all three move together; F's line moves as a whole. An
edge of P that does cross it has a free end by (a). Its upper block has moved up by w relative to its lower block, and its
boundary has moved with the upper blocks by w or not at all. So the sum (point + point − 2·boundary) is off by +w or −w,
and moving the free point by w inside its block repairs it. A piece has at most one free end on a cut edge (c), so these
repairs do not interfere. Each free point of P moves at most once, by w. So every boundary has its own edge, centred.

**The new root** is the far end of R, on top of R, at **z = t + w** (F above) or **z = |F| + t + w** (F below).

* (a) The edges crossing the boundary above R are the old ones that crossed the boundary above A (each with a free end)
  and, if F is above, u–(root of F), whose F end is free. **So the property repeats.**
* (b) The two new pinned–pinned edges join u to its neighbours. An old pinned–pinned edge joins neighbours, and can only
  be separated if it crossed the boundary above A, which (a) forbids.
* (c) A: its root is now on an edge, pinned at the top; its other end is free, or pinned at the bottom (a cut end with
  t < s/2; or the lower end of P's parent stretch), or unused. R: lower end pinned at the bottom, root pinned at the top.
  F's root block: the root end is free; the other end is pinned or unused.
* (d) A free point of P was at least m(P) = m(N) + w inside its block and has moved by at most w. Free points of F
  have not moved and m(F) = m(N) + w. The new one is F's root. R has length w ≥ μ.

So z ∈ G(N): this rule **defines** G(N) for a junction branch, as the set of z it reaches with P and F either way round.
All sets G, Fr are finite unions of intervals.

### 2.5 G is never empty

Let S ≤ B be the numbers of nodes of the two branches, so |N| = B + S + w.

| P | F goes | z | x | z runs over |
|---|---|---|---|---|
| small | above | t + w | S + 2w − z, in the big one | [w, S + w] |
| big | below | S + t + w | S + w + S − z, in the small one | [S + w, 2S + w] |
| big | above | t + w | B + 2w − z, in the small one | [B − S + 2w, B + w] |
| small | below | B + t + w | 2B + w − z, in the big one | [B + w, B + S + w] |

(For each row, z runs over the range as t runs over P's interval with x inside F's interval. In row one, x = S + w − t
exceeds |F| = B only when z < S + 2w − B ≤ 2w.) Rows one and two cover [w, 2S + w]; rows three and four cover
[B − S + 2w, |N|]. They overlap, because B − S + 2w ≤ 2S + w: indeed B ≤ 2.9 S by 3, and w < 0.1 S since S ≥ ℓ ≥ 100 w.
So every z ∈ [2w, |N|] has a row in which t and x lie in their intervals. It is reached unless t ∉ G(P) or x ∉ Fr(F) in
that row; t is z shifted and x is z reflected, so lengths are kept. Each of the two branches X, Y is P in two rows and F
in two rows. With β(N) = length of [0, |N|] missing from G(N):

> β(N) ≤ 2 (β(X) + β(Y)) + 2 (c(X) + c(Y)) + 2w.

Here c(X) ≤ β(X) + 3W for every branch X (an end stretch: c ≤ 2m < 3W; a junction: c ≤ β + w/2). So, b_h being a bound
for β on branches of height at most h,

> b_h ≤ 8 b_{h−1} + 14 W ≤ 8 b_{h−1} + 19 W.

**Claim: b_h ≤ 8^{h+1} W − 3W.** Height 0: β ≤ 3m < 3.6 W ≤ 5W. ✓ Step:
8 (8^h W − 3W) + 19 W = 8^{h+1} W − 5W. ✓ ∎

(The "− 3W" matters: from the bare statement β ≤ 8^{h+1}W the step does not close.)

For the whole tree, β(T) < 8^{H+1} W ≤ 8^{H+1} ℓ / (100·8^H) = 0.08 ℓ < |T|. **So T has a rough labelling with (a)–(d)**
(with m(T) = μ: every free point is at least μ inside its block, and every piece at least μ long).

## 3. From rough to real

Fix that rough labelling. Write λ_b for the length of block b.

**Cut.** Each end stretch that is in two pieces is cut at the letter boundary nearest the rough cut (A holds the root
end). Then block b has n_b nodes with |n_b − λ_b| ≤ 2 (a junction: n = 1, λ = 0). Let K be the number of blocks. For
every boundary, the number M of real nodes below it differs from its rough position by at most 2K; the same holds for the
bottom and top of every block.

**Stacking.** Label each block alone by an α-labelling, and move its places of each colour up by the number of nodes of
that colour in the blocks below. A block with N nodes below it and n nodes then uses exactly the edge sums
N, …, N + n − 2 (none if n = 1), and the places of each colour fill 0, 1, 2, …. The sums of {0, …, n_T − 2} not used
are, once each, M − 1 for the K − 1 boundaries. **So T gets an α-labelling if the cut edge of every boundary has
sum M − 1.**

**The sum condition.** Take a node on place p of its colour in a block with N nodes below, and let D = (colour 0 nodes
below the block) − (colour 1 nodes below it). Put ζ = N + 2p + 1. Its final place is (ζ − 1 + D)/2 for colour 0 and
(ζ − 1 − D)/2 for colour 1. So an edge x–y (x of colour 0) has sum M − 1 exactly when

> ζ_x + ζ_y = 2M − (D_x − D_y).

For a block b let d_b be its colour difference and E = Σ |d_b| over all blocks. D_x − D_y is, up to sign, the sum of d_b
over the blocks from the lower of x's and y's blocks up to, not including, the upper one, **however many blocks the edge
skips**.

**Pinned–pinned edges** (by (b): a junction j and the neighbouring block, a piece Z). Give j place 0.
* j below Z: M − 1 is the number of nodes up to and including j, less one, which is the number of nodes below j. The end
  y of the edge in Z has final place (nodes of y's colour below j) + p_y, and j has final place (nodes of j's colour below
  j). The sum is (nodes below j) + p_y, so it is right exactly when **p_y = 0**.
* Z below j: j's final place is (nodes of its colour below Z) + (nodes of its colour in Z). The sum is
  (nodes below Z) + (nodes of j's colour in Z) + p_y and M = (nodes below Z) + n_Z, so it is right exactly when
  **y has depth 0** in Z.

So the end of Z takes place 0 at its bottom rim, or depth 0 at its top rim, as the rough labelling says.

**Pinned–free edges.** Let x be the pinned end with rough point v, and y the free end with rough point 2b − v, where b is
the rough boundary. Give x **place 1** if it is pinned at the bottom rim, **depth 1** if at the top rim; a junction gets
place 0. Then |ζ_x − v| ≤ 2K + 3 + |d(x's block)|: for a bottom end ζ = N + 3; for a top end ζ = N + n ± d − 3; for a
junction ζ = N + 1. The place q that y must take in its block Y is now determined (it is M − 1 − (final place of x), less
the nodes of y's colour below Y). Let lo, hi be the rough rims of Y, so that lo + μ ≤ 2b − v ≤ hi − μ. Then

> 2q + 1 = ζ_y − N_Y = 2M ∓ (D_x − D_y) − ζ_x − N_Y ≥ μ − 8K − 3 − |D_x − D_y| − |d(x's block)|,

and, writing c for the depth y then has, from 2c = (N_Y + n_Y) − ζ_y ± d_Y − 1,

> 2c ≥ μ − 8K − 4 − |D_x − D_y| − |d(x's block)| − |d_Y|.

Whichever of the two blocks is lower, |D_x − D_y| + |d(x's block)| + |d_Y| ≤ 2E: the first counts the blocks from the
lower one up to below the upper one, and the other two add at most E. Below we have **μ ≥ 8K + 2E + 20**, so
**q ≥ 8 and c ≥ 7**. In particular the place exists.

**Unused ends.** If a piece has one unused end and its other end is pinned at a rim, give the unused end place or depth 1
at the opposite rim. If its other end is free, give the unused end place 1. (A piece with both ends unused does not occur,
as H ≥ 1.)

**Every piece now meets Statement D.** A piece has at least μ − 2 > 100 nodes. *Side bound:* a stretch with n nodes has at
least (n − 4)/3 nodes of each colour. Cut the letters into neighbouring pairs, perhaps with one left over. In a pair
(a, b) the spine nodes have different colours, and the own-colour and other-colour counts of the letters 0, 1, 2, 3 are
(1,0), (1,1), (2,1), (3,1), so one colour gets own(a) + other(b) and the other other(a) + own(b). Since
2·own(b) − other(b) ≥ 1 and 2·other(a) − own(a) ≥ −1, each colour gets at least a third of every pair. The left-over
letter has at most 4 nodes. ∎ So every piece has more than 30 nodes of each colour.

By (c), one of the two end spine nodes of a piece is on place or depth 0 or 1 (a pinned end, or else the unused one), and
the other, **counted from the same side of the line**, is at least 5: it is pinned or unused at the opposite rim (more
than 30 nodes of its colour), or it is free (q ≥ 8 and c ≥ 7). So the smaller number is at most 4, if it is 0 the larger
is at least 5, and two nodes of one colour differ. The piece has at least 26 letters, hence at least 20 consecutive inner
letters, which by 5 are neither all 1 and 3 nor 0 and 2 in turn. By Input 2 no pair is excluded. So D gives the piece an
α-labelling with its two end spine nodes exactly as asked. A junction is a single node.

**The numbers.** T has at most 2^H − 1 junctions and 2^H end stretches, so K ≤ 2(2^H − 1) + 2·2^H < 4·2^H. A piece has
|d| ≤ 2e and a junction |d| = 1, so E ≤ K(2e + 1). Hence
8K + 2E + 20 ≤ K(4e + 10) + 20 < 4·2^H (4e + 10) + 20 ≤ 2^H (16e + 60). By 4, μ = w_min/20 ≥ 2^H (16e + 60). ✓

Stacking the pieces and junctions in the order of the line gives every cut edge its sum. **T has an α-labelling.** ∎

## 4. Stated in the field's idiom

**Theorem.** *Trees of maximum degree 3 obtained by joining long lobsters three at a time, of any height, satisfying
conditions 1–5 of §1, admit α-labelings.* Method: stacking α-labellings by the joining rule of Kotzig (1973, Lemma 5),
with the pieces from the spine-end theorem of README §43.4. This page states no more about prior work than
[page six](../../src/lobster/LONG_ARMS_6.md) §7; no new search was made.

## 5. What a machine still carries

**Machine-only: Statement D**, with its computations (the finite reading of its induction step from 54 nodes; the sizes
22 to 53; the tests of its lists of pieces; its two exceptional lobsters and three impossible pairs). Its Lemma 1 is by
hand. §§1–3 are by hand: there is no certificate, table or search in this theorem beyond D.

## 6. Reader B's check

Written from this file; the builders and checkers of the authors and of referee A were not opened or run. Command:
`sh notes/proofs/check_long_arms_8_B/run.sh` ([`check_long_arms_8_B/`](check_long_arms_8_B/)).

**No failure.** [`check.py`](check_long_arms_8_B/check.py) builds the sets G of §2 exactly, rebuilds labellings from the
rule and re-checks halfway, (a)–(d) from scratch; then does the cuts and end places of §3.

| what | size | result |
|---|---|---|
| §2 and the end places of §3, at the theorem's own sizes (heights 1–4; e = 1, 5, 50; block counts and colour differences random up to the bounds) | 400 trees, 5,554 rough labellings, 36,653 free ends | 0 failures; smallest place 3337, depth 77 (needed: 5); β ≤ 8^(h+1)W − 3W on every branch, at most 0.684 of it |
| whole trees, height 1: words, pieces labelled, stacked, tested from the definition of α-labelling | 16 trees, up to 107,817 nodes | all right |
| whole tree, height 2 | 1 tree, 474,742 nodes | right |
| **control:** pieces of one colour only | 24 trees | 2,996 failures, as required |
| **control:** one branch of the top junction many times the other | 40 trees | the bound on β breaks 40 times, as required |
| **control:** whole trees with the colour counts ignored in the joining edges | 4 trees | all 4 wrong, as required |

**Limits of the check.** The whole trees are smaller than the theorem asks (conditions 1 and 4 relaxed, keeping
μ ≥ 8K + 2E + 20; at height 2 also condition 2, with a factor of about 3 in place of 8). Pieces in them are labelled by
[`lib.h`](check_lobster_every_B/lib.h), an earlier reader B search, used only to find labellings; every whole tree is
tested independently of it. No whole tree of height 3 or more. Statement D was not rerun.

**What differs from [page eight](../../src/lobster/LONG_ARMS_8.md).** Nothing in the statement, except that "15 letters
in a row all 1 and 3, or 0 and 2 in turn" is spelled out. In the proof: the induction on β now closes as written
(b_h ≤ 8^{h+1}W − 3W), an end stretch loses 3m, the small loss in row one of the table (when the branches are nearly
equal) is counted, and the unused end beside a free end is given its place.

## 7. Second theorem: branches that differ a little, size conditions free of the height

**Result.** If at every junction one branch is a little longer than the other (but not too much), the parent stretches need
only be at most 1/100 of an end stretch, at every height, instead of 1/(100·8^H). First writer:
[page ten](../../src/lobster/LONG_ARMS_10.md) §§1–2; referee A found they stand
([report](../../tools/meet/referee/long_arms_7_A.md), verdict 3).

**Theorem 2.** Let T be one branch of height H ≥ 1, ℓ the fewest nodes on an end stretch, e ≥ 1, and W the most nodes on a
parent stretch. At a junction let S and B be the numbers of nodes of the shorter and the longer branch. Suppose

1. W ≤ ℓ/100;
2. if a branch of a junction is itself a junction, its parent stretch has at least 4 times as many nodes as the parent
   stretch of the junction above it;
3. at every junction B − S ≥ 6W and B ≤ 2S − 10W, and if the shorter branch is an end stretch also B ≤ 1.5S − 6W;
4. and 5. conditions 4 and 5 of §1.

**Then T has an α-labelling.** (Such trees exist at every height: end stretches are free, so every junction can be given
B = 1.25 S.)

Neither theorem contains the other: §1 allows equal branches. Conditions 2 and 4 together still make the lowest parent
stretches, hence the smallest such trees, grow exponentially with H.

### 7.1 Margins

Rough labellings, (a)–(d), μ, m(N) and the rule of 2.2 and 2.4 are as before (w(N), the parent stretch of N). One thing is
widened: **the free root of the second branch F may be anywhere in F's root block** at least m(F) from both rims, not only
in the middle. This is still a rough labelling of F with its root free: the root is on no edge of F, so taking F with root
on top at t_F and putting the root's point anywhere in [t_F − w(F) + m(F), t_F − m(F)] changes no edge, keeps (b), leaves
one free end on the root block (its other end is pinned), and satisfies (d). The rule 2.4 uses only (b), (c), (d) of F, so
it holds as written.

By 2 the parent stretches along a path going down grow by a factor 4 or more, so any set of them on one path adds up to
at most 4W/3. Hence m(N) ≤ W/20 + 4W/3 ≤ **M := 1.4 W**. Put **A := 3W**.

For a branch X define c(X), d(X): for an end stretch c = d = m(X); for a junction with shorter branch S,
c(X) = w(X) + c(S), d(X) = d(S). So d(X) is the m of the end stretch reached by always going to the shorter branch, at
most M, and c(X) is that m plus the parent stretches passed on the way down, at most M + 4W/3 < A.

### 7.2 Claim

> For every junction branch N, **the rule reaches every root position z in [c(N), |N| − d(N)]**, that is, in
> [w + c(S), |N| − d(S)].

Induction on the height. For a branch X write Pos(X) for the set of root positions known: for an end stretch
[m, s/2 − m/2] ∪ [s/2 + m/2, s − m] and s (2.2; it has one inner **hole**, within M/2 of s/2); for a junction the whole
of [c(X), |X| − d(X)], by induction. In both cases Pos(X) contains [A, |X| − A] except that hole.

**The free root.** Every branch F can have its root free at any x in [A, |F| − A]. An end stretch: directly, since
A > m(F). A junction with w_F = w(F): we need t_F in Pos(F) with x + m(F) ≤ t_F ≤ x + w_F − m(F). By 2, m(F) ≤ w_F/20 +
w_F/3 < w_F/2, so that interval is not empty. It meets [c(F), |F| − d(F)]: first x + m(F) ≤ |F| − d(F) since
m + d ≤ 2M < A; second x + w_F − m(F) ≥ c(F) = w_F + c(S_F) since x ≥ c(S_F) + m(F). For the last: let P be the sum of the
parent stretches above F and D the sum of those on the path from S_F down to the end stretch that gives c(S_F). Then
m(F) = μ + P and c(S_F) = (μ + P + w_F + D) + D, and P + w_F + D ≤ 4W/3, so
c(S_F) + m(F) = 2μ + 2(P + w_F + D) − w_F < W/10 + 8W/3 < A. ✓

**The four rows** (2.5's table, with x now allowed in [A, |other| − A]). N has parent stretch w and branches S, B
(nodes); t is the root position of the first branch, x the free root of the other.

| row | first | other goes | z | x | needs t in Pos(first) with |
|---|---|---|---|---|---|
| R1 | S | above | t + w | S + w − t | t ≤ S + w − A (then A ≤ x ≤ B − A as B − S ≥ 6W ≥ w + A) |
| R2 | B | below | S + t + w | S − t | A ≤ t ≤ S − A |
| R3 | B | above | t + w | B + w − t | B + w − S + A ≤ t ≤ B + w − A |
| R4 | S | below | B + t + w | B − t | t ≥ A (then A ≤ x ≤ B − A as t ≤ S and B − S ≥ A) |

**Covering [w + c(S), |N| − d(S)].** Here |N| = B + S + w, and w ≤ W.

* z ≤ S + w − A: R1 with t = z − w, which lies in [c(S), S − A].
* z ≥ B + w + A: R4 with t = z − B − w, which lies in [A, S − d(S)].
* S + w − A ≤ z ≤ B + w − A: R3 with t = z − w, in [S − A, B − A]. Its condition t ≥ B + w − S + A holds as
  2S − B ≥ 10W ≥ w + 2A. If B is an end stretch, its hole is not met: t ≥ S − A > B/2 + M/2, as S − B/2 ≥ 5W > A + M/2.
* B + w − A ≤ z ≤ B + w + A: R2 with t = z − S − w, in [B − S − A, B − S + A]. This is inside [A, S − A] as B − S ≥ 6W
  and 2S − B ≥ 6W, and it is below the hole of B as S − B/2 ≥ 5W > A + M/2.

In the last two cases t lies in [c(B), B − d(B)]. So Pos(B) has t in all of them, and Pos(S) too, **except in the first
two cases when S is an end stretch and t falls in its hole**, within M/2 of S/2. Then:

* first case (z = w + t): use **R3** with the same t. Its condition t ≥ B + w − S + A holds since
  t ≥ S/2 − M/2 and 1.5S − B ≥ 6W ≥ w + A + M/2; and t ≤ B + w − A plainly. If B is an end stretch, t is at least
  (B − S)/2 − M/2 ≥ 2W below B/2, outside B's hole.
* second case (z = B + w + t): use **R2** with t′ = B − S + t, which gives the same z. Then t′ ≤ S − A since
  t ≤ S/2 + M/2 and 1.5S − B ≥ 6W ≥ A + M/2; t′ ≥ A; and t′ is (B − S)/2 − M/2 ≥ 2W or more above B/2, outside B's hole.

Every z of the interval is reached. ∎

### 7.3 Conclusion

The whole tree is a junction branch, and [c(T), |T| − d(T)] is not empty (|T| > 100W, c + d < 2A). So T has a rough
labelling with (a)–(d), free points at least m ≥ μ inside and pieces at least μ long. §3 uses nothing else of the rough
labelling, apart from conditions 4 and 5 and the count of blocks of a tree of height H. **So T has an α-labelling.** ∎

In the field's idiom: *trees of maximum degree 3 obtained by joining long lobsters three at a time admit α-labelings when,
at each junction, the two branches have sizes B, S with B − S ≥ 6W, B ≤ 2S − 10W (and B ≤ 1.5S − 6W if the smaller is a
single lobster).* Method as in §4 (Kotzig 1973, Lemma 5). **Machine-only:** Statement D, as in §5; nothing new.

## 8. Reader B's check of Theorem 2: passed

[`check2.py`](check_long_arms_8_B/check2.py) builds, at every junction, the row that 7.2 **names**, re-checks the rough
labelling from scratch (halfway, (a)–(d)) and then does the end places of §3. It uses only reader B's own code of §6; no
program of the pages or the referee. `sh check_long_arms_8_B/run2.sh rough` (or `control`, `real1`, `real2`; a few minutes
each).

| what | size | result |
|---|---|---|
| exact numbers at the theorem's sizes, heights 1–6, conditions often at their limits | 480 trees; 50,576 places built at junctions | every named row works; no end place outside what D allows |
| whole trees, height 1, tested from the definition | 24 trees, up to 60,780 nodes | all right |
| whole tree, height 2 | 1 tree, 240,357 nodes | right |
| **control:** equal branches | 40 trees | 1,495 of 7,975 places have none of the four rows; in all 40 trees |
| **control:** B − S = 2W | 40 trees | 448 places with no row; in all 40 trees |
| **control:** ratio 2.5 | 40 trees | 1,046 places with no row; in all 40 trees |
| **control:** colour counts ignored in the joining edges | 4 trees | 3 wrong, 1 still right |

**Limits.** The whole trees are far smaller than the theorem asks: conditions 1 and 4 are relaxed (ends about 25 W or
more, parent stretches from about 800 nodes at height 1 and 400 at height 2), with conditions 2 and 3 kept (3 up to the
few nodes the words overshoot); each finished labelling is tested, so the relaxation cannot pass a wrong one. Pieces are
labelled by `lib.h` as in §6. No whole tree of height 3 or more.
