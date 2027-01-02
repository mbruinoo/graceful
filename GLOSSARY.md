# Glossary, with a picture for every word

One heading per word, so a reply can link straight to it (`GLOSSARY.md#root`). In most pictures the red-orange node is the
[root](#root). The pictures are drawn by the `gloss*` and other scripts in [`src/figs/`](src/figs/); every example is found by
search from the definition, and the script checks the property it shows. What **Proved**, **Classical**, **Conjecture**,
**Observation** and **Fails** mean: [Status words](#status-words).

<!-- contents -->

**[Shapes of trees](#shapes-of-trees)**: [Node](#node) · [Tree](#tree) · [Degree](#degree) · [Root](#root) · [Branch node](#branch-node) · [Leaf](#leaf) · [Share of leaves](#share-of-leaves) · [Busy node](#busy-node) ·
[Inner node](#inner-node) · [Skeleton](#skeleton) · [Branch](#branch) · [Limb](#limb) · [Arm](#arm) · [Leg](#leg) ·
[Path](#path) · [Star](#star) · [Double star](#double-star) · [Spider](#spider) · [Spine](#spine) · [Caterpillar](#caterpillar) ·
[Lobster](#lobster) · [Lobster with both ends on chosen places](#lobster-with-both-ends-on-chosen-places) · [Inner node as a joint](#inner-node-as-a-joint) · [Stiff side](#stiff-side) · [Forced place](#forced-place) · [K-distant tree](#k-distant-tree) ·
[Comb](#comb) · [Half-comb](#half-comb) · [Word](#word) · [Bare run](#bare-run) · [Side](#side) · [Every number its side allows](#every-number-its-side-allows) ·
[T(a, b, L)](#ta-b-l) · [Banana tree](#banana-tree) · [Symmetrical tree](#symmetrical-tree) · [Tree name](#tree-name)

**[The line picture](#the-line-picture)**: [Graceful labelling](#graceful-labelling) · [Slot](#slot) · [Arc](#arc) · [Graceful line](#graceful-line) · [Rail](#rail) · [Placement](#placement) ·
[Tree placement](#tree-placement) · [Outer bracket](#outer-bracket) · [Shadow](#shadow) · [Gap](#gap) · [Sorted gap](#sorted-gap) · [Throat](#throat) ·
[Alpha-labelling](#alpha-labelling) · [Tucking into the gap](#tucking-into-the-gap) · [Level](#level) · [Wall, region](#wall-region) · [Zigzag](#zigzag) · [Staircase](#staircase) ·
[Permutation of a line](#permutation-of-a-line) · [Loop](#loop) · [Depth](#depth) · [Core](#core) · [Ring](#ring) · [Block](#block) ·
[Rainbow copy](#rainbow-copy)

**[Moves](#moves)**: [Comes off alone](#comes-off-alone) · [Corner leaf](#corner-leaf) · [End pin](#end-pin) · [Rigid line](#rigid-line) · [Ready](#ready) · [Sorted-gap insert](#sorted-gap-insert) ·
[True pair](#true-pair) · [Near-miss move](#near-miss-move) · [Chain](#chain) · [Loop move](#loop-move) · [Transfer](#transfer) · [Slide](#slide) ·
[Right slide](#right-slide) · [Jump](#jump) · [Re-hang](#re-hang) · [Way-back condition](#way-back-condition) · [Stuck request](#stuck-request) · [Repair](#repair) ·
[Parity rule for repairs](#parity-rule-for-repairs) · [Walk at fixed size](#walk-at-fixed-size) · [Piece layout](#piece-layout) · [J-step](#j-step) · [Frozen step](#frozen-step) · [Tower](#tower) ·
[Turn](#turn) · [Inside out](#inside-out) · [Slot set](#slot-set) · [Evenly leafed caterpillar](#evenly-leafed-caterpillar) · [Halving a caterpillar](#halving-a-caterpillar) · [Insertion in a tail](#insertion-in-a-tail) ·
[Full branch](#full-branch) · [Balance rule](#balance-rule) · [Reached by a cut](#reached-by-a-cut) · [Wide node](#wide-node) · [Marked slot set](#marked-slot-set) · [Segment](#segment) ·
[Two at once](#two-at-once) · [Shell](#shell) · [Keep and swap](#keep-and-swap) · [Birth step](#birth-step) · [Swap for a leg of 3](#swap-for-a-leg-of-3) · [Nest](#nest) ·
[Pair swap](#pair-swap) · [Held number](#held-number) · [Leaves on one side](#leaves-on-one-side)

**[Lemmas and rules](#lemmas-and-rules)**: [Bracket rule](#bracket-rule) · [Pair rule](#pair-rule) · [Block 02](#block-02) · [Port](#port) · [Sibling lemma](#sibling-lemma) · [Clean set](#clean-set) ·
[Clone lemma](#clone-lemma) · [Leaf cone](#leaf-cone) · [Survival rule](#survival-rule) · [Fixed-end lemma](#fixed-end-lemma) · [Throat lemma](#throat-lemma) · [Gluing lemma](#gluing-lemma) ·
[Root-end lemma](#root-end-lemma) · [Cut rule](#cut-rule) · [Path law](#path-law) · [Two-stars lemma](#two-stars-lemma) · [Closed build](#closed-build) · [Two-stack lemma](#two-stack-lemma) ·
[Zigzag trap](#zigzag-trap) · [Two-bracket step](#two-bracket-step) · [Ring rule](#ring-rule) · [Depth law](#depth-law) · [Spine theorem](#spine-theorem) · [Leaf hand-over](#leaf-hand-over) ·
[Leafy lobster theorem](#leafy-lobster-theorem) · [Any-slot theorem](#any-slot-theorem) · [Hanging rule](#hanging-rule) · [Sinking of the root](#sinking-of-the-root) · [End lemma](#end-lemma) · [Sealed corner](#sealed-corner)

**[Candidates and conjectures](#candidates-and-conjectures)**: [Graceful Tree Conjecture](#graceful-tree-conjecture) · [W3](#w3) · [R](#r) · [R star](#r-star) · [E](#e) · [E4](#e4) ·
[PD](#pd) · [PD4](#pd4) · [HUB3](#hub3) · [UL](#ul) · [LAST(2)](#last2) · [Universal line](#universal-line) ·
[C5](#c5) · [TE](#te) · [Home](#home) · [Ready share](#ready-share) · [TL](#tl) · [Conjecture A](#conjecture-a) ·
[Conjecture B](#conjecture-b) · [Conjecture B3](#conjecture-b3) · [Kotzig's graph](#kotzigs-graph) · [Conjecture G](#conjecture-g)

**[Older words](#older-words)**: [Growth placement](#growth-placement) · [Anchor](#anchor) · [Run](#run) · [Island](#island) · [Hole](#hole) · [Clean cut](#clean-cut) ·
[Gap split](#gap-split) · [Deal](#deal) · [Zigzag deal](#zigzag-deal) · [Fattening](#fattening) · [Seam](#seam) · [Skolem sequence](#skolem-sequence) ·
[Debt](#debt) · [Tidiness](#tidiness) · [Spare label](#spare-label) · [Spare leaf](#spare-leaf) · [One-band line](#one-band-line) · [Bracket](#bracket) ·
[Dot](#dot) · [Label](#label) · [Cycle](#cycle) · [Fold](#fold) · [Buildable](#buildable) · [Insert](#insert) ·
[Dog-ear](#dog-ear) · [Mid](#mid) · [Starfish](#starfish) · [Main gap](#main-gap) · [Umbrella](#umbrella) · [Hub](#hub) ·
[Bush](#bush) · [Peel](#peel) · [Charge](#charge) · [Tip identity](#tip-identity) · [Free-neighbour cut](#free-neighbour-cut) · [Short piece with v](#short-piece-with-v) ·
[Slide statement](#slide-statement) · [Middle statement](#middle-statement) · [Alpha for lobsters with at most 3 edges per node](#alpha-for-lobsters-with-at-most-3-edges-per-node) · [Doubling](#doubling) · [Flip](#flip) · [Leaf at 0](#leaf-at-0) ·
[Leaves at the gap](#leaves-at-the-gap) · [Subdivision](#subdivision) · [Glue at a node](#glue-at-a-node) · [Copies at every node](#copies-at-every-node) · [Two copies joined](#two-copies-joined) · [Stacking](#stacking) ·
[Two copies joined by a path](#two-copies-joined-by-a-path) · [Leaves on every node](#leaves-on-every-node) · [Forbidden ending, Y-leg](#forbidden-ending-y-leg) · [Parity property](#parity-property) · [Perfect matching](#perfect-matching) · [Status words](#status-words) ·
[Reserve](#reserve)

<!-- end of contents -->

# Shapes of trees

## Node

One of the points of a tree. Two nodes joined by an edge are *neighbours*. (Older pages say "dot" or "vertex".)
Picture under [Root](#root).

## Tree

Nodes joined by edges so that there is exactly one way to walk from any node to any other. A tree with n nodes has
n − 1 edges. Picture under [Root](#root); a drawing that is *not* a tree is under [Placement](#placement).

## Degree

The number of neighbours of a node. "v of largest degree" means that no node has more neighbours than v. Picture
under [PD4](#pd4), where the root has degree 4 and the node on slot 5 has degree 5.

## Root

The node we choose to give the number 0. The notebook's symbol for it is *v*. (Earlier pages say "hub".)

![root, branch node, leaf, inner node](figures/gloss_root_branch_node.png)

## Branch node

Any node with three or more neighbours (blue ring in the picture under [Root](#root)). The root is often chosen
to be one, but any node can be a branch node.

## Leaf

A node with exactly one neighbour (green in the picture under [Root](#root)).

## Share of leaves

How many of a tree's nodes are leaves, as a part of all its nodes. "A share of leaves" in a result means: a part fixed in advance, however small (say 1 node in 100), and the tree has at least that many. In the picture, 15 of the 40 nodes are leaves; a long path has only 2, however long it is.

![a graceful tree of 40 nodes, 15 of them leaves, and its linear diagram](figures/middle.png)

## Busy node

A node with many neighbours. "No busy node" in a result means: a limit is fixed in advance, as large as you like (say 10), and no node has more neighbours than that. In the picture, the centre of a star is as busy as a node can be.

![a star, whose centre is a busy node, and a double star](figures/gloss_star_double_star.png)

## Inner node

A node that is neither a leaf nor the root (white in the picture under [Root](#root)).

## Skeleton

What is left of a tree when all its leaves are taken off: the [inner nodes](#inner-node) and the edges between them. A tree is its skeleton
together with one number for each inner node, how many leaves sit there. Picture under [Leaf cone](#leaf-cone): there the skeleton
is v with two neighbours h and p, or v, p and two big nodes on p.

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

A branch that is a bare path, as in a [spider](#spider) (limb 1 in the picture under [Branch](#branch)). A leg can hang at
any node; when it hangs at the root it is a limb.

## Path

A tree that is one bare line of nodes, with no side nodes. Picture under [Anchor](#anchor).

## Star

One node joined to all the others.

![star and double star](figures/gloss_star_double_star.png)

"The star" can also mean its simplest graceful line: every arc starts at slot 0 (first panel under
[Conjecture A](#conjecture-a)).

## Double star

Two neighbouring nodes; every other node is a leaf on one of the two (picture under [Star](#star)).

## Spider

A tree with one centre and any number of [legs](#leg). S(3, 2, 1, 1) is the spider with legs of 3, 2, 1 and 1 nodes.
("Starfish" is the author's name for it.)

![a spider](figures/gloss_spider.png)

## Spine

A path through the tree taken as its backbone.

![spine and caterpillar](figures/gloss_spine_caterpillar.png)

## Caterpillar

A tree in which every node is on the spine or is a leaf hanging directly on it (pictures under [Spine](#spine) and
[Lobster](#lobster)). Every caterpillar is graceful: **Classical** (Rosa 1967; README §2). See [Staircase](#staircase).

## Lobster

A tree with a spine that every node can reach in at most 2 steps. A caterpillar allows 1 step.

![caterpillar, lobster, 3-distant tree](figures/gloss_lobster.png)

For a reader who knows none of the words: [what the note on lobsters provides, as a moving picture](figures/paper_for_everyone.gif)
([frame by frame, as stills](figures/paper_for_everyone/README.md)).

## Lobster with both ends on chosen places

Take a [lobster](#lobster) whose spine nodes are bare, carry one leaf, or carry a leg of 2 nodes. The question is which
numbers its two spine ends (green) can be given in an [α-labelling](#alpha-labelling). Each square of the lower picture is one
pair of places. The green squares are promised at every size from 19 nodes, unless a count mod 2 forbids it
([`src/lobster/ANYLETTERS.md`](src/lobster/ANYLETTERS.md); **Proved**). The upper picture shows why: the longest arcs use only
the two ends of the spine, and what is left is a shorter lobster.

![one lobster, one step of the argument, and the pairs of places](figures/lobster_anyletters.png)

The same question with one more thing a spine node may carry, a node with two leaves (right end of the top row below). These are
all lobsters with at most 3 edges per node; three bare spine nodes in a row are left out. The statement and its exact status
are in [`src/lobster/DEG3.md`](src/lobster/DEG3.md).

![the four things a spine node may carry, and one step of the argument](figures/lobster_deg3.png)

## Inner node as a joint

Two trees can be joined by a new edge if the two nodes at its ends can be given numbers that fit. For a [lobster](#lobster) this
was known for the two ends of the spine. The picture shows how to steer a node v in the middle: cut the spine next to v, label
each piece alone, and put one labelling inside the other. The orange piece holds the smallest numbers and pushes v up by 3.
Statement and its exact status: [`notes/proofs/lobster_every_node_27dec.md`](notes/proofs/lobster_every_node_27dec.md).

![a lobster in three pieces, and its linear diagram](figures/lobster_every_node.png)

## Stiff side

Cut a lobster at a node v of the spine and read one of the two parts outward from v. Leave out its first few letters. The part
is stiff if what follows is completely regular (only spine nodes with a leaf or a forked branch, say) and its far end then
fixes a parity: in the picture, ending in a bare node is stiff, ending in a node with a leaf is allowed. The statements about
inner nodes leave stiff sides out. Exact definition: [`notes/proofs/lobster_every_node_27dec.md`](notes/proofs/lobster_every_node_27dec.md) §2.

![a stiff side and an allowed side](figures/stiff_side.png)

## Forced place

Sometimes a node cannot have every number its [side](#side) allows, only every second or every third one, whatever
[α-labelling](#alpha-labelling) is chosen. This happens when, counting one more edge at the node, all the node counts
of edges in each side agree when divided by 2 (or 3). In the picture the middle node of a path of 5 nodes, which is to
get one more edge, is never number 0 or 2 in its side. Argued by hand, not yet refereed:
[`src/lobster/DEG4.md`](src/lobster/DEG4.md) §6.

![two small examples of forced places](figures/lobster_deg4_places.png)

## K-distant tree

A tree with a spine that every node can reach in at most k steps: k = 1 gives the caterpillars, k = 2 the
[lobsters](#lobster). Picture under [Lobster](#lobster).

## Comb

A spine with exactly one leaf on every spine node.

![comb and half-comb](figures/gloss_comb.png)

## Half-comb

A caterpillar whose spine nodes are bare in turn: bare, then a node with 0, 1 or 2 leaves, then bare, and so on
(right side of the picture under [Comb](#comb)). These are the arms of the [any-slot theorem](#any-slot-theorem).

## Word

The leaves along a spine, written as digits: 0201 means no leaf on the first spine node, two on the second, none on the
third, one on the fourth (README §36).

![the word 0201](figures/gloss_word.png)

## Bare run

Spine nodes without a leaf that follow each other directly. The tree at the top has a bare run of 11 nodes. A bare run at an
end of the tree is a *tail* ([`src/catpos/ALLCAT.md`](src/catpos/ALLCAT.md)).

![a caterpillar with a bare run of 11 nodes](figures/allcat.png)

## Side

Colour the nodes of a tree with two colours so that every edge joins two different colours. Every tree can be
coloured this way, in one way only (up to swapping the colours). The nodes of one colour are a *side*. In the
picture, red and blue are one side (6 nodes) and grey is the other (3 nodes). In an α-labelling one side gets all
the small numbers and the other side all the large ones. The literature says *bipartition* for the colouring and
*stable set* or *partite set* for a side.

![one tree, its two sides, and one node given each number its side allows](figures/every_place.png)

## Every number its side allows

The model sentence (the author, 26 Dec 2026): *every node can be given every number its side allows.* In full:
colour the tree in two colours as under [Side](#side); pick a node; for each number that its side receives (in
the picture 0 to 5 for the red node) there is an α-labelling of the whole tree that gives the node that number.
The picture shows the six labellings for one node. The sides can also be swapped, so that the node's side gets
the large numbers; that is the same picture mirrored. Older pages say "every node takes every place of its side"
(*place*: which of its side's numbers the node gets, counted from the small end).

## T(a, b, L)

The family of README §24 to §26: a middle node w joined to A (which has a leaves), to B (which has b leaves) and to a
bare path of L edges.

![T(2, 3, 3)](figures/gloss_t_abl.png)

## Banana tree

A root, some *stems* hanging on it, and at the end of every stem a node with its own bunch of leaves (README §20 to
§22). Older words there: *mid* for the stem node, *hub* for the node with the leaves. S(J, A, M): J stems of A nodes
each (the end node included), M leaves on every end node.

![a banana tree](figures/gloss_banana.png)

## Symmetrical tree

A rooted tree in which all nodes at the same distance from the root have the same number of nodes hanging on them. Also
called *spherically symmetric* (README §11, §22). Graceful: **Classical** (credits in README §22).

![a symmetrical tree](figures/gloss_symmetrical.png)

## Tree name

A way to write a rooted tree as text. Each pair of brackets is one node, and inside it stand the nodes that hang on it.
The outer pair is the root. In [`src/w3`](src/w3/WRITEUP.md) and [`src/count`](src/count/WRITEUP.md), square brackets
`[]` mark one special leaf or node.

![how to read a tree name](figures/gloss_tree_name.png)

# The line picture

## Graceful labelling

Number the n nodes 0 to n − 1 so that the edges, measured as differences, are 1, 2, …, n − 1, each exactly once.
Put each node on a line at its number and draw each edge as an arc: then every arc length appears exactly once.
The notebook calls the numbers *slots*, the arcs *brackets*, and the whole picture a *graceful line*.

![a graceful labelling, and a leaf coming off](figures/w3_example.png)

## Slot

A place on the line, numbered from 0. Every slot holds one node. "Slot", "number" and "label" mean the same thing.
(README §1 to §12 mostly number the slots from 1.)

![slots and arcs](figures/gloss_slot_arc.png)

## Arc

An edge of the tree, drawn on the line. Its *length* is the difference between its two slots. The notebook's older word
is *bracket*. Picture under [Slot](#slot).

In the author's words: "Put the nodes on the number line. Each edge is drawn as an arc, and its length is the
distance between its two nodes. An edge of length 3 has 2 nodes under it." A node or slot is *under* an edge when it
lies strictly between the edge's two ends. (Older entries say the arc "passes over" it. The whole picture is the *linear diagram* of the labelling, the
author's preferred name, 22 Dec 2026; the literature says *linear layout* or *arc diagram*, and calls the distance
between an edge's ends its *length* there too. Older entries say "graceful line".)

![an edge of length 3 and a path of 4 nodes](figures/gloss_length.png)

Edges are sized by length, paths and legs by counting nodes: *an edge of length 3* is 3 apart on the number
line; *a path of 4 nodes* is four nodes in a row. (The literature also says "a path of length 3" for that path,
counting its three edges.)

## Linear diagram

Nodes on a line at 0, 1, 2, …, with edges drawn as arcs above it. The preferred name for the picture; older pages say
*graceful line*. Picture under [Slot](#slot).

## Graceful line

The picture of a [graceful labelling](#graceful-labelling): one node on every slot, one arc of every length. Picture
under [Slot](#slot). In the write-ups, "a line of T" always means a graceful line of the tree T.

## Rail

The track on which the arc of one length can move. The longest arc has one place, the next one two places, and so on
(README §1).

![rails](figures/gloss_rail.png)

## Placement

A choice of one place on every [rail](#rail) (README §1). All lengths then appear once, but the arcs need not form a
tree.

![a tree placement, and one that is not](figures/gloss_placement.png)

## Tree placement

A placement whose arcs do form a tree (left side of the picture under [Placement](#placement)). It is the same thing as a
[graceful line](#graceful-line) of that tree.

## Outer bracket

The longest arc. It always joins the two end slots. README §27: a line that can be built at all can be built inside its
outer bracket, with both end nodes staying put (**Proved**).

![the outer bracket](figures/gloss_outer_bracket.png)

## Shadow

The arcs that pass over one gap between two neighbouring slots (README §25). In the picture under
[Sorted-gap insert](#sorted-gap-insert), the blue arcs are the shadow of the gap.

## Gap

An ordinary word, used for more than one thing; always say what it is a gap between or in. In the linear diagram: the
space between two neighbouring nodes, "the gap between nodes 3 and 4" (the dotted lines in the pictures under
[Throat](#throat)). Other uses in the notebook: a place opened to take a new leaf ("open a gap", an empty slot); a
number not yet used as a label ([run](#run)); and the older [Main gap](#main-gap).

## Sorted gap

A gap whose shadow is exactly the k longest arcs, for some k (README §24). Only at such a gap can a
new leaf go in. Picture under [Sorted-gap insert](#sorted-gap-insert).

## Throat

A gap between two neighbouring slots that every arc passes over.

Older word. In replies say it plainly: *a gap with every arc above it*. Any gap has some number of arcs above it; this
is the case where that number is all of them. A labelling with such a gap is an [α-labelling](#alpha-labelling), the
literature's term.


![throat](figures/gloss_throat.png)

Six more on 8 nodes, three with a throat and three without. Of the 752 graceful labellings on 8 nodes, 132 have a
throat; two trees on 8 nodes have none in any labelling (`python3 src/figs/throats.py`).

![throats, with and without](figures/gloss_throats.png)

## Alpha-labelling

A graceful labelling with a [throat](#throat): colour the nodes in turn, blue and yellow, and all blue numbers are smaller
than all yellow ones. **Classical** (Rosa 1967). Not every tree has one. Other names met in the
literature: "bipartite" and "interlaced" labelling (from memory, not re-checked; the notebook does not use them).

![an alpha-labelling](figures/gloss_alpha.png)

## Tucking into the gap

The joining move for α-labellings (in the literature this family of constructions goes back to Kotzig and to Stanton and Zarnke). Take a tree A with an [α-labelling](#alpha-labelling) and a tree B with a graceful labelling. Pull the two sides of A apart at the gap that has every arc above it, set B down in the opening, and add one new edge from the node of A just left of the opening to the node of B with B's largest number. Every arc of A grows by the number of nodes of B, B's arcs are unchanged, and the new edge fills the one missing length. If B is also α-labelled, so is the result.

![B tucked into the gap of A](figures/tuck_alpha.png)

## Level

Give every node a height so that each edge goes up exactly 1 from its smaller number to its larger number. The *levels*
of a labelling are the heights used. An [α-labelling](#alpha-labelling) has two levels; the picture has three (bottom, middle, top).
**Observation:** for every tree on up to 16 nodes and every leaf of it, some graceful labelling with at most three levels lets
that leaf [come off alone](#comes-off-alone). With two levels this **Fails** at 7 nodes ([write-up](notes/walls_dimensions_26dec.md)).
From 27 Dec 2026: two levels are enough for every tree on up to 16 nodes except a centre with exactly three leafy branches
(**Observation**, [write-up](notes/three_levels_27dec.md)). A *wrong leaf* is a leaf that alone breaks the two levels, orange here:
![one leaf the wrong way](figures/three_levels_one_leaf.png)

![three levels, and a leaf that comes off](figures/walls_levels.png)

## Wall, region

Let the nodes slide along the line to positions between the whole numbers. A *wall* is where two edges have the same length. A *region* is everything
that can be reached without touching a wall. No region holds two graceful labellings, so every move crosses a wall
(argued, not refereed; [write-up](notes/walls_dimensions_26dec.md)). In the picture one wall is crossed: the red and the blue edge trade lengths.

![one wall crossed](figures/walls_one_wall.png)

## Zigzag

The graceful line of a path that jumps from one end of the line to the other and works inwards: 0, 6, 1, 5, 2, 4, 3. With the
root at the end of a path and on slot 0, it is the only graceful line (README §32, §33).

![the zigzag](figures/gloss_zigzag.png)

## Staircase

A graceful labelling in which, going from each arc to the next shorter one, the left end stays put or steps one
slot to the right; the longest arc starts at 0. The arcs nest like steps. The trees drawn this way are exactly the
[caterpillars](#caterpillar) (**Classical**, Rosa 1967; README §2). The star is the simplest staircase.

![star, staircase, one jump](figures/gloss_staircase.png)

Four staircases and the caterpillar each one draws. Each "stay" gives a node one more leaf; each "step" moves the
spine on. The literature has no single word for this: it is the classical caterpillar labelling, a special
α-labelling.

![four staircases](figures/gloss_staircases.png)

Another way to see it (the author's, 22 Dec 2026): a staircase is a graceful line in which no two arcs cross.
**Observation**, every graceful line on at most 10 nodes: no crossing exactly when staircase
(`python3 src/figs/noncrossing_check.py 9`).

## Permutation of a line

With the root on slot 0, every other node owns one arc: the one towards the root. Write down, for each slot, the length of
the arc that its node owns. Every length appears once, so this is a shuffle of the numbers 1 to N. The notebook writes it
π (README §30).

![the permutation and its loops](figures/gloss_permutation.png)

## Loop

Follow the [permutation](#permutation-of-a-line): from a slot, go to the slot whose number is the length it owns, and so
on. You always come back to the start. The slots you visit form a *loop* (also called *cycle*). Picture under
[Permutation of a line](#permutation-of-a-line). Loops cannot all stay short: see [C5](#c5).

## Depth

How many slots lie between a node and the [throat](#throat), or, for a [core](#core), between the first node of the core and
the core's edge (README §34, §36). README §35 counts one more: there the nodes next to the throat are at *distance* 1.

![depth of each node](figures/gloss_depth.png)

## Core

The last m nodes of a leg, sitting on m neighbouring slots, joined to the rest by an arc of length m, with every other arc
passing over them (README §34). (README §22 uses "core" for something else: a fixed pattern at the two ends of the line.)

![a core](figures/gloss_core.png)

## Ring

The part of a core that lies around a smaller core of the same shape and depth (README §34). In §35 a ring can be a small
branch instead of part of a bare leg.

![a ring round a smaller core](figures/gloss_ring.png)

## Block

A whole [branch](#branch) sitting on neighbouring slots, with every arc from outside passing over all of it
([`src/blocks`](src/blocks/WRITEUP.md), [`src/w3`](src/w3/WRITEUP.md) §8). (README §11 also says "block" for a stretch of used slots.)

![a block](figures/gloss_block.png)

## Rainbow copy

Give every possible arc a colour, its length. A graceful labelling is then a copy of the tree with every colour once: a *rainbow* copy, the
literature's word. On a circle every length has equally many places; on the line the longest arc has only one, and under the condition "every arc
above one gap" so has the shortest. *Pinned* means that one chosen node must stand on one chosen number (the red node in the second picture;
[notes](notes/rainbow_26dec.md)).

![every arc coloured by its length, and a tree with one arc of each colour](figures/rainbow.png)

![one tree as arcs and as dots; places per length on the line and round a circle](figures/rainbow_line_cycle.png)

# Moves

## Comes off alone

A leaf comes off alone if deleting it and closing the gap leaves a graceful labelling of the smaller tree. It
happens exactly when every arc longer than the leaf's own passes over the leaf's slot and every shorter arc
stays clear of it. (Older word: the leaf *peels*.)

![why the leaf comes off alone](figures/w3_separator.png)

## Corner leaf

A leaf, not the [root](#root), at one end of the longest arc or of the shortest arc of a labelling with a gap
that has every arc above it ([alpha-labelling](#alpha-labelling)). Taking it away always leaves such a labelling of the
smaller tree, with the leaf's neighbour now at the end of its side; putting it back there is always allowed. For
branches with at most 3 edges at a node, some labelling with a corner leaf exists for 96% of (branch, slot) pairs
at 14 nodes and 99.5% at 17 (**Observation**, all branches); [`src/deg3/WRITEUP.md`](src/deg3/WRITEUP.md).

![a corner leaf and the line without it](figures/gloss_corner_leaf.png)

## End pin

A node held at the outer end (place 0) or at the inner end (the last place) of its side. Taking away a
[corner leaf](#corner-leaf) frees the leaf's own corner and holds its neighbour on the matching corner of the other
side, so a request never needs more than one end pin at each end ([`src/pair`](src/pair/WRITEUP.md) §3). An end pin
that is not a leaf and has no leaf beside it stops the corner-leaf chain.

![removing a corner leaf pins its neighbour](figures/gloss_end_pin.png)

## Rigid line

A line with no leaf on any of its four corner places (the two outer ends and the two inner ends) and no split into an
outer and an inner piece: no corner leaf comes off and no cut takes it to smaller lines. Smallest example: the path of
7 nodes with the root at one end on place 2 and the node two steps in at the outer end; that request has exactly one
line, and it is rigid ([`src/pair`](src/pair/WRITEUP.md) §3).

![the only line of the request is rigid](figures/gloss_rigid_line.png)

## Ready

A numbering is ready for a new leaf at a node p if a slot can be opened so that the bigger tree, with the new leaf
on p, is graceful. It is "comes off alone" read backwards.

![statement R: ready at each inner node](figures/r_example.png)

## Sorted-gap insert

Open a new slot at a [sorted gap](#sorted-gap) and put a leaf in. The arcs over the gap grow by one, and the new arc takes
the length that this sets free. The rule is **Proved** (README §24, T2; credit there: Younso; MathWorld's "leaf
extension").

![a sorted-gap insert](figures/gloss_sorted_gap_insert.png)

## True pair

Two leaves that do not come off alone, but do come off together and leave a graceful line (README §29;
[`src/thin`](src/thin/WRITEUP.md)). Which pairs do this is settled by the [pair rule](#pair-rule).

![a true pair](figures/gloss_true_pair.png)

## Near-miss move

Hang a new leaf one slot short of where the sorted-gap rule wants it. The line is then not graceful: one length comes
twice and one is missing. A second leaf repairs it at once (README §25).

![a near-miss move](figures/gloss_near_miss.png)

**Observation:** sorted-gap inserts and near-miss moves together build every tree on n ≤ 16 nodes (README §25).

## Chain

A line built up from a single edge, one move at a time, with a graceful line after every move (README §27). A line that has
a chain is called *buildable*. The kind of move allowed is named by a letter: T (sorted-gap inserts only), N, B, A (more
and more two-leaf moves).

![a chain](figures/gloss_chain.png)

## Loop move

Take all nodes of one [loop](#loop), or of several, and hang each of them directly on the root. The line stays graceful, and
it does so only for whole loops. **Proved** (README §30). Older words: *fold*, and *unfold* for the way back. (§19 uses
"folds" for something else: see [Tidiness](#tidiness).)

![a loop move](figures/gloss_loop_move.png)

## Transfer

Move two leaves a and b from one node u to another node w. This keeps the line graceful when the slots of a and b add up
to the slots of u and w (README §31; from Hrnčiar and Haviar 2001, **Classical**). The same sum rule moves whole branches
([operations page](OPERATIONS.md#re-hang-one-or-two-branches)).

![a transfer](figures/gloss_transfer.png)

## Slide

Move one arc one step along its [rail](#rail). The slide is *legal* if the picture is a tree before and after (README §1).

![a legal slide and one that is not](figures/gloss_slide.png)

## Right slide

A [slide](#slide) one step to the right (middle panel under [Slide](#slide)). See [Conjecture A](#conjecture-a).

## Jump

Lift one arc and put it down somewhere else at the same length, so that the picture is a tree before and after.

![a jump](figures/gloss_jump.png)

Kotzig's conjecture asks whether jumps connect all graceful labellings on the same slots; README §33 proves it when two arcs
may move at once. Status of the one-arc case: open; README §37 (**Proved**) settles it when the long arcs already form a
[staircase](#staircase) and there is room on one side.

## Re-hang

A [jump](#jump) read on the tree: one arc is lifted and put down elsewhere at the same length, every node keeps its place,
and one branch now hangs by another of its nodes on another node. In a labelling with a gap that has every arc above it
both ends of the arc change, so a single leaf is never re-hung this way ([`src/rehang`](src/rehang/WRITEUP.md) §1).

![a re-hang that frees a corner leaf](figures/gloss_re_hang.png)

## Way-back condition

After a [re-hang](#re-hang) took the edge x–y of a tree T to x′–y′ and gave the tree T2, a line of T2 turns into a line of T by moving
that arc back exactly when x and y are as far apart as x′ and y′. A line of T2 need not have this
([`src/rehang`](src/rehang/WRITEUP.md) §4).

![one line of T2 leads back, another does not](figures/gloss_way_back.png)

Some graceful labelling with this condition is called a *way back*. If the edge taken out and the edge put in have no node in common, there is one in every case
checked from 11 nodes on (**Observation**; [`src/jump0`](src/jump0/WAYBACK.md)).

![one labelling serves two trees](figures/gloss_exchange_way_back.png)

## Stuck request

A request (the root on a given place, some nodes pinned at the ends) whose lines are all [rigid](#rigid-line) and stay so after any
number of [re-hangs](#re-hang) that keep the root and the pinned places. The smallest has 8 nodes
([`src/rehang`](src/rehang/WRITEUP.md) §7).

![the smallest stuck request](figures/gloss_stuck_request.png)

## Repair

One leaf of a gracefully labelled tree is hung on another node. Its edge now usually has a length that is already in use. A repair puts a few edges
elsewhere so that every length occurs once again, for the new tree. Its size is the number of edges that end up in another place. In random
labellings a search finds repairs of about 10 edges at 50 to 1,000 nodes ([`src/jump0`](src/jump0/WRITEUP.md)); that is what the search finds, not a bound. The shortest
possible repair is smaller but grows slowly with the number of nodes, so no fixed number is enough (**Observation**, sampled; [`src/repair`](src/repair/WRITEUP.md)).

![a repair that changes 3 edges](figures/gloss_repair.png)

## Parity rule for repairs

A leaf is to move from node q to node p. If the numbers of q and p differ by an odd number, every [repair](#repair) gives a new number to some node that has an even
number of edges in the new tree. So leaves alone cannot do it, unless p was itself a leaf. The reason: multiply each node's number by its number of edges and add up. In every graceful labelling
of a tree with n nodes this sum has the parity of n(n − 1)/2 ([`src/repair`](src/repair/WRITEUP.md) §2; **Proved**, ledger row 219).

![a repair that must move a node with two edges](figures/gloss_repair_parity.png)

## Walk at fixed size

A way to build a graceful labelling of a wanted tree without ever changing the number of nodes: start from a labelled tree, move one leaf at a time towards
the wanted tree, and do a [repair](#repair) after each step. The start can be the star or a random labelling; the second works much
better ([`src/jump0`](src/jump0/WRITEUP.md) §4).

![half way on the two routes](figures/gloss_walk_fixed_size.png)

## Piece layout

Cut a tree into [caterpillars](#caterpillar) and lay them from the outside in: each piece takes the lowest and the highest numbers still unused, as a zigzag. Each place between two
pieces leaves one length free: the number of nodes not yet laid. If the cut edges have exactly those lengths, in any order, the labelling is graceful. The rule is
Classical (Koh, Rogers and Tan 1980, Theorem 5 with Corollary 7a); it is also that of the [shells](#shell). Here it is used for a whole given tree ([`src/jump0`](src/jump0/WAYBACK.md),
[`src/layout`](src/layout/WRITEUP.md)). Equal branches at one node can be laid without any search, their roots alternately high and low (second picture).

![a tree in three pieces](figures/gloss_piece_layout.png)

![five equal stars at one node, laid by rule](figures/layout_equal_stars.png)

## J-step

Go from one graceful line of a tree to another line of the *same* tree, with the root staying on slot 0 and at most j arcs
changing place. A *3-step* moves at most 3 (README §34).

![a 2-step](figures/gloss_j_step.png)

## Frozen step

A step that puts in one leaf or one [true pair](#true-pair) and moves nothing else; the old nodes only shift to make room.
Every floor in the picture under [Tower](#tower) is a frozen step (README §32).

## Tower

A line grown by [frozen steps](#frozen-step) only, with the root on slot 0 all the time (README §32).

![a tower](figures/gloss_tower.png)

## Turn

One round of the [ring rule](#ring-rule): at depth t, add 2t + 1 leaves, with 3-steps in between, until the core has its
old shape again, one ring further in (README §34).

![one turn at depth 1](figures/gloss_turn.png)

## Inside out

Take a line with a [throat](#throat) and reverse the order of the nodes on each side. Length L becomes n − L, so the line
stays graceful ([`src/hub`](src/hub/WRITEUP.md)).

![inside out](figures/gloss_inside_out.png)

## Slot set

All the slots on which the root of a [branch](#branch) can stand, counted from the outside, in lines that have a [gap with every arc
above it](#throat). A leaf has the slot set 0. The set says how deep a waiting node may be when the branch is put in
([`src/e2e`](src/e2e/WRITEUP.md) §3).

![the slots of a root](figures/e2e_slotset.png)

## Evenly leafed caterpillar

A [caterpillar](#caterpillar) whose spine nodes carry at most one leaf each, with at most 2 bare spine nodes in a row, at most 3 with a leaf in a row, and the bare
nodes spread evenly: in every stretch of the spine the bare nodes at even steps and those at odd steps differ by at most 2 in number (for some choice of the spine: it may end at a leaf or one step before). From 16 nodes on every node
of it can stand on every place of its side (**Proved**, with a computer-checked base, 23 Dec 2026: [`notes/proofs/catpos_23dec.md`](notes/proofs/catpos_23dec.md); the condition is on some reading of the spine).

![evenly leafed and not](figures/catpos_even.png)

## Halving a caterpillar

Cut a spine edge near the middle, label each half with a [gap with every arc above it](#throat), and put one half inside the other. It works when the two ends of the
cut edge are equally far from the gap in their halves. A node v of the inner half then stands further in by as many places as the outer half has nodes on v's side
([`src/catpos`](src/catpos/WRITEUP.md)). The rule for joining is Classical (Kotzig).

![halving](figures/catpos_halving.png)

## Insertion in a tail

A way to make a bare tail 4 nodes longer (or 8, 12, …). Remove one special edge x–y of the tail: the one whose length is the number of nodes on x's side of the [gap with every arc above it](#throat). Put new nodes at both ends of the line and on both sides of the gap, and run the path through them. If the end of the tail
stood in the middle of its side, it still does ([`src/catpos/TAIL.md`](src/catpos/TAIL.md); built from Kotzig 1973, Theorem 4, Lemma 5 and the exchange of Lemma 9; the insertion itself is not in that paper (one paper checked; no novelty claimed)).

![4 new nodes in a tail](figures/catpos_tail.png)

## Full branch

A branch whose root can stand on every slot of its side: its [slot set](#slot-set) is everything. The branch in the picture under
[Slot set](#slot-set) is full. A full branch hung on the root of a full branch is full again when the sizes are balanced
([`src/e2e`](src/e2e/WRITEUP.md), Theorem J; **Proved**, README §39).

![two full branches joined](figures/e2e_join.png)

## Balance rule

In a line with a [gap with every arc above it](#throat), take every node that is not a leaf: (its number of edges − 1) times its
steps from the middle of its own side, counted positive towards the gap. The sum is 0. So some slots are impossible for a root before
any search ([`src/slots`](src/slots/WRITEUP.md), Lemma 1; **Proved**, README §41). For large branches with at most 3 edges at every node
it seems to be nearly the only obstacle (Observation, to 18 nodes).

![the balance rule](figures/slots_balance.png)

## Reached by a cut

A pair (tree, [node](#node) v) is reached when some edge can be cut so that the joining rule builds a [graceful
labelling](#graceful-labelling) with v near an end of the line: the side holding v must have an
[α-labelling](#alpha-labelling), the other side only a graceful one. The middle of a spider with 4 legs of 2 nodes is
never reached ([note](notes/near_end_28dec.md)).

![a pair no cut reaches](figures/near_end_wide.png)

## Wide node

A node joined to all nodes of the other side of the line, or to all but a few. Its arcs use one solid block of lengths, and the lengths
left over crowd onto two nodes. So few of its neighbours can have further neighbours. This is why a tree of diameter 4 (no path has more than 5 nodes) has
a [gap with every arc above it](#throat) only if it is a [caterpillar](#caterpillar) ([`src/slots`](src/slots/WRITEUP.md), Lemma 4; **Proved**, README §41).

![a wide node](figures/slots_wide.png)

## Marked slot set

The part of the [slot set](#slot-set) that remains when one more thing is asked of the line: a given leaf y
[comes off alone](#comes-off-alone), or the line is [ready](#ready) at a given node p ([`src/slots`](src/slots/WRITEUP.md) §4).

![a marked slot set](figures/slots_marked.png)

## Segment

A branch with one deeper branch cut off at a node p. We keep two numbers for each line of it: the slot of the root b and the
number of slots between p and the [throat](#throat). Segments are put together like links of a chain
([`src/e2e`](src/e2e/WRITEUP.md) §3).

![a segment and the same one inside out](figures/e2e_segment.png)

## Two at once

The last two branches of the root put in together, when neither would fit after the other. In the picture the legs of 7 and 9
nodes go in together ([`src/e2e`](src/e2e/WRITEUP.md) §5). A rule by nested [shells](#shell): [`src/two`](src/two/WRITEUP.md).

![two legs put in at once](figures/e2e_two.png)

## Shell

One piece of a few [branches](#branch) put in at the same time, the pieces nested inside one another like shells. Every shell but the
innermost has a [gap with every arc above it](#throat), and the next shells go into that gap. The arcs inside all the shells then
leave free exactly the numbers "nodes still open before shell 1, before shell 2, …", and the arcs that join the shells must take
those lengths, in any order (Classical: Koh, Rogers and Tan 1980, Theorem 5 with Corollary 7a). In the picture, legs of 4 and 10 nodes are cut into four shells ([`src/two`](src/two/WRITEUP.md)).

![four shells](figures/two_shells.png)

## Keep and swap

The two ways to put two whole branches in at once with two [shells](#shell). *Keep* is one after the other: the outer branch's
arc at the root is the longest. *Swap*: the two arcs at the root trade lengths and the outer branch's root moves to the root's side
of the line. Swap reaches depths that one after the other cannot ([`src/two`](src/two/WRITEUP.md) §2).

![keep and swap](figures/two_swap.png)

## Birth step

A leaf becomes an [inner node](#inner-node): it gets its first leaf, or two or three leaves at once. The tree below has one inner node
less. A few old edges (at most 3) may be re-placed; the rest only makes room. In the picture one edge is re-placed. Used to climb from
one [skeleton](#skeleton) to the next bigger one ([`src/skel`](src/skel/WRITEUP.md)).

![a leaf becomes an inner node](figures/skel_birth.png)

## Swap for a leg of 3

Three leaves of the root, on the slots a, x − a and x − 2a, move to the top of the line. The slots and lengths they
leave are just right for a leg of 3 nodes on the node at slot x ([`src/leg3`](src/leg3/WRITEUP.md); argued there, not
refereed).

![the swap](figures/gloss_swap.png)

## Nest

A way to give one node q any number of legs of 2 nodes at once. The new nodes go into a gap with every arc above it, as nested
pairs: first with last, second with last but one, and so on. In each pair the node at an even distance from q is joined to q. The even lengths
are then used from q and the odd ones inside the pairs. It works when q stands next to the gap or one slot away
([`src/tips`](src/tips/WRITEUP.md) §1; **Proved**, README §38).

![the nest](figures/tips_nest.png)

The situation it answers, "many short legs": one node q carrying several bare paths of 2 or 3 nodes. Same example
drawn as a tree and as a linear diagram:

![many short legs on one node](figures/gloss_short_legs.png)

## Pair swap

Three pairs of a [nest](#nest) become two legs of 3 nodes, on the same six slots and with the same six lengths
([`src/tips`](src/tips/WRITEUP.md) §2; **Proved**, README §38). Not the same move as the [swap for a leg of 3](#swap-for-a-leg-of-3).

![the pair swap](figures/tips_swap.png)

## Held number

A number skipped on purpose while a [zigzag](#zigzag) numbers a caterpillar, and given to a later leaf. In the upper picture the second
spine node has 0; the zigzag runs to the left end first, then on to the right, and the number 1 is held for a later leaf (red).
Chung and Hwang (1981) do this when all spine nodes have the same number of leaves. For other caterpillars see
[the write-up](notes/pdf_batch5_24dec.md).

![a held number, and leaves on one side](figures/pdf_batch5.png)

## Leaves on one side

The nodes of a tree fall into two sides, so that every edge joins one side to the other. Barrientos and Minion (2017) ask for trees
where any numbers of leaves may be hung on the nodes of one side and the tree still has an [α-labelling](#alpha-labelling). The lower picture above
is one: any leaves on the yellow and blue nodes. That follows from Corollary V (README §39, **Proved**).

# Lemmas and rules

## Bracket rule

A leaf comes off alone exactly when every longer arc passes over its slot and every shorter arc does not. **Proved**
(README §24, T1). Same rule as [Comes off alone](#comes-off-alone).

![the bracket rule, yes and no](figures/gloss_bracket_rule.png)

## Pair rule

Tells when two leaves come off together. Look at an arc and count how many of the two leaves it passes over: 0, 1 or 2.
Arcs shorter than both leaf arcs must count 0, and arcs longer than both must count 2. For the lengths in between, write
the counts in order of length: the row must be made of the pieces "1" and "02". **Proved** (README §24, T4).

![the pair rule](figures/gloss_pair_rule.png)

## Block 02

The piece "02" in the [pair rule](#pair-rule): of two arcs next to each other in length, the shorter passes over neither
leaf and the longer over both. README §29: without it, [PD](#pd) **fails** at 10 nodes, so an induction has to carry it.
Picture under [Pair rule](#pair-rule).

## Port

A gap where a new leaf on the node w fits ([sorted](#sorted-gap), and at the right distance from w). *Port lemma*: after a leaf
goes in, the gap beside it, on the side away from w, is again a port. So a port takes leaves for ever. **Proved** (README
§26).

![a port](figures/gloss_port.png)

## Sibling lemma

If a leaf comes off alone, a second leaf on the same node can be slid in right beside it, on the far side from that node.
Both then come off alone, and so does every leaf that did before. **Proved** (README §28).

![the sibling lemma](figures/gloss_sibling_lemma.png)

## Clean set

A set of leaves such that every arc passes over as many of them as there are shorter arcs in the set. One leaf is clean exactly
when it comes off alone. A clean set always comes off together; a pair that needs a [block 02](#block-02) comes off
but is not clean (README §29). Picture under [Clone lemma](#clone-lemma). (README §9 calls a leaf "clean" in a growth placement: see
[Clean cut](#clean-cut).)

## Clone lemma

A [clean set](#clean-set) can be doubled in place: every leaf gets a copy immediately beside it, on the side away from its
node. The new line is graceful and every other clean set stays clean. **Proved** (README §29).

![the clone lemma](figures/gloss_clone_lemma.png)

## Leaf cone

All the trees that one graceful line gives by doubling [clean sets](#clean-set) in place ([clone lemma](#clone-lemma)). A single
clean leaf on a node adds 1, 2, 3, … leaves there; a clean pair on one node adds 2, 4, 6, …; a clean pair with one leaf on each of two nodes
adds the same number to both. The new leaf y still comes off alone in all of them. If a few cones together hold every choice of leaf numbers,
those few lines settle [R](#r) for the whole [skeleton](#skeleton) ([`src/ready`](src/ready/WRITEUP.md)).

![one line gives every bigger hub](figures/ready_cone.png)

## Survival rule

Tells which leaves still come off alone after a new leaf goes in at a port. An old leaf survives if the new gap lies under its
arc, or if it lies under the new leaf's arc, but not both. A leaf that did not come off alone before does not start
to. **Proved** (README §29).

![the survival rule](figures/gloss_survival_rule.png)

## Fixed-end lemma

If a line with the root on an end slot can be built at all, it can be built with the root on that end from the first edge to
the last move. **Proved** (README §27).

![the fixed-end lemma](figures/gloss_fixed_end.png)

## Throat lemma

Put a new leaf into the [throat](#throat), on a node beside it. The new leaf comes off alone, there is again a throat, and
every other leaf that came off still does (except that node, if it was a leaf itself). **Proved** (README §29).

![the throat lemma](figures/gloss_throat_lemma.png)

## Gluing lemma

Take a line with a [throat](#throat) and a node w beside it, and a second line with w on slot 0. Put the second line into the
throat of the first, joined at w: the result is graceful (**Classical**: Huang, Kotzig and Rosa 1982). A leaf comes off
the big line exactly when it comes off its own part (**Proved**, README §29).

![the gluing lemma](figures/gloss_gluing_lemma.png)

## Root-end lemma

If the root v has only one [inner node](#inner-node) next to it, the root end of the tree can be cut off and glued back on. Lay v and the nodes after it, up
to the first node w that branches, as a [zigzag](#zigzag); lay the branch at w, a smaller tree, with w on 0; slide it into the [throat](#throat)
beside w. v stays on 0, and a leaf that comes off alone still does. A use of the [gluing lemma](#gluing-lemma); argued, not refereed
([`src/skel`](src/skel/WRITEUP.md)).

![the root end glued on](figures/skel_strip.png)

## Cut rule

A way to build a labelling that is ready for a new leaf out of two smaller ones. Cut the edge from a node w down to a node b. Lay the rest with the
root on 0 and the [branch](#branch) at b by itself; slide the branch into the [gap with every arc above it](#throat). It fits when b is as many slots from the end of
its line as there are slots between w and that gap. Both parts have a set of such numbers (see [slot set](#slot-set)); one common number is enough. Argued, not refereed
([`src/skel`](src/skel/WRITEUP.md) §5).

![a branch slides into the gap](figures/skel_cut.png)

## Path law

Hang a bare path on a node, one node at a time, by [sorted-gap inserts](#sorted-gap-insert). It stops after at most 2 nodes, or
it can go on for ever. It goes on for ever exactly when the node is on an end slot, or the line has a throat and the node
is on the arc of length 1. **Proved** (README §29).

![the path law](figures/gloss_path_law.png)

## Two-stars lemma

The root has two neighbours that carry leaves, and otherwise only leaves of its own. With the root on slot 0, a leaf of the
one neighbour and a leaf of the other never both come off alone. **Proved** (README §29).

![the two-stars lemma](figures/gloss_two_stars.png)

## Closed build

A way to number a tree node by node, starting with the root on 0: at every moment the unused numbers are one block, and so are
the unused lengths (Van Bussel 2004; README §31). With one node per step this works for all trees on n ≤ 15 and **fails**
at 16 nodes.

![a closed build](figures/gloss_closed_build.png)

## Two-stack lemma

A step of a [closed build](#closed-build) that hangs the new node on one of the two nodes at the edges of the unused block never
depends on the size of the tree. Every stage of such a build is itself a graceful line. **Proved** (README §31).

![the two-stack lemma](figures/gloss_two_stacks.png)

## Zigzag trap

[Frozen steps](#frozen-step) can run one leg for ever only while the line is a [zigzag](#zigzag). Once off the zigzag they never get back
to it, and the leg stops. So no [tower](#tower) built from finitely many starts reaches all trees. **Proved**
(computer-assisted; README §32).

![the zigzag trap](figures/gloss_zigzag_trap.png)

## Two-bracket step

If a graceful line with the root on slot 0 is not the star, moving one or two arcs gives a graceful line of a tree in which the
root has more neighbours. So every line is at most N − deg(v) such steps from the star. **Proved** (README §33).

![a two-bracket step](figures/gloss_two_bracket_step.png)

## Ring rule

At depth 1 to 8, a long enough leg in [core](#core) form can grow for ever by single leaves and 3-steps, all inside the core:
one [turn](#turn) after another, [ring](#ring) inside ring. The line needs a throat and the root on slot 0. **Proved**
(computer-assisted; README §34). Pictures under [Ring](#ring) and [Turn](#turn).

## Depth law

On a line with a [throat](#throat), take for every node (2 minus its number of neighbours) times its distance to the throat, and add
up. The sum is always (n + 2 + D²)/2, where D is the difference between the two sides. **Classical** (the *tip
identity*, Younso; README §35).

![the depth law](figures/gloss_depth_law.png)

README §34 has a second, different "depth law" (**Proved**): while two legs grow, their depths together rise by one per two
nodes, so a turn at depth t needs at least 2t + 1 leaves.

## Spine theorem

Every tree that has a path with at most 3 further nodes hanging at each path node, any shapes in any order, is graceful.
**Proved** (computer-assisted; README §35).

![the spine theorem](figures/gloss_spine_theorem.png)

## Leaf hand-over

Hang a leaf at an [arm](#arm)'s centre instead of at a [spine](#spine) node, and leave it on its slot. On a line with a gap with every arc above it, all leaves that go
from one node to another change their edge length by the same amount. If the ups and downs close up, the line stays graceful.
[Write-up](src/lobster/WRITEUP.md).

![one leaf goes up by 4, two go down by 2](figures/lobster_hand_over.png)

## Leafy lobster theorem

A [lobster](#lobster) whose spine nodes all carry at least one [arm](#arm), of any sizes, and enough single leaves is graceful. "Enough" depends on the
arms nearby, not on the length of the spine. **Proved** by hand ([write-up](src/lobster/WRITEUP.md)).

![three rings, one inside the other](figures/lobster_rings.png)

## Any-slot theorem

Take a [half-comb](#half-comb) with 11 or more nodes. It has a throat line with its first spine node on every slot of that node's
side, except perhaps the exact middle slot, and except six listed words. **Proved** (computer-assisted; README §36).

![the any-slot theorem](figures/gloss_any_slot.png)

(The picture shows a smaller arm, 10 nodes, that also reaches every slot; found by search.)

## Hanging rule

An arm can be hung on the root by putting it into the [throat](#throat). This works when the arm has a throat line that starts at
the depth where the root now is ([`src/hub`](src/hub/WRITEUP.md); README §36). For the last arm the referees repaired
the wording.

![the hanging rule](figures/gloss_hanging_rule.png)

## Sinking of the root

Every arm put into the throat leaves some of its nodes between the root and the new throat, so the root lies deeper after each arm
(README §36). In the picture under [Hanging rule](#hanging-rule) the root goes from depth 0 to depth 1. The next arm
must be able to start at that depth, which is why the [any-slot theorem](#any-slot-theorem) is needed.

## End lemma

If the first k places of one side (counted from the outer end) all hold leaves, and that side has more than k nodes, then the node at the outer end of
the other side is joined to all of them and to the next place too: the arcs of lengths n−1, n−2, …, n−1−k all
start there. One line of counting, written in [`src/deg3/WRITEUP.md`](src/deg3/WRITEUP.md) §2 (**Proved**,
ledger row 219); it explains why the 19-node branch of README §41 misses slots 2 and 10.

![leaves at the first places force one node to be joined to all of them](figures/gloss_end_lemma.png)

## Sealed corner

The longest arcs fill the first places of both sides exactly, with no arc to spare; then the next length has no arc,
because both its ends would have to lie beyond the filled places. Example: if a node u stands at the outer end of its
side and a bare path of m nodes hangs on it, the longest arcs are forced along the path, so u's other neighbour must
stand on one of the first m places of its side, whatever the [balance rule](#balance-rule) allows. This makes
infinitely many requests fail that balance allows. Argued in [`src/pair/WRITEUP.md`](src/pair/WRITEUP.md) §1 (one
writer, not refereed); m = 1 is the [corner leaf](#corner-leaf) fact.

![the longest arcs forced into a staircase](figures/gloss_sealed_corner.png)

# Candidates and conjectures

## Graceful Tree Conjecture

Every tree has a [graceful labelling](#graceful-labelling). **Conjecture**, open. Often shortened to GTC. Every other
entry in this group is a step towards it or a stronger statement.

## W3

Candidate. Take any branch node as root. Then some graceful labelling with the root on 0 has a leaf, not on the
root, that comes off alone. (A star with the root in the middle does not count.) **Observation**: all trees on 5 to 15 nodes.
Picture under [Graceful labelling](#graceful-labelling). Status and evidence:
[`src/count/WRITEUP.md`](src/count/WRITEUP.md), [`src/w3/WRITEUP.md`](src/w3/WRITEUP.md).

## R

Candidate. Take any branch node as root and any inner node p. Then some graceful labelling with the root on 0 is
ready for a new leaf at p. **Observation**: all trees on 5 to 16 nodes and 21,148 larger cases. Picture under
[Ready](#ready). Status and evidence: [`src/w3/WRITEUP.md`](src/w3/WRITEUP.md).

## R star

Written R\*. Like [R](#r), but p may also be a leaf, as long as no node other than the root has two or more leaves.
**Observation** ([`src/w3`](src/w3/WRITEUP.md)). The picture shows the smallest tree (8 nodes) where the
excluded case really goes wrong.

![the exception that R* leaves out](figures/gloss_r_star.png)

## E

Candidate. Root of largest degree. Then *every* leaf y that is not on the root has its own graceful line, root on 0, in which y
comes off alone. **Observation**: two exceptions, at 9 and 11 nodes; none on 12 ≤ n ≤ 18 (README §32).

![candidate E](figures/gloss_e.png)

## E4

Candidate. Like [E](#e), but for any root with four or more neighbours, largest or not. **Observation**, smaller tree on
n ≤ 15 ([`src/count`](src/count/WRITEUP.md) §1). Picture under [E](#e).

## PD

Candidate. Root of largest degree. Then there is *one* graceful line, root on 0, from which every leaf comes off, alone or in a
[true pair](#true-pair). (Leaves that a symmetry of the tree exchanges count as one.) **Observation**: all trees on n ≤ 20 (README §29).

![a PD line](figures/gloss_pd.png)

## PD4

Candidate. Every root with four or more neighbours has a [PD](#pd) line, whatever the rest of the tree. **Observation**: all
rooted trees on n ≤ 17 (README §32).

![a PD line for a root of degree 4](figures/gloss_pd4.png)

## HUB3

Candidate. Every tree has a graceful line in which each node with 3 or more leaves has, among its own leaves, a
[clean](#clean-set) single or a clean pair. **Observation**: all trees on 3 to 16 nodes
([`src/pdmine`](src/pdmine/WRITEUP.md); not in the README). With the root also on slot 0 it **fails** at 17 nodes.

![candidate HUB3](figures/gloss_hub3.png)

## UL

Candidate. Every tree has a leaf that can sit on slot 0 while every other leaf comes off (up to symmetry). **Observation**: all
trees on n ≤ 16 (README §29).

![a leaf on slot 0](figures/gloss_ul.png)

## LAST(2)

Every leaf is the last one added on some [buildable](#chain) line, for a root with two leaves of its own. True for n ≤ 18;
**fails** at 22 nodes (README §28). In the picture under [Chain](#chain), the green leaf at 6 nodes is last.

## Universal line

A single line in which every leaf, except those on the root, can be the last one added. *Par-universal* asks this for only one leaf on each node
that has leaves (README §28). "Every rooted tree with two leaves on the root has one" **fails**; so
[PD](#pd) asks for less. Picture under [PD](#pd) shows the similar idea with "comes off" in place of "last".

## C5

Every tree has a graceful line, root of largest degree on 0, whose [loops](#loop) all have length 5 or less. True for n ≤ 18;
**fails** on the path with 148 nodes. No other fixed bound works either (**Proved**; README §30). Picture under
[Permutation of a line](#permutation-of-a-line).

## TE

The *two-ended rule*: one node per step from the root, each new arc the longest or the shortest one left, the unused slots in at most two
blocks. True from every branch node for n ≤ 18; **fails** at 36 nodes, the spider S(1, 3, 31) (README §31).

![a two-ended build](figures/gloss_two_ended.png)

## Home

Join two graceful lines of the same rooted tree when a small step leads from one to the other. *Home* is the largest connected
piece. "Home to home" asks for a leaf insert that goes from home to home; [`src/home`](src/home/WRITEUP.md) found that
home is nearly all lines, so this says little more than [E](#e) with a choice of leaf.

![home](figures/gloss_home.png)

(The picture uses plain 3-steps on a small tree. The write-up uses larger steps, with leaf arcs free.)

## Ready share

Of all lines of a tree with the root on 0, the share that is [ready](#ready) at p. It can be as small as you like, so "most lines
are ready" cannot be the reason that one is (argued in [`src/count`](src/count/WRITEUP.md) §3, not refereed).

![the ready share](figures/gloss_ready_share.png)

## TL

"The two longest arcs both end on the root." Tried as a property to carry through an induction;
**fails** at 17 nodes ([`src/home`](src/home/WRITEUP.md) §5). In the picture under [Ready share](#ready-share), line 1 is a TL line.

## Conjecture A

Every tree can be reached from the star by legal [right slides](#right-slide). **Conjecture**, checked for all trees on n ≤ 14 (README
§3). For caterpillars it is **Proved** (§2).

![from the star to a path by right slides](figures/gloss_right_slides.png)

## Conjecture B

Every tree has a [growth placement](#growth-placement). **Conjecture**; checked here for all trees on n ≤ 26. It is Horton's "edge
search conjecture" of 2003, checked by Horton to n ≤ 29 (README §3). Picture under [Growth placement](#growth-placement).

## Conjecture B3

Every tree has a growth placement whose unused slots never form more than three [runs](#run). **Conjecture**; all trees on n ≤ 26
(README §11). Picture under [Run](#run).

## Kotzig's graph

Every graceful line of a tree on slots 0 to m is one point; two points are joined when one [jump](#jump) leads from one to the
other. Kotzig's conjecture (1984) says that everything is connected; checked here for n ≤ 14 (README §3, Observation D, and
§33).

![Kotzig's graph for 4 nodes](figures/gloss_kotzig_graph.png)

## Conjecture G

About graphs, not trees. Any possible list of neighbour counts belongs to a *shift-closed* graph: push any arc one
slot to the left and it lands on another arc of the graph. **Conjecture**, all lists for up to 12 nodes (README §24).

![a shift-closed graph](figures/gloss_shift_closed.png)

# Older words

## Growth placement

A graceful line in which the arcs, put down longest first, form one connected tree at every moment (README §2). The lengths then get
shorter along every way out from the node on the first slot (Theorem 7, **Proved**).

![a growth placement](figures/gloss_growth.png)

## Anchor

A node that can sit on the first slot in some [growth placement](#growth-placement) (README §7). Not every node is one.

![anchors of the path on 7 nodes](figures/gloss_anchor.png)

## Run

Put down the arcs longest first and watch the slots that are still empty. A *run* is a stretch of neighbouring empty slots
(README §11).

![the tape](figures/gloss_runs.png)

## Island

Two meanings. (1) In README §11: a stretch of *used* slots between the two end blocks, such as slot 6 in the third row of the
picture under [Run](#run). (2) In README §1 to §4 and §18: a set of graceful lines that [slides](#slide) join to each other but to no
other line.

![an island of two lines](figures/gloss_slide_island.png)

## Hole

A single empty slot that a growth placement has skipped and must fill later (README §12, §14). Also called a *skip*. In the
picture under [Run](#run), slot 7 is a hole from the third row on.

## Hole for an unknown tree

*(1 Jan 2027; [large rules](notes/large_rules.md). Not the older "hole" above.)* Cut a tree at a node w into a part we label (blue) and a part we know nothing about (orange, t edges). Label the blue part once so that it leaves out the numbers k, 2k, …, tk steps away from w, all on one side, and the lengths k, 2k, …, tk. Then every graceful labelling of the orange part with w at 0 fits: multiply its numbers by k and count from w. In the picture w is at 10, k = 3, and the hole is 7, 4, 1 with the lengths 3, 6, 9.

![the same blue part with two different orange trees in its hole](figures/large_rules.png)

## Clean cut

In a growth placement: a place where the arcs passing over are exactly the longest ones, so that a leaf can go in or come out
(README §9, Lemma 8, **Proved**). Today's words are [sorted gap](#sorted-gap) and [comes off alone](#comes-off-alone); picture under
[Bracket rule](#bracket-rule).

## Gap split

Open a gap, put in a new node, hang it on an old node y, and let it take over some of y's arcs (README §10). If it takes none, it
is an ordinary leaf insert.

![a gap split](figures/gloss_gap_split.png)

## Deal

A game that numbers a spider with its centre on 0. Hand out the numbers m, m − 1, …, 1 to the legs like cards. Each number moves the
tip of that leg up or down by that much, and no slot may be visited twice (README §13).

![a zigzag deal and another deal](figures/gloss_deal.png)

"Every spider has a deal" (Conjecture S) **fails**: legs 44, 2, 1.

## Zigzag deal

A [deal](#deal) in which every leg goes up, down, up, down in turn (left side of the picture under [Deal](#deal); README §12, §13).

## Fattening

Join a tree S with m edges and 2m + 1 copies of a tree T, all at their roots. If both had growth placements from their roots,
so has the result. **Proved** (README §15, Theorem 13).

![fattening](figures/gloss_fattening.png)

## Seam

A place in the line of a [banana tree](#banana-tree) where the arcs ending to the right of it are exactly the arcs longer than some
number. New leaves can be put in there (*row insertion*, README §21, Lemma 21.2, **Proved**).

![a seam](figures/gloss_seam.png)

## Skolem sequence

Cells 1 to 2J, covered by one arc of each length 1 to J, every cell used once (Skolem 1957). README §20 builds banana trees from
them; "oriented" adds a mark L or U on every arc.

![a Skolem sequence](figures/gloss_skolem.png)

## Debt

While a growth placement is being built: the number of empty slots that are *not* under an arc. The author's picture is a
folded page corner, a *dog-ear* (README §23). No fixed debt is enough for all trees (Theorem 23.1, **Proved**).

![debt](figures/gloss_debt.png)

## Tidiness

The least number of steps in a growth placement that are not [staircase](#staircase) steps (README §19, where such steps are the
"folds"). It is 0 exactly for caterpillars (**Proved**). Conjecture F33 there (**Conjecture**, all trees on n ≤ 22): every tree
has a build whose empty slots are always one run plus single holes. Pictures under [Staircase](#staircase) and [Run](#run).

## Spare label

One number more than there are nodes, so that one slot stays empty. Conjecture S1: every node of every tree can then be the root
of a growth-type numbering. **Conjecture**, all trees on n ≤ 23 (README §18, §19). Not the same as [Spare leaf](#spare-leaf).

![one spare label](figures/gloss_spare_label.png)

## Spare leaf

A leaf that hangs directly on the root. The write-ups [`src/f2`](src/f2/WRITEUP.md) and [`src/thin`](src/thin/WRITEUP.md) call such leaves
"spares".

![spare leaves](figures/gloss_spare.png)

## One-band line

A line that is graceful except for one length that comes twice and one that is missing (README §25). It is the halfway
picture of a [near-miss move](#near-miss-move).

![a one-band line](figures/gloss_one_band.png)

## Bracket

The older word for [Arc](#arc). In the author's first picture an edge was a bracket sliding on a [rail](#rail).

## Dot

The older word for [node](#node), used in README §24 to §29. Picture under
[Root](#root).

## Label

The number of a node: the same as its [slot](#slot).

## Cycle

The older word for [loop](#loop). Picture under [Permutation of a line](#permutation-of-a-line).

## Fold

The older word for a [loop move](#loop-move). In README §19, "folds" are the steps counted by [tidiness](#tidiness).

## Buildable

A line is buildable if it has a [chain](#chain).

## Insert

Put a new leaf into a gap: see [sorted-gap insert](#sorted-gap-insert).

## Dog-ear

The author's picture for an arc in [debt](#debt).

## Mid

The older word for the stem node of a [banana tree](#banana-tree).

## Starfish

The author's name for a [spider](#spider).

## Main gap

While a growth placement is built: the longest [run](#run) of empty slots. README §14 (Lemma 12, the *offset rule*, **Proved**) tells which
node a new arc across the main gap must hang on, from the number of [holes](#hole).

## Umbrella

An arc seen from a leaf that it passes over. "Every longer arc is an umbrella over the leaf" is one half of the [bracket
rule](#bracket-rule). Only used in the picture under [Comes off alone](#comes-off-alone).

## Hub

An older word with two meanings: the [root](#root), or any node with many leaves. Do not use it; say root or
[branch node](#branch-node). It lives on in the names HUB3 and `src/hub`.

## Bush

An older word for a small [branch](#branch) hanging at a spine node (README §35). Say branch.

## Peel

The older word for [comes off alone](#comes-off-alone).

## Charge

A bookkeeping number for each leaf in README §24 (T5, [`PROOFS.md`](tools/meet/PROOFS.md)): the length of the leaf's arc, plus the
number of arcs that pass over the leaf, minus the number of edges. A leaf that comes off alone has charge 0; from 8 nodes on, charge 0 is not
enough. Compare the [bracket rule](#bracket-rule).

## Tip identity

Younso's name for the [depth law](#depth-law) of README §35.

## Free-neighbour cut

Cut the tree at an edge of the spine and ask only for one node v in one of the two pieces. The end of the cut edge in v's piece may land on any
number; the other piece then has to answer it, and it can if its side is long enough. Used in [`INNER2.md`](src/catpos/INNER2.md)
(argued there, not refereed yet: **Conjecture**).

![v on 5 both times, its neighbour u on 4 or on 6](figures/inner_step.png)

## Short piece with v

A way to put a chosen node v of a caterpillar on a chosen number. Cut the tree into four or five pieces: the left end, a **short piece with v** (at most
11 nodes, small enough to list all its labellings), one or two long pieces, and the right end. Each piece is labelled by itself, then the pieces are
stacked. Used in [`THREE.md`](src/catpos/THREE.md): it worked for every tree tried when v is near a poor end (**Observation**, samples from 80 to 6,000 nodes).

![a tree in four pieces, and the labelling they give](figures/three_pieces.png)

A long piece may also stand between the left end and the short piece. With both kinds of cut, every inner node of every large caterpillar tried was reached
([`INNER3.md`](src/catpos/INNER3.md), **Observation**; the statement for all sizes is a **Conjecture**).

![the long piece between the left end and the short piece with v](figures/inner_direct.png)

There may also be a long piece on each side of the short piece. In the linear diagram below, the blue long piece lies further in than the short piece with v,
and the brown one lies outermost. With this order added, every such caterpillar with 14,000 nodes or more is settled:
[`inner_25dec.md`](notes/proofs/inner_25dec.md) (**Proved**, computer-assisted; first written in [`INNER4.md`](src/catpos/INNER4.md)).

![one long piece on each side of the short piece with v](figures/inner_lift.png)

*Room*: how far the tightest of the size conditions is from failing, as a part of the number of nodes. Room 0.0027 at 2,000 nodes is about 5 nodes.

## Slide statement

A way to put both ends of a lobster's spine on numbers in the middle. Cut the lobster into four pieces x, N, M, y along the spine, label each by itself, and
stack them: M outermost, then x, then y, N innermost. The three cut edges get exactly the lengths the pieces leave free. *Slide* means: move the piece M
one spine node along and try again. Among 7 neighbouring pieces M of the right size one works, except along a regular stretch of bare nodes and legs of 2 nodes
in turn. **Proved** (computer-assisted), README §43.2: [proof](notes/proofs/lobster_middle_26dec.md).

![one lobster in four pieces, stacked](figures/lobster_middle_stack.png)

## Middle statement

A claim about lobsters whose spine nodes are bare, or carry one leaf, or one leg of 2 nodes. Number each side of the tree from its outermost place to its
innermost. If both ends of the spine are to sit at least 1,000 places from the extremes, an α-labelling with exactly those two places exists, whatever the
places are. Two conditions: never three bare spine nodes in a row, and no regular stretch of 6 spine nodes (six leaves in a row, or leg of 2 nodes and bare
node in turn). **Proved** (computer-assisted), README §43.2: [proof](notes/proofs/lobster_middle_26dec.md).

![which pairs of places are settled](figures/lobster_middle_map.png)

With 32 places instead of 1,000 the same is argued in [`lobster_middle_low.md`](notes/proofs/lobster_middle_low.md). **Conjecture** (argued, not refereed). Example: a lobster
with 100 nodes on each side, to scale.

![which pairs are settled with 32 places](figures/lobster_middle_low.png)

A shorter [second write-up](notes/proofs/lobster_middle_low_B_26dec.md) needs only 23 places (17 if both spine ends are on one side); 32 follows from it. A referee found that it stands; its status is in README §43.2.

![32 places, 23 places, and the stack used near the end of the spine](figures/lobster_middle_low_B.png)

## Alpha for lobsters with at most 3 edges per node

Take a lobster in which no node has more than 3 edges. It has an [α-labelling](#alpha-labelling), with bare spine runs as long as you like, unless it is one
of five small trees (8, 9, 10, 10 and 12 nodes) or belongs to one family: spine nodes in turn bare and with a path of 2 nodes, bare at both ends, with an odd
number of paths (7, 15, 23, 31, … nodes). Computer-assisted argument in
[`younso_table_check.md`](tools/meet/referee/younso_table_check.md); **Proved** (computer-assisted) on 26 Dec 2026: [proof](notes/proofs/subcubic_lobster_alpha_26dec.md), README §43.3. The method is Younso's.

The trees without one:

![the exceptions](figures/subcubic_alpha_exceptions.png)

One that has it, with three bare spine nodes in a row. Every arc is above the gap between nodes 5 and 6:

![an example with 11 nodes](figures/subcubic_alpha_example.png)

## Doubling

Make a tree twice as large: every node becomes a pair of nodes joined by an edge, and each old edge is hung on either node of its two pairs. The new numbers are twice the old
ones, and the two numbers of a pair always add up to the largest number (Broersma and Hoede 1999: **Classical**). If the small tree has equally many nodes on both
[sides](#side) and every node can be given every number its side allows, the same is true of the large one: [note](notes/new_trees_from_placement_26dec.md), §9, not refereed yet: **Conjecture**.

![a path of 4 nodes, a tree of 8 nodes over it, and its linear diagram](figures/doubling.png)

## Flip

Replace every number x by n − 1 − x. Lengths do not change. **Classical** ([operations page](OPERATIONS.md#flip-the-numbers)).

![flip](figures/ops_flip.png)

## Leaf at 0

A new leaf on the node numbered 0 gets the next number, n; its edge is the new longest one. **Classical** ([operations page](OPERATIONS.md#add-a-leaf-at-0-or-at-the-largest-number)).

![leaf at 0](figures/ops_leaf_at_end.png)

## Leaves at the gap

In an α-labelling, any number of leaves can be added on node 0 and on the first node above the gap. **Classical** (Chen, Lu and Yeh 1997).

![leaves at the gap](figures/ops_leaves_at_gap.png)

## Subdivision

A new node in the middle of every edge. A graceful tree stays graceful. **Classical** (Burzio and Ferrarese 1998).

![subdivision](figures/ops_subdivide.png)

## Glue at a node

Two trees become one by making a node of each into a single node. **Classical** (Huang, Kotzig and Rosa 1982); the conditions are on the [operations page](OPERATIONS.md#glue-two-trees-at-one-node).

![glue at a node](figures/ops_glue.png)

## Copies at every node

A copy of one graceful tree hung at every node of another graceful tree, always by the same node. **Classical** (Stanton and Zarnke 1973).

![copies at every node](figures/ops_copies.png)

## Two copies joined

Two copies of one graceful tree, joined by an edge between the two copies of any node, have an α-labelling. **Classical** (Chen, Lu and Yeh 1997).

![two copies joined](figures/ops_two_copies.png)

## Stacking

Several α-labelled pieces put on top of each other and joined by one edge fewer than there are pieces; each new edge has one equation to satisfy. **Proved** ([operations page](OPERATIONS.md#stack-several-trees-and-join-them)).

![stacking](figures/ops_stack.png)

## Two copies joined by a path

Two copies of an α-labelled tree joined by a short path between the copies of a node on a suitable number. **Classical** (Barrientos and Minion 2019).

![two copies joined by a path](figures/ops_twin_path2.png)

## Leaves on every node

Leaves added to every node of an α-labelled tree at once, under counting conditions. **Classical** (Lapierre and McGuinness 2015).

![leaves on every node](figures/ops_leaves_everywhere.png)

## Forbidden ending, Y-leg

Words of Luiz's thesis (2018) for lobsters with at most 3 edges per node. A *Y-leg* is a node with two leaves hanging
on the spine (our letter `C`). A *forbidden ending* is a spine that starts, reading from either end, `0P`, `LP` or
`LLP` (0 bare, L one leaf, P a path of 2 nodes). Both pictures below are ones the thesis asked about.

![one lobster with two forbidden endings, one with a Y-leg](figures/luiz_questions.png)

## Parity property

A tree has it when all nodes of one colour have an even number of edges, all nodes of the other an odd number, and adding up
the lengths of all edges then gives odd = even. Such a tree has no α-labelling. **Classical** (Brinkmann and others 2012). For lobsters with
at most 4 edges per node: the spine nodes are in turn plain (bare, or with two leaves) and branched (a path of 2 nodes, or a node with
three leaves), plain at both ends, and the number of branched ones is odd. Top row of the picture; below it, trees with no
α-labelling for no such simple reason ([write-up](src/lobster/DEG4.md)).

![the parity family and seven other lobsters with no α-labelling](figures/lobster_deg4_exceptions.png)

## Perfect matching

A choice of edges that uses every node exactly once: the nodes are split into pairs, and each pair is joined by an edge. A tree has at most one. It has none if its number of
nodes is odd, or if two leaves hang on one node. Shrinking each pair to a single node gives the smaller tree called the *contree*; [doubling](#doubling) is the way back.

![left and middle: a lobster of 10 nodes with a perfect matching (thick) and an α-labelling; right: a lobster with none](figures/luiz_perfect_matching.png)

## Status words

**Proved**: a complete argument is written down, and for results from several workers two independent referees found no
gap. **Classical**: proved by someone else, who is named. **Conjecture**: believed, not proved, with evidence.
**Observation**: true in every case checked, with the bound. **Fails**: there is a counterexample. "Argued, not refereed"
means that an argument is written but nobody independent has checked it yet.

## Reserve

A way to finish a graceful labelling in one step at the end (candidate of 27 Dec 2026; the idea is the absorber of
Montgomery, Pokrovskiy and Sudakov and of Adamaszek and others, and the reserve of Dumas's preprint). Set a part of
the tree aside (here: five leaves). Number the rest loosely: all numbers different, all lengths different, but some
lengths missing. Then give every set-aside leaf a free number so that each missing length appears exactly once: a
marriage problem between leaves and missing lengths. The example is found by search and checked by its script.

![leaves set aside, the rest numbered loosely, then each leaf married to a missing length](figures/reserve_finish.png)

Measured ([scan](notes/reserve_scan_27dec.md), **Observation**, random trees of 60 to 1000 nodes): the number of
leaves that must be set aside grows roughly like n^(2/3), far fewer than all the leaves but not a fixed handful.

![share of loose cores that finish, and the reserve needed against tree size](figures/reserve_growth.png)

## Reset

A stretch of a lobster's spine that can be labelled from any of the chosen places for its first node to any of them for its last, so what came before no longer matters. Used in [`RESETS4.md`](src/lobster/RESETS4.md).

![one stretch, place 0 to place 0 and place 0 to place 3](figures/lobster_deg4_reset.png)

## Junction

A node of the spine where the spine itself branches: three pieces of spine meet there. In the picture, the black dots u and v. A plain path has none; an H has two.

![two junctions, u and v](figures/long_arms4_orient.png)

## Stretch

The piece of spine from one junction to the next, or from a junction to a free end, together with the leaves and small branches that hang on it. Its size is its number of nodes, hanging ones included. In the picture above under [Junction](#junction), the thick blue bars are two stretches.

![stretches between junctions](figures/long_arms4_orient.png)

## Guest

A small tree with an [α-labelling](#alpha-labelling), of any shape, that shares one node with the spine of a long [stretch](#stretch)
([`GUESTS.md`](src/lobster/GUESTS.md)).

![two guests on a stretch](figures/guests.png)

## Tip

A tree with an [α-labelling](#alpha-labelling) hung on the far end of a long [stretch](#stretch). In the picture the tip is pink; the
stretch is cut in two or three pieces around it, and each piece has its own colour in the tree and in the linear diagram.

![one tree of 18 nodes with a tip, cut and stacked in four ways](figures/guests_tip_example.png)

## Star debt

Slice off the star at the end of a longest path. The numbers and lengths the rest of the tree is now missing are its star debt; hanging the star back
pays it. The idea is the author's ([`src/stardebt`](src/stardebt/WRITEUP.md)). Not the same as [Debt](#debt).

![a star debt, the smallest break, and how many debts are needed](figures/stardebt.png)

## Joint (star slicing)

Cut off an *end star*: the next-to-last node of a longest path, with its leaves. The **joint** is the node of what is left where that star was hanging.
In the picture the first cut is the red star (nodes 8, 6, 7) and its joint is node 3. ([SLICE2](src/stardebt/SLICE2.md))

![end stars and joints on a 16-node tree](figures/stardebt_slice.png)

## Cordial

Number the nodes, counting mod k, and give each edge the *sum* of its two ends. The tree is cordial for this k if the node numbers are spread evenly (no number is used two or more times oftener than another) and the edge sums are too. Any abelian group can take the place of "mod k" (Cahit 1987 for k = 2; Hovey 1991).

In replies: "all but finitely many trees are cordial, for each way of counting" ([README 46.0](README.md)).

![inner nodes on 0, the leaves do the rest](figures/inner_zero.png)

## k-gracious

A graceful labelling in which every edge's length is "top colour minus bottom colour", with only the remainders mod k kept (Grannell, Griggs, Holroyd 2001).

In replies: "the tree works mod k". Every tree does for k = 2 to 5 (theirs), 6 and 7 ([README 45](README.md)); for every k, all large trees do, for k = 8 from 55 million edges on ([README 46.0](README.md#460-all-large-trees-with-no-condition), checked in Lean without the size).

![a piece that cannot be labelled mod 4 and one that can](figures/gracious_pieces.png)

## Step and break

Write the edges of a [graceful labelling](#graceful-labelling) from longest to shortest. The **step** is how far the left end moves from one edge to the next. A step of 0 or +1 means the new edge sits just inside the last one, one shorter; any other step is a **break**.

![a tree with two breaks](figures/compress_jumps.png)

No labelling has exactly one break ([argument, not yet refereed](src/compress/WRITEUP.md#breaks)).

## Bred rule

A way of numbering a tree one node at a time, found by breeding formulas (30 Dec 2026). Put 0 on a start node; each move numbers a neighbour of a numbered node. Use the longest unused edge length that fits; prefer a leaf whose number goes up, then any move up or a leaf going down, then a move down into the smallest [branch](#branch). Moves are never undone.

![the rule with one exception](figures/bred_exception.png)

See [the write-up](src/compress/BRED_RULE.md).

## Longest edge

The edge of length n - 1 in a graceful labelling. It always joins the nodes numbered 0 and n - 1. In the picture the thick green edge is the longest; the red one never can be
([`src/zeronode/WRITEUP.md`](src/zeronode/WRITEUP.md)).

![a tree with a possible and an impossible longest edge](figures/longest_edge.png)

## Error of a numbering

Put the edges in order of length. In a graceful labelling the k-th shortest edge has length k. The error says how far a numbering is from that: with error at most 2, the k-th shortest edge has length between k and k + 2.

![a tree of 20 nodes with error 2](figures/exact_B_lengths.png)


## Gracesize

The most different edge lengths any numbering 0, …, n−1 of a tree can have (the literature's word: Rosa and Širáň). A tree is graceful when it is n − 1. In the picture 12 of 13 edges have different lengths in one numbering, so the gracesize is at least 12.

![a tree of 14 nodes with 12 different lengths](figures/five_sevenths.png)


## Cherry

A node that has two leaves, together with those two leaves (a usual word in the literature on trees). When the node has number a, its leaves can take any two numbers that add up to a: the edges then have those same two lengths. In the picture node 9 has the leaves 2 and 7, with lengths 7 and 2.

![a graceful tree on 15 nodes in which node 9 has the leaves 2 and 7](figures/exact.png)

## Tripled block

A pattern of small stars that supplies the longest lengths exactly. The block has two stars of 12 leaves (red, blue) and one single edge (orange). Three copies of it, with all numbers multiplied by 3 and shifted a little, fill exactly the places the block left; then nine copies, and so on.

![a tree of 61 nodes with the block in colour, its linear diagram, and the tripling](figures/no_stars.png)

## Switch

Two waiting leaves whose numbers can be chosen in two ways. In the first way they use up certain numbers and lengths. In the second way they leave room for one more leaf, with one more number and one more length, and everything else stays used exactly once. In the picture the blue and the orange leaf are the switch; the red leaf, number 7 and length 6 can be let in or left out. Switches are prepared before the other leaves are placed at random, and take in what the random placing leaves over.

![one switch in a tree of 17 nodes, both ways](figures/switches.png)

## Almost every tree

"Almost every tree has a property" means: list all trees on n labelled nodes; the share of them that has the property gets as close to 100% as you like when n grows. There can still be infinitely many trees without it. It is said about large trees only, and it is weaker than "every tree". In the picture: near the two ends of the number line, how often each pair of numbers gets an edge in the labelling plan for almost every tree.

![how often each pair of numbers gets an edge near the ends, and the share of leaves](figures/almost_law.png)

## Offset of an edge

How lopsided an edge sits on the number line: add its two numbers and compare with N, the largest number. The edge 5–9 in a tree with numbers 0 to 9 has offset |5 + 9 − 9| = 5; the edge 0–9 has offset 0. In a graceful tree with few leaves almost every edge must have a small offset.

![the offsets of the edges of a graceful path of 10 nodes](figures/beyond.png)

## Extra star

In the plan for large trees: a node with 12 leaves that is put near an end of the number line, just behind the nodes that supply the longest lengths. Numbers near the ends need nodes with many neighbours. The extra stars (red) supply them, so the rest of the tree may have fewer leaves.

![what stands on the numbers near the left end: ordinary nodes, extra star centres, waiting leaves](figures/leafy.png)

## Fork

A node with exactly two leaves and one further edge. In the picture: red, 8 forks hang on a path of 8 nodes; together with the blue start they have the 45 longest lengths.

![a graceful tree of 67 nodes with 8 forks on a path, and its linear diagram](figures/fronts.png)

## Open edge

While a tree is being numbered: an edge from a node that already has its number to a node that has none yet. In the picture: when only the blue nodes are numbered, the edge from 4 to 51 is open.

![a graceful tree of 60 nodes built from a path outwards, and its linear diagram](figures/scales.png)

## Slack

A path is to fill a block of numbers and lengths that has a few holes. Count every number from its own end of the line, and list the edges by the sum of their two numbers, smallest first. The slack after k edges is the sum of these k sums, minus the cheapest way to supply k edge ends on each side. If it is ever negative, no path can do it. In the picture, left: number 5 (open ring) and the sum 7 are missing, and the slack is never below 0.

![a path on a block with two holes, its slack, and a graceful tree of 35 nodes built from three paths](figures/pathlike.png)

## Node placed last between two neighbours

A node with two neighbours that gets its number at the very end. If its neighbours are on numbers a fixed even distance apart, its two lengths are always the same distance apart, so it can be treated like a waiting leaf. In the picture, orange: node 8 lies between 27 and 29 and uses the lengths 19 and 21.

![a graceful tree of 36 nodes with two leaves, and its linear diagram; four nodes placed last in orange](figures/path_finish.png)

## Fan

A way to place the longest edges of a tree with few leaves: rows of 1, 2, 3, … numbers, by turns from the lower and the upper end of the number line. Each path comes in from the bottom row, turns at the middle of some row, and goes out again. All the longest lengths are used once each. Right in the picture: a real graceful tree of 28 nodes that begins this way.

![the fan and a graceful tree of 28 nodes that contains its first two paths](figures/path_fan.png)

## Rows (a tree built in rows)

The numbers are put in rows, by turns from the lower and the upper end, and every edge joins neighbouring rows. So a bare path is as long as the number of rows it passes. A [stretch](#stretch) here is a bare path between two nodes that are leaves or branch nodes. A spider with three legs has three stretches. In the picture, each colour is one stretch.

![a tree of 46 nodes with three stretches, built in rows, and its linear diagram](figures/weave.png)

## Cluster (in a tree with few leaves)

Leaves and branch nodes that are close together, with the short paths between them. Seen from far away a cluster looks like one node: the number of long paths leaving it plays the part of its degree. In the picture, the black nodes 42 and 14 with the edge between them are a cluster that four long paths leave.

![a tree of 51 nodes with two branch nodes next to each other, built in rows, and its linear diagram](figures/weave_short.png)

## Shortest edges in one row

A way to end a tree built in [rows](#rows-a-tree-built-in-rows). All longer edges lead from a low number to a high one. The shortest edges, here those of length 1, 2, 3 and 4, join two numbers inside one row (yellow). The result is a [graceful labelling](#graceful-labelling), but not an α-labelling.

![a tree of 27 nodes with four long legs; its edges of length 1 to 4 lie inside one row of the linear diagram](figures/one_row_end.png)

## Spare pieces for the finish

Small parts of a large tree that are kept open until most of the numbers are placed, to repair what is left. Two kinds: a leaf with its parent (or 4 nodes in a row), whose numbers are chosen last; and pairs of nodes that may swap numbers, which changes some lengths and uses no new number. In the write-ups: *windows* and *exchange nodes*. See README §51.

![blue: a leaf and its parent kept open; orange: two nodes that may swap numbers](figures/supplies.png)

## Reserve

Parents still waiting for a leaf, numbers and lengths that are set aside at the start and used last. When something late takes a length that was planned for one of them, a few of the planned edges are opened and regrouped until every number and length fits again. See README §54.

![a planned edge loses its length; one spare edge is opened and three edges are regrouped](figures/reserve.png)

## Tree shift

A move between two trees with the same number of nodes. Take two nodes x and y joined by a bare path (or by one edge); everything else that hangs at y moves to x. Starting from the path, such moves reach every tree, and the star comes last. Csikvári's word is *generalized tree shift*. See [the path has the fewest](notes/shift_order.md).

![four shifts on seven nodes, from the path to the star; the orange part moves from the blue node to the black one](figures/shift_order.png)

## Midpoint rule

Draw the linear diagram of a graceful labelling and mark the middle of every arc. Let c be the centre of the line. Square each middle's distance from c and add them up. That total is always n(n−1)/8, plus half of (degree − 2)·(distance of the node from c)² added over all nodes. A leaf has degree 1, so it lowers the total; a branch node raises it. Example: the path numbered 0, 3, 1, 2 has middles 1.5, 2 and 1.5 and centre 1.5, so the total is 0.25. In the notes the total is called the *spread*. See [the path has the fewest](notes/path_outside_in.md).

![two trees with 9 nodes, with the middle of every arc marked](figures/path_outside_in.png)

## Spare leaf

One extra leaf hung at the root of a tree, so that the root, numbered 0, has a little room: the leaf takes whatever number is left. Example: a root with one neighbour that carries two leaves has 4 graceful labellings once a spare leaf is added. Two guesses about these counts would together have proved the conjecture: one for gluing two trees, which still stands, and one for hanging a tree under a new root, which fails at 18 nodes. See [the note](notes/spare_leaf.md).

![the two rules with a spare leaf](figures/spare_leaf.png)

## Gluing at 0

Take two trees, choose a node in each, and make the two chosen nodes one node. Count the graceful labellings with 0 on the chosen node. Example: one tree has 2 of them, the other has 1, and the glued tree has 6. The guess is that the glued tree never has fewer than the product, apart from a small known family. See [the note](notes/gluing.md).

![two small trees glued at the node numbered 0](figures/gluing.png)

## Pile

The set of leaves at one node. A *giant pile* has many times more leaves than the rest of the tree has nodes. In this picture p has a pile of 14 leaves (grey).

![a tree with a pile of leaves at p](figures/zero_one_pile.png)

## Helper branch

Used with one giant pile at a node p that is counted as 0. The pile's leaves have number = length, so the other nodes must use the same set of numbers as of lengths. If one node is left whose number is no length, a helper branch takes it up. The smallest is a bare path of 4 nodes at p (green): together with the orange leaf its nodes are 3, 4, 7, 10, 17 away from p, and the edges have lengths 3, 4, 7, 10, 17. In general it is a branch with a node that has an odd number of children, at least three edges from p. (In the working notes: an *absorber*.)

![the green path of 4 nodes takes up the orange leaf](figures/zero_one_pile.png)
