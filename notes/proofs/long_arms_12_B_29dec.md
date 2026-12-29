# Nearly equal branches, with parent stretches a fixed share of an end stretch (reader B, one file)

**Result.** Cut an end stretch in **three** pieces and its root can be put on top at every place but those near its two ends.
So at a junction the two branches may be equal or nearly equal, at any height, while every parent stretch has only to be at
most 1/400 of the shortest end stretch. The tree has an [α-labelling](../../GLOSSARY.md#alpha-labelling), so it is graceful.

**Reader B's check: passed** (29 Dec 2026; §6). Computer-assisted through Statement D only. **Status: Proved** (README §43.10, third
theorem; set by the helm, 29 Dec 2026).
First writer: [`LONG_ARMS_12.md`](../../src/lobster/LONG_ARMS_12.md) §§1–3; referee A:
[`long_arms_12_A.md`](../../tools/meet/referee/long_arms_12_A.md) (no gap).

![an end stretch in three pieces, root on top at the middle](../../figures/long_arms12_three.png)

![the four orders at one junction](../../figures/long_arms12_cover.png)

## 0. What is used

All words, the two inputs (Statement D, README §43.4, and its Lemma 1), the **rough labelling** with conditions (a)–(d),
"root on top at t", "root free", the joining rule and the passage from rough to real are those of
[`long_arms_8_B_29dec.md`](long_arms_8_B_29dec.md), cited below as **[8B]**: §§0, 2.1, 2.3, 2.4, 3 and 7.1. They are not
repeated. As there, |X| and S, B are the numbers of nodes on the stretches of a branch (junctions not counted), and these
are the rough lengths.

## 1. Theorem

Let T be one branch of height H ≥ 1, ℓ the fewest nodes on an end stretch, W the most nodes on a parent stretch, e ≥ 1.
At a junction let S ≤ B be the sizes of its two branches and D = B − S. Call the junction of **kind F** if
50W ≤ D ≤ S/4, and of **kind N** if D < 50W and each of its two branches is an end stretch or a junction of kind F.
Suppose

1. W ≤ ℓ/400;
2. if a branch of a junction is itself a junction, its parent stretch has at least 4 times as many nodes as the parent
   stretch of the junction above it;
3. every junction is of kind F or of kind N;
4. every parent stretch has at least 2^H (400e + 1500) nodes;
5. condition 5 of [8B] §1 (no three 0s in a row; no 15 letters all 1 and 3, or 0 and 2 in turn; in every initial part of a
   stretch the two colours differ by at most e).

**Then T has an α-labelling.**

*Margins.* μ = (fewest nodes on a parent stretch)/20 and, for a branch X, m(X) = μ + the parent stretches above X. By 2 the
parent stretches above a branch shrink by a factor 4 or more going up. So if w is the parent stretch of the junction
above X, then μ ≤ w/20 and **m(X) ≤ w/20 + 4w/3 < 1.39w ≤ 1.39W**. For a junction F with parent stretch w_F the same count
gives m(F) ≤ w_F/20 + w_F/3 < w_F/2.

## 2. An end stretch

**Lemma.** An end stretch E of length s, with m = m(E), has a rough labelling with (a)–(d) and root on top at t for every
t in [m, s − m], and for t = s.

*Proof.* [8B] §2.2 gives t = s and t in [m, (s−m)/2] ∪ [(s+m)/2, s−m]. It remains to give t in [3m, s − 2m]; since
s ≥ 400W > 7m, we have 3m < (s−m)/2 and (s+m)/2 < s − 2m, so the three sets together cover [m, s − m].

Cut E, from the root end, into p₀, p₁, p₂ of lengths m, s − t, t − m. On the line put p₂ at the bottom, then p₀, then p₁:
p₂ fills [0, t−m], p₀ fills [t−m, t], p₁ fills [t, s]. The root is at the top of p₀, at t. The two cut edges:

| edge | pinned point | its boundary | free point | distances of the free point from the rims of its block |
|---|---|---|---|---|
| p₀–p₁ | p₀'s end, on p₀'s bottom rim, t − m | above p₀, at t | t + m, in p₁ | m and s − t − m ≥ m |
| p₁–p₂ | p₁'s end, on p₁'s bottom rim, t | above p₂, at t − m | t − 2m, in p₂ | t − 2m ≥ m (from below) and m |

Each boundary has its own edge, crossing it, with the boundary halfway between the two points. (a) Both edges cross the
boundary above p₀ and each has a free end. (b) Neither edge has two pinned ends. (c) p₁ and p₂ have one free end each; p₀
has both ends pinned (the root counting), at opposite rims. (d) The last column; the pieces have lengths m, s − t ≥ 2m and
t − m ≥ 2m, all at least μ. ∎

For the root free, one piece: any x in [m, s − m] ([8B] §2.3).

## 3. Junctions

The rule is [8B] §2.4, with the free root of the second branch anywhere in its root block at least m from both rims
([8B] §7.1). The rule uses of its two branches only (a)–(d), so the three-piece labellings of §2 go into it unchanged.

For a junction X with parent stretch w, shorter branch S and longer branch B define two numbers c_X, d_X (what is lost at
the bottom and at the top), for an end stretch c = d = m:

* kind F: c_X = w + c_S, d_X = d_S;
* kind N: c_X = w + max(c_S, w + β_B − D), d_X = max(d_S, α_B − D);

where α_B = β_B = m(B) if B is an end stretch, and α_B = max(0, c_B − w_B + m(B)), β_B = d_B + m(B) if B is a junction with
parent stretch w_B. (α_B and β_B are what is lost at the two ends for a free root; see 3.2.)

### 3.1 The numbers stay small

**c_X, d_X ≤ 5W − 1.2w for every junction X** with parent stretch w. Induction from the bottom. A junction branch of X has
parent stretch at least 4w, so its c and d are at most 5W − 4.8w. An end stretch has c = d = m < 1.39w.

* c_S + w is at most 5W − 3.8w or 2.39w, and both are at most 5W − 1.2w since w ≤ W. d_S likewise.
* Kind N, the other term: as D ≥ 0 it is at most 2w + β_B. For B a junction this is at most
  2w + (5W − 4.8w) + 1.39w < 5W − 1.2w; for B an end stretch at most 3.39w ≤ 5W − 1.2w.
* Kind N, d: α_B is at most (5W − 4.8w) − 4w + 1.39w for a junction and 1.39w for an end stretch. ∎

So c, d ≤ 5W, and α, β ≤ 6.4W. Put **a = 6.5W**.

### 3.2 Claim

For a branch X let Pos(X) be the root-on-top places obtained and Fr(X) the free-root places obtained. A **hole** is a
stretch of places missing.

> **Kind F:** Pos(X) ⊇ [c_X, |X| − d_X]. **Kind N:** the same, apart from places within 7W of |X|/2.

By §2 an end stretch has Pos ⊇ [m, s − m] and Fr ⊇ [m, s − m].

*Free roots, given the claim for F.* A point x is a free-root place of a junction F if some t in Pos(F) lies in the window
[x + m, x + w_F − m], m = m(F) < w_F/2. For α_F ≤ x ≤ |F| − β_F the window meets [c_F, |F| − d_F]. So for kind F,
Fr(F) ⊇ [α_F, |F| − β_F]. For kind N the point x is lost only if the whole window lies in the hole, and then x is within
7W + m < 8.5W of |F|/2.

**Proof of the claim**, by induction on the height. So a branch of kind E (end stretch) or F has no hole in Pos or Fr; a
branch of kind N has a hole in Pos within h = 7W of its middle and in Fr within h′ = 8.5W of its middle.

Let X have parent stretch w. The four orders of [8B] §2.4 (t is the root place of the first branch, x the free-root place
of the other, z the root place obtained; S, B also stand for the sizes):

| row | first | other goes | z | x | t allowed by x in [α, size − β] of the other |
|---|---|---|---|---|---|
| R1 | S | above | t + w | S + w − t | S + w − B + β_B ≤ t ≤ S + w − α_B |
| R2 | B | below | S + t + w | S − t | β_S ≤ t ≤ S − α_S |
| R3 | B | above | t + w | B + w − t | D + w + β_S ≤ t ≤ B + w − α_S |
| R4 | S | below | B + t + w | B − t | β_B ≤ t ≤ B − α_B |

and besides t must be in Pos(first) and x outside the hole of Fr(other).

**Kind N** (D < 50W). Neither branch has a hole. Every branch has at least 400W nodes.

* R1 with t from max(c_S, w + β_B − D) to S + w − a (at most S − d_S, as w + d_S ≤ 6W): z from c_X to S + 2w − a.
* R3 with t from max(c_B, D + w + β_S) ≤ 57.5W to B + w − a (at most B − d_B): z up to B + 2w − a, starting at most at
  58.5W, which is below S + 2w − a. **So R1 and R3 give [c_X, B + 2w − a].**
* R2 with t from a to S − a: z in [S + w + a, 2S + w − a].
* R4 with t from max(c_S, β_B) ≤ a to min(S − d_S, B − α_B): z up to B + w + S − max(d_S, α_B − D) = |X| − d_X, starting
  at most at B + w + a ≤ 2S + w − a. **So R2 and R4 give [S + w + a, |X| − d_X].**

What may be left lies inside (B + 2w − a, S + w + a). Measured from |X|/2 = (S + B + w)/2, its ends are at
(D + 3w)/2 − a ≥ −6.5W and (w − D)/2 + a ≤ 7W. ∎

**Kind F** (50W ≤ D ≤ S/4, so S ≥ 200W; in fact S ≥ 400W). Branches may be of either kind. Five intervals cover
[c_X, |X| − d_X].

**(1) [w + c_S, S + w − a]: R1** with t = z − w, which lies in [c_S, S − a]. The range of t in the table holds:
w − D + β_B < 0 and a ≥ α_B. Two things can go wrong, not both (the two sets of t are D/2 − w > h + h′ apart).

* t within h of S/2 (hole of S). Use **R3 with the same t**, which gives the same z. It needs t ≥ D + w + β_S: true, since
  S/2 − h ≥ S/4 + w + a. The hole of B is at t near B/2 = S/2 + D/2, at distance D/2 ≥ 25W > 2h. The Fr hole of S is at
  t near S/2 + D + w, at distance D + w ≥ 50W > h + h′.
* x = S + w − t in the Fr hole of B, that is t within h′ of S/2 + w − D/2. Use **R3 with the same t**. It needs
  S/2 + w − D/2 − h′ ≥ D + w + a: true, since D ≤ S/4 and S ≥ 400W give S/2 ≥ 1.5D + a + h′. The hole of B is D − w ≥ 49W
  away (more than h + h′) and the Fr hole of S is 1.5D ≥ 75W away (more than 2h′).

**(2) [B + w + a, |X| − d_S]: R4** with t = z − B − w, which lies in [a, S − d_S]; the range in the table holds as
t ≤ S ≤ B − a. Two things can go wrong.

* t within h of S/2 (hole of S), or x = B − t in the Fr hole of B (t within h′ of S/2 + D/2). Use **R2 with t′ = t + D**:
  S + t′ + w = B + t + w, the same z. In both cases t ≤ S/2 + D/2 + h′, so a ≤ D ≤ t′ ≤ S/2 + 1.5D + h′ ≤ S − a.
  The hole of B is at t′ = B/2, that is t = S/2 − D/2; the Fr hole of S is at t′ = S/2, that is t = S/2 − D. From t near
  S/2 these are D/2 ≥ 25W > 2h and D ≥ 50W > h + h′ away; from t near S/2 + D/2 they are D > h + h′ and 1.5D > 2h′ away.

**(3) [S + w − a, B + 2w − a]: R3** with t = z − w, from S − a to B + w − a. Then t ≥ D + w + a as S − D ≥ 2a + w, and
t ≤ B − d_B. The hole of B (t near B/2 ≤ 5S/8) and the Fr hole of S (t near S/2 + D + w ≤ 3S/4 + w) lie below S − a − h′.

**(4) and (5) [B + 2w − a, B + w + a]: R2** with t = z − S − w, from D + w − a ≥ a to D + a ≤ S − a. Both holes (t near B/2
and near S/2) lie above S/4 + a + h′ ≥ D + a + h′. ∎

## 4. The conclusion

The whole tree is a junction branch, and [c_T, |T| − d_T] minus a possible hole of length 14W is not empty. So T has a
rough labelling with its root on top and (a)–(d), free points at least μ inside their blocks and pieces at least μ long.
[8B] §3 (cut at letters, stack, fix the end places, label every piece by Statement D) uses only that, condition 5 and a
count of blocks. Two things change, since an end stretch is now in **up to three** pieces.

**Every boundary stays within 2K of its rough place.** (K = number of blocks.) The two cuts of a three-piece stretch are
moved to the nearest letter boundary, by at most 2 nodes each, so p₀ and p₂ are off by at most 2 and p₁ by at most 4. A
junction is off by 1 and every other piece by at most 2. The pieces of one stretch lie on the line in the order p₂, p₀, p₁,
with other blocks perhaps between them. So what a boundary has below it from that stretch is nothing (error 0), p₂
(at most 2, one block), p₂ and p₀ (the whole stretch minus p₁: at most 4, two blocks) or all three (0). In each case the
error is at most 2 for each block below. ✓

**The count.** K ≤ 2(2^H − 1) + 3·2^H < 5·2^H. A block's two colours differ by at most 2e (a junction: 1), so
E ≤ K(2e + 1), and 8K + 2E + 20 ≤ K(4e + 10) + 20 ≤ 2^H (20e + 60). By 4, μ ≥ 2^H (20e + 75). So μ ≥ 8K + 2E + 20 ✓, and
every piece has at least μ − 4 > 100 nodes.

The end places are of the kinds [8B] §3 treats: p₀ has both ends pinned at opposite rims; p₁ one pinned and one free; p₂
one free and one unused. **So T has an α-labelling.** ∎

*Example.* W = 100,000 (with 4 and 5: H = 2 and e = 1 ask for 7,600 nodes or more on a parent stretch). A junction of kind
F over end stretches of 40,000,000 and 46,000,000 nodes, under a parent stretch of 100,000, meets under a parent stretch of
25,000 an end stretch of 86,100,000 nodes, exactly as long: kind N.

## 5. Against README §43.10

In the field's idiom: *trees of maximum degree 3 obtained by joining long lobsters three at a time admit α-labelings when
the joining paths are short and, at each junction, the two branches have sizes S ≤ B ≤ 5S/4, where branches differing by
less than 50W are each a single lobster or a junction whose branches differ by at least 50W.* Method: Kotzig's joining rule
(1973, Lemma 5) with the pieces from README §43.4. No new search of the literature was made.

**New here:** junctions with B − S < 6W, down to equal branches, at heights 2 and above, with parent stretches up to ℓ/400
at every height. §43.10's second theorem asks B − S ≥ 6W; its first allows equal branches but asks parent stretches of at
most ℓ/(100·8^H). At height 1 nothing is new: a single junction is in §43.9, with no condition on the lengths.

**What §43.10 allows and this does not:** B more than 5S/4 (first theorem: up to 2.9S; second: up to about 2S, 1.5S over an
end stretch); parent stretches up to ℓ/100 (second theorem); a junction with D < 50W over a junction of kind N (both
theorems, within their other conditions), so for example the tree in which every junction has two equal branches, at height
2 or more, is covered by §43.10's first theorem and **not** here. Condition 4 here asks a little more than there
(400e + 1500 against 320e + 1200).

## 6. Reader B's check: passed

[`check_long_arms_12_B/build.cpp`](check_long_arms_12_B/build.cpp), written from this file and [8B]; no program of the pages,
the referee or an earlier reader is included or run. It has its own rough rule (integers), cuts, end places, **piece
labeller** and test. `sh notes/proofs/check_long_arms_12_B/run.sh` (small and control parts), `run.sh big` (the theorem's
size; 10 minutes on one core, 1 GB).

The tree: height 2, a junction of kind N over a junction of kind F and an end stretch; words random; root places chosen to
force stretches into three pieces. Every finished labelling is tested from the definition.

| what | size | result |
|---|---|---|
| whole trees **at the theorem's own sizes** (e = 1: top parent 7,602, lower 30,403, ends 12.2 to 25.0 million) | 1 tree of 51,087,213 nodes, 2 root places, 9 pieces, 2 stretches in three | both right |
| whole trees, top parent stretch 200 and 400 (same ratios) | 1.4 and 2.8 million nodes, 4 trees each | 200: all 16 right; 400: 3 trees all right, the 4th has one root place at the end of the range that fails (below) |
| every row the proof names, at each size run, junctions of both kinds, then (a)–(d) from scratch | some 6,000 rough labellings per tree | no failure |
| **control:** colour counts ignored in the joining edges | 3 trees, 2 root places each | all 6 wrong, as required |
| **control:** no three-piece places | 3 trees | a named row fails in each, as required |

**Smallest sizes at which it still works in practice:** most root places work with a top parent stretch of 40 (7 of 8
trees right at all 4 places; condition 4 asks 10,800 for e = 3); here and there, up to 400, a root place at an end of the
range leaves a free point next to a rim and that piece has no labelling (μ = top/20 is then below the error 8K + 2E that
§4 budgets for); at 20 short pieces fail. At the theorem's size the program also demands the free end be 5 from both rims.

**Limits.** The theorem-size run is one tree, height 2, e = 1, two root places; no whole tree of height 3 or more. Condition
1 was kept at 1/400 in every run. Statement D was not rerun. The piece labeller is a search that finds labellings; it
proves nothing, and the whole tree is tested independently of it.

## 7. What a machine still carries

**Machine-only: Statement D**, as in [8B] §5. §§1–4 are by hand: no certificate, table or search beyond D.
