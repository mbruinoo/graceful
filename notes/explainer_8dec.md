<!-- The explainer of 8 Dec 2026, kept as it was. Several statements are out of date. The current page: ../EXPLAINER.md -->

# One page: what this project found, in words you can say out loud

*Status words are used exactly as in `CLAUDE.md`. "Proved" means a written argument plus two independent
referee reads inside this project; none of it has been reviewed by outside mathematicians.*

## The problem

Take any tree with `n` vertices. Number the vertices `0 … n−1` so that the edges, measured as the difference
of their two end numbers, come out as `1, 2, …, n−1`, each exactly once. The **Graceful Tree Conjecture**
(Rosa, 1967) says this can always be done. It is open.

## The picture

Put the numbers on a line. Each edge becomes a **bracket** (an arch) between two points. "Graceful" means: one
arch of every width. Everything below is about moving, adding and removing arches in that picture.

## The idea: grow the tree one leaf at a time

Open a gap in the line, drop in a new point, and hang it on an old point with one new arch. Old arches that span
the gap get one wider; the rest stay.

**The leaf rule** (Proved; also checked in Lean for all sizes): this keeps the picture graceful exactly when the
arches spanning the gap are *the widest ones*. Then the new arch has only two possible partners, one each side.

A tree is **buildable** if it can be grown from a single edge this way, graceful at every step.

## What is Proved

1. **Arms of any sizes.** A centre with any number of arms, each arm carrying any number of leaves, plus at least
   one leaf on the centre: always buildable, centre at 0. The recipe is a *two-pointer walk*: two partners, one
   moves a step each time the other is fed. (README §15, "Unequal arms".)
2. **The classical diameter-4 labelling is buildable.** The textbook labelling (centre at 0, odd centre degree)
   was known to be graceful; we show it can be *grown* leaf by leaf, in an explicit order: leaves nearest the
   middle of their pool come off first. (README §15, Theorem CH.)
3. **Stacking.** Any graceful tree with a chosen vertex at 0 can sit in the "stomach" of a spider whose legs are
   added in rings, and stay graceful. (README §13/§15.)
4. **The two-leaf rule.** Add two points at once. Old arches widen by 0, 1 or 2. There is an exact pattern test
   for when all widths stay different, and it leaves exactly two widths free for the two new arches.
   (README §15, "Two leaves at once".)

## What is observed, not proved

* One leaf at a time is **not enough**: 1,514 trees on 12–17 vertices cannot be built that way at all.
* Two leaves at a time builds **every tree up to 17 vertices** from one edge, including those 1,514.
* Two leaves at a time alone is **not enough either**: the spider with legs 6, 13, 20 (40 vertices) has no such
  build. Mixing one-leaf and two-leaf moves builds it.
* The live conjecture: *every tree can be grown from one edge by one-leaf and two-leaf moves.* It would imply the
  Graceful Tree Conjecture. It is stronger than that conjecture, so it is not easier; its value is that it comes
  with a picture and with rules that can be proved family by family.

## What is new, as far as we could check

The one-leaf *step* is in print (Dagal–Hugo 2021; MathWorld credits E. Pegg, 2026). We did not find in print: the
exact rule for when the step is legal, "buildable" as a property, the band lemma and the two-pointer walk, the
buildability of the classical diameter-4 labelling, or the two-leaf rule. The literature search covered Gallian's
survey and what could be opened online; several theses and older papers could not be read.

Also Proved since this page was written: spiders with legs a, b, b+1 (and a few relatives) are built by two-leaf
moves alone. Two-leaf moves alone **Fail** on 138 of the three-leg spiders up to 55 vertices (first at 40), and the
number of one-leaf fixes needed grows with size; these families were already known graceful, so this is a limit of
the method, not a new result about trees.

8 Dec, later: mixing one-leaf and two-leaf moves also **Fails**. The spider with legs 5, 20 and 26 (52 vertices)
cannot be built from any starting edge; two independently written exhaustive searches agree. So "grow every tree
by inserting one or two leaves" cannot be the whole proof. Do not say the mixed method builds every tree.

## What not to say

* Not "we proved the conjecture" or "we are close". No all-trees statement is proved.
* Not "new" without "as far as our search went".
* Not "verified" for anything beyond the Lean file, which checks the leaf rule and the two-pointer lemma only.

## A fair one-sentence version

"We found a way to *grow* graceful trees one or two leaves at a time, with exact drawable rules for when a step is
legal; it proves gracefulness constructively for some families, explains why one leaf at a time must fail, and
leaves a concrete conjecture about two-leaf growth."

## Things to show

* Film of rules tried on real trees at 25/50/100: `src/attack2/explore/wallmap/try_25_50_100.gif`
* The two-leaf move: `src/attack2/explore/legmove/gif/two_leaf_m12.gif`
* A 40-vertex build with its Lean check: `src/attack2/explore/band2/gif/lean_build40.gif`, `lean/Walk40.lean`
* Stacking: `src/rules/equal/gif/stack.gif`
