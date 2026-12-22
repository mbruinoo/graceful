# Glossary, with a picture for every word

One heading per word, so a reply can link straight to it (`GLOSSARY.md#root`). The pictures are drawn by
[`src/figs/glossary.py`](src/figs/glossary.py) and the other scripts in [`src/figs/`](src/figs/); the examples in
them are found by brute force from the definitions.

## Root

The node we choose to give the number 0. The notebook's symbol for it is *v*. (Earlier pages say "hub".)

![root, branch node, leaf, inner node](figures/gloss_root_branch_node.png)

## Branch node

Any node with three or more neighbours (blue ring in the picture under [Root](#root)). The root is often chosen
to be one, but any node can be a branch node.

## Leaf

A node with exactly one neighbour (green in the picture under [Root](#root)).

## Inner node

A node that is neither a leaf nor the root (white in the picture under [Root](#root)).

## Branch

A node together with everything hanging below it, seen from the root.

![limb, branch, leg](figures/gloss_limb_branch_leg.png)

## Limb

A branch that starts at a neighbour of the root (the shaded boxes in the picture under [Branch](#branch)). A limb
is either a [leg](#leg) (bare) or an [arm](#arm) (not bare). (Earlier pages say "arm". "Limb" has some precedent for a rooted
piece hanging at a node, for instance in Schwenk's work on trees; from memory, not re-checked.)

## Arm

A limb that is not a leg: it carries at least one side node (limbs 2 and 3 in the picture under [Branch](#branch)).
Legs are bare; arms carry things. (README §36 says "arm" for any limb; its arms are caterpillars, so nearly all of
them are arms in this sense too.)

## Leg

A branch that is a bare path, as in a spider (limb 1 in the picture under [Branch](#branch)). A leg can hang at
any node; when it hangs at the root it is a limb.

## Spine

A path through the tree taken as its backbone.

![spine and caterpillar](figures/gloss_spine_caterpillar.png)

## Caterpillar

A tree in which every node is on the spine or is a leaf hanging directly on it (picture under [Spine](#spine)).
A *lobster* allows nodes two steps from the spine; a *k-distant tree*, k steps.

## Graceful numbering

Number the n nodes 0 to n − 1 so that the edges, measured as differences, are 1, 2, …, n − 1, each exactly once.
Put each node on a line at its number and draw each edge as an arc: then every arc length appears exactly once.
The notebook calls the numbers *slots*, the arcs *brackets*, and the whole picture a *graceful line*.

![a graceful numbering, and a leaf coming off](figures/w3_example.png)

## Comes off alone

A leaf comes off alone if deleting it and closing the gap leaves a graceful numbering of the smaller tree. It
happens exactly when every arc longer than the leaf's own passes over the leaf's slot and every shorter arc
stays clear of it.

![why the leaf comes off alone](figures/w3_separator.png)

## Ready

A numbering is ready for a new leaf at a node p if a slot can be opened so that the bigger tree, with the new leaf
on p, is graceful. It is "comes off alone" read backwards.

![statement R: ready at each inner node](figures/r_example.png)

## Throat

A gap between two neighbouring slots that every arc passes over.

![throat](figures/gloss_throat.png)

## W3

Candidate. Take any branch node as root. Then some graceful numbering with the root on 0 has a leaf, not on the
root, that comes off alone. Picture under [Graceful numbering](#graceful-numbering). Status and evidence:
[`src/count/WRITEUP.md`](src/count/WRITEUP.md), [`src/w3/WRITEUP.md`](src/w3/WRITEUP.md).

## R

Candidate. Take any branch node as root and any inner node p. Then some graceful numbering with the root on 0 is
ready for a new leaf at p. Picture under [Ready](#ready). Status and evidence:
[`src/w3/WRITEUP.md`](src/w3/WRITEUP.md).

## Staircase

A graceful numbering in which, going from each arc to the next shorter one, the left end stays put or steps one
slot to the right; the longest arc starts at 0. The arcs nest like steps. The trees drawn this way are exactly the
[caterpillars](#caterpillar) (Classical, Rosa 1967; README §2). The star is the simplest staircase.

![star, staircase, one jump](figures/gloss_staircase.png)

Four staircases and the caterpillar each one draws. Each "stay" gives a node one more leaf; each "step" moves the
spine on. The literature has no single word for this: it is the classical caterpillar labelling, a special
α-labelling.

![four staircases](figures/gloss_staircases.png)

## Jump

Lift one arc and put it down somewhere else at the same length, so that the picture is a tree before and after
(right-hand panel under [Staircase](#staircase)). Kotzig's conjecture asks whether jumps connect all graceful
numberings on the same slots; README §33 proves it when two arcs may move at once. Status of the one-arc case:
open; [`src/stairstep/WRITEUP.md`](src/stairstep/WRITEUP.md) settles it when the long arcs already form a staircase
and there is room on one side.
