# Operations on labelled trees

**The map of moves: 23 tested operations that turn labelled trees into labelled trees, and four wishes that no operation can grant.**
Most need only a [graceful labelling](GLOSSARY.md#graceful-labelling). The ones that join trees nearly all ask one of them for an
[α-labelling](GLOSSARY.md#alpha-labelling), or a chosen node on a chosen number; that is where the
[placement theorems](#where-a-node-on-a-given-number-comes-from) come in. None of this settles the conjecture: it is open.

## Reading this page

Put the nodes on the number line at 0, 1, …, n − 1. Each edge is an [arc](GLOSSARY.md#arc), and its length is the distance between
its two nodes. The labelling is graceful when the lengths are 1, …, n − 1, once each. A node is named by its number.
Colour the nodes in two colours so that every edge joins two colours; the nodes of one colour are a [side](GLOSSARY.md#side) (blue
and yellow in the pictures). In an α-labelling one side holds 0 … k (the *low* side) and the other k + 1 … n − 1.
Red marks what an operation adds, moves or uses. Page numbers come from our reading notes and from AI transcriptions of the papers;
no person has compared them with print. The same list for programs is [`web/operations.json`](web/operations.json), the functions are
[`src/ops/ops.py`](src/ops/ops.py).

## Summary

**On one tree**

| Operation | Needs | Gives | Status |
|---|---|---|---|
| [Flip the numbers](#flip-the-numbers) | graceful | same tree | Classical |
| [Flip within each side](#flip-within-each-side) | α | same tree | Classical |
| [Add a leaf at 0, or at the largest number](#add-a-leaf-at-0-or-at-the-largest-number) | graceful; the node is on 0 or n − 1 | 1 more node | Classical |
| [Add any number of leaves on the two end nodes](#add-any-number-of-leaves-on-the-two-end-nodes) | α | l + m more nodes, α | Classical |
| [Open a gap and hang a leaf in it](#open-a-gap-and-hang-a-leaf-in-it) | graceful; a gap and a node that fit | 1 more node | Proved |
| [Delete a leaf and close its gap](#delete-a-leaf-and-close-its-gap) | graceful; a suitable leaf | 1 node fewer | Proved |
| [Copy a set of leaves](#copy-a-set-of-leaves) | graceful; a clean set D of leaves | one more node per leaf in D | Proved |
| [Delete two leaves together](#delete-two-leaves-together) | graceful; a suitable pair | 2 nodes fewer | Proved |
| [Move one edge to another place of the same length](#move-one-edge-to-another-place-of-the-same-length) | graceful | usually a different tree | Proved |
| [Re-hang one or two branches](#re-hang-one-or-two-branches) | graceful; two nodes u, v | different tree, same numbers | Classical |
| [Give node 0 one more neighbour](#give-node-0-one-more-neighbour) | graceful; not the star centred on 0 | different tree, same n | Proved |
| [Join a closed set of nodes straight to node 0](#join-a-closed-set-of-nodes-straight-to-node-0) | graceful; a set Z | different tree, same n | Proved |
| [Split a node in two](#split-a-node-in-two) | graceful | 1 more node, **if the test passes** | not a theorem |
| [Put a node in the middle of every edge](#put-a-node-in-the-middle-of-every-edge) | graceful | 2n − 1 nodes | Classical |
| [Double the tree](#double-the-tree) | graceful | 2n nodes | Classical |
| [Put leaves on every node](#put-leaves-on-every-node) | α, plus counting conditions | graceful | Classical |

**Joining trees, or copies of one**

| Operation | Needs | Gives | Status |
|---|---|---|---|
| [Join two trees by one new edge](#join-two-trees-by-one-new-edge) | A α, B graceful; a matching pair of nodes | a + b nodes | Classical |
| [Glue two trees at one node](#glue-two-trees-at-one-node) | A α, B graceful; u an end of a side of A, v on 0 or the top of B | a + b − 1 nodes | Classical |
| [A copy of one tree at every node of another](#a-copy-of-one-tree-at-every-node-of-another) | H and G graceful; any node r of G | h · g nodes | Classical |
| [Two copies of a tree joined at any node](#two-copies-of-a-tree-joined-at-any-node) | graceful; any node v | 2n nodes, α | Classical |
| [Stack several trees and join them](#stack-several-trees-and-join-them) | every piece α; one equation per new edge | α | Proved |
| [Two copies joined by a path](#two-copies-joined-by-a-path) | α; v on a given number | 2n + 1 nodes, α | Classical |
| [Two copies joined by a longer path](#two-copies-joined-by-a-longer-path) | α; v on k − 1 | 2n + 3 nodes, α | Classical |

**Cannot be done**

| Wish | Smallest counterexample | Status |
|---|---|---|
| [Turn any tree into an α-labelled one](#no-operation-can-always-give-an-α-labelling) | 7 nodes | Fails |
| [Put a chosen node on 0](#no-operation-can-always-put-a-chosen-node-on-0) | 5 nodes (α), 6 nodes (graceful) | Fails |
| [Add a leaf on a chosen node, keeping the old nodes in order](#a-leaf-cannot-always-be-added-by-opening-a-gap) | 4 nodes | Fails |
| [Delete some leaf and close its gap](#a-leaf-cannot-always-be-deleted-by-closing-its-gap) | 5 nodes | Fails |

## Part 1: on one tree

### Flip the numbers

*(complementary labelling)* · **Classical** · glossary: [flip](GLOSSARY.md#flip)

Replace every number x by n − 1 − x. Every edge keeps its length. An α-labelling stays an α-labelling.

![flip the numbers](figures/ops_flip.png)

Source: Hrnčiar and Haviar 2001, Lemma 1, p. 134; Chen, Lu, Yeh 1997, Lemma 2, p. 339 ([our reading](LITERATURE.md)).

### Flip within each side

*(inverse α-labelling)* · **Classical** · glossary: [inside out](GLOSSARY.md#inside-out)

Let k be the largest number on the low side. A low number x becomes k − x; a high number y becomes n + k − y. An edge of length d gets length n − d.

![flip within each side](figures/ops_flip_sides.png)

Source: Chen, Lu, Yeh 1997, Lemma 1, p. 339 ([our reading](LITERATURE.md)).

### Add a leaf at 0, or at the largest number

*(leaf extension, sprouting)* · **Classical** · glossary: [leaf at 0](GLOSSARY.md#leaf-at-0)

On the node numbered 0: the new node is n. On the node numbered n − 1: every number goes up by one and the new node is 0.

![add a leaf at 0, or at the largest number](figures/ops_leaf_at_end.png)

**Seen with the line running on to the left** (the author's idea): labels matter only up to a shift, since only the differences
count. So on the node numbered n − 1 the new node can simply be put at −1, with nothing renumbered. It is the move on node 0 seen in a mirror: there the new node goes
to n. Either way the new edge has length n. Adding 1 to every number brings −1 … n − 1 back
to 0 … n.

![a new leaf at n joined to node 0, and its mirror image at -1 joined to node n-1](figures/ops_leaf_mirror.png)

Source: Hrnčiar and Haviar 2001, p. 134; [README §2](README.md#2-what-is-proved), Lemma 6.

### Add any number of leaves on the two end nodes

*(Lemma 3 of Chen, Lu and Yeh)* · **Classical** · glossary: [leaves at the gap](GLOSSARY.md#leaves-at-the-gap)

Any number l of leaves on the node numbered 0 and any number m on the node numbered k + 1, at once. In the picture l = 1, m = 2.

![add any number of leaves on the two end nodes](figures/ops_leaves_at_gap.png)

Source: Chen, Lu, Yeh 1997, Lemma 3, p. 340 ([our reading](LITERATURE.md)).

### Open a gap and hang a leaf in it

*(sorted-gap insert)* · **Proved** · glossary: [sorted-gap insert](GLOSSARY.md#sorted-gap-insert)

Choose a gap between two neighbouring numbers. It works when the edges over that gap, say c of them, are exactly the c longest, and after the numbers above the gap move up by one, the node v is at distance n − c from the empty number. Put the leaf there.

![open a gap and hang a leaf in it](figures/ops_insert_leaf.png)

Source: [README §24](README.md#24-peeling-leaves-refereed-arguments-from-the-helm-session), rule T2. A form of it is in Younso, [hexagon 2612.01478v1](https://hexagonmath.org/2612.01478v1), p. 4 (not peer reviewed).

### Delete a leaf and close its gap

*(peel, clean cut)* · **Proved** · glossary: [clean cut](GLOSSARY.md#clean-cut)

The leaf's edge has length d. It works exactly when every longer edge has the leaf under it and no shorter edge does. This is the previous operation read backwards.

![delete a leaf and close its gap](figures/ops_remove_leaf.png)

Source: [README §24](README.md#24-peeling-leaves-refereed-arguments-from-the-helm-session), rule T1; [README §9](README.md#9-clean-cuts-an-induction-step-that-works-almost-always), Lemma 8.

### Copy a set of leaves

*(sibling lemma, clone lemma)* · **Proved** · glossary: [clone lemma](GLOSSARY.md#clone-lemma)

D is clean when every edge has as many nodes of D under it as D has edges shorter than it (D's own edges included). Each leaf in D gets a copy immediately beside it, on the same node, on the side away from that node. D stays clean, so it can be done again. One leaf is the sibling lemma.

![copy a set of leaves](figures/ops_clone.png)

Source: [README §28](README.md#28-twins-a-leaf-that-comes-off-cleanly-can-be-doubled-in-place) and [README §29](README.md#29-what-a-new-leaf-spoils-the-throat-and-the-path-law).

### Delete two leaves together

*(two-leaf rule)* · **Proved** · glossary: [pair rule](GLOSSARY.md#pair-rule)

The two leaf edges have lengths d₁ < d₂. For every other edge count how many of the two leaves are under it (0, 1 or 2). Edges shorter than d₁ must count 0, edges longer than d₂ must count 2, and the counts for the lengths in between, written in increasing order of length, must be made of the blocks `1` and `02`. In the picture neither leaf can be deleted alone.

![delete two leaves together](figures/ops_remove_two.png)

Source: [README §24](README.md#24-peeling-leaves-refereed-arguments-from-the-helm-session), rule T4.

### Move one edge to another place of the same length

*(jump; a slide moves one step)* · **Proved** · glossary: [jump](GLOSSARY.md#jump)

Lift an edge and put it down elsewhere at the same length. It works exactly when the result is still a tree (the two new ends lie in the two pieces).

![move one edge to another place of the same length](figures/ops_jump.png)

Source: [README §2](README.md#2-what-is-proved), Lemma 1.

### Re-hang one or two branches

*(transfer; component moving)* · **Classical** · glossary: [transfer](GLOSSARY.md#transfer)

Two branches hanging at u by nodes u₁ and u₂ move to v when u₁ + u₂ = u + v. One branch moves when 2u₁ = u + v. The node v must not be inside a moved branch.

![re-hang one or two branches](figures/ops_transfer.png)

Source: Hrnčiar and Haviar 2001, Lemma 3, pp. 134–135; Mishra and Panigrahi 2006, Lemma 1.6, p. 133 (they credit Wang, Jin, Lu and Zhang 1994) ([our reading](LITERATURE.md)).

### Give node 0 one more neighbour

*(two-bracket step)* · **Proved** · glossary: [two-bracket step](GLOSSARY.md#two-bracket-step)

At most two edges move and the node numbered 0 gains a neighbour. Repeating it always ends at the star.

![give node 0 one more neighbour](figures/ops_two_bracket_step.png)

Source: [README §33](README.md#33-two-brackets-at-a-time-the-jump-graph-is-connected-in-steps-of-two).

### Join a closed set of nodes straight to node 0

*(loop move)* · **Proved** · glossary: [loop move](GLOSSARY.md#loop-move)

Each node other than 0 has one edge towards node 0. If the lengths of these edges, for the nodes in Z, are exactly the numbers in Z, then every node of Z can be hung straight on node 0.

![join a closed set of nodes straight to node 0](figures/ops_loop_move.png)

Source: [README §30](README.md#30-edges-as-nodes-the-loops-of-a-graceful-line-and-why-they-cannot-stay-short).

### Split a node in two

*(gap split)* · **not a theorem** · glossary: [gap split](GLOSSARY.md#gap-split)

Open a gap, put a new node there joined to y, and hand it some of y's edges. There is no condition known in advance: build it and test it.

![split a node in two](figures/ops_gap_split.png)

Source: [README §10](README.md#10-vertex-splitting-growth-labelings-of-most-trees-can-be-built-by-local-moves) (there it is a move on growth placements). A move to try, not a theorem.

### Put a node in the middle of every edge

*(subdivision graph)* · **Classical** · glossary: [subdivision](GLOSSARY.md#subdivision)

The node numbered n − 1 gets 2n − 2. A node x at even distance from it gets 2x, at odd distance 2n − 3 − 2x; the middle nodes take what is left.

![put a node in the middle of every edge](figures/ops_subdivide.png)

Source: Burzio and Ferrarese 1998, [Theorem 3, p. 279](https://doi.org/10.1016/S0012-365X(97)00069-1) ([our reading](notes/papers_read_5.md)). The formula above was written here from their construction and is checked by program.

### Double the tree

*(strongly graceful tree over a contree)* · **Classical** · glossary: [doubling](GLOSSARY.md#doubling)

Node f becomes a pair of nodes numbered 2f and 2n − 1 − 2f, joined by an edge. Each old edge is hung on the same member of both pairs, your choice which.

![double the tree](figures/ops_double.png)

Source: Broersma and Hoede 1999, Theorem 3, p. 185 ([our reading](notes/new_trees_from_placement_26dec.md)).

### Put leaves on every node

*(Corollary 1.3 of Lapierre and McGuinness)* · **Classical** · glossary: [leaves on every node](GLOSSARY.md#leaves-on-every-node)

The low side of H is not larger than the high side. The node numbered k gets at least one leaf, every other node a positive even number, and the low side gets in all at least twice as many leaves as the high side has nodes. The old numbers are kept (low) or raised by the number of leaves (high). Our function finds the leaf numbers by search.

![put leaves on every node](figures/ops_leaves_everywhere.png)

Source: Lapierre and McGuinness 2015, Corollary 1.3, p. 315 ([our reading](notes/new_trees_from_placement_26dec.md)).

## Part 2: joining trees, or copies of one

### Join two trees by one new edge

*(joining rule; Construction J; tucking into the gap)* · **Classical** · glossary: [tucking into the gap](GLOSSARY.md#tucking-into-the-gap)

Let A have s numbers on its low side and B have b nodes. Pick x in A. If x is low, y must be the node of B numbered x + b − s; if x is high, the node numbered x − s. If B has no node with that number, this x cannot be used. B goes into the gap of A and the new edge has length b. The result is an α-labelling if B is one and x, y are on different sides (one low, one high). The [ring lemma](README.md#35-rings-with-bushes-long-spines-as-a-finite-check) (in method Younso, [hexagon 2611.01156v1](https://hexagonmath.org/2611.01156v1), not peer reviewed) is this rule with B α-labelled, used again and again along a spine.

![join two trees by one new edge](figures/ops_join.png)

Source: Kotzig 1973, Lemma 5, p. 273; Chen, Lu, Yeh 1997, Theorem 1, p. 340, for B only graceful ([our reading](LITERATURE.md)).

### Glue two trees at one node

*(identification)* · **Classical** · glossary: [glue at a node](GLOSSARY.md#glue-at-a-node)

In A, u is numbered 0, k, k + 1 or n − 1 (the flips move these into each other). In B, v is on 0 or on the largest number. The two become one node. α if B is α. Lemma 2 of Hrnčiar and Haviar (p. 134) is a case with a caterpillar as A. Done again and again with α-labelled trees it builds chains (Barrientos and Minion 2019, Theorem 3.1, pp. 208–209).

![glue two trees at one node](figures/ops_glue.png)

Source: Huang, Kotzig, Rosa 1982, Lemma 2.1, p. 32 ([our reading](LITERATURE.md)); also Construction I1 of Chen, Lu and Yeh, p. 341.

### A copy of one tree at every node of another

*(rooted product)* · **Classical** · glossary: [copies at every node](GLOSSARY.md#copies-at-every-node)

Every node of H gets its own copy of G, always by the same node r. An edge of H of length d gets length g · d.

![a copy of one tree at every node of another](figures/ops_copies.png)

Source: Stanton and Zarnke 1973, stated as Theorem 1 of Koh, Rogers and Tan 1980, p. 280 ([our reading](notes/papers_read_5.md)).

### Two copies of a tree joined at any node

*(Construction K)* · **Classical** · glossary: [two copies joined](GLOSSARY.md#two-copies-joined)

Join node v of one copy to node v of the other. Only a graceful labelling is needed, v is any node, and the result is an α-labelling.

![two copies of a tree joined at any node](figures/ops_two_copies.png)

Source: Chen, Lu, Yeh 1997, Theorem 3, pp. 341–342 ([our reading](LITERATURE.md)).

### Stack several trees and join them

*(Stacking Lemma (the notebook's cut-and-stack))* · **Proved** · glossary: [stacking](GLOSSARY.md#stacking)

Each piece is α-labelled. Call a node's *place* its number on the low side, and n − 1 − its number on the high side (n the nodes of its piece): both count from the outer end. Put the pieces on top of each other in a chosen order. k pieces get k − 1 new edges with levels 1 … k − 1, once each; an edge between the a-th and the b-th piece from below needs a level i with a ≤ i < b. Each new edge has one equation: (number of places on the lower end's side that lie above it in its own piece) + (nodes of that side in pieces a + 1 … i) = (place of the upper end) + (nodes of the other side in pieces i + 1 … b − 1). Two α-labelled pieces give a case of the joining rule above.

![stack several trees and join them](figures/ops_stack.png)

Source: [notes/proofs/inner_25dec.md §2](notes/proofs/inner_25dec.md); the placement proofs use up to five pieces.

### Two copies joined by a path

*(T_v^{+2})* · **Classical** · glossary: [two copies joined by a path](GLOSSARY.md#two-copies-joined-by-a-path)

The path has 2 edges; v is numbered k − x, where the numbers k + 1 … k + x are leaves on the node numbered k (x = 0 needs no leaves).

![two copies joined by a path](figures/ops_twin_path2.png)

Source: Barrientos and Minion 2019, Theorem 3.2, pp. 209–211 (the printed proof misnumbers the middle node) ([our reading](notes/new_trees_from_placement_26dec.md)).

### Two copies joined by a longer path

*(T_v^{+4})* · **Classical** · glossary: [two copies joined by a path](GLOSSARY.md#two-copies-joined-by-a-path)

The path has 4 edges; v is numbered k − 1, and the tree has at least 3 edges (`twin_path4`). Not drawn: its smallest result has 11 nodes.

Source: Barrientos and Minion 2019, Proposition 1, p. 211 ([our reading](notes/new_trees_from_placement_26dec.md)).

## Part 3: no operation exists for this

"Fails" here means: the thing asked is impossible on the example, checked by trying every labelling ([`src/ops/nogo.py`](src/ops/nogo.py)).
The tree with no α-labelling and the two nodes that cannot get 0 are in the literature (cited below). The last two are small examples
found here; we have not searched the literature for them.

![three trees: one with no α-labelling, and two with a node that cannot get 0](figures/ops_no_such.png)

### No operation can always give an α-labelling

The [spider](GLOSSARY.md#spider) with three legs of 2 nodes (7 nodes) has graceful labellings but no α-labelling, and it is the only such
tree on up to 7 nodes. **Classical** (Rosa 1967). So "convert to α" is not an operation; to use a tree as the α side of a join, one
has to know it has an α-labelling.

### No operation can always put a chosen node on 0

The middle node of a path of 5 nodes gets 0 in no α-labelling (**Classical**: Rosa 1967, Theorem 5(b), p. 352, stated there without proof). In the 6-node spider with legs of 1, 1 and 3 nodes, the first node of
the long leg gets 0 in no graceful labelling at all (**Classical**: Van Bussel 2004, Fig. 1). No smaller cases exist.

### A leaf cannot always be added by opening a gap

In this labelling of the star on 4 nodes, no gap takes a new leaf on the node numbered 2. The tree with that leaf is still graceful,
with other numbers. Whether *every* tree with a leaf added is graceful is the conjecture itself: an operation that always added a leaf
anywhere, whatever it did to the numbers, would prove it, and none is known. ([README §24](README.md#24-peeling-leaves-refereed-arguments-from-the-helm-session) records, from MathWorld, that through
22 nodes every rooted tree has *some* labelling with a gap for a new leaf at the root.)

![a star labelling with no gap for a leaf on node 2](figures/ops_no_gap.png)

### A leaf cannot always be deleted by closing its gap

In this labelling of the path of 5 nodes no leaf can be deleted (and the gap closed) to leave a graceful labelling.

![a path labelling from which no leaf can be deleted](figures/ops_no_removal.png)

Also: no operation is known that joins two *different* trees at chosen nodes when both are only graceful. That one is not shown impossible.

## Where a node on a given number comes from

The joins above need a node on a given number. These theorems supply it. Here "every node can be given every number its side allows"
means: for a chosen node and a chosen number on its side there is an α-labelling with that node on that number
([words](GLOSSARY.md#every-number-its-side-allows)). In all of them a [caterpillar](GLOSSARY.md#caterpillar) has at most 3 edges at
every node and no three bare [spine](GLOSSARY.md#spine) nodes in a row unless said otherwise. All are **Proved**, computer-assisted;
full statements and proof files are in the README.
In the table a *place* counts from the outer end of the line: the number itself for a node on the low side, n − 1 − number on the high side.

| Trees | What can be chosen | Where |
|---|---|---|
| Caterpillars, n ≥ 16, where in every stretch of the spine the bare nodes of one side outnumber those of the other by at most 2 (the same side throughout the spine) | every node, every number its side allows; one exception: if only one node has exactly two neighbours, it takes every second number | [§42](README.md#42-every-place-of-every-node-classes-of-caterpillars), Theorem U₂ |
| Caterpillars, n ≥ 14,000, no condition on the sides | the same, same exception | [§42](README.md#42-every-place-of-every-node-classes-of-caterpillars), last theorem |
| Evenly leafed caterpillars, n ≥ 16: at most one leaf per spine node, at most 2 bare or 3 leafed spine nodes in a row, and in every stretch the bare nodes at even and at odd steps differ by at most 2 (the same side throughout the spine) | every node, every number its side allows | [§42](README.md#42-every-place-of-every-node-classes-of-caterpillars), first theorem |
| Caterpillars, n ≥ 18, one end of the spine left free | the other end: every number its side allows (one exception) | [§42](README.md#42-every-place-of-every-node-classes-of-caterpillars), far-end theorem |
| Caterpillars, n ≥ 27, first end of the spine on place 0 or 1 | the last end: every place q ≥ ⌊26n/100⌋ − 3 (for n ≤ 38, q ≥ 4), unless a count mod 2 forbids | [§42](README.md#42-every-place-of-every-node-classes-of-caterpillars), 26 percent theorem |
| [Lobsters](GLOSSARY.md#lobster), n ≥ 19: each spine node bare, with one leaf or one leg of 2 nodes, never three bare in a row; apart from at most 3 spine nodes at each end, the spine alternates bare and leg of 2 (at least 4 such) | both spine ends, one of them within 2 of an end of its side (some pairs excluded; see the statement) | [§43](README.md#43-lobsters-the-two-spine-ends-of-a-long-tail) |
| Lobsters whose spine nodes are bare, have one leaf or one leg of 2 nodes, never three bare in a row, n ≥ 19 | both spine ends, one of them among the 5 nearest an end of its side (some corners, and pairs barred by a count mod 2, excluded) | [§43.1](README.md#431-every-spine-pattern) |
| The same lobsters whose spine (0 bare, 1 leaf, 2 leg) has no stretch 111111, 202020 or 020202 | both spine ends, each at least 1,000 numbers from the ends of its side | [§43.2](README.md#432-both-spine-ends-in-the-middle) |

[§43.3](README.md#433-every-lobster-with-at-most-3-edges-per-node-which-have-an-α-labelling) says which lobsters with at most 3 edges per node
have an α-labelling at all (all but five trees and one family), without choosing a node.

## Other moves, listed but not drawn or coded

These are in the notebook or the papers read. Their conditions are not restated here; follow the link.

* Further gluings and joins of copies: Koh, Rogers and Tan 1980, Theorem 1(b), Theorems 2 to 5 ([our reading](notes/papers_read_5.md)); [piece layout](GLOSSARY.md#piece-layout) is Theorem 5.
  Barrientos and Minion 2019, Theorem 3.3, four trees of a special class at a new node ([our reading](notes/new_trees_from_placement_26dec.md)).
  Burzio and Ferrarese's two Δ constructions ([our reading](notes/papers_read_5.md)). Lapierre and McGuinness, Theorems 1.2 and 3.1, rooted trees at every node ([our reading](notes/new_trees_from_placement_26dec.md)).
* Doubling that keeps α when the small tree is α-labelled and its sides differ in size by at most one: Luiz's thesis, Theorem 4.13 ([our reading](notes/literature_luiz_thesis_25dec.md)).
* Notebook moves for particular shapes: [halving](GLOSSARY.md#halving-a-caterpillar), [insertion in a tail](GLOSSARY.md#insertion-in-a-tail),
  [leaf hand-over](GLOSSARY.md#leaf-hand-over), [ring rule](GLOSSARY.md#ring-rule), [shells](GLOSSARY.md#shell) and [keep and swap](GLOSSARY.md#keep-and-swap),
  [swap for a leg of 3](GLOSSARY.md#swap-for-a-leg-of-3), [pair swap](GLOSSARY.md#pair-swap), [birth step](GLOSSARY.md#birth-step),
  [near-miss move](GLOSSARY.md#near-miss-move), [fattening](GLOSSARY.md#fattening).

## How this was checked

`python3 src/ops/ops.py` runs the functions on small inputs (all of them for most; random samples for stacking, a few leaf counts for leaves on every node) and tests each output from the definition (graceful, and α where
claimed). `python3 src/ops/check_json.py` checks that each `test` expression in `web/operations.json` is true exactly when the function
applies. `python3 src/figs/ops.py` draws the pictures from the functions. These tests show the functions do what is said on small
trees; they are not proofs, and they do not show that a condition is the weakest possible.
