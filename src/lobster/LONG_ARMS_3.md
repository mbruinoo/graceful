# Skeletons of any shape: rough labellings

*29 Dec 2026: the step from rough to exact (§2) is superseded by the lemma written out in [page seven](LONG_ARMS_7.md) §1 and [page eight](LONG_ARMS_8.md) §3 (neither refereed).*

**Found.** To label a tree with far-apart junctions it is enough to solve a much looser puzzle about a handful of
intervals on a line (a *rough labelling*, §1). A solution gives an exact
[α-labelling](../../GLOSSARY.md#alpha-labelling) of every tree of that shape whose stretches are long enough and close
to the lengths used. A computer search solves the puzzle for shapes that pages [one](LONG_ARMS.md) and
[two](LONG_ARMS_2.md) do not reach, for example ten junctions arranged as three equal three-junction branches round a
centre. No general rule that always solves it was found.

**Status.** §1 and §2 are an argument, not refereed (29 Dec 2026), resting on Statement D (README §43.4, **Proved**,
computer-assisted). Each shape in §3 rests on one certificate found by computer. Nothing here is proved for all shapes.

![a rough labelling and what an edge must satisfy](../../figures/long_arms3_rough.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| skeleton, junction, stretch | a node with three neighbours is a junction; the paths-with-hair between them, or to a free end, are stretches; the skeleton is the shape with stretch lengths forgotten | three arms at one node: 1 junction, 3 stretches |
| block | a junction node alone, or one of the pieces a stretch is cut into | 1 junction + 3 stretches cut in 3 = 10 blocks |
| cut edge | a tree edge between two blocks | 10 blocks: 9 cut edges |
| boundary | the point between two neighbouring blocks in the chosen order | 10 blocks: 9 boundaries |
| pinned end, free end | of a block's two end nodes, one is at the very bottom or top of the block (within 4 places); the other may be anywhere | |
| colour, place | colour the tree in two colours; inside a block each colour has its own places 0, 1, 2, … | |
| mixed | as on page one: the middle letters are not all 1s and 3s, and not 0 and 2 in turn | |

## 1. Rough labelling

Cut every stretch into pieces. Give each block a length (0 for a junction) and put the blocks in an order along a line,
so each block is an interval. Give **each boundary its own cut edge**, with the edge's two blocks on the two sides of
it. Each cut edge needs a point in each of its two blocks, at its end nodes, such that

> **the boundary is exactly halfway between the two points.**

A pinned end's point is the bottom or top of its block. A free end's point is anywhere in its block, not nearer than 8%
of the block's length to either rim. A junction's point is its own place. When both ends are pinned the two distances to
the boundary must be 0.

## 2. From rough to exact

**The exact condition.** Label every block alone with an α-labelling and stack the blocks in the order: a block's places
of each colour are moved up by the number of nodes of that colour below it. A block with N nodes below it and n nodes of
its own then uses the edge sums N, …, N + n − 2. The sums not used are exactly one per boundary: (nodes below the
boundary) − 1. So the whole labelling is an α-labelling **if and only if** each boundary's cut edge has that sum.
(This is the joining rule of pages one and two, Kotzig 1973, for any number of blocks.)

**The lemma.** Suppose a skeleton has a rough labelling. Take a tree of that shape whose pieces, in nodes, are L times
the lengths (within a small factor), mixed, and nearly balanced between the two colours. For L large it has an
α-labelling.

*Why.* A node on place p of its colour, in a block with S nodes of that colour below, sits at about 2(S + p) in the
stacked line when colours are balanced. So "the edge's sum is right" reads "the boundary is halfway between the two ends",
up to an error made of the colour imbalance below and a few units for the pinned ends. Choose the pinned end on a place
0 to 4 from its rim. The sum condition then fixes the free end's place; the 8% margin is of size L and swallows the
error, so the place exists. Where both ends are pinned the two blocks touch the boundary and the two small places are
chosen to add up. Statement D then labels each piece with its two end nodes on those places (one of them is within 4
of a rim). ∎

The bounds (how large L, how much imbalance) are not worked out: they depend on the certificate.

## 3. What the search finds

[`rough.cpp`](longarms3/rough.cpp) looks for a rough labelling by random local search, with every stretch cut into 3.
When it finds one it builds a real tree of that shape, computes the places, labels the pieces and tests the whole tree
from the definition. Saved solutions are in [`certs/`](longarms3/certs/); `sh src/lobster/longarms3/run.sh` rebuilds
and tests a tree from each (10 seconds, no search). `sh src/lobster/longarms3/search.sh` repeats the random tally.

Shapes (junctions J; all stretches the same length): **path** = junctions in a row, each with one arm; **bin** = a
complete binary shape; **tri** = three equal binary branches round a centre; **rand** = a random tree of junctions.

| test | rough labelling found | exact labelling built and tested |
|---|---|---|
| 10 named shapes: path 3, 5, 7, 10; tri 4, 10; bin 7; random shapes of 7, 9, 9 junctions | 10 of 10 (saved) | 10 of 10 |
| random shapes, equal lengths, 3 to 9 junctions, 6 each, 150 s each | 22 of 24 | 22 of 22 |
| random shapes, lengths 1 to 2 units, 3 to 7 junctions, 6 each | 17 of 18 | 17 of 17 |

Every tree tested had more than 10,000 nodes. The misses are searches that ran out of time (all at 7 or 9
junctions). Also not found in the time given: path of 15, complete binary of 15, random of 11. **No shape has been
shown to have no rough labelling**; larger shapes are limited by the search, as far as seen.

**Beyond page two.** *tri 10* with all stretches about equal is not reached by pages one and two: wherever it is rooted,
some join has two composite branches that both outweigh what the stretch above can repair. Some other shapes in the
table are covered by page two (all complete binary ones with balanced colours).

## 4. What is left

* **A rule.** Something that writes down a rough labelling for every skeleton. That, with §2, would give every tree with
  far-apart junctions, up to the next two points. The search's solutions have not yet shown a pattern.
* **All length ratios.** A certificate covers lengths near the ones used. One skeleton needs finitely many certificates
  only if the margin can be kept over every ratio; unlike lengths were sampled, not covered.
* **Colour-biased stretches.** §2 assumes each piece is nearly balanced. A biased stretch needs the two colours tracked
  separately in the rough puzzle.
* Referee, reader B, Lean. Stretches that are not mixed, short arms, bare legs.

## 5. Prior work

Method: the joining rule (Kotzig 1973) and the pieces of §43.4. The idea of relaxing the labelling and then repairing is
familiar from Adamaszek, Allen, Grosu and Hladký, "Almost all trees are almost graceful" (**Classical**; their
relaxation is different: more labels than nodes). No new literature search was made for this page.
