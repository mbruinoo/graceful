# Junctions on junctions to any depth: one rule writes down a rough labelling

*29 Dec 2026: superseded by [page eight](LONG_ARMS_8.md), which restates the theorem for real trees with explicit sizes (not yet refereed).*

**Found.** One rule writes down a [rough labelling](LONG_ARMS_3.md#1-rough-labelling) for every
[skeleton](../../GLOSSARY.md#skeleton) in which each junction has two branches, however deep, provided the stretch
*above* each junction is much shorter than the stretches below it and the two branches at each junction are within a
factor 2.9 of each other in total length. With page three's lemma this gives an
[α-labelling](../../GLOSSARY.md#alpha-labelling) of such trees when the stretches are long, mixed and balanced between
the two colours. No stretch is cut into more than two pieces, at any depth.

So the worry that each level of junctions asks for one more spare boundary does not come true. What a level costs is
length: the stretch above must be about 8 times shorter than the one below.

**Status.** An argument, not refereed (29 Dec 2026). §2 and §3 (the rough labelling) are complete as written and use
nothing else. The last step to a real tree (§4) is [page three's lemma](LONG_ARMS_3.md#2-from-rough-to-exact), also an
unrefereed argument, on top of Statement D (README §43.4, **Proved**, computer-assisted).

![the rule, and the four choices covering all positions](../../figures/long_arms6_rule.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| skeleton, junction, stretch | a node where three paths-with-hair meet is a junction; each path-with-hair is a stretch; the skeleton is the shape with lengths forgotten | three arms at one node: 1 junction, 3 stretches |
| parent stretch, branch, child | root the tree at one free end. Above a junction u (towards the root) is its parent stretch R; below it are two branches. A branch is either one end stretch, or a junction with its parent stretch and its two branches | R, u, and two bare-ended stretches |
| height | 0 for an end stretch; a junction is one more than the taller of its branches | three arms at one node: height 1 |
| block, boundary, cut edge | as on page three: a junction node or a piece of a stretch; the point between neighbouring blocks on the line; the tree edge between two blocks | |
| pinned end, free end | a piece's end node at the very bottom or top of its block; or anywhere inside | |
| root on top at t | the tree's root end is the top of its block, and that point is at position t on the line | |
| open gap | every cut edge with one block below the gap just above the root's block and one above it has a free end | a single block: nothing crosses, so it is open |

## 1. The statement

Let N stand for a branch, |N| its total length, w(N) the length of its parent stretch (if it has a junction), H the
height of the whole skeleton, ℓ the shortest end stretch. Ask:

1. every parent stretch has w ≤ W = ℓ / (100·8^H);
2. if a branch of a junction is itself a junction, its w is at least 8 times the w above it;
3. at every junction the two branches have total lengths within a factor 2.9.

End stretches are otherwise free. **Then the skeleton has a rough labelling**, in page three's sense with one change:
free ends keep a distance of at least μ = (smallest w)/20 from the rims of their block, not 8% of its length. (Page
three's lemma needs only some fixed distance, with L large.)

For a branch N let m(N) = μ + (sum of w over all junctions above N). Let **Pos(N)** be the
set of t in [0, |N|] for which N has a rough labelling with *root on top at t*, the gap above the root's block *open*,
and every free end at least m(N) inside its block. Let β(N) be the total length of [0, |N|] missing from Pos(N).
The claim is that β(N) is small, so Pos(N) is never empty.

## 2. The two ingredients

**An end stretch**, length s, root end to be on top at t. For t = s use one block. Otherwise cut it into A = [0, t],
holding the root on its top, and B = [t, s], and join them by their cut edge across the boundary t.

* t > s/2: B's cut end is pinned at its top, s. Its mirror image in t is 2t − s, inside A: A's cut end is free there.
* t < s/2: A's cut end is pinned at its bottom, 0. Its mirror image in t is 2t, inside B: B's cut end is free there.

The other end of B, when its cut end is the free one, is the tip of the stretch: no edge uses it, so it is pinned.
Either way the gap above A carries one edge and it has a free end. So Pos holds everything except a little near 0,
s/2 and s: β ≤ 4m ≤ 8W.

**A junction**, with branches P and F. Take a labelling of P with root on top at t (block A) and open gap, and a
labelling of F whose root end node is free at some point x of its line. Insert just above A the junction node u
(length 0) and then the parent stretch R (length w); put the whole line of F above the line of P, or below it. The new
edges are:

* A to u, and u to R: all these points are at t, on the boundaries, so they fit exactly;
* u to F's root: across the boundary between P's stack and F's line. It fits when F's free point is the mirror image
  of u: **x = |P| − t + w** (F above) or **x = |F| − t** (F below).

The old edges of P that crossed the gap above A now cross a gap widened by R. Each has a free end (the gap was open),
and that end moves by at most w to fit again. Their boundary goes where it was, or above R if it was that gap. No other
edge changes. Every boundary has exactly one edge.

**The new root** is the far end of R, on top of R: at **t + w** (F above) or **|F| + t + w** (F below). The edges
across the gap above R are the old ones across the gap above A, which have free ends, and, if F is above, the edge to
F's root, whose F end is free. **So the gap above the new root is open again.** This is the step that lets the rule
repeat.

The free root of a branch F with a junction: if t ∈ Pos(F), the point t − w(F)/2 is in the middle of the root's block,
so it can serve as x. For an end stretch take one block; any x not within m of its rims serves.

## 3. Every position can be reached

Let S ≤ B be the total lengths of the two branches; the new tree has length B + S + w.

| P | F goes | new root z | where x must lie | z covers (up to small gaps) |
|---|---|---|---|---|
| small | above | t + w | S − t + w in F = big | (w, S + w) |
| big | below | S + t + w | S − t in F = small | (S + w, 2S + w) |
| big | above | t + w | B − t + w in F = small | (B − S + 2w, B + w) |
| small | below | B + t + w | B − t in F = big | (B + w, B + S + w) |

Rows one and two give (w, 2S + w). Rows three and four give (B − S + 2w, |N|). They overlap because B < 3S − w. So
every z above w is covered by some row. A point z is lost only if the t or the x it asks for is missing, and each row
asks by a shift or a reflection, which keeps lengths. Hence, with X, Y the branches,

β(N) ≤ 4 (β(X) + β(Y)) + 2 (c(X) + c(Y)) + 3W ,

where c, the extra loss of a free root, is at most 4W for an end stretch and w(F) ≤ W for a junction. So
β at height h is at most 8·(β at height h−1) + 19W, which from β ≤ 8W gives β ≤ 11·8^h W ≤ 0.11 ℓ. The whole tree has
Pos non-empty. ∎

Margins: each junction above moves a free point by at most its w, which is why m(N) adds them up; condition 2 makes
the middle of a root block (w(F)/2 from the rims) far more than m(F) inside it.

## 4. From rough to real

Page three's lemma: a skeleton with a rough labelling gives an α-labelling of every tree whose pieces are L times the
lengths used (roughly), [mixed](../../GLOSSARY.md#lobster), and nearly balanced between the colours, L large. Here
"nearly" means: off by much less than μL, and since a stretch is cut where the rule says, every long part of a
stretch must be balanced. The pinned–pinned edges here all join neighbouring blocks, where the fit does not depend on
colour counts.

L must be huge for tall skeletons (μ is about W·8^−H). Nothing is claimed about how huge.

## 5. Checked by program

[`ride.py`](longarms6/ride.py) does §2 in exact fractions and re-checks every condition of a rough labelling from
scratch. [`realize.cpp`](longarms6/realize.cpp) builds a real tree from the result, using page three's piece labeller,
and tests the labelling from the definition. `sh src/lobster/longarms6/run.sh`.

* Rough labellings: heights 1 to 6, 20 random skeletons each, 20 asked root positions each: 2400 of 2400 built and
  checked (up to 163 blocks).
* Real trees: six saved solutions in [`certs/`](longarms6/certs/) built and tested: heights 2 (19,700 to 31,923
  nodes; `run.sh`) and 3 (250,578 to 354,420 nodes; `./realize certs/h3_1.txt 24000`, about 3 minutes each, run once).
  These use larger w than §1 asks, so that the trees stay small; the rule worked anyway.

## 6. What this does not do

* **Short parent stretches are needed here.** Equal lengths, or a longer stretch above, are not covered; page three's
  search finds rough labellings for many such shapes, without a rule.
* **Lopsided junctions** (one branch over 3 times the other) leave a hole in the middle of §3's table. Page two's
  joins work in the opposite regime (one branch far outweighed); the two have not been combined.
* Junctions of four or more paths, bare stretches (not mixed), colour-biased stretches.
* Kotzig 1973, Remark 13, conjectures that among all trees of one shape made from **bare** paths only finitely many
  have no α-labelling. This is the same kind of question, for stretches with hair and for one region of lengths only;
  it does not settle any case of it.

## 7. Prior work

Method: the joining rule (Kotzig 1973, Lemma 5) and the pieces of README §43.4. Trees built by hanging arms on arms to
any depth are known when the hung pieces match in size (Barrientos 2025; Sethuraman and Murugan 2016); with free
lengths, not found in what we have read
([notes](../../notes/literature_long_arms_29dec.md), a short search).
