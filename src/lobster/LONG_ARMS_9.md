# How long can a parent stretch be? Observation: the limit does not seem to shrink with height

**Found.** [Page eight](LONG_ARMS_8.md) asks every parent stretch to be at most 1/(100·8^H) of the shortest end stretch,
H the height. The same rule in fact works far beyond that: with the lowest parent stretches **a tenth** of an end
stretch, 89% to 100% of asked root positions build at every height tried (1 to 7), and every skeleton tried has one.
So the 8^H in page eight looks like a product of its counting argument, not of the construction.

**Status: Observation** (random skeletons to height 7, exact arithmetic; no proof; the last two sections are a coarse
search). These are rough labellings;
page eight's lemma turns any one with a margin into real trees.

![share of root positions that build, by height](../../figures/long_arms9_relax.png)

## Words

| Handle | Plain meaning |
|---|---|
| parent stretch, end stretch, height, root position | as on [page eight](LONG_ARMS_8.md) |
| lowest parent stretch | that of a junction whose two branches are end stretches; each one higher up is shorter by the stated factor |

## Numbers

End stretches 1 to 1.2. Share of 20 asked positions built, 20 complete skeletons per cell (heights 1 to 4,
[`relax.py`](longarms9/relax.py)), 10 random ones (5 to 7, [`tall.py`](longarms9/tall.py)). Each parent stretch 8 times
the one above:

| lowest parent stretch | h=1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| 0.03 | .97 | .98 | .98 | .99 | | | |
| 0.1 | .90 | .89 | .92 | .94 | .97 | .99 | 1.00 |
| 0.3 | .51 | .48 | .47 | .42 | .71 | .76 | .76 |
| 1 | .03 | 0 | 0 | 0 | | | |

With a factor of 3 in place of 8 the picture is the same, a little lower at 0.3 (.21 at height 4). With **the same**
length at every level it collapses with height (.04 at height 4 already at 0.001): some shrinking upward is needed, as
condition 2 of page eight says.

## What it means

* A theorem with a condition free of H (say: parent stretches at most a tenth, each at most a third of the one below)
  is likely to be reachable with this same rule. The missing part is an argument that the positions lost at one level do
  not pile up at the next; page eight simply adds them.
* **Equal lengths are out of this rule's reach** already at height 1, where [page five](LONG_ARMS_5.md) shows they can be
  done with more block orders. So comparable lengths need more orders, not longer arguments about this one.

## Why it dies, and which extra move helps

A long parent stretch goes into the gap above the parent child's top block, and every old free end across that gap has to
move by the stretch's whole length. With comparable lengths the free end is pushed out of its block. That is the wall
for this rule; only parent children taken as a single piece (nothing crosses) survive.

[`moves.py`](longarms9/moves.py) tries extra moves, re-matching all cut edges to boundaries each time and checking the
result exactly. Share of root positions built (each parent stretch 8 times the one above):

| lowest parent stretch | height | the one rule | other child in any gap, re-matched | **also parent stretch cut in two** |
|---|---|---|---|---|
| 0.3 | 1 / 2 / 3 | .51 / .48 / .47 | the same | **.67 / .75 / .80** |
| 1 (equal) | 1 / 2 / 3 | .03 / 0 / 0 | the same | **.14 / .09 / 0** |

* Moving the other child's line into other gaps and re-matching **adds nothing**.
* **Cutting the parent stretch**, with only one part in that gap, adds much. The extra column is a lower bound: the
  search guesses the parent child's root at a few places only, and was cut off by time at height 3 (40 and 100
  positions there).

So the next rule to look for cuts the parent stretch, probably in more than two parts as the lengths even out.

## Handover (29 Dec 2026, from the session that wrote pages four to nine)

Open, in order: (1) a rule with the parent stretch cut: start from `joins2` in `moves.py`, replace the guessed root
places by the exact set (each block order gives an interval of positions, two linear programs), and see which cut orders
carry the coverage; (2) an argument for page eight's theorem with a condition free of the height (§ above, the table by
height); (3) lopsided junctions: not tried. The idea on the table is that the heavy branch's stretch does the work of
page four's Theorem 4.
