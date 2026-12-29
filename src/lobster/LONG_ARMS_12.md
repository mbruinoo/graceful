# Equal end stretches: an end stretch cut in three has no hole, and nearly equal branches are allowed

**Found.** Cut an end stretch in **three** pieces and its root can be put on top at every place except near the two ends.
The hole at its middle, which every page since [page eight](LONG_ARMS_8.md) has worked around, is gone. So two equal
end stretches may meet at a junction, and so may any two nearly equal branches that have no hole of their own.

**Status: §§1-3 Proved** (computer-assisted through Statement D only; README §43.10, third theorem; the text to cite is
[reader B's file](../../notes/proofs/long_arms_12_B_29dec.md)). §4: checks. §5: Observation. §6: coarse search, a lower bound.

![an end stretch in three pieces, root on top at the middle](../../figures/long_arms12_three.png)

![the four orders at one junction](../../figures/long_arms12_cover.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| stretch, junction, branch, parent stretch, end stretch, height, rough labelling, (a)-(d), root on top at t, root free | as in [reader B's file](../../notes/proofs/long_arms_8_B_29dec.md) §§0-2 | three paths at one node: height 1 |
| S, B | the nodes on the stretches of the shorter and the longer branch of a junction | 1,000 and 1,210 |
| W, D | the most nodes on a parent stretch; D = B − S | |
| Pos(X), Fr(X) | places where the rule puts the root of the branch X on top; places where it can put it free | |
| hole | a stretch of places missing from such a set | |
| kind E | an end stretch | a single lobster |
| kind F | a junction with 50 W ≤ D ≤ S/4; its two branches may be of any kind | 500,000 and 600,000 nodes, W = 1,000 |
| kind N | a junction with D < 50 W whose two branches are each of kind E or F | two equal end stretches |

## Theorem

Let T be built from one branch of height H ≥ 1, ℓ the fewest nodes on an end stretch, e ≥ 1. Suppose

1. every parent stretch has at most W ≤ ℓ/400 nodes;
2. if a branch of a junction is itself a junction, its parent stretch has at least 4 times as many nodes as the one above;
3. every junction is of kind F or of kind N;
4. every parent stretch has at least 2^H (400 e + 1500) nodes;
5. [page eight](LONG_ARMS_8.md)'s condition 5 (no three bare spine nodes in a row; not 15 letters all 1 and 3, or 0 and
   2 in turn; in every initial part of a stretch the two colours differ by at most e).

**Then T has an [α-labelling](../../GLOSSARY.md#alpha-labelling).**

*Example.* W = 100,000. A junction of kind F over end stretches of 40,000,000 and 46,000,000 nodes, under a parent
stretch of 100,000 (86,100,000 nodes on its stretches), meets an end stretch of 86,100,000 nodes under a parent stretch of
25,000: the two branches are exactly equal, kind N.

**Still left out.** A junction with D < 50 W over a branch of kind N (two such holes can fall on the same places), and
D > S/4.

## 1. Three pieces

Let E be an end stretch of length s, a = m(E) its margin (page eight's: every free point at least a from both rims of its
block, every piece at least μ ≤ a long).

**Lemma.** E has a rough labelling with (a)-(d) and root on top at t, for **every** t in [3a, s − 2a].

*Proof.* Cut E, from the root end, into pieces p₀, p₁, p₂ of lengths a, s − t and t − a. On the line put p₂ at the bottom,
then p₀, then p₁. So p₂ fills [0, t − a], p₀ fills [t − a, t], p₁ fills [t, s], and the root, at the top of p₀, is at t.
The two cut edges:

| edge | pinned end | boundary it is centred on | free point | how far inside its block |
|---|---|---|---|---|
| p₀–p₁ | p₀'s end, at its bottom rim t − a | above p₀, at t | t + a, in p₁ | a from the bottom, s − t − a ≥ a from the top |
| p₁–p₂ | p₁'s end, at its bottom rim t | above p₂, at t − a | t − 2a, in p₂ | a from the top, t − 2a ≥ a from the bottom |

Each boundary has its own edge, which crosses it and is exactly halfway between its two points. (a) both edges cross the
boundary above the root's block, and both have a free end. (b) no edge has two pinned ends. (c) no piece has two free
ends; p₀ has both ends pinned (the root counting), at opposite rims. (d) holds by the last column, and the pieces are
a, s − t ≥ 2a and t − a ≥ 2a long. ∎

With the two-piece places of reader B's §2.2, [m, (s − m)/2] ∪ [(s + m)/2, s − m], and 3m < (s − m)/2:
**Pos(E) ⊇ [m, s − m] (and s), with no hole.** For the root free, one piece as before: Fr(E) = [m, s − m].

## 2. The junction

Rule and margins are those of reader B's §§2.4 and 7.1 (the free root of the second branch anywhere in its root block at
least m from both rims). μ = (fewest nodes on a parent stretch)/20, m(X) = μ + the parent stretches above X. By condition
2 the parent stretches down any path grow by 4 or more, so for a branch X of a junction with parent stretch w,
**m(X) ≤ w/20 + 4w/3 < 1.39 w**.

### 2.1 Margins do not grow

For a junction X write c_X, d_X for what is lost at the bottom and at the top: Pos(X) ⊇ [c_X, |X| − d_X] apart from a
hole (§2.2). For an end stretch c = d = m. With S the shorter branch and B the longer:

* kind F: c = w + c_S, d = d_S;
* kind N: c = w + max(c_S, w + β_B − D), d = max(d_S, α_B − D);

where Fr(B) starts at α_B and ends β_B short of |B|: α = β = m for an end stretch, α ≤ max(0, c − w_B + m),
β = d + m for a junction with parent stretch w_B.

**c_X, d_X ≤ 5W − 1.2 w_X** for every junction X, by induction from the bottom. A junction branch has w_B ≥ 4w.

* F: c = w + c_S is at most w + 5W − 4.8w if S is a junction and w + 1.39w if it is an end stretch; both are at most
  5W − 1.2w (w ≤ W). d = d_S likewise.
* N: w + c_S as for F. w + (w + β_B − D) ≤ 2w + β_B: for B a junction at most 2w + (5W − 4.8w) + 1.39w < 5W − 1.2w;
  for B an end stretch at most 3.39w ≤ 5W − 1.2w. d: α_B is at most (5W − 4.8w) − 4w + 1.39w, or 1.39w. ∎

So every branch has c, d ≤ 5W and α, β ≤ 6.4W < **a := 6.5 W**: Pos is defined on [5W, |X| − 5W] and Fr on
[a, |X| − a], apart from holes.

**The free root of a junction** F with parent stretch w_F: x is free if the window [x + m, x + w_F − m] meets Pos(F)
(m = m(F) < w_F/2). The window is at most W long, so for x in [α_F, |F| − β_F] it is lost only if it lies inside a hole of
Pos(F).

### 2.2 Claim

> **Kind F:** Pos(N) ⊇ [c_N, |N| − d_N]. **Kind N:** the same, apart from places within **7W** of |N|/2.

Induction on the height. So a branch of kind E or F has no hole in Pos or in Fr; a branch of kind N has a hole in Pos
within 7W of its middle, and in Fr within 8.5W of its middle (the window lies inside the hole of Pos, and m < 1.39 W).

The four orders (S, B also the lengths; t the root of the first branch, x the free root of the other):

| row | first | other goes | z | x | allowed t (from x in [α, size − β] of the other) |
|---|---|---|---|---|---|
| R1 | S | above | t + w | S + w − t | S + w − B + β_B ≤ t ≤ S + w − α_B |
| R2 | B | below | S + t + w | S − t | β_S ≤ t ≤ S − α_S |
| R3 | B | above | t + w | B + w − t | D + w + β_S ≤ t ≤ B + w − α_S |
| R4 | S | below | B + t + w | B − t | β_B ≤ t ≤ B − α_B |

and t in Pos(first), x outside the other's Fr hole.

**Kind N** (D < 50 W; neither branch has a hole). Every branch has at least 400 W nodes.

* R1, t from max(c_S, w + β_B − D) to S + w − a: z from c_N to S + 2w − a.
* R3, t from max(c_B, D + w + β_S) ≤ 57.5 W to B + w − a: z up to B + 2w − a, starting at most at 58.5 W, below
  S + 2w − a. So **R1 and R3 give [c_N, B + 2w − a].**
* R2, t from a to S − a: z in [S + w + a, 2S + w − a].
* R4, t from max(c_S, β_B) ≤ a to min(S − d_S, B − α_B): z up to |N| − max(d_S, α_B − D) = |N| − d_N, starting at most at
  B + w + a ≤ 2S + w − a. So **R2 and R4 give [S + w + a, |N| − d_N].**

What is left is inside (B + 2w − a, S + w + a). Its ends are (D + 3w)/2 − a ≥ −6.5W and (w − D)/2 + a ≤ 7W from |N|/2. ∎

**Kind F** (50 W ≤ D ≤ S/4, so S ≥ 200 W; in fact S ≥ 400 W by condition 1 and the induction). Branches may be of kind N:
Pos holes within h = 7W of the middle, Fr holes within h' = 8.5W. Five intervals cover [c_N, |N| − d_N].

**(1) [w + c_S, S + w − a]: R1** with t = z − w. Two things can go wrong.

* t within h of S/2 (hole of S). Use **R3 with the same t**. It needs t ≥ D + w + β_S: true, as
  S/2 − h ≥ S/4 + W + a. Its holes: B's is at t = S/2 + D/2, at distance D/2 ≥ 25W > 2h; S's Fr hole is at
  t = S/2 + D + w, at distance ≥ 51W > h + h'.
* x = S + w − t in the Fr hole of B, that is t within h' of S/2 + w − D/2. Use **R3 with the same t**. It needs
  S/2 + w − D/2 − h' ≥ D + w + a: true, as S/2 ≥ 1.5 D + a + h' (D ≤ S/4 and S ≥ 400W). B's hole is D − w ≥ 49W away
  and the Fr hole of S is 1.5 D ≥ 75W away.

**(2) [B + w + a, |N| − d_N]: R4** with t = z − B − w.

* t within h of S/2, or x = B − t in B's Fr hole (t within h' of S/2 + D/2). Use **R2 with t′ = t + D**: the same z. It
  needs t′ ≤ S − a: true, as t ≤ S/2 + D/2 + h' and S/2 ≥ 1.5 D + a + h'. Its holes are at t = S/2 − D/2 (of B) and
  t = S/2 − D (of S, set free), at distances D/2 ≥ 25W > 2h and D ≥ 50W from the two places replaced.

**(3) [S + w − a, B + w − a]** (in fact up to B + 2w − a): **R3** with t = z − w from S − a to B + w − a. Then
t ≥ D + w + a. B's hole, at B/2 ≤ 5S/8, and S's Fr hole, at t = S/2 + D + w ≤ 3S/4 + W, are both below S − a − h'.

**(4), (5) [B + 2w − a, B + w + a]: R2** with t = z − S − w, from D + w − a ≥ a to D + a. Both holes (t near B/2 and near
S/2) lie above S/4 + a + h'. ∎

## 3. The conclusion

The whole tree is a junction branch and [5W, |T| − 5W] minus the hole is not empty, so T has a rough labelling with
(a)-(d). Reader B's §3 (from rough to real) uses only that, condition 5, and a count. The count changes, since an end
stretch is now in **up to three** pieces:

* blocks K ≤ 2 (2^H − 1) + 3·2^H < 5·2^H; the colour differences add to at most K (2e + 1);
* each cut is moved to the nearest letter boundary (at most 2 nodes), so every boundary of the line is still within 2K of
  its rough place; the middle piece p₁ may differ from its rough length by 4, and every piece still has more than 100 nodes;
* so 8K + 2E + 20 < 2^H (20 e + 60) ≤ μ, by condition 4. ✓

Nothing else in §3 looks at how many pieces a stretch has: p₀ has its two end spine nodes pinned at opposite rims, p₁ one
pinned and one free, p₂ one free and one unused, all cases treated there. So **T has an α-labelling.** ∎

## 4. Checks

`sh src/lobster/longarms12/run.sh`.

* [`three.py check`](longarms12/three.py): the lemma at 3,000 places of random end stretches, middle included, and after
  one junction above it (2,926 joins), conditions (a)-(d) re-checked in exact fractions. Controls (pieces too long; two
  edges on one boundary) rejected.
* **Real trees.** Two equal end stretches under a parent stretch, root at the place both two-piece orders miss
  (`three.py cert`), then built with random lobster words and tested from the definition by
  [`realize.cpp`](longarms6/realize.cpp): 4,209 and 4,049 nodes, both exact α-labellings.
* [`checka.py`](longarms12/checka.py): the claim of §2.2 on page ten's exact sets, heights 1 to 6, 3,000 trees each: no
  junction breaks it; the widest lost end is 2.67 W and the hole reaches 2.67 W from the middle. Controls: two equal
  branches of kind N (40 of 40 trees break it); two equal end stretches without the three-piece places (40 of 40).

**Limits.** The exact sets use idealised lengths, and give an end stretch [m, s − m] by the lemma. The real trees have
height 1 and are far below condition 4.

## 5. What it does to equal branches in general (Observation)

[Page ten](LONG_ARMS_10.md) §3 measured the share of root places lost when branches are equal everywhere. The same
programs with three-piece end stretches ([`full.py`](longarms12/full.py), [`full2.py`](longarms12/full2.py); w is a
parent stretch as a share of an end stretch):

| trees | heights | two pieces | three pieces |
|---|---|---|---|
| all subtrees of a height identical, parents 4 times shorter going up, lowest w = 0.01 | 4 to 8 | .080 to .082 | .055 |
| independent families, equal lengths, parents 3 times shorter going up, lowest w = 0.002 | 8, 9 | .173, .202 | .154, .160 |
| the same, lowest w = 0.1 | 7 to 9 | 1.000 (nothing left) | .89 to .90 |

So the total loss page ten found at w = 0.1 came partly from the hole of the end stretch. The loss still grows with
height for equal branches of kind N inside each other: this page does not remove that.

## 6. Cut parent stretches as long as what is below (coarse)

**No property that reproduces itself was found.** Three-piece end stretches widen height 1 a lot, but the next level
loses most of it. [`grow.py`](longarms12/grow.py) builds complete trees bottom-up (end stretches 1, every parent stretch
w), keeps one labelling per 1/100 of root positions, joins them by [page ten](LONG_ARMS_10.md)'s orders, and enforces
condition (c) on every piece. Shares of all root positions, **lower bounds**:

| w, moves | height 1 | height 2 | height 3 | height 4 |
|---|---|---|---|---|
| 0.3, parent stretch cut | .80 (one run from .14 to .87) | .37, scattered | .05 | 0 |
| 0.3, uncut (control) | .48 | .09 | 0 | |
| 1, parent stretch cut | .49 | .22 | .01 | 0 |
| 1, uncut (control) | 0 | | | |
| page ten, two-piece ends, cut: w = 0.3 / w = 1 | .54 / .49 | .27 / .27 | | |

![where the root can go at heights 1 and 2, parent stretch 0.3 of an end stretch](../../figures/long_arms12_cut.png)

**What can and cannot be read from this.** The one sentence tried, "the root can go on top anywhere in a middle window",
holds for the children at height 1 (w = 0.3, with the cut and the three pieces) and fails at height 2. The rows at
heights 3 and 4 say **nothing**: the search got through only about 900 and 100 joins there (about 10,000 at height 2), so
they are limited by time. The height-2 rows are also lower bounds from one stored labelling per position. So this is not a
proof that the orders cannot reproduce a property, only that none was seen to.

## 7. Open, and prior work

* Kind N over kind N: the middle hole of a junction has no filling order yet. A cut **parent** stretch is the junction's
  version of the third piece; §6 is as far as it was taken.
* D between S/4 and page four's range.

Method: the joining rule of Kotzig 1973, Lemma 5, as on pages six and eight; Statement D for the pieces. Prior work: as on
[page six](LONG_ARMS_6.md#7-prior-work); not found in what we have read.
