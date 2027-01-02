# graceful — a bracket model for the Graceful Tree Conjecture

In mathematics, a "tree" is a set of points joined by lines, with no loops.

<p align="center"><img src="figures/trees_not_trees.gif" width="640" alt="Trees and not trees"></p>

The points are called "nodes," and the lines are called "edges". Mathematicians use trees to represent many different concepts, but we can think of these problems like a math puzzle. One puzzle in particular has plagued researchers since 1967: the [Graceful Tree Conjecture](https://en.wikipedia.org/wiki/Graceful_labeling).

A graceful labelling means giving a label to every node and edge, with the counting numbers 1, 2, 3, 4, ... like this:

<p align="center"><img src="figures/labelling.gif" width="420" alt="Gracefully labelling a tree"></p>

Each edge's label is the difference between the nodes it connects. For example, an edge that connects 5 and 3 would be labeled **2**. (5 - 3 = 2)

The Graceful Tree Conjecture proposes that *all* trees can be labeled this way. This problem seems simple for smaller trees:

<p align="center"><img src="figures/three_unlabelled.png" width="200" alt="A tree with three nodes"> <img src="figures/three_labelled.png" width="200" alt="The same tree, gracefully labelled"></p>

However, for larger sized trees (n=8), labelling becomes more difficult:

<p align="center"><img src="figures/eight.gif" width="460" alt="Three labellings of one tree with eight nodes"></p>

We've already computed the graceful labelling of every tree with up to 35 nodes ([Fang, 2010](https://arxiv.org/abs/1003.3045)). But the conjecture has not yet been proven: there's no general rule (or set of rules) that prove all trees, even extremely large trees, can be labeled gracefully.

<!-- figure still to come: animation of a very large tree being labelled -->

---

## The notebook

**Status: the Graceful Tree Conjecture is open, and nothing here proves it.**
This repository makes one picture of the problem exact, proves a few small
things about it, and records two conjectures that are *stronger* than the
Graceful Tree Conjecture and survive an exhaustive computer search.

Interactive version (drag the brackets, watch the proofs): `web/index.html`.

The bracket-and-slide picture is the repository author's; see `INTUITION.md`
for the original idea in their words and a table of who contributed what.
The formalisation, proofs, searches and conjectures were produced by Claude
(Anthropic's AI model) under the author's direction.

## 1. The model

Put vertices `1, 2, …, n` on a line. For each length `k = 1, …, n−1` there is
one **bracket** of length `k`. It sits at a position `p_k ∈ {1, …, n−k}` and is
the edge `{p_k, p_k + k}`. Think of each length as having its own horizontal
rail; a bracket moves only along its rail.

* A **placement** is the tuple `(p_1, …, p_{n−1})`. There are `(n−1)!` of them.
* Every placement is a graceful labeling of the graph it draws: the vertex
  labels are `1..n` and the edge lengths are `1..n−1`, each once.
* A **tree placement** is one whose `n−1` brackets form a tree.
  Most placements are not: brackets can close a cycle and leave a vertex
  out (for `n = 4`: `{1,4}`, `{1,3}`, `{3,4}` is a triangle missing vertex 2).
  A *rail* is only the track of positions available to one bracket.
* The **Graceful Tree Conjecture (GTC)** says: every tree shape on `n`
  vertices is drawn by at least one tree placement.
* The **star** is the placement `p_k = 1` for all `k` (centre at vertex 1).
* A **slide** changes one `p_k` by `±1`. A slide is **legal** if both the
  placement before and after are trees. A **right slide** is `p_k → p_k + 1`.

Reflection `i ↦ n+1−i` maps placements to placements, and right slides to left
slides.

## 2. What is proved

**Lemma 1 (slide rule).** Let `e = {a, b}` be a bracket of a tree placement
and let `A ∋ a`, `B ∋ b` be the two pieces left when `e` is removed. Moving
`e` to `{a', b'}` gives a tree iff `a'` and `b'` lie in different pieces.

*Proof.* `n−1` edges on `n` vertices form a tree iff they are connected. The
new edge reconnects `A` and `B` iff it has one foot in each. ∎

**Theorem 2 (staircases = caterpillars; classical, Rosa 1967).** Call a
placement a *staircase* if `p_{n−1} = 1` and `p_k − p_{k+1} ∈ {0, 1}` for all
`k`: each bracket shares one foot with the next longer bracket ("keeps left"
if the difference is 0, "keeps right" if it is 1) and its other foot is one
step inward. Then every staircase is a caterpillar, and every caterpillar is
drawn by a staircase.

*Proof.* Left feet weakly increase and right feet weakly decrease as `k`
falls, so the foot that moves lands on a vertex untouched by any longer
bracket. Each bracket therefore adds exactly one new vertex: no cycle, `n`
vertices, a tree. The shared feet form a path (the spine) and every other
vertex has degree 1. A run of `m` equal choices hangs `m` vertices on one
spine vertex, a change of choice advances along the spine, so any sequence of
leaf counts along a spine is realised. ∎

**Theorem 3 (right slides reach every caterpillar).** Every staircase can be
reached from the star by right slides, passing only through staircases.

*Proof.* Write `d_k = p_k − p_{k+1} ∈ {0,1}`. A right slide of bracket `k ≥ 2`
changes `(d_k, d_{k−1})` from `(0,1)` to `(1,0)`; a right slide of bracket 1
changes `d_1` from 0 to 1. So a 1 can be created at `d_1` and moved up one
index per slide. Build the target pattern from the largest index down. ∎

**Lemma 4 (all right-slide routes have the same length).** Any route of right
slides from the star to a placement `p` has length `Σ (p_k − 1)`.

*Proof.* Each right slide raises `Σ p_k` by exactly 1, and the star has
`Σ p_k = n − 1`. ∎

**Definition (growth placement).** A placement is a *growth placement* if, for
every `k`, brackets `n−1, n−2, …, k` form a connected tree; equivalently each
bracket, taken longest first, has exactly one foot on a vertex already used.
Equivalently: in the graceful labeling, edge 1 is a pendant edge, after
deleting it edge 2 is a pendant edge, and so on. Staircases are growth
placements.

**Lemma 5.** Every growth placement is a tree placement (same argument as
Theorem 2).

**Lemma 6 (leaf extension).** If a tree `T` has a growth placement, and `v` is
either foot of its longest bracket, then `T` plus a new leaf at `v` has a
growth placement. The same holds with "has a growth placement" replaced by
"is drawn by a placement reachable from the star by legal right slides".

*Proof.* For the vertex labelled `n`: shift all labels up by one and add the
new longest bracket `{1, n+1}`. For the vertex labelled 1: keep all labels and
add `{1, n+1}`. In both cases the old brackets never touch the new vertex, so
the growth order carries over, and so does any sequence of legal slides once
the starting placement is reached. For the vertex labelled 1 the starting
placement is the star itself. For the vertex labelled `n` it is "bracket `n`
at position 1, every shorter bracket at position 2", which is reached from
the star on `n+1` vertices by sliding brackets `1, 2, …, n−1` right once each
in that order (a staircase at every step, Theorem 3). ∎

## 3. Conjectures

Each of A and B implies GTC.

**Conjecture A (right-slide conjecture).** For every `n`, every tree shape on
`n` vertices is drawn by a placement reachable from the star by legal right
slides.

**Conjecture B (growth conjecture).** Every tree has a growth placement.
*This is Horton's "edge search conjecture"* (M. Horton, *Graceful Trees:
Statistics and Algorithms*, honours thesis, University of Tasmania, 2003,
§4.5; restated as Conjecture 3 in Brankovic and Reynolds, *Computer search for
graceful-like labelling: a survey*, 2022). Horton reports it verified for all
trees on `n ≤ 29` vertices. It was reached here independently and is not this
repository's conjecture (section 19).
Earlier still, F. Van Bussel (*Towards the Graceful Tree Conjecture*, MSc
thesis, Toronto, 2000) defined *path-decreasing* edge labellings (labels
decrease along every path out of a distinguished vertex), which is the
form of Theorem 7, and computed with the zigzag subclass (4 trees on
`n ≤ 17` have none) without conjecturing it for all trees. By Horton's
account Cahit's 1975 caterpillar labelling already has the property (not
opened here). Found by the fifth literature search
(`src/attack2/lit/REPORT_growth.md`).

**Observation C.** For `n ≥ 3`, every tree placement admits at least one legal slide
(checked `n ≤ 14`).

**Observation D.** If a bracket may jump to any position on its rail in one
move, all tree placements form one connected component (checked `n ≤ 14`).
*This is Kotzig's conjecture* (A. Kotzig, *Recent results and open
problems in graceful graphs*, Congr. Numer. 44 (1984) 197–219), as reported
by Van Bussel (MSc thesis, Toronto 2000, §1.2.3, passage read): Kotzig's
graph `T_m` has the gracefully labelled trees with `m` edges as vertices,
two being joined when one comes from the other "by changing the endpoints
of one of [its] edges" — a bracket jumping along its rail — and "whether
`T_m` is connected … remained a conjecture"; Kotzig showed that the edge of
value 1 can always be exchanged. So Observation D is evidence for Kotzig's
conjecture, not a new statement. *Read 23 Dec 2026* (library scan supplied by the
author; six pages checked against the page images, the rest from the scan's text layer): the paper states
connectedness of `T_n` as its Conjecture 1 (p. 204), with diameter at most `C(n,2)` ("I present it only as a
conjecture because I still have not found the proof"), proves it only for the labellings with no two edges
crossing (`T*_n`, Theorem 6), and proves that the edge of value 1 can always be exchanged (Theorem 7). So Van
Bussel's reading is right, the conjecture is open, and the 1984 abstract announced more than the paper proves.
His Theorem 5 (add edges longest first, each joining two components; the step is always possible and every
graceful tree arises so) is a relative of the growth placement of §4. The slide graph (one step at a time,
Conjecture A, Observation C) is a subgraph of `T_m` and was not found in
print.
Restricted to α-labellings the same statement **Fails** at 8 nodes: with 4 nodes on each side the 52 labellings
fall into components of 48, 2 and 2 ([`src/rehang`](src/rehang/WRITEUP.md); ledger rows 199, 200; one writer). This
says nothing against Kotzig's conjecture itself.

## 4. Evidence

Exhaustive over all tree placements (`src/slide.cpp`):

| n | tree shapes | tree placements | slide components | in star's component | shapes reached by right slides only |
|---|---|---|---|---|---|
| 7 | 11 | 164 | 5 | 148 | 11 |
| 8 | 23 | 752 | 11 | 696 | 23 |
| 9 | 47 | 4,020 | 55 | 3,622 | 47 |
| 10 | 106 | 23,576 | 171 | 22,082 | 106 |
| 11 | 235 | 155,632 | 1,013 | 147,342 | 235 |
| 12 | 551 | 1,112,032 | 4,987 | 1,067,746 | 551 |
| 13 | 1,301 | 8,733,628 | 34,181 | 8,433,246 | 1,301 |
| 14 | 3,159 | 73,547,332 | 216,791 | 71,562,128 | 3,159 |

For `n ≤ 6` the slide graph is connected. From `n = 7` small components split
off, but the star's component always contains every shape.

Growth placements, exhaustive over all trees (`src/growsolve.cpp`, trees from
`networkx.nonisomorphic_trees`): **every tree on `n ≤ 23` vertices has
one**, and every tree on `n ≤ 26` vertices by the stronger three-run check of
section 11 (279,793,450 trees at `n = 26`). Every spider on `n ≤ 48` vertices has one too (section 8). Spot checks: 200 uniformly random trees at each of `n = 30, 40, 50`,
the path on 40, complete binary tree on 31, complete ternary on 40, spiders
with 10 legs of length 3 and 7 legs of length 5 — all have one.

Number of growth placements for `n = 4..13`:
4, 12, 32, 116, 412, 1764, 7888, 40220, 214600, 1275368.

Negative result: slides that also preserve the growth property are too rigid.
Growth-preserving right slides from the star reach exactly `5·2^(n−4) − 1`
placements (`5 ≤ n ≤ 11`) and miss some shapes from `n = 9` on; allowing left
slides as well does not fix this (`src/growslide.py`).

## 5. Relation to known work, and caveats

A literature pass (Gallian's survey, 28th ed. 2025, sections on graceful trees
and α-labelings read in full; Fang's paper read in full; others by abstract or
partial text) found the following. Items marked † were not read directly.

**The model is known.** Choosing one position for each length is Sheppard's
"labelling sequence" (1976†), which gives the `(n−1)!` count; as a picture it
is the *graceful chessboard* of Haviar and Ivaška (2015†): one dot on each
diagonal of the adjacency matrix. That is the same data, one position per
length; the drawing is a different one. The linear diagram (nodes on the
number line, an arc per edge, length as distance) **is in print** (Alemany-Puig, Esteban, Ferrer-i-Cancho,
[arXiv:2312.04487](https://arxiv.org/abs/2312.04487), 2023, Figure 1.1(c); Li,
[arXiv:2610.34877](https://arxiv.org/abs/2610.34877), 2026), and an α-labelling as a unit interval shared by all
edges is Frucht's observation (as reported in Gallian's survey). Moving one edge at the same length is Kotzig's
exchange (§3). Slides as one-step moves, the slide graph's islands and Conjecture A were not found. Search:
[`notes/linear_diagram_search_27dec.md`](notes/linear_diagram_search_27dec.md).

**The growth order is known as a search order.** Fang's computer verification
of GTC for `n ≤ 35` (*A computational approach to the graceful tree
conjecture*, arXiv:1003.3045, 2010; derandomising Horton's 2003 thesis†) uses
a backtracking search that puts label 0 on the root (the centre of the tree)
and assigns edge labels `n−1` down to `1`, each to an unlabelled vertex whose
parent is already labelled. Every labeling that search outputs is a growth
placement with the centre as anchor. So:

* `src/growsolve.cpp` is a re-discovery of that search (with the anchor left
  free instead of fixed at the centre).
* Fang's table is evidence for Conjecture B far beyond this repository's
  range: the search succeeded, within a backtrack cap, for 104,635,672 of
  104,636,890 trees at `n = 25` and 2,262,333,140,305 of 2,262,366,343,746 at
  `n = 35` — more than 99.998% at every size from 20 to 35. The rest were
  finished by a different (tabu) search and are not known to have or lack a
  growth placement. Some trees genuinely have none anchored at the centre
  (section 7: the middle of the path on 7 vertices is not an anchor), which
  matches Fang's remark that fixing the root at 0 "misses a lot of potential
  solutions".
* **Correction (section 19).** An earlier version said the growth property
  was not found in print as a property of labelings or as a conjecture. That
  was wrong: Conjecture B is Horton's edge search conjecture (2003), verified
  by Horton for `n ≤ 29`, which is beyond this repository's own exhaustive
  range. Horton's condition on a labeling is equivalent to the growth
  property.
* What was not found (a web search only; paywalled sources and the review
  databases were not checked): Theorem 7 as a stated theorem; clean cuts and
  gap splits; Theorem 9; the `R`-run refinement and Conjecture B3.

**Nearby notions.** Which vertex can carry label 0 ("0-rotatable",
"0-centred", "0-ubiquitously graceful": Van Bussel 2004; Anick 2016; Luiz,
Campos, Richter 2020) is the anchor question without the growth condition; Van
Bussel shows some diameter-4 trees cannot have the centre at 0. Anick's study
found that the trees with fewest graceful labelings fall in two caterpillar
families, consistent with section 8. Dumitru and Nacu (arXiv:2607.12597, 2026)
use a largest-difference-first search for spiders and state that it is not
proved to succeed.

**Classical results used.** Caterpillars: Rosa 1967 (Theorem 2 is that result
in bracket language). Transfers: Hrnčiar and Haviar 2001, all trees of
diameter ≤ 5 are graceful; here a transfer looks like a pair of brackets
reflected together (an informal remark, not worked out). The gluing
statement of section 7 is, as a statement about graceful labelings, the
amalgamation lemma of Huang, Kotzig and Rosa (1982), not Stanton–Zarnke or
Koh–Rogers–Tan as an earlier version said; that it preserves the growth
property was not found in print.

**State of the conjecture (2026).** Open. Verified for `n ≤ 35` (Fang).
Spiders: graceful with at most 4 legs (Huang–Kotzig–Rosa 1982, Theorem 2.5) and with 5 (Panpa et al.
2025†), with leg lengths differing by at most 1 (Bahls–Lake–Wertheim 2010),
and some further families; open in general. Lobsters (Bermond's conjecture):
open. Asymptotically, every large tree has a labeling using labels up to
`(1+γ)n` when the maximum degree is `O(n/log n)` (Adamaszek, Allen, Grosu,
Hladký 2020) and gracesize at least `(1−ε)n` (Letzter, Pokrovskiy, Williams,
arXiv:2511.11331). Those proofs embed randomly and do not place edge labels
in a prescribed order, so they do not obviously adapt to growth.

**Caveats.** This search was done by an AI system in a few hours and is
not a substitute for an expert's reading. Graceful labelings are abundant for
small trees, so strong statements can hold for all small cases and still be
false.

## 6. Reproducing

```sh
cd src
g++ -O2 -o slide slide.cpp        && ./slide 11 iso      # slide graph statistics
g++ -O2 -o growth growth.cpp      && ./growth 11         # count growth placements
g++ -O2 -o growsolve growsolve.cpp
pip install networkx
python3 gentrees.py 16 | ./growsolve 16                  # growth placement for every tree
python3 growslide.py                                     # growth-preserving slides
python3 export_atlas.py && python3 ../web/build.py       # rebuild the interactive page
g++ -O2 -o growsolve_big growsolve_big.cpp
python3 spiders.py 48 | ./growsolve_big 48 20000         # every spider on 48 vertices
```

## 7. Trying to prove Conjecture B by induction (what was tried, where it breaks)

**The naive step fails.** Deleting the last-placed leaf of a growth placement
leaves `n−1` vertices on `n−1` of the `n` labels with lengths `2..n−1`. That is
not a growth placement of a smaller tree, so "remove a leaf, recurse" does not
close.

**What does go through: gluing at the top (proved).** Let `O` be a tree with a
growth placement on labels `1..r+1` in which every bracket joins a label
`≤ a+1` to a label `> a+1`, and let `x` be the vertex labelled `a+1`. Let `T'`
have a growth placement on `m` vertices with `y` labelled 1 (or `m`; in that case reflect `T'` first). Then the
tree obtained by identifying `x` with `y` has a growth placement: keep `O`'s
low labels, raise its high labels by `m−1`, and drop `T'` into the gap
`a+1..a+m`. `O`'s lengths become `n−1..m`, `T'` keeps `m−1..1`, and the build
order is `O` first, then `T'`. Lemma 6 is the case `O = K_2`. This is the
classical "α-labeling ⊕ graceful labeling" composition; the point is that it
preserves growth.

So induction needs **anchors**: vertices that can carry label 1 in some growth
placement (`src/anchors.cpp`, exhaustive):

| n | vertices over all trees | non-anchors | trees with every vertex an anchor |
|---|---|---|---|
| 8 | 184 | 6 | 18 / 23 |
| 10 | 1,060 | 19 | 95 / 106 |
| 12 | 6,612 | 37 | 525 / 551 |
| 14 | 44,226 | 84 | 3,092 / 3,159 |

For all `n ≤ 14`: almost every vertex is an anchor (99.8% at `n = 14`), every
tree has one, and non-anchors have degree ≤ 3. But they exist (the smallest is
at `n = 6`; the simplest to state are the three middle vertices of the path on
7 vertices), and they follow no pattern
found so far, so "every vertex is an anchor" cannot be the induction
hypothesis. Lemma 6 alone only ever produces anchors at the two ends of the
top bracket, which regenerates exactly the caterpillars.

**A small-state variant fails.** Require the unused labels to form a single
interval `(a, b)` throughout. Then the state is just `(a, b)` and each new leaf
has four options: label `a+1` hung on `b` or on its mirror `2a+2−b`; label
`b−1` hung on `a` or on its mirror `2b−2−a`. This covers every tree on ≤ 8
vertices and 91% at 15, but misses the spider with four legs of length 2 at
`n = 9`, and should fail for most large trees if the observed growth rate
persists: such placements grow by a factor ≈ 2.5 per vertex in the data (the
provable bound is only 4), trees by ≈ 2.96 (`src/interval.cpp`,
`src/classify.py`).

**Where that leaves the induction.** The missing ingredient is a lemma that
produces anchors at *internal* vertices of a tree from growth placements of
smaller trees. The data says such anchors nearly always exist; nothing proved
here creates them.

**Leaf rule (proved).** Let `ℓ` be a leaf of `T` with neighbour `v`. Then `ℓ`
is an anchor of `T` if and only if `v` is an anchor of `T − ℓ`. (If `ℓ` has
label 1 its only bracket is the top one, `{1, n}`, and everything else is a
growth placement of `T − ℓ` on `2..n` with `v` at the top label; conversely
Lemma 6.) The counts agree: the kinds of non-anchor leaf at `n` (vertices
up to symmetry of the tree) are as many as the kinds of non-anchor at `n−1`,
for every `n ≤ 14`. So every exception traces back to a
*primitive* internal non-anchor; there are 1, 2, 2, 4, 4, 5, 14, 18, 24 kinds
of those for `n = 6..14`, almost all of degree 2, with no rule found.

**"Label 1 on a leaf" fails.** One might hope every tree has a growth
placement with label 1 on a leaf, which would make the leaf rule a complete
induction. It does not: among `n ≤ 14`, one tree on 10 vertices and one on 12
have no anchor leaf (and one more appears at `n = 15`).

**Every vertex of degree ≥ 4 is an anchor: true for `n ≤ 19`, fails at
`n = 24`.** This was recorded here as an observation for `n ≤ 14`. It holds
for every tree on `n ≤ 19` vertices and is false in general: in the 24-vertex
tree with edges `0-1, 1-2, 1-3`, leaves `4..11` on `2`, leaves `12..20` on `3`
and leaves `21, 22, 23` on `0`, the degree-4 vertex `0` is not an anchor (two
independent exhaustive searches, and two referees; section 16).

## 8. A cleaner statement of the growth property, and a counterexample hunt

**Theorem 7 (heap form; proved).** A graceful labeling of a tree is a growth
placement if and only if, rooting the tree at the vertex labelled 1, edge
lengths strictly decrease along every path away from the root. (The same
holds rooting at the vertex labelled `n`.)

*Proof.* In a growth placement the brackets of length `≥ k` form a subtree
containing the top bracket `{1, n}`, so each vertex's edge towards the root
was placed before any edge below it, i.e. is longer. Conversely, if lengths
decrease away from the root then the set of edges of length `≥ k` is closed
under moving towards the root, hence connected. ∎

**Corollary (signed-sum form).** Write labels as `0..m`, `m = n−1`. Conjecture
B says: every tree has a root, a bijection `w` from non-root vertices to
`{1..m}` with `w(child) < w(parent)`, and signs `ε`, such that the signed
sums `Σ ε(u) w(u)` along root paths take each value `0, 1, …, m` exactly once.
The sum set obeys `Σ(X) = {0} ⊔ ⊔_children (ε_i a_i + Σ(C_i))`, so the
conjecture is a statement about tiling an interval by translates of the sum
sets of subtrees. An *anchor* is exactly a vertex that can serve as the root.

**Rigid build orders fail.** Requiring the build order to be a depth-first
walk fails for 1 of 47 trees at `n = 9` and 896 of 3,159 at `n = 14`;
breadth-first fails from `n = 7` (`src/ordered.cpp`). The freedom to
interleave branches is essential.

**Where a counterexample would be.** The number of growth placements per tree
has median 56, 110, 258, 572, 1260 for `n = 10..14`, but a few trees have very
few (`src/growcount.cpp`, `src/scarce.py`). The scarcest overall are
caterpillars (safe by Theorem 2). The scarcest non-caterpillars fall in a
handful of families (`src/hardfam.py`): a centre carrying one hub of leaves
and two legs of length 2 (12–24 placements for `n = 10..14`); three equal hubs
around a centre; spiders with three equal legs. Each family was pushed to
52–56 vertices and a growth placement was found every time.

**Spiders.** Every spider on `n ≤ 48` vertices has a growth placement
(exhaustive over all leg-length partitions; 124,730 spiders at `n = 48`;
`src/spiders.py`). Solutions with the centre as root are few and show no
uniform pattern (`src/spiderview.py`), so this is evidence, not a
construction. Gracefulness of all spiders is open.

**Related recent work.** MathWorld's *Graceful Tree Conjecture* entry
describes a different leaf-by-leaf strategy (E. Pegg Jr. and E. Weisstein,
August 2026): open a gap in the label sequence and attach a new leaf to the
root with the gap's label; reported to work for every rooted tree through 22
vertices, and stated there not to be a proof. That move re-labels the tree at
each step; a growth placement is a single labeling whose edges peel off in
order of length. See section 5 for Fang's search, which already builds
labelings in growth order, and for what was and was not found on Theorem 7.

## 9. Clean cuts: an induction step that works almost always

Fix a growth labeling with labels `1..n`. A leaf `ℓ` with label `L`, hung by an
edge of length `j`, is **clean** if the other edges that jump over `L` (one
end below `L`, one above) are exactly the edges longer than `j`.

**Lemma 8 (clean-cut removal and insertion; proved).** If `ℓ` is clean, delete
it and close the gap (labels above `L` drop by one). The result is a growth
labeling of `T − ℓ`. Conversely, in a growth labeling on `n` vertices, if the
edges jumping over a cut position are exactly the `c` longest, open a gap
there: those edges lengthen by one, length `j = n − c` becomes free, and a new
leaf with the gap's label may be hung by a bracket of length `j` on a vertex
`u` at distance `j` from the gap, provided `u` is the root or `u`'s edge
towards the root is one of the `c` edges that jump the cut. Here the root is
the vertex labelled 1, or the vertex labelled `n` if the cut is at the far
left. Given a clean cut, this condition on `u` is necessary and sufficient
for the result to be a growth labeling.

*Proof.* Closing the gap shortens exactly the edges that jumped over `L`, i.e.
those longer than `j`, by one, and leaves shorter edges alone; so lengths
`1..j−1, j+1..n−1` become `1..n−2`, order of lengths is preserved, and hence
so is "lengths decrease away from the root" (Theorem 7; root at the vertex
labelled 1, or at the vertex labelled `n` when `L = 1` and the deleted leaf
was the old root). Insertion is the inverse, and by Theorem 7 the new leaf's
edge, of length `j`, must be shorter than its parent's edge towards the root,
which after opening the gap means that edge is one of the lengthened ones. ∎

Lemma 6 is the special case where the cut is at the far left or far right
(`c = 0`). The gap move is the one described on MathWorld (Pegg, Weisstein,
2026) for graceful labelings in general; the content here is that a leaf can be
added this way only at a clean cut (otherwise two lengths collide and the
labeling is not even graceful), and that it then preserves the growth
property exactly when the new leaf's parent satisfies the condition above.

**How often is a leaf clean?** (`src/cleancut.cpp`, exhaustive.)

| n | leaves over all trees | leaves clean in no growth labeling | trees with no clean leaf at all |
|---|---|---|---|
| 9 | 226 | 2 | 0 |
| 10 | 556 | 5 | 1 |
| 11 | 1,333 | 2 | 0 |
| 12 | 3,365 | 3 | 0 |
| 13 | 8,500 | 3 | 0 |
| 14 | 22,007 | 4 | 0 |

So for `n ≤ 14` every tree except one arises from a growth labeling of a
smaller tree by one clean gap insertion. The exception is the spider with
three legs of length 3 (`n = 10`): it has growth labelings, but none with a
clean leaf.

**Why this is still not a proof.** The step needs the smaller tree to have a
growth labeling *with the right clean cut next to the right vertex*, and the
labeling the step produces need not have the cuts required by the next step.
Carrying only "is a growth labeling" forward is not enough: starting from a
single edge and applying clean gap insertions repeatedly reaches 10 of 11
trees at `n = 7`, 93 of 106 at `n = 10` and 2,663 of 3,159 at `n = 14`
(`src/derive.cpp`); the first tree missed is the spider with three legs of
length 2. The open problem in this form: find a property of growth labelings,
stronger than having one clean cut, that is preserved by the insertion it
enables.

**How the reachable class compares with α-labelings.** A placement is an
*α-placement* if all brackets jump over one common point (the classical
α-labeling). For `n = 7..14` (`src/alpha.cpp`, `src/derive.cpp`):

| n | trees | with an α-placement | reached by clean gap insertions | reached but no α-placement | α-placement but not reached |
|---|---|---|---|---|---|
| 9 | 47 | 42 | 43 | 2 | 1 |
| 11 | 235 | 213 | 205 | 11 | 19 |
| 13 | 1,301 | 1,219 | 1,112 | 43 | 150 |
| 14 | 3,159 | 3,012 | 2,663 | 82 | 431 |

The two classes overlap heavily but neither contains the other, so the
gap-insertion closure is not the α-labelable trees under another name.

**Theorem 9 (α and growth together force a staircase; proved).** If a
placement is a growth placement and all its brackets jump over one common
point, then it is a staircase. Hence a tree has such a placement if and only
if it is a caterpillar.

*Proof.* Let the common point separate left feet `1..A₀` from right feet. Give
bracket `k` the cell `(a, β)` where `a` is its left foot and `β = n − (right
foot)`, so `a ≥ 1`, `β ≥ 0`. A bracket of length `k` has `a + β = n − k`: the
bracket placed at step `t = n − k` lies on anti-diagonal `t` (the top bracket
is the cell `(1, 0)` at step 1). A row or column is *used* once a cell lies in
it. The growth property says each new cell lies in exactly one used row or
column and uses one new one. Claim: after every step `t` the used rows are
`1..A` and the used columns are `0..B` for some `A + B = t`. This holds after
the last step, when every label is used. If it holds after step `t`, the cell
placed at step `t` satisfies `a ≤ A`, `β ≤ B` and `a + β = t = A + B`, so it is
`(A, B)`, and the row or column it newly used is the last one; removing it
leaves the same shape with `A` or `B` one smaller. By backward induction the
claim holds throughout, and the cell at step `t+1` is `(A+1, B)` or
`(A, B+1)`: bracket `k−1` keeps one foot of bracket `k` and moves the other
one step inward. ∎

Checked by brute force for `n ≤ 12` (`src/alphagrowth_check.py`): exactly
`2^(n−2)` growth placements are α-placements, and all are staircases. So
outside caterpillars every growth placement contains a bracket that does not
jump the common point; the classical α-labeling toolkit cannot be combined
with growth beyond caterpillars.

## 10. Vertex splitting: growth labelings of most trees can be built by local moves

A leaf can only be added through a gap by a clean-cut insertion (if any other
set of edges jumps over the gap, two lengths collide). To go further, allow
the new vertex to be more than a leaf.

**Gap split move.** In a growth placement on `n` vertices, open a gap at `L`
(labels `≥ L` move up by one; brackets jumping over the gap lengthen by one).
Put a new vertex `x` at label `L`, join it to an existing vertex `y`, and move
any chosen subset of `y`'s other edges from `y` to `x`. Keep the result if it
is a growth placement. Moving no edge is the leaf insertion of Lemma 8;
moving one edge places `x` in the middle of an edge. Read backwards the move
is: contract an edge, then close the gap. Every tree on `n+1` vertices
contracts to trees on `n`, so in principle this move can reach anything.

**What it reaches, starting from a single edge** (`src/derive2.cpp`):

| n | trees | leaf insertions only | + put `x` in the middle of an edge | any split |
|---|---|---|---|---|
| 7 | 11 | 10 | 11 | 11 |
| 8 | 23 | 21 | 23 | 23 |
| 9 | 47 | 43 | 46 | 46 |
| 10 | 106 | 93 | 105 | 105 |
| 11 | 235 | 205 | 232 | 233 |
| 12 | 551 | 474 | 539 | 544 |
| 13 | 1,301 | 1,112 | 1,274 | 1,283 |

With splits the number of reachable placements grows by a factor of about 3.5
per vertex, faster than the number of trees (about 2.96), so counting no
longer rules out reaching everything. The trees missed are few and of one
kind: the spider with four legs of length 2 (`n = 9`), the spider with three
legs of length 3 (`n = 10`), and at `n = 11, 12` trees made of three or four
long equal arms with a small decoration. They all have growth placements; the
placements just do not arise from a smaller growth placement by one split.

**One step back is almost always possible.** Drop the requirement that the
smaller placement was itself built by splits: ask only whether a tree has
*some* growth placement that comes from *some* growth placement of a smaller
tree by one gap split (`derive2 N 3 prefix full`). For `n ≤ 13` this holds
for every tree except one: the spider with three legs of length 3. About two
thirds of all growth placements on 13 vertices arise this way (851,358 of
1,275,368). So that spider is the only tree found whose growth placements
are all "primitive".

**The exceptions are not one tidy family.** Add every growth placement of
each unreached tree as a new starting point and continue
(`derive2 N 3 prefix prim`). New unreached trees keep appearing: 1, 1, 1, 2,
3, 7 of them for `n = 9..14`. They are spider-like or built from a few equal
branches, but they do not form a single recognisable family, so "prove the
generic case by splits and handle one explicit family separately" is not
available in this simple form. An earlier version of this section suggested
it was; that was too optimistic.

**Growth placements and right slides are unrelated.** Most growth placements
are *not* reachable from the star by legal right slides (31,774 of 40,220 at
`n = 11`; `src/growreach.py`), so Conjecture B does not feed Conjecture A.

**Where the difficulty sits.** An induction by gap splits must carry, for each
tree, which cuts are available next to which vertices. One step back is
almost always possible; no property found so far is both preserved by the
step and strong enough to guarantee the next one.

## 11. Blocks and holes: how little freedom a growth placement needs

Watch the set of unused labels while brackets are placed longest first
(`src/trace.cpp` prints it; the page shows it as a "tape"). Typically a block
of used labels grows in from each end and a few holes are left behind and
filled late by short brackets. Call a maximal interval of unused labels a
*run*. A growth placement is an **`R`-run growth placement** if the unused
labels never form more than `R` runs. `R = 1` is the interval variant of
section 7: used labels are a left block and a right block. `R = 2` allows one
island between them, `R = 3` two islands.

| | `R = 1` | `R = 2` | `R = 3` |
|---|---|---|---|
| first tree with no such placement | spider `S(2,2,2,2)`, `n = 9` | two trees at `n = 16` | none found |
| trees without one, `n = 15` | 724 of 7,741 | 0 | 0 |
| trees without one, `n = 16` | — | 2 of 19,320 | 0 |
| trees without one, `n = 18` | — | 1 of 123,867 | 0 |
| exhaustive range with none missing | `n ≤ 8` | `n ≤ 15` | `n ≤ 26` (279,793,450 trees at `n = 26`) |

(`src/holes.cpp` enumerates placements; `src/runsolve.cpp` and
`src/runsolve_gen.cpp` search tree by tree, the latter with a built-in tree
generator, `src/treegen.h`, validated against the known numbers of trees. The
two `R = 2` failures at `n = 16` were confirmed independently: the enumerator
finds 19,318 of 19,320 shapes.)

**Conjecture B3 (three-run growth conjecture).** Every tree has a growth
placement in which the unused labels never form more than three runs.
B3 implies B, which implies GTC.

Evidence beyond the exhaustive range: 300 uniformly random trees at each of
`n = 30, 40, 50, 60`; and the symmetric families that defeat `R = 2` (three to
eight equal branches, hubs of odd size, equal-leg spiders), followed to 53
vertices, where three runs were always enough and sometimes necessary.

**Why this matters.** The state of a three-run build is at most four blocks of
used labels, i.e. a handful of integers, and each step has a bounded number of
choices (the new label must extend a block or start an island). That is the
smallest search space found so far that still seems to contain every tree, and
the search is fast: all 2,144,505 trees on 21 vertices in about two minutes on
one core.

**Caution, from this project's own history.** The two-run version looked
universal through `n = 15` (7,741 trees) and then failed for 2 trees in 19,320
at `n = 16`. Most of its known failures are trees with three equal branches;
one of the two 16-vertex failures has only two equal branches and a longer
third (the two trees are listed in `verify/REPORT.md`). A three-run failure could be waiting in the same way at a size not
yet reached.

**Parity in the failures.** In the family "centre, three arms of length 2,
each ending in a hub of `m` leaves", one run suffices when `m` is even and
three are needed when `m` is odd (`m = 2..8`). Unexplained.

**Lemma 10 (balance rule; proved).** Play on a row of `n` cells with the two
end cells used and joined. A move picks an unused cell `x` and a used cell `y`
such that the number of used cells strictly between them equals the number of
unused cells outside the interval from `x` to `y`; it marks `x` used and joins
`x` to `y`. The trees obtained after `n − 2` moves, with cells as labels, are
exactly the growth placements. Bracket lengths never need to be mentioned.

*Proof.* When `k` cells are unused the next bracket in a growth placement has
length `k`, so `k − 1` cells lie strictly between its feet. Of the `k` unused
cells one is `x`; the others are between the feet or outside. Hence
(used between) `= k − 1 −` (unused between) `=` (unused outside). The converse
is the same count read backwards. ∎ (Checked for `n ≤ 9`,
`src/balance_check.py`.)

Equivalently: going right from `x`, the partner is the `(1 + j + b)`-th used
cell, where `j` unused cells lie to the left of `x` and `b` to the right of
the partner. With a single gap and no holes, an end cell of the gap attaches
across the gap to the innermost cell of the opposite block (`j = b = 0`): a
staircase step. Each outstanding hole shifts that target one cell deeper.

**The two-skip rule (fails at `n = 22`).** For a while the following looked
universal: every tree has a growth placement in which, at every moment, the
unused labels are one run together with at most two isolated single labels
(two blocks grow inward; a move may skip one cell; at most two skipped cells
wait to be filled). It holds for every tree on `n ≤ 21` vertices and fails for
exactly one of the 5,623,756 trees on 22 vertices: two vertices, each carrying
six leaves, joined by a path with one extra pendant path
(edges `0-1 1-2 2-3 3-4`, leaves `5..10` on `4`, `0-11 11-12 12-13`, leaves
`14..19` on `13`, `12-20 20-21`). That tree can be built with three single
skips, and with only two runs when a hole may have more than one cell.
Confirmed with a second solver (`src/runsolve128.cpp`) and by the independent
re-verification of section 16, which used a SAT solver for this tree.

| rule | first failure | exhaustive range with no failure |
|---|---|---|
| one run, at most one single skipped cell | 1 tree at `n = 10` (spider `S(3,3,3)`); none at 11, 12; 1 at 13 | `n ≤ 9` |
| one run, two skipped cells, both on the same side of the run | 1 tree at `n = 15` | `n ≤ 14` |
| one run, at most one skipped cell on each side of the run | 1 tree at `n = 18` | `n ≤ 17` |
| one run, at most two single skipped cells | 1 tree at `n = 22` | `n ≤ 21` |
| at most three runs of any sizes (B3) | none found | `n ≤ 26` |

(`./holes n R HS SIDE` enumerates; `./runsolve_gen n 3 part parts 1 SIDE`
searches tree by tree. The two agree at `n = 13` and `n = 15`.)

The number of single skipped cells needed therefore grows with the size of
the tree: none suffices up to 8 vertices, one up to 9, two up to 21. It is not
monotone in between: the spider `S(3,3,3)` on 10 vertices needs two, while
every tree on 11 or 12 vertices needs at most one; and one tree on 22
vertices needs three, while every one of the 14,828,074 trees on 23 vertices
needs at most two (`verify/results/log_n23.txt`). (An earlier version of
this table gave 13 and 18 as first failures for two of the rules; those rules
had only been run from `n = 12` up. `src/skipmin.cpp` now computes the least
number of skips for every tree and all rows were re-run from `n = 5`. A later
independent re-verification (section 16) corrected the "one on each side" row
a second time: read literally, that rule first fails for one tree on 18
vertices; the value 10 came from this repository's program treating the
leftmost single cell as the main run when every unused run is a single cell.) Every
tightening tried has failed, the looser ones at larger sizes. Conjecture B3
(three runs of any size) is the loosest of these rules and has not failed for
`n ≤ 26`, but by the same pattern it may fail at a size not yet reached; the
statement to trust least is any fixed bound on the number of holes. What
survives all of this is Conjecture B itself, with no bound on holes.

In a build with at most two skipped cells each step has at most six candidate cells (either end of the
main run, one cell in from either end, or a skipped cell) and two possible
partners for each, and the state is the main run plus at most two positions.

**Spherically symmetric trees** (every vertex at depth `i` has `d_i`
children) are the natural stress test for these rules. With a 128-bit
solver (`src/runsolve128.cpp`): three runs suffice, and are needed, for
branching `(3,3,3)` on 40 vertices, `(4,4)` on 21, `(5,5)` on 31,
`(2,2,2,2,2)` on 63 and `(3,3,3,2)` on 94; two runs suffice for `(2,2,2)` and
`(2,2,2,2)`. None needed four.

## 12. What the number of skips depends on, and spiders

**Least number of skips, tree by tree** (`src/skipmin.cpp`, exhaustive; a skip
is a single unused cell outside the main run, as in section 11):

| n | trees | need 0 | need 1 | need 2 |
|---|---|---|---|---|
| 9 | 47 | 46 | 1 | 0 |
| 10 | 106 | 104 | 1 | 1 |
| 12 | 551 | 531 | 20 | 0 |
| 14 | 3,159 | 2,926 | 232 | 1 |
| 16 | 19,320 | 17,132 | 2,177 | 11 |
| 18 | 123,867 | 103,980 | 19,837 | 50 |

No tree on `n ≤ 21` needs three; one on 22 does (section 11).

**What predicts it** (all 32,307 trees with `11 ≤ n ≤ 16`,
`src/skipfeat.py`). The best single predictor found is the largest number of
*non-leaf* neighbours of any vertex, i.e. how many real branches meet at one
point:

| branches meeting at one vertex | trees | need at least one skip |
|---|---|---|
| ≤ 2 (caterpillars) | 8,232 | 0% |
| 3 | 19,922 | 8% |
| 4 | 3,674 | 37% |
| 5 | 430 | 76% |
| 6 | 45 | 98% |
| 7 | 4 | 100% |

Leaves do not count: maximum degree by itself predicts nothing (stars and
near-stars need no skips). Number of branch vertices and diameter are weak
predictors. The trees needing *two* skips at `n ≤ 16` are almost all built
from three to five equal branches of depth at least 2 (for instance spiders
with all legs of length 3). So skips are needed to return to a vertex where
several deep branches meet; this is a tendency, not a law, and the exact
number depends on arithmetic coincidences (next table).

**Spiders.** Spiders put all branching at one vertex, so they are the natural
test. Least number of skips for the spider with `k` legs of length `L`
(`src/runsolve128.cpp`, which now treats unbuilt branches of the same shape as
interchangeable):

| `L` \ `k` | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 1 | 1 | 1 | 1 |
| 3 | 2 | 2 | 2 | 2 | 2 |
| 4 | 0 | 2 | 1 | 2 | 2 |
| 5 | 0 | 1 | 1 | 2 | 2 |
| 6 | 1 | 1 | 1 | 1 | 2 |

Over *all* spiders (every multiset of leg lengths, `src/spiderskips.sh`):

| n | spiders | need 0 | need 1 | need 2 | need more |
|---|---|---|---|---|---|
| 16 | 168 | 143 | 24 | 1 | 0 |
| 20 | 480 | 378 | 102 | 0 | 0 |
| 24 | 1,243 | 888 | 343 | 12 | 0 |
| 26 | 1,945 | 1,325 | 591 | 29 | 0 |
| 28 | 2,996 | 1,930 | 990 | 76 | 0 |
| 30 | 4,550 | 2,823 | 1,557 | 170 | 0 |

**Observation (even `n` from 10 to 30).** Every spider can be built with
at most two skips. Unlike general trees, there is no sign yet of the number
growing. Whether all spiders are graceful is an open problem (known for at
most 5 legs and for leg lengths differing by at most one; section 5), so a
proof of this observation would be a new theorem.

**A cleaner form of the spider question.** Put the centre at label 0 and let
every leg zigzag. Then a graceful numbering is exactly this: split the numbers
`1..m` into one strictly decreasing list per leg, of the leg's length, so that
all the alternating sums `w_1`, `w_1 − w_2`, `w_1 − w_2 + w_3`, … over all
lists are different. (They are then automatically the labels `1..m`, the
lists are the edge lengths going outward, and the result is a growth placement
anchored at the centre.) `src/spiderzig.cpp` searches for such a split.

For every spider on `n ≤ 21` vertices a split exists, except:

* three-legged spiders with a leg of length 1 and certain other two legs
  (`(3,3,1)`, `(5,5,1)`, `(6,5,1)`, …); these are caterpillars and have
  staircases;
* `S(3,3,3)`;
* `S(2,2,…,2)` with `k = 5` and `k = 8` legs (and `k = 11`, on 23 vertices,
  outside the fully checked range).

**Lemma 11 (an arithmetic obstruction; proved).** The spider with `k` legs of
length 2 has no zigzag split when `k ≡ 2 (mod 3)`.

*Proof.* Let `I` be the labels next to the centre and `O` the outer labels,
so `I ⊔ O = {1..2k}`. The inner edge lengths are the labels in `I`, so the
outer edge lengths are exactly the numbers in `O`. Each outer label is its
inner neighbour minus an outer edge length, so `ΣO = ΣI − ΣO`, i.e.
`3·ΣO = ΣI + ΣO = k(2k+1)`. If `k ≡ 2 (mod 3)` then `k(2k+1) ≡ 1 (mod 3)`. ∎

*Credit (Classical for legs of length 2).* For spiders with all legs of
length 2 a zigzag deal is the same thing as an *ordered graceful labelling*
with the centre lowest (Nowakowski and Whitehead, Discrete Math. 233 (2001)):
Lemma 11 is their Lemma 1, and the existence of a zigzag deal for
`k ≡ 0, 1 (mod 3)` is their Theorem 6. Not in their paper: the centre-0 deal
for `k ≡ 2 (mod 3)`, the recursive rule of §15, legs longer than 2, and §20.
Comparison and enumeration in `src/attack2/lit/REPORT_2star.md`.

So the zigzag form is not universal, and its failures are arithmetic, in the
same way as the parity effect noted in section 11. Those spiders still have
growth placements with at most two skips; they need a leg that does not
alternate, or the centre away from label 0.

**What a proof for spiders would need.** A rule for dealing the numbers
`m, m−1, …, 1` to the legs. Dealing them in strict rotation fails (two legs
get the same second label). The builds found by search for equal legs
interleave the legs in a regular but not purely rotating order
(`src/spidershow.py` prints them). No explicit rule has been found.

## 13. The spider dealing problem

**Setting.** Put a spider's centre at label 0, labels `0..m`. A growth
placement anchored at the centre is then a *deal*: hand the numbers
`m, m−1, …, 1` to the legs, one at a time, each leg receiving as many numbers
as its length; each number moves that leg's tip up or down by that amount
(the first move of a leg is up, from 0). The deal is valid if no label is
visited twice. A *zigzag deal* is one in which every leg alternates up, down,
up, … (section 12).

**Conjecture S fails (added 6 Dec 2026).** The statement below is false:
the spider with legs of length `44, 2, 1` (48 vertices) has **no** valid
deal (**Fails**; exhaustive, three independent programs:
`FREE=1 ./spiderzig 0 44 2 1`, `src/attack2/explore/spiderOffset/offset.cpp`
and `check_LT21.py`, and the coordinator's `coordinator_check.cpp`, 13,492
search nodes). **`(44, 2, 1)` is the smallest counterexample, and the only one on 48
vertices** (*Observation*, exhaustive): every spider on `n ≤ 47` vertices has
a valid deal, and so does every spider on 48 vertices except `(44,2,1)`
(`coordinator_all.cpp`: 124,730 spiders at `n = 48`; the six cases that hit
its node cap, one at `n = 44` and five at `n = 48`, have deals found by
`spiderzig` or `coordinator_sat.py` and re-checked from the definition by
`coordinator_vfy.py`; all in `src/attack2/explore/spiderOffset/`). The tree itself is a caterpillar and has a
growth placement anchored elsewhere, so Conjecture B and gracefulness are
not affected; what fails is the centre as anchor. Further failures
(**Observation**, `L ≤ 490`): `(L, 2, 1)` for `L = 44, 59, 89, 125, 149,
185, 194, …` (20 values, all `≡ 5` or `14 (mod 15)`), and `(L, 2, 2)` for
`L = 99, 159, 324` — so there are failures with no leg of length 1. Every
failure found has one very long leg and two short ones.
**Spiral Lemma (Proved).** Let `X ⊂ {0..m}` contain 0, sorted
`x_0 = 0 < x_1 < … < x_N`, and let a leg *spiral* over `X`:
`x_0, x_N, x_1, x_{N−1}, …`. Let `Lo` be the lower `⌈(N+1)/2⌉` elements of
`X` and `Hi` the rest. Call the labels not in `X` *holes*. A hole `h` below
`max Lo` with `j` elements of `Lo` below it *faces* the `j`-th largest
element of `Hi`; a hole above `min Hi` with `j` elements of `Hi` above it
faces `x_j` (so a hole above everything faces 0); a hole between `max Lo`
and `min Hi` faces `max Lo`. Then the step lengths of the spiral are
exactly `{1..m}` minus the *shadows* `|f(h) − h|`, each shadow once.
*Proof.* Write the spiral as `a_0, b_1, a_1, b_2, …` with the `a_i`
increasing through `Lo` and the `b_j` decreasing through `Hi`. Its lengths
`b_1 − a_0 > b_1 − a_1 > b_2 − a_1 > …` decrease. Between `b_j − a_{j−1}`
and `b_j − a_j` the values skipped are `b_j − h` for the holes between
`a_{j−1}` and `a_j`; between `b_j − a_j` and `b_{j+1} − a_j` they are
`h − a_j` for the holes between `b_{j+1}` and `b_j`; above the first length
they are `h − 0` for holes above `b_1`; below the last length
`min Hi − max Lo` they are `h − max Lo` for the holes in between. ∎
*Picture:* the long leg spirals inward, and every label it skips casts a
bracket across the spiral to the label facing it; those brackets are
exactly the lengths left for the other legs.

**Theorem 13.1 (one long leg with legs 2 and 1; Proved).** The spider with
legs `(L, 2, 1)` has a valid deal for every `L ≥ 3` with
`L ≢ 5, 14 (mod 15)`. The long leg spirals over the labels the short legs
leave (`m = L + 3`):

| `L` | `m` | leaf label | 2-leg labels |
|---|---|---|---|
| `≡ 1 (mod 3)`, `≥ 4` | `3q+1` | `m−1` | `0 → m → 2q` |
| `≡ 0 (mod 3)`, `≥ 3` | `3q` | `m` | `0 → m−1 → 2q−1` |
| `≡ 1 (mod 5)`, `≥ 6` | `5p+4` | `p+1` | `0 → m → 2p+2` |
| `≡ 3 (mod 5)`, `≥ 3` | `5p+6` | `3p+3` | `0 → m → 4p+4` |
| `≡ 2 (mod 5)`, `≥ 7` | `5p+5` | `m` | `0 → 3p+2 → 4p+3` |

*Proof.* In each row the three holes' shadows are the three short-leg
lengths (first row: holes `m`, `m−1` face 0, hole `2q` faces `q−1` with
shadow `q+1`, and the short legs have lengths `m`, `q+1` and `m−1`); the
other rows are the same computation, written out in
`src/attack2/referee_spiral_VV/REPORT.md`. The Spiral Lemma then gives all
lengths once. Residues: rows 1–2 leave `L ≡ 2 (mod 3)`, of which rows 3–5
take all but `5, 14 (mod 15)`. ∎ Similar families for `(L, 2, 2)`:
`L ≡ 2 (mod 3)`, `L ≡ 2, 3 (mod 5)` (same reports).
*Refereeing:* referees VV and WW found no gap in the lemma, the families
(each checked for every `L ≤ 3000`) or the non-existence claims (VV by two
methods; WW exhaustively for `L ≤ 200` and `L ≤ 170`), each with its own
code. *Explained 7 Dec by Theorem W below (the remark that follows is kept as written on 6 Dec):* why `L = 44` fails. Twenty placements of the short
legs let the long leg complete 43 of its 44 steps; no parity or sum
invariant was found, so the non-existence is "the computer checked it".

**Theorem W (which `L` fail; Proved, computer-assisted).** For `L ≥ 3` the
spider `(L, 2, 1)` has no valid deal exactly when
`L ≡ 5, 14, 35, 44 (mod 45)`, `L ≢ 1 (mod 7)`, `L ≢ 3, 5, 8 (mod 11)` and
`L ≢ 4, 9 (mod 13)`. The failing set has period 45045 and density
`64/1365 ≈ 4.7%`; it begins `44, 59, 89, 125, 149, 185, 194`. Equivalently a
deal exists iff `L ≡ 0, 1 (mod 3)`, or `1, 2, 3 (mod 5)`, or `1 (mod 7)`, or
`2 (mod 9)`, or `3, 5, 8 (mod 11)`, or `4, 9 (mod 13)` — twelve explicit
spiral deals (five are Theorem 13.1).

*The picture.* For `L ≥ 33` the long leg must alternate, so it is the spiral
over the labels the short legs leave free. Each of the three holes casts a
shadow, and the three shadows must be the short legs' lengths
`{a, b, |c − b|}`. Up to a bounded correction the shadow of `h` is
`|m − 2h|`: fold the line at `m/2` and stretch by 2. Solving
`{T(x), T(y), T(z)} = {x, y, |z − y|}` for this tent map, with the integer
corrections put back, gives finitely many affine families
`(a, b, c) = P·m + Q`, each alive on one residue class of `m`; 22 survive,
and the classes they cover are exactly the complement of the failing set.

*What is argued by hand and what is computed.* Full text:
`src/attack2/explore/why44/PROOF.md` (referees
`src/attack2/referee_why44_LL`, `_MM` read it fresh and found no gap;
earlier referees `_EE`, `_FF`). By hand: the window lemma; alternation of
the long leg for `L ≥ 476`; the bounded-defect lemma and the reduction to
finitely many candidates with eventually periodic status; the twelve
existence families for general `p`; the residue arithmetic. By computer,
each by at least two independent programs: every deal for `3 ≤ L ≤ 475`
(so the statement at `L = 44` itself, and alternation for `33 ≤ L ≤ 475`,
are "the computer checked it" — 58 non-alternating deals exist, the last at
`L = 32`); the 324 linear systems, the evaluation of the 19,790 candidates
(status constant beyond `m = 88`) and the one-period comparison.

**More failures with three legs (Fails).** `(727, 3, 1)` has no valid deal
(404,541,331 search nodes; three programs), and it is the smallest failure
of the form `(L, 3, 1)`: every `3 ≤ L ≤ 726` has a deal (exhaustive, referee
FF). Also `(772, 3, 1)`. For `(L, 2, 2)` the failures with `L ≤ 560` are
exactly `99, 159, 324, 549`; `744` and `879` also fail. No failure of
`(L, 3, 2)` is known (exhaustive `L ≤ 420`, helper only).
A *pumping* method that produces such families (insert one label in each
of a balanced set of gaps and re-spiral) is in the helper's report; referee
VV supplied two missing steps, and it is recorded as a method, not a lemma.
**Theorem 13.2 (`K` legs of length 4; Proved).** For every `K ≥ 1` the
spider with `K` legs of length 4 has a valid deal. Each leg is given by its
numbers, largest first, and the labels it visits.

*Even `K = 2a + 4`, `m = 8a + 16`.*

| leg | numbers | labels |
|---|---|---|
| `A_u`, `u = 1..a` | `4a+9+u, 4a+7−u, 3a+5−u, 2u+1` | `4a+9+u, 2u+2, 3a+7+u, 3a+6−u` |
| `B_v`, `v = 1..a+1` | `7a+14+v, 7a+13−v, 6a+11−v, 2v` | `7a+14+v, 2v+1, 6a+12+v, 6a+12−v` |
| `T1` | `4a+9, 4a+7, 3a+5, 2a+3` | `4a+9, 2, 3a+7, 5a+10` |
| `T2` | `7a+14, 7a+13, 6a+11, 3a+6` | `7a+14, 1, 6a+12, 3a+6` |
| `T3` | `m, m/2, m/4, 1` | `m, m/2, m/4, m/4+1` |

*Odd `K = 2a + 5`, `m = 8a + 20`.*

| leg | numbers | labels |
|---|---|---|
| `A_u`, `u = 1..a` | `7a+19+u, 7a+16−u, 6a+13−u, 2u+1` | `7a+19+u, 2u+3, 6a+16+u, 6a+15−u` |
| `B_v`, `v = 1..a+1` | `4a+11+v, 4a+9−v, 3a+7−v, 2v` | `4a+11+v, 2v+2, 3a+9+v, 3a+9−v` |
| `T1` | `7a+17, 7a+16, 6a+14, 6a+13` | `7a+17, 1, 6a+15, 2` |
| `T2` | `7a+18, 3a+7, 2a+5, 2a+3` | `7a+18, 4a+11, 2a+6, 3` |
| `T3` | `7a+19, 4a+10, 2a+4, 1` | `7a+19, 3a+9, 5a+13, 5a+14` |
| `T4` | `8a+20, 6a+15, 4a+11, 4a+9` | `8a+20, 2a+5, 6a+16, 2a+7` |

*Small cases (labels):* `K = 1`: `4,1,3,2`. `K = 2`: `7,1,6,2` and `8,5,3,4`.
`K = 3`: `10,1,9,3`; `11,6,2,4`; `12,5,8,7`.

*Proof.* The `A` and `B` legs go up, down, up, down; each label is the
previous one plus or minus the next number, one line of algebra per move.
Level by level the numbers, and separately the labels, fall into intervals
(with `A` on odd and `B` on even cells where the two families interleave)
that tile `1..m`; numbers decrease along each leg because `u ≤ a`,
`v ≤ a+1`. The complete move-by-move and interval-by-interval bookkeeping
for both cases, including `a = 0`, is written out in
`src/attack2/referee_spiderEq_CC/REPORT.md` §1 (referees `_CC`, `_DD`: no
gap found; formulas rebuilt independently for every `K ≤ 6005`). ∎

These trees are Classical as graceful trees (Bahls–Lake–Wertheim); the
statement here is the deal with the centre at 0, not searched for in the
literature. Found in `src/attack2/explore/spiderEq/` from solver shapes;
legs of length 5: no rule (two interleaved families with at most five patch
legs do not exist at width 100). *Also argued there (helper for odd length; referee CC's sharper count for even length; exhaustive for small cases; one referee only):*
a deal in which every leg zigzags and all odd-level labels lie above all
even-level labels exists only for `K = 1` (odd or even leg length).

**What replaces Conjecture S.** *Conjecture S′:* every spider with at least
four legs has a valid deal. *Observation:* with one long leg `L` and three
short legs `(2,1,1)`, `(2,2,1)`, `(2,2,2)`, `(3,1,1)`, `(3,2,1)`, `(3,2,2)`,
`(3,3,1)`, `(3,3,2)`, `(3,3,3)`, `(4,1,1)`, `(4,2,1)`, `(4,2,2)`, `(4,3,1)`,
`(4,3,2)`, `(4,4,1)`, `(4,4,2)`, `(5,2,2)`, `(5,3,2)`, `(6,2,2)`, or four
short legs `(2,2,2,2)`, `(3,2,2,2)`, `(3,3,2,2)`, a deal exists for
every `6 ≤ L ≤ 400` (`coordinator_check.cpp`); and every spider on
`n ≤ 48` vertices other than `(44,2,1)` has one. Conjecture TB (§15) was unaffected by this; it fails for another reason (§15, 7 Dec).
Report: `src/attack2/explore/spiderOffset/REPORT.md`. The original text is
kept below.

**Conjecture S (centre-anchored spiders; Fails, see above).** Every spider has a valid deal;
that is, a graceful labeling with the centre labelled 0 and edge lengths
decreasing outward along every leg.

Evidence: every spider on `4 ≤ n ≤ 37` vertices has one, with no
exception (`FREE=1 ./spiderzig n`; exhaustive over all leg-length patterns
with at least three legs). The spiders that have no zigzag deal (`S(3,3,3)`,
legs of length 2 with `k ≡ 2 mod 3`, …) all have a valid deal once a leg may
move twice in the same direction. Conjecture S implies that all spiders are
graceful, which is open.

**Reductions and partial steps (proved).**

* *Legs of length 1 can be ignored.* If a spider has a valid deal, so does
  the spider with extra legs of length 1: deal the new longest numbers to the
  new legs first (Lemma 6). So Conjecture S reduces to spiders with all legs
  of length at least 2.
* *One more leg of any length, without the anchor.* If a tree has a growth
  placement with `y` as anchor, then the tree with a pendant path of any
  length `r` attached at `y` has a growth placement. (Gluing statement of
  section 7 with `O` the path on `r` edges in zigzag form: started from its
  label-1 end if `r` is even, or reflected if `r` is odd, its other end carries
  the largest low label.) In particular: if a spider has a valid deal, the
  spider with one more leg of any length is graceful. The new placement is not
  anchored at the centre, so the step cannot be repeated.

**What does not work** (all for centre-anchored deals).

| rule tried | result |
|---|---|
| zigzag deal, numbers handed out in a repeating order of period 3, 6 or 9, three equal legs | no order works for all leg lengths (`src/dealrule.py`) |
| level by level (every leg gets its `j`-th number before any gets its `(j+1)`-th) | fails for 3 of 11 spiders at `n = 8`, 129 of 288 at `n = 18` |
| first number of every leg first, then free | fails for 3 of 11 at `n = 8`, 26 of 480 at `n = 20`; most failures have many legs of length 1 or 2 (5 of the 26 at `n = 20` have no leg of length 1) |
| leg by leg (finish one leg before starting the next) | the second leg cannot start unless the first has at least half the edges |
| growing by clean gap insertion of one leaf at a time (Lemma 8), keeping the centre at 0 | reaches 36 of 231 leg patterns at `n = 17` (`src/derive_spider.cpp`) |

**Status.** No explicit dealing rule has been found, for all spiders or for a
new family. What this section adds is the exact form of the problem
(Conjecture S), its verification range, the reduction to legs of length at
least 2, and a list of natural rules that are now known not to work.

*Added 5 Dec 2026.* That status is as of when this section was written. An
explicit dealing rule now exists for one family: every spider with equal legs
of length 3, for every number of legs (**Proved**, §20, Corollary 20.12).

**Theorem 13.3 (`K` legs of length 5; Proved).** For every `K ≥ 1` the
spider with `K` legs of length 5 has a valid deal (centre 0, lengths
decreasing outward on every leg). `K = 1`: labels `5,1,4,2,3`. `K = 2`:
`10,6,3,5,4` and `9,1,8,2,7`. Every `K ≥ 3` by three families `K = 3a+3`,
`3a+4`, `3a+5` (`a ≥ 0`): three fat groups `A_u, B_u, C_u`, each leg going
up, down, up, down, up with numbers and labels affine in `a` and `u`, plus
three single legs. For `K = 3a+3` (`u = 1..a`; numbers, largest first):

| leg | numbers | labels |
|---|---|---|
| `A_u` | `10a+9+u, 10a+9−u, 9a+8−u, 6a+5+2u, 2u+1` | `10a+9+u, 2u, 9a+8+u, 3a+3−u, 3a+4+u` |
| `B_u` | `11a+10+u, 6a+4+2u, 4a+3−u, 3a+3−u, 2u+2` | `11a+10+u, 5a+6−u, 9a+9−2u, 6a+6−u, 6a+8+u` |
| `C_u` | `14a+13+u, 14a+14−u, 13a+13−u, 6a+4−u, 5a+4−u` | `14a+13+u, 2u−1, 13a+12+u, 7a+8+2u, 12a+12+u` |
| `T1` | `12a+11, 10a+9, 9a+8, 8a+7, 1` | `12a+11, 2a+2, 11a+10, 3a+3, 3a+4` |
| `T2` | `15a+15, 11a+10, 6a+4, 4a+3, 2` | `15a+15, 4a+5, 10a+9, 6a+6, 6a+8` |
| `T3` | `15a+14, 13a+13, 12a+12, 8a+6, 6a+5` | `15a+14, 2a+1, 14a+13, 6a+7, 12a+12` |

The tables for `3a+4` and `3a+5`, and the proof (each label is the previous
one ± the next number; the numbers tile `1..m` and the labels tile `1..m`
as lists of consecutive intervals, pairs of groups interleaving on odd and
even cells; every difference of consecutive numbers on a leg is positive),
are in `src/attack2/explore/spiderEq5/REPORT.md`; referees
`src/attack2/referee_len5_UU`, `_VV`: no gap found; rebuilt from the
written tables and checked from the definition for every `K ≤ 3100`
(`spiderEq5/rule5.py`). That such spiders are graceful is Classical
(equal-leg spiders; Bahls–Lake–Wertheim); the deal with the centre at 0 was
not searched for in the literature. Found by passing to the infinite-width
limit (six three-group shapes) and then searching exactly for the single
legs; the same pipeline reproduces Theorem 13.2.

*Legs of length 6.* No rule. *Fails:* two legs of length 6 have no valid
deal (smallest equal two-leg failure is `(3,3)`; also `(6,6)` … `(10,10)`,
exhaustive, `spiderEq5/small.py`; `(3,3)`, `(6,6)` re-found by
`src/attack2/explore/newshape/anybase.py`). `K = 1, 3, 4` have deals.
*Observation:* in the infinite-width limit there is no shape with one, two
or three equal groups for length 6 (exhaustive search); four-group shapes
exist.

## 14. What a skip does (worked by hand)

**Setting.** Labels `1..n`, brackets placed longest first. At any moment call
the longest run of unused labels the *main gap*; `a` is the used label just
left of it and `d` the used label just right of it. The other unused labels
are *holes* (skipped cells); let `H` be their number. A new label placed in
the main gap and joined to a label on the far side of the gap is an *across*
move.

**Lemma 12 (offset rule; proved).** Suppose the new label is `a + 1 + s`
(counting from the left, having skipped `s ≥ 0` cells) and the move is across.
Then its partner is exactly `d + H + s`: the label `H + s` places in from the
innermost label on the right. Symmetrically, the new label `d − 1 − s` joins
`a − H − s`. In words: **the partner sits as many places in from the tip of
the opposite block as there are holes after the move.**

*Proof.* The bracket placed has length equal to the number of unused labels,
`(d − a − 1) + H`. So the partner of `a + 1 + s` is
`a + 1 + s + (d − a − 1) + H = d + H + s`. The other side is the same count. ∎
(Checked on all 70,382 across moves in all growth placements with `n ≤ 10`,
`src/offset_check.py`.)

**Reading it as two stacks.** Think of the left block and the right block as
stacks whose tops are `a` and `d`. With no holes, a new label on one side
joins the *top* of the other stack. Staying on the same side adds another
child to that top; switching sides descends to the child just added. One can
only walk down a path, hanging leaves along the way: a caterpillar
(Theorem 2). Once the walk has descended past a vertex, that vertex is buried
one place down and can never be joined again by an across move.

With one hole, every across move joins the cell *one place down* instead of
the top. So a vertex becomes available as a parent one push after it is
placed, and the build can return to it after having gone past it once.

**Corollary (threads).** Hold `H` holes fixed and push alternately left,
right, left, …. The `i`-th left label joins the right label pushed `H + 1`
pushes earlier, and the `i`-th right label joins the left label pushed `H`
pushes earlier; following parents, the push index drops by `2H + 1` per round
trip. So the across edges form **`2H + 1` parallel paths**: no holes, one
path; one hole, three paths growing in rotation; two holes, five.

**The smallest example.** The spider with four legs of length 2 (9 vertices)
is the smallest tree that needs a skip (section 11). Its build, with the
centre at label 1:

| bracket | new label | joins | what happened |
|---|---|---|---|
| 8 | 9 | 1 | the only place for the longest bracket |
| 7 | 2 | 9 | left block grows; joins the right tip |
| 6 | 7 | 1 | **skips 8**; so it joins one place down on the left: the centre, not 2 |
| 5 | 6 | 1 | one hole still open: again one place down, the centre |
| 4 | 3 | 7 | left block grows; joins one place down on the right |
| 3 | 4 | 1 | a same-side bracket (see below) |
| 2 | 8 | 6 | the hole is filled by a short same-side bracket |
| 1 | 5 | 4 | |

After `1–9` and `9–2` the centre is buried under label 2. Without a hole every
further across move would join 2 or 9, and the centre could never get its
remaining legs that way. The skip is what brings the centre back into reach.

**Two more facts that complete the picture.**

* *Same-side brackets come late.* A new label `a + 1` can also join a label on
  its own side, namely `a + 1 − t` where `t` is the number of unused labels.
  That label exists only when `t ≤ a`, i.e. once a block is at least as large
  as what remains. So roughly the first half of every build consists of
  across moves only, and obeys the offset rule exactly.
* *A hole is repaid late.* A hole at `h` can only be filled by a bracket of
  length `t` joining `h − t` or `h + t`, both of which must already be used;
  for a hole inside a block this needs `t` small. So holes opened early stay
  open for most of the build: `H` goes up easily and comes down only near the
  end.

**What this says about which trees are hard.** During the across phase the
number of holes is the number of places down that parents are taken from, on
both sides at once, and it cannot be lowered. A tree whose first half can be
laid out so that this depth never has to decrease is easy. Several equal deep
branches meeting at one vertex force the build to keep returning to that
vertex while the branches advance, which is the three-or-five-threads
pattern, and that is exactly the kind of tree found to need skips
(section 12). This is an explanation of the data, not yet a theorem about
which trees need how many holes.

## 15. Composition: fattening, and explicit rules for spider families

These results came from a multi-agent run: four independent attempts, each
followed by an independent referee who re-implemented the rule from its
statement and tried to break it. The statements below are the ones that
survived; the first is re-proved here and was re-checked by the main author's
own program, including for trees that are not spiders.

**Theorem 13 (fattening; Proved).** Let `S` and `T` be trees with growth
placements anchored at roots `r_S` and `r_T`, with `m` and `n` edges. Then the
tree obtained by gluing `S` and `2m + 1` copies of `T` at their roots has a
growth placement anchored at the glued root.

*Construction.* Use labels from 0, roots at 0. Put `k = 2m + 1` and, for
`x ∈ [−m, m]`, `δ(x) = −x − m` if `x ≤ 0`, `δ(x) = m + 1 − x` if `x > 0`.
Keep `S` as it is (labels `0..m`). For every non-root vertex `v` of `T`, with
label `ℓ` and depth `j ≥ 1`, and every `i ∈ [−m, m]`, make a copy with label
`kℓ + δ^{j−1}(i)`, joined to the copy of `v`'s parent with the same `i`
(copies of children of the root are joined to the root).

*Proof.* `δ` reverses `[−m, 0]` and reverses `[1, m]`, so it is a permutation
of `[−m, m]`; and `τ(x) = x − δ(x)` equals `2x + m` for `x ≤ 0` and
`2x − m − 1` for `x > 0`, so it takes each value of `[−m, m]` once.
*Labels.* For a fixed vertex of `T` with label `ℓ`, the copies carry
`kℓ + δ^{j−1}(i)`, `i ∈ [−m, m]`, which is the window `[kℓ − m, kℓ + m]`.
The labels of `T` are `1..n`, so the windows tile `[m + 1, m + kn]`; with
`S` on `[0, m]` every label is used once.
*Lengths.* Take an edge of `T` of length `c` from parent label `p` to child
label `p + sc` (`s = ±1`), and let the parent's copy carry offset `E`. The
copy edge joins `kp + E` to `k(p + sc) + δ(E)`, so its length is
`kc − sτ(E)` (for an edge at the root, `kc + i`). As `i` runs over
`[−m, m]`, so does `E` and hence `−sτ(E)`: the copies of that edge have
exactly the lengths `kc − m .. kc + m`. For `c = 1..n` these windows tile
`[m + 1, m + kn]`; with `S`'s lengths `1..m`, every length is used once.
*Downhill.* Along a path away from the root in `T` the lengths drop by at
least 1 per edge, so in a copy they drop by at least `k − 2m = 1`; all copy
lengths exceed `m`, so `S` stays downhill too. By Theorem 7 this is a growth
placement anchored at the root. ∎

Checked: all 28,056 pairs of anchored growth placements of trees with at most
7 vertices each (`src/fatten_trees.py`); for spiders, all 638,401 pairs of
valid deals with at most 9 edges each, by the referee.

*Picture.* Scale `T` by `2m + 1`. Every label and every length of `T` becomes
a window of `2m + 1` cells; the root's window is `[−m, m]` and `S` sits in its
right half; the copies thread the windows, shuffled by `δ` at each step.

**Consequences (all with no search).**

* *Stacking.* If a tree with `t` edges has an anchor `v`, then hanging
  `2t + 1` pendant paths of any common length `L` on `v` gives a tree with a
  growth placement anchored at `v`. For spiders there is a closed form: with
  `k = 2t + 1`, leg `s = 1..k` receives `t + (L−1)k + s` first and then
  `t + (L−j)k + u(s)` for `j = 2..L`, where `u(s) = 2s` for `s ≤ t` and
  `2s − k` otherwise, moving up, down, up, …
  (`src/rules/equal/rule_equal.py`, proof in `src/rules/equal/REPORT.txt`;
  refereed as complete).
* *Equal-leg spiders in towers.* `K` legs of length `L` have a valid deal
  whenever `K = 1 + (2L+1) + … + (2L+1)^j`: 6 legs of length 2, 8 of length
  3, 10 of length 4, then 31 legs of length 2, 57 of length 3, ….
* *`2j + 1` legs of length `L` plus `j` legs of length 1*, for every `L` and
  `j`.
* *Odd bunches of any anchored tree.* For any tree `T` with anchor `v` and any
  `j ≥ 0`: `2j + 1` copies of `T` glued at `v`, plus `j` leaves at `v`, has a
  growth placement. The result is anchored at `v`, so the step can be
  repeated and mixed with Lemma 6.

**Theorem 13A (split fattening; Proved).** In Theorem 13 the `2m + 1`
copies need not be copies of one tree. Let `S` be a spider with a valid deal
on `m` edges, `k = 2m + 1`, `W = [−m, m]`. Suppose `W = I_1 ⊔ … ⊔ I_r` where
each block is *symmetric* (`I_t = −I_t`) and *self-similar*: some permutation
`ψ_t` of `I_t` has jumps `ψ_t(x) − x` running over `I_t`, each once. Let
`T_1, …, T_r` be spiders with valid deals, all on the same number `n` of
edges. Then the spider with the legs of `S` and `|I_t|` copies of every leg
of `T_t` has a valid deal.

*Construction.* `S` keeps its deal on `0..m`. For each block `t` and each
`i ∈ I_t`, a leg of `T_t` with labels `ℓ_1, ℓ_2, …` is copied to the labels
`kℓ_j + ψ_t^{j−1}(i)`.

*Proof.* *Labels:* the copies of a vertex of `T_t` with label `ℓ` carry
`kℓ + I_t`; every `T_t` has exactly one vertex with label `ℓ`, so over all
blocks the copies of `ℓ` fill the window `kℓ + W`, and the windows tile
`[m + 1, m + kn]`. *Numbers:* an edge of `T_t` with number `c` and direction
`s`, whose parent copy has offset `E`, is copied to a step
`ksc + (ψ_t(E) − E)`; since `|ψ_t(E) − E| ≤ 2m < k ≤ kc` the direction is
kept and the number is `kc + s(ψ_t(E) − E)`. As `E` runs over `I_t` these are
`kc + s·I_t = kc + I_t` (symmetry). A first edge goes from 0 to `kc + i`,
which is up because `kc + i ≥ k − m > 0`, again giving `kc + I_t`. Each
`T_t` uses the number `c` once, so over all blocks the copies of the `c`-edge
carry `kc + W`; with `S` on `1..m` every number is used once. *Decreasing:*
consecutive numbers on a copy are `kc + u`, `kc′ + u′` with `c ≥ c′ + 1`,
`u, u′ ∈ W`, so they differ by at least `k − 2m = 1`. ∎

Theorem 13 is the case of one block with `ψ = δ`. *Blocks:* `{0}`;
`d·[−h, h]` (with `d·δ_h`); `{±a, ±b, ±(a+b)}` (the 6-cycle
`a → a+b → b → −a → −(a+b) → −b → a`); any disjoint union of blocks. No block
has size 2 or 4. The punctured window `[−m, m] ∖ {0}` is a block for every
`m ≥ 3` (**Proved**, Theorem PW: explicit translation pieces in each class
of `m` mod 4, `src/attack2/explore/hairs45/REPORT.md`; referees AW and AY
found no gap, AW with a second proof by generating functions that needs no
small cases; literature for this statement not searched, not claimed new),
so for every `m ≥ 3`: *if `S` has a deal on `m` edges and `T_0`, `T_1`
have deals on the same number of edges, then `S + T_0 + 2m·T_1` has a
deal.* With Skolem triples (Classical) the copies split in steps of 6, e.g.
`{2^{6+6α}, 3^{4(25−α)}}` has a deal for `α = 0, 1, 6, 7, …, 24, 25`
(using the length-2 rule below for `{2^6}`).
*Refereeing:* helper's proof; coordinator's own build from the statement
(6,000 glued deals); referees RR and SS found no gap, each with its own code
(`src/attack2/explore/spiderMix/REPORT.md`, `referee_splitfat_RR`, `referee_splitfat_SS`). Close to Bell–Cummins
2019, Thm 3.1, which allows different graphs in one collection but needs
equal edge counts and matching bipartition data; the split into symmetric
self-similar blocks was not found (`src/attack2/explore/lit4/REPORT.md`).

**Gluing alone cannot reach every spider (Proved; same referees).** A gluing
of the kind in Theorems 13 and 13A produces `M = m + (2m+1)n` edges, so
`2M + 1 = (2m+1)(2n+1)`; for a spider with no leg of length 1 and `m ≥ 1`
both factors are at least 5. So a spider with all legs of length at least 2
and `2M + 1` prime is never the result of such a gluing; the smallest is
`(2,2,2)` (`2M + 1 = 13`). (Scope, from referee RR: the *top-block* form of
13A, below, allows a factor 3; a prime `2M + 1` is still excluded.)

**Conjecture TB (top blocks).** A *top block at offset `m`* is a deal of some
legs that uses exactly the labels and numbers `m+1 … m+N`; it sits on top of
any deal on `m` edges. Conjecture: for `m ≥ 1`, every multiset of at least
`2m + 2` legs, each of length at least 2, is a top block at offset `m`.
*Observation:* true for `m = 1, 2` with `N ≤ 26`, `m = 3, 4` with `N ≤ 28`,
`m = 5` with `N ≤ 30`, `m = 6` with `N ≤ 32` (`spiderMix/tb.cpp`); with
exactly `2m + 1` legs it can fail (smallest: `(10,2,2)` at `m = 1`).
*Proved implication:* Conjecture TB implies that every spider with all legs
of length at least 2 and at least `2L + 3` legs (`L` the shortest leg) has a
valid deal: deal the shortest leg alone as a zigzag path, then put the rest
on top. (No case of this implication with `L ≥ 3` lies inside the checked
range.)

**Conjecture TB fails (added 7 Dec 2026).** At `m = 1` the legs `(2,2,2,30)`
(`2m+2 = 4` legs, `N = 36`) have **no** top block (**Fails**; exhaustive,
three programs: `src/attack2/explore/topL/tbl.cpp`, CP-SAT
`src/attack2/explore/topL/sat.py`, and the coordinator's
`src/attack2/explore/newshape/own_tb.cpp`, 2,187 nodes). *Observation*
(`src/attack2/explore/shortleg/REPORT.md` §0, §4): it is the only failure at
`m = 1` among multisets of at least 4 legs with `N ≤ 36`; at `m = 2`,
`(2^5, 26)` fails; `(2,2,2,b)` fails for every `54 ≤ b ≤ 100`, `(2^5, b)` at
`m = 2` for every `26 ≤ b ≤ 60`, and more legs do not cure it (`m = 1`,
`(2^4, b)` fails at `b = 129, 144, 145`). The obstruction is one very long leg
among short ones; that this happens for every `m` and every set of short
legs is the Long-Leg Theorem below, so a corrected TB must bound the longest
leg. The
implication above stays true but its hypothesis is false. This is about
stacking only: the spiders `(30,2,2,2,1)` and `(26,2,2,2,2,2,2)` do have valid
deals (`own_tb 0 1 2 2 2 30`, `own_tb 0 2 2 2 2 2 2 26`).

**Long-Leg Theorem (one long leg among short ones never stacks; Proved).**
Fix `m ≥ 1`. If a top block at offset `m` consists of one leg of length `b`
and further legs (any number, any lengths `≥ 1`) of total length `S ≥ m`,
then `b < B(m,S)`, where `e* = min(S mod m, max(0, S−2m))`,
`t = ⌊(S−m−e*)/m⌋ + 1`, `X* = 2^{t−1}(S+m+1+e*) − S`,
`N* = 3X* + ⌈(7(S−m)+4)/2⌉` and `B(m,S) = max(N*, 2S−m+2) − S`
(about `1.5·2^{S/m}(S+2m)`). Hence **Conjecture TB fails for every `m ≥ 1`
and every number of legs `k ≥ 2m+2`**: `(2^{k−1}, b)` has no top block for
every `b ≥ B(m, 2k−2)` (`B = 764, 614, 465, 579` for `k = 2m+2`,
`m = 1 … 4`). Argument: `src/attack2/explore/longleg/REPORT.md` §2 with the
corrections at its end; referees `referee_longleg_AO`, `referee_longleg_AP`,
7 Dec 2026: no gap found; not searched in the literature.

* *The picture.* Give an edge the *depth* `N+1 −` its length; a block uses
  each depth once and depths increase outward along a leg. The long leg must
  zigzag between the top and the bottom of the rail, closing in like a
  spiral, for about two thirds of its length. Every label it skips belongs
  to a short leg (a *hole*) and makes it skip exactly one depth, at about
  twice the hole's distance from the end. A short-leg edge can only fill a
  depth near its own ends, and the `m+1` first labels forced at the very top
  fill none, so the skipped depths out to distance `X` need `m` more holes
  than there are within `X`: at least `m` fresh holes in every stretch
  `(X, 2X+S]` (*doubling lemma*, sharp). There are only `S` holes.
* Only the long leg's decreasing lengths are used; the short legs' order
  condition, parities and number are not.
* **Window lemma (Proved; same referees).** Deal the depths in order from
  the top without fixing `N` (open a leg at the next top column, or extend a
  tip to the opposite side). If no play gets past depth `d_max`, there is no
  top block for any `N ≥ 2·d_max + m + 1`. With an exhaustive search below
  that this gives exact answers (computer-assisted; `longleg/window.cpp`,
  re-implemented by both referees): the long legs `b` with **no** block are
  exactly
  `m = 1`, `(2,2,b)`: `b ≥ 10`;
  `m = 1`, `(2,2,2,b)`: 30, 38–39, 42–43, 48–51 and every `b ≥ 54`;
  `m = 1`, `(2^4,b)`: 129, 144–145, …, 236–243 and every `b ≥ 246`;
  `m = 2`, `(2^4,b)`, `(2^5,b)`, `(2^6,b)`: `b ≥ 10`, `26`, `66`;
  `m = 3`, `(2^6,b)`, `(2^7,b)`, `(2^8,b)`: `b ≥ 12`, `24`, `44`;
  `m = 4`, `(2^8,b)`, `(2^9,b)`: `b ≥ 12`, `22`; `m = 5`, `(2^10,b)`:
  `b ≥ 14` (full lists and four families with legs of length 3 and 4 in the
  report; `m = 5`, `(2^11,b)`, `b ≥ 24`, was rechecked by one referee only
  for `b ≥ 22`). Legs of length 2 are not needed: at `m = 1`, `(3,3,3,b)`
  first fails at `b = 119`.
* *Observation:* the true thresholds are far below `B` but grow at the rate
  the doubling lemma predicts, a factor of about `4^{1/m}` per extra leg of
  length 2 (`m = 1`: 10, 54, 246; `m = 2`: 10, 26, 66; `m = 3`: 12, 24, 44).

**Theorem 15.3 (one long leg plus an odd number of legs of length 2; Proved).**
Let `k ≥ 3` be odd and `L ≥ 1` with `L + k ≡ 1 (mod 3)`. Then the spider with
one leg of length `L` and `k` legs of length 2 has a valid deal, hence is
graceful. For `L ≥ (k−1)/2` the deal is explicit: write `L + k = 3q + 1`,
`m = L + 2k`; the short legs are

      0 → m − (2r mod k) → 2q + (k+1)/2 − r,      r = 0, …, k−1,

and the long leg zigzags high, low, high, … over the remaining labels. For
`L ≤ (k−1)/2` it is Theorem 15.1 (`k ≥ 2L+1`). Also (Proved): the spider
`(L, 2, 2, 2)` has an explicit valid deal for **every** `L ≥ 1`: with
`m = L + 6 = 3p + ρ` the short legs are `m−2, m−1, m` followed by
`2p−2, 2p, 2p−3` (`ρ = 0`), `2p−2, 2p, 2p−1` (`ρ = 1`), `2p+1, 2p−2, 2p`
(`ρ = 2`). Arguments: `src/attack2/explore/referee_gridpieces_AR/REPORT.md`
(directly from the definition) and `referee_gridpieces_AQ/REPORT.md` (through
the Spiral Lemma); source `src/attack2/explore/gridpieces/REPORT.md`;
7 Dec 2026. **Not new as a gracefulness result (literature check, 7 Dec
2026):** S. Shan and Y. Zhong, *Graceful Labeling of Two Families of
Spiders*, arXiv:2605.14295 (May 2026), Theorem 4: every spider with one leg
of arbitrary length and all other legs of length at most two has a graceful
labelling with the centre labelled 0 (Classical from here on; every `L` and
`k`, by one formula in the parity of `L`). Their labelling is not a valid
deal: along the long leg the edge labels are not decreasing (read from the
arXiv HTML, not yet from the PDF). What is ours is the deal (decreasing
lengths, so further blocks can be stacked on it) and the mechanism below.

* *Why it works (the proof in the picture).* The short legs start at the top
  `k` labels and end on `k` consecutive labels just above `2q`, two thirds of
  the way up. The long leg zigzags between the bottom and the top; when the
  top runs out it finishes inside one block. Its lengths are therefore two
  runs, `[1, q]` and `[q+k+1, L+k]`; the short legs' first lengths are the top
  `k` labels and their second lengths are exactly the missing run
  `[q+1, q+k]` (`r ↦ 2r mod k` spreads them out).
* *Where it came from:* the author's suggestion (7 Dec 2026) to construct on
  the grid and, when a batch cannot stack, to carry what is missing forward
  and settle it with later legs. For a long leg the missing part has a
  formula: each label `c` it skips (a *hole*) removes one length (its
  *shadow*, `2c − (L+k) +` the number of holes above `c`, Spiral Lemma §13),
  and a short leg from the top to `c` supplies one length.
* **Tops Lemma (Proved; statement and proof in
  `referee_gridpieces_AQ/REPORT.md` §B, referees `referee_tops_AS`,
  `referee_tops_AT`, 7 Dec 2026: no gap; the range conditions are sufficient,
  not necessary).** With holes `2q + g`, `g ∈ G`, `L + k = 3q + ρ`, and tops
  `m − t(g)`, the deal is valid iff the *core puzzle*
  `{g + t(g)} = {2ρ + k − 2g − r(g)}` holds (`r(g)` = holes above), given two
  range conditions implied by `q ≥ k`. The puzzle does not involve `L`.
  Summing it: `3 | k(2ρ+1)`, so holes all near two thirds need
  `L + k ≡ 1 (mod 3)` unless `3 | k`.
* *The mechanism (interpretation).* Scale the rail to `[0,1]`. A hole at `y`
  needs a short leg ending at `2y` or `2 − 2y`: the tent map. So in the limit
  the short legs end on its periodic orbits: `2/3`; `{2/5, 4/5}`;
  `{2/7, 4/7, 6/7}`, …, which is where the moduli 3, 5, 7, 9 of Theorem W come
  from. The bottom of the rail is a repelling fixed point, which is the
  doubling chain of the Long-Leg Theorem.
* *Observation* (`gridpieces/REPORT.md` §0.5, §3): `(L, 2^k)` has a valid
  deal for every `L ≥ 1` and every `3 ≤ k ≤ 8`: computer-found families
  mixing holes near `2/3` with holes near `2/5` and `4/5`, one per class of
  `m` mod 15 (mod 5 for `k = 4`), each checked from the definition to
  `L = 3000` or more, small `L` by search. *Conjecture:* every `k ≥ 3`.
  For `k = 2` the spiders `(99,2,2)`, `(159,2,2)`, `(324,2,2)` have no valid
  deal (they are graceful, having three legs).

**Corollary 15.4 (two leg lengths, any number of legs; Proved).** For every
`K ≥ 1` the following spiders have a valid deal, hence are graceful:

* `K` legs of length 4 and `k` legs of length 2, for every `k ≥ 8K + 1`;
* `K` legs of length 5 and `k` legs of length 2, for every `k ≥ 10K + 1`;
* `K` legs of length 5 and `k` legs of length 3, for every odd `k ≥ 10K + 1`.

Proof: the base (`K` equal legs) has a valid deal by Theorem 13.2 (length 4)
or 13.3 (length 5), on `m = 4K` or `5K` edges; a top block of `k ≥ 2m+1`
legs of length 2 (Theorem 15.1), or of an odd number `k ≥ 2m+1` of legs of
length 3 (Theorem 15.2), sits on top of it by the definition of a top block.
Every ingredient has two referees. *Observation:* one instance rebuilt and
checked from the definition (legs 5, 5 and 21 legs of length 2, 53
vertices). **Literature status (7 Dec 2026):** as graceful trees, the least case
(`k = 8K+1`, resp. `10K+1`) is Classical for exactly 2m+1 equal arms and
no leaves (Bell–Cummins 2019, Thm 3.1); the valid deals and the larger
`k` were not found. Checked against
Gallian's survey (28th edition, 2025, §2.1), Bahls–Lake–Wertheim 2010 (leg
lengths must differ by at most one, or all but one leg), Shan–Zhong 2026 (at
most three legs longer than 2), Panpa et al. (at most five legs);
Saengsura–Poomsa-ard 2025 (read from the PDF: leg lengths at least doubling
or exceeding the running sum, and Theorem 7, one arbitrary leg plus equal
legs, which covers `K = 1`); Huamaní–Tajudeen (Bull. ICA, in press 2026:
`3ℓ` legs of length `4m+1` with `4ℓ−1` of length `2m+1`; at `m = 1` that is
legs 5 and 3 in ratio about 3 : 4, outside our `k ≥ 10K+1`);
Kanetkar–Sane 2007 (3 to 6 legs in arithmetic progression, as quoted by
others); Dumitru–Nacu, arXiv:2607.12597 (fixed legs plus sufficiently many
legs of length 1, hub label 1). Huamaní–Atoche 2024 (read from the PDF, supplied by the author of
this notebook: `ℓ` legs of length `2m+1` with `2ℓ` or `2ℓ−1` legs of length
`m+1`, and one leg `2m+1`, `ℓ` legs `2m+2`, `2ℓ+1` legs `m+1`, all for
`ℓ, m > 1`; about two short legs per long one, outside our `k ≥ 8K+1`).
Not found online: Jampachon et al. So for `K ≥ 4` with legs of
length 2, and `K ≥ 2` with legs of length 3, these are candidate new
graceful trees: nothing read covers them, one source is unread. Related
idea in print: Dumitru–Nacu's "self-matched legs" packing theorem (legs
with disjoint label sets attached at the hub, unused labels as leaves) is
the nearest thing found to a top block; theirs fills with leaves, ours
stacks whole blocks. (With base legs of length 3 the
lengths 2, 3 or 3, 3 differ by at most one and the result is Classical.)

**Corollary 15.5 (hairs on any graceful tree; Proved).** Let `T` be any
tree with `m ≥ 1` edges and a graceful labelling, and let `v` be the vertex
labelled 0. Attach at `v` either `k` new legs of length 2, any `k ≥ 2m+1`,
or an odd number `k ≥ 2m+1` of new legs of length 3 (also `k = 2m+2`, `2m+4`,
`2m+6`, `2m+8` and every even `k ≥ 16m+8`). The new tree is graceful, again
with `v` labelled 0. Proof: a top block at offset `m` uses exactly the labels
and lengths `m+1 … m+N` and hangs from 0; the definition never looks at what
occupies `0 … m`, so it sits on any graceful labelling with 0 at `v`, not
only on a deal of a spider; Theorems 15.1 and 15.2 supply the blocks. ∎
Since the result again has 0 at `v`, the step repeats: **towers** of blocks
(lengths 2 and 3 in any order, each block large enough for the tree under
it) are graceful. Replacing the labelling by `m − f` shows the same at the
vertex labelled `m`. In the picture: the old tree keeps its brackets at the
left end of the rail and every new bracket is longer than all of them.
*Observation:* 180 trees rebuilt and checked from the definition: 60 random
gracefully labelled trees on 2 to 6 edges (19 of them not spiders centred
at the vertex labelled 0), each with `2m+1` and `2m+2` legs of length 2 and
`2m+1` legs of length 3 (`src/attack2/explore/newshape/own_hairs.py`).
**Literature status (7 Dec 2026):** the case `k = 2m+1` is Classical for
exactly 2m+1 equal arms and no leaves (Bell–Cummins 2019, Thm 3.1); the
other `k` were not found after the searches listed in
`src/attack2/explore/lit4/REPORT.md` and `literature2/REPORT.md`. Nearest in
print: attaching leaves at the vertex labelled 0 (Classical); Huang–Kotzig–
Rosa 1982, gluing a tree with an α-labelling at the vertex labelled 0 (the
spider `2^k` has no α-labelling for `k = 3, 4, 5`, own brute force
`own_alpha2k.py`, so that lemma does not give
this); Barrientos–Minion, pendant copies of `P_3` for the weaker
ρ-labellings; Dumitru–Nacu 2026, many leaves around fixed legs. Not claimed
new.

**Literature for the blocks at the vertex labelled 0** (search of 7 Dec,
`src/attack2/explore/literature2/REPORT.md`, which lists what was read and
what could not be opened). *The framework is not new:* Superdock 2014
(arXiv:1403.1564, Def. 5.3, Lemma 5.4, Thm 5.1) has labellings whose
vertex labels equal the edge labels plus `{0}` and uses them to attach
leaves and doubling legs at the vertex labelled 0; a top block at offset
`m` is that object on `{0} ∪ [m+1, m+N]`. *The case `m = 0`* (a spider
with centre 0) of Corollary 15.5, Theorems M and LB for an odd number of
legs is Bahls–Lake–Wertheim 2010 (Involve 3, Thm 1); of Theorem F it is
Shan–Zhong 2026 (Graphs Combin. 42, Thm 4). *The one-gap move* with every
edge crossing the cut is Huang–Kotzig–Rosa 1982. *The punctured window* is
an additive permutation of `[−m, m]` (Abrham–Kotzig 1981) fixing 0; that
case was not found. *Not found:* the statements for a general graceful
tree `T` with the thresholds in `m` (15.5, M, A1, LB, F), the parity cut
and clean cut (P, C). *Read on 7 Dec from copies supplied by the author:* Jin et al., "The
joint sum of graceful trees", Comput. Math. Appl. 26 (1993) 83–87: Thm
2.1 joins `T`, `R`, `R` in a chain by new edges between the vertices
labelled 0 (with `R` a single vertex this hangs one path of length 2 at
the vertex labelled 0 of any graceful `T`, moving the 0 to the end of the
path; no bundle of legs, no overlap); its "glue trees" (Thm 3.1) are trees
with an α-labelling, joined by an edge. Liu et al., "The radical product
of graceful trees" (same issue): copies glued at a leaf labelled 0. Van
Bussel 2004 (Discrete Math. 277): which vertices can carry 0; the trees in
which some vertex cannot number 1, 1, 3, 3, 4, 5, 9, 9, 14 for
`n = 6 … 14` and all lie in an explicit class built from diameter-4 trees
(his Conjecture 6), so the bundle theorems apply at almost every vertex
of almost every small tree. Abrham–Kotzig 1981 (Discrete Math. 37): an
extended Skolem sequence gives an additive permutation with its 0 where
the sequence has its 0; so a sequence with the 0 in the middle gives the
punctured window. Such sequences exist for `m ≡ 0, 3 (mod 4)` and for no
other `m ≤ 12` (own search `lit_rosa.py`; the classical existence theorem
for these "Rosa sequences" is quoted from memory, not read). So Theorem PW
is classical for `m ≡ 0, 3 (mod 4)` and was not found for `m ≡ 1, 2`.
Guyer 2016 (thesis, Duquesne): leaves attached at the vertex labelled 0
and then moved elsewhere by transfers; no legs of length 2.

**Theorem F (leaves as filler; Proved).** Let `m ≥ 1`, `a ≥ 0`, `b ≥ 1`.
There is a top block at offset `m` made of `a` leaves and `b` legs of
length 2 if and only if `2a + b ≥ 2m+1` (`b` odd) or `2a + b ≥ 2m+2` (`b`
even). So a graceful tree with `m` edges stays graceful after hanging `a`
leaves and `b` legs of length 2 at the vertex labelled 0 whenever the
inequality holds: one leaf is worth two legs, and a single leg of length 2
can be added at the cost of `m` leaves.
*Picture.* A leaf at label `x` has length `x`, so leaves only fill cells.
The legs `0 – f – s` need their differences `f − s` to be exactly their
second labels. Take seconds `s_i = m+1+i` (`i = 0 … b−1`) and firsts
`f_i = 2m+2 + i + p(i)` with `p(i) = (j+i) mod (2j+1)` for `b = 2j+1`, and
`p(i) = 2j−2i` (`i ≤ j`), `4j+3−2i` (`i > j`) for `b = 2j+2`; the
differences `m+1+p(i)` are the seconds again, and the `m − j` cells not
used are leaves. Example, `m = 3`: legs `0–9–4`, `0–11–5`, `0–10–6`, leaves
`7, 8` (differences `5, 6, 4`). *Only if:* the differences of `b` disjoint pairs sum to at most
(top `b` labels) − (bottom `b`), and they must sum to the seconds.
*Refereeing:* own proof in `src/attack2/explore/leaffill/REPORT.md`;
referees BA (`referee_leaffill_BA`, brute force `m ≤ 6`, 44,508 blocks
`m ≤ 120`) and BB (`referee_leaffill_BB`) found no gap. Literature (`src/attack2/explore/lit4/REPORT.md`): the case `b = 2m+1`,
`a = 0` is Classical (Bell–Cummins 2019, Thm 3.1) and `m = 0` is
Shan–Zhong 2026; the exact threshold was not found.
*Observation* (`leaffill/gapfill.cpp`, every labelling of every tree on
8 to 12 vertices, every vertex): with the one-gap move below, one leg of
length 2 and two leaves, or two legs and one leaf, can be added at every
vertex from some labelling; one leg alone fails for 0, 1, 1, 1, 3 rooted
trees at 8 … 12 vertices.

**Theorem M (mixed bundles of legs of length 2 and 3; Proved).** For every
offset `m ≥ 0` and every split `a + b = 2m+1` with `a, b ≥ 0`, there is an
explicit top block at offset `m` made of `a` legs of length 2 and `b` legs
of length 3. **Theorem A1 (Proved).** For every `m ≥ 0` and every even
`b ≥ 2m`, one leg of length 2 together with `b` legs of length 3 is a top
block at offset `m`. So, as in Corollary 15.5: a graceful tree with `m`
edges stays graceful after hanging, at the vertex labelled 0, any mix of
`2m+1` legs of lengths 2 and 3, or one leg of length 2 with any even number
`b ≥ 2m` of legs of length 3. (A1 covers the even counts that legs of length
3 alone leave open, at the cost of one leg of length 2; it says nothing
about legs of length 3 alone.)
*Picture.* Theorem M: the second label of each leg sits in the window
`2m+1 + [−m, m]`; the 3-legs take a comb of displacements and the 2-legs
the rest, and a `CP(m, s)` solution (above) is exactly a permutation with
the leftover displacements. A1: take the family-O block of Theorem 15.2
and cut the top vertex off one leg (the *top cut*: a leg `(H, x, y)` with
`H − x = y` and `H` the top label becomes the 2-leg `(y, x)`).
Further explicit mixes with more than `2m+1` legs (Theorem B and the ladder
line, by extending 2-legs at the bottom) are in the report.
*Refereeing:* helper's proofs in `src/attack2/explore/mixed23/REPORT.md`
(with corrections appended); own build `newshape/own_mixed.py`; referees AU
(`referee_mixed23_AU`, `m ≤ 150`) and AX (`referee_mixed23_AX`, `m ≤ 40`)
found no gap, each with its own code. Literature not searched; not claimed
new. *Observation:* for lengths 2 and 3 and `m ≤ 5`, the coin bound is the
only obstruction found to a mixed block.

**The one-gap move: legs of length 2 at any vertex, keeping the labelling.**
Let `g` be a graceful labelling of a tree `T` with `m` edges, `u` a vertex,
`k ≥ 1`, `w = 2k`. *The move:* pick a cut `p`, shift every label `≥ p` up
by `w` (a gap of `w` empty cells opens at `p … p+w−1`; brackets that
*cross* `p`, one end below and one at or above, grow by `w`), then hang `k`
legs `u – a – b` using exactly the gap cells, so that the result is a
graceful labelling of `T` plus `k` legs of length 2 at `u`. Write `d` for
the distance from `u` to the gap: `d = p − g(u)` if `g(u) < p`, else
`g(u) − p + 1`.
**Theorem P (parity cut; Proved).** Suppose every odd length crosses `p`
and the even lengths that cross are exactly those `≥ 2e` (with
`2e ∈ {m+1, m+2}` if none crosses). If `d ∈ {2e−1, 2e}` the move works for
every `k ≥ 1`: pair the gap cells in nested pairs (first with last, second
with second-last, …) and join to `u` the cell of each pair at even
distance. Conversely, if the move works with `k = 1` or `k = 2` at `p`,
then `p` is such a cut and `d ∈ {2e−1, 2e}`.
**Theorem C (clean cut; Proved).** Suppose the lengths that cross `p` are
exactly those `> t`. If `d = t+1`, the move works for every `k ≥ 2t+1`
(the gap, seen from `u`, is a top block at offset `t`: Theorem 15.1; for
`t = 0`, Theorem P). At such a cut no `u` works with `k ≤ 2t`.
**Fails:** no `k` works for every labelling and vertex. Smallest example:
`m = 4`, brackets `0–1, 0–3, 0–4, 2–4`, `u` the vertex labelled 2: the
one-gap move from this labelling fails at every cut for every `k`. (Other
labellings of the same tree are not excluded.)
*Observation* (`src/attack2/explore/cutrule/`, all trees on `n ≤ 12`
vertices, every vertex): some graceful labelling has a parity cut at the
right distance, except for 6 rooted trees, which have a clean cut with
`t = 1`. *Observation* (`fewhairs/gap.cpp`, all trees on 5 to 12 vertices,
every vertex): the move works from some labelling for each `k = 3, 4, 5, 6`.
*Refereeing:* helper's proofs in `src/attack2/explore/cutrule/REPORT.md`
(corrections appended; one sentence of its §4 reduction was false and is
replaced there); own check `newshape/own_parity.py` (7,164 cases);
referees AV (`referee_cutrule_AV`, brute force over all labellings,
`m ≤ 8`, `k ≤ 6`) and AZ (`referee_cutrule_AZ`, `m ≤ 7`, `k ≤ 5`) found no
gap. Literature not searched; not claimed new.

**Theorem LB (legs of length 4 and 5; Proved).** For `L = 4` and `L = 5`
and every offset `m ≥ 0` there is a top block of `k = 2m+2` legs and of
`k = 2m+3` legs of length `L`. So, as in Corollary 15.5: any graceful tree
with `m` edges, plus `2m+2` or `2m+3` legs of length 4 (or of length 5) at
the vertex labelled 0, is graceful.
*Picture.* Cut the labels `m+1 … m+Lk` into `L` bands of `k`. `2m` legs
zigzag between the bands in fixed columns `(r, σ(r))`, with lengths dropping
by exactly `k` per step; `σ` is the punctured-window permutation of Theorem
PW. The remaining `k − 2m` legs (two or three) are a small explicit gadget
that fills the leftover columns. For `m ≥ 3` the blocks are explicit; for
`m ≤ 2` they are stored certificates (`scan_L4.out`, `scan_L5.out`).
*Refereeing:* helper's proof in `src/attack2/explore/hairs45/REPORT.md`;
referees AW (`referee_hairs45_AW`, blocks rebuilt for `3 ≤ m ≤ 400`, gadgets
checked symbolically in `m`) and AY (`referee_hairs45_AY`, `3 ≤ m ≤ 300`)
found no gap, each with its own code. Literature not searched; not claimed
new. *Observation:* for `L = 4` (`m ≤ 5`) and `L = 5` (`m ≤ 4`) search found
a block for every `k` tried from `2m+1` to about `2m+12`.

**Theorem BP (band product; Proved).** Call a set of legs at 0 a *skeleton*
if lengths strictly decrease outward along every leg and the set of labels
equals the set of lengths, `S`. Let `b = 2h+1`, suppose any two elements of
`S` differ by at least `b`, and `min S ≥ h+1`. Let `τ(u) = h − ((u+2h) mod b)`
on `[−h, h]` (a bijection, and `u − τ(u)` takes every value of `[−h, h]`
once). Replace each leg `(P_1, …, P_ℓ)` by the `b` legs
`(P_1+u, P_2+τ(u), …, P_ℓ+τ^{ℓ−1}(u))`, `u ∈ [−h, h]`. The result is a
skeleton with label set `S + [−h, h]`, and for every `m` with
`m+1 ≤ min S − h`, together with leaves on the free labels of
`[m+1, max S + h]` it is a top block at offset `m`.
*Picture.* Every label of the skeleton widens into a band of `b` labels and
every leg into `b` parallel legs; `τ` shuffles the copies so that each
bracket length `Q` also widens into the band `Q + [−h, h]`. Bands do not
collide because the skeleton's labels are at least `b` apart, and leaves
fill what is left.
**Corollary BP3 (leaves and legs of length 3; Proved).** For `m ≥ 0`,
`a ≥ 0` and odd `b`, there is a top block at offset `m` of `a` leaves and
`b` legs of length 3 **if and only if `a + b ≥ 2m+1`**: one leaf is worth
one leg. (Only if: the coin bound. If, `b ≤ 2m+1`: the skeleton
`(3c, c, 2c)`, `c = m+1+h`. If, `b ≥ 2m+1`: Theorem 15.2 plus leaves on top.)
Example, `m = 3`, `b = 3`: legs `0–14–5–9`, `0–15–4–10`, `0–16–6–11`,
leaves 7, 8, 12, 13; labels and lengths are both `4 … 16`.
**Corollary BP4 (Proved: sufficiency).** For odd `b ≤ 2m+1`, `2m+1−b` leaves
and `b` legs of length 4 form a top block at offset `m` (skeleton
`(3c+b, c, 2c+b, c+b)`). *Observation:* this is the least number of leaves
for `b = 1`, `m ≤ 6` and `b = 3`, `m ≤ 3` (brute force, referee BC).
*Refereeing:* helper's proof in `src/attack2/explore/unify/REPORT.md` §3,
with corrections appended; referees BC (`explore/referee_bp_BC`, 273 + 2,184
blocks rebuilt, rows checked symbolically; supplied the hypothesis
`min S ≥ h+1`) and BD (`explore/referee_bp_BD`, 264 blocks) found no gap,
each with its own code. The gap-exactly-`b` case is the fattening map of
Theorem 13. Widening with spacing exactly `b` is Bell–Cummins 2019,
Lemma 2.3, and the `b = 2m+1`, `a = 0` cases of BP3 and BP4 are their
Thm 3.1; spacing above `b`, the leaf filler and the iff in BP3 were not
found (`src/attack2/explore/lit4/REPORT.md`). The same report's
window bound, Theorem R, Theorems FR and FR6 are **not** refereed yet.

**Lemma LR (when a leaf comes off; Proved).** In a graceful placement with
brackets of lengths `1 … m`, let `v` be a leaf whose bracket has length `r`.
Deleting `v` and closing its cell leaves a graceful placement **if and only
if the brackets passing strictly over `v` are exactly the brackets longer
than `r`**. (Closing the cell shortens exactly the brackets over `v` by one;
if these are the lengths `r+1 … m` they become `r … m−1`, and conversely a
shortened length `L−1 ≥ 1` must be `r` or again a shortened one, which
forces the set to be `r+1 … m`.) It is the add-a-leaf move read backwards.
At the ends of the rail it gives the classical case: the leaf on the longest
bracket. *Refereeing:* `src/attack2/explore/moves/REMOVAL.md`; referees BC
and BD, each testing all 21,116 (placement, leaf) pairs on trees with at
most 9 vertices, no mismatch. A context-free session
(`src/attack2/explore/blind/REPORT_v1.md`) arrived at the same rule
independently. Elementary; only the end cases are folklore (Edwards–Howard 2006;
Jampachon et al. 2014, Lemma 2.2); the general rule was not found after
the searches listed in `src/attack2/explore/lit4/REPORT.md`. Standalone
write-up: `notes/removal_note.md`.
*Observation* (`moves/removable.out`, every tree placement, `n ≤ 10`
vertices): the share of placements from which neither a leaf nor a pendant
path of two edges can be removed is 0, 0, 10, 15, 19, 24, 29 % at
`n = 4 … 10`.

**Diamond lemma and cores (Proved).** If `u ≠ v` are two removable leaves of
a graceful placement with `m ≥ 2` brackets, then `u` is still a removable
leaf after `v` is removed, and the two orders of removal give the same
placement. Hence **every graceful placement has a unique core**: remove
removable leaves in any order, stopping at a single bracket; the placement
reached does not depend on the order. The *stuck* placements (no removable
leaf; the single bracket counts as stuck) are exactly the cores, and a
placement can be built from one bracket by adding leaves if and only if its
core is the single bracket.
*Picture.* Closing the cell of `v` shortens exactly the brackets longer than
`v`'s own and keeps the left-to-right order, so every bracket stays on the
same side of `u`, and the "longer brackets over, shorter ones clear" test
for `u` survives. Every placement is a core plus a word of leaf insertions.
**Jump rule (Proved; a sufficient condition).** For a leaf `v` with bracket
length `r`, its *defect* is the number of other brackets on the wrong side
(longer than `r` but not over `v`, or shorter but over `v`). Let `v` have
defect 1 and let the offending bracket have length `d`. Cut it; the tree
falls into two parts. If two labels at distance `d`, one in each part,
neither equal to `v`, straddle `v` when `d > r` and do not straddle `v` when
`d < r`, then moving the bracket onto them gives a graceful placement in
which `v` is removable.
*Refereeing:* `src/attack2/explore/moves/JUMP.md`; referees BF
(`explore/referee_jump_BF`, 11,824 ordered pairs, 2,390 rule jumps) and BG
(`explore/referee_jump_BG`), each with its own code on every tree placement
with at most 9 vertices, found no gap. The diamond property and
order-independence were first seen experimentally by a context-free session
(`src/attack2/explore/blind/REPORT_v5.md`). Elementary; not found in the
literature check below.
*Observation* (every tree placement, `n = 5 … 9` vertices; `moves/core.out`,
`jumprule.out`, `jumpdepth.out`): stuck placements number 2, 4, 30, 166,
1110; a leaf of defect 1 exists in 2, 4, 30, 156, 1022 of them; the rule
frees 2, 2, 20, 106, 802; some single jump frees 2, 4, 26, 158, 1026; two
jumps free every one. **Conjecture J.** A bounded number of bracket jumps
always produces a removable leaf (evidence: two suffice for `n ≤ 9`). Jumps
usually change the tree, so this concerns the network of all placements,
not a fixed tree.

**Same-tree jumps** (*Observation*, every tree placement, `n ≤ 9`;
`moves/sametree.out`, `sametree_k.out`). Join two placements of the same
tree when they differ in one bracket. No tree on 5…9 vertices has a
connected graph: 4020 placements at `n = 9` fall into 2870 pieces, and 770
of the 1110 stuck placements sit in pieces with no removable leaf at all.
Moving up to two brackets at once leaves 168 sealed, three leaves 4, four
leaves none (`n = 7, 8`: 26, 4, 0 and 94, 14, 0, 0). Every tree on
`n ≤ 9` vertices has at least one placement with a removable leaf. So a
jump argument has to pass through other trees. The three-bracket moves
are not one manoeuvre: at `n = 9`, 85% of the essential ones move three
brackets by three different amounts; group slides and group flips of any
size still leave 164 sealed; half are three single jumps through other
trees (`moves/JUMP.md` §8, `three_b.out`, `clean.out`, `via.out`).

**Where a leaf can go in** (Proved; `src/attack2/explore/leafy/REPORT.md`
with the corrections of referees `referee_leafy_BK`, `referee_leafy_BL`,
which are the statements below). Labels `0..m`; *gap* `g` (`0 ≤ g ≤ m+1`)
is the slot before old label `g`. Inserting a point at gap `g` lengthens
exactly the brackets crossing the gap by one.
*Lemma IC (insertion catalogue).* A new leaf can be inserted at gap `g`,
giving a graceful placement, iff the brackets crossing the gap are exactly
the lengths `r..m` for some `r` (`r = m+1` when none cross). Then the new
bracket has length `r` and the leaf hangs on old label `g−r` or `g+r−1`,
whichever exist; at least one does. *Proof.* With `C` the crossing set the
new lengths are (non-crossing) ∪ `(C+1)` ∪ `{r}`. If `c ∈ C` and
`c+1 ∉ C` with `c < m`, length `c+1` appears twice; so `C` is an upper
interval and the missing length is its least element. For `r ≥ 2` bracket
`r−1` lies wholly on one side of the gap, which leaves room for length `r`
on that side. ∎ Example: edges 1–2, 1–3, 0–3 admit gap 0 (`r=4`, on 3),
gap 1 (`r=3`, on 3), gap 2 (`r=1`, on 1 or 2), gap 3 (`r=2`, on 1), gap 4
(`r=4`, on 0).
(i) Gaps 0 and `m+1` are always usable (Classical folklore: new end label
joined to the other end). (ii) `r = 1` is usable iff the placement is an
α-labelling (Rosa 1967), at the gap after the critical label.
(iii) Every gap is usable iff the brackets are nested, each inside the next
longer; there are `2^(m−1)` such placements, they are exactly those built
from one bracket by end insertions, their trees are exactly the
caterpillars, and every leaf in them is removable (caterpillars graceful:
Classical, Rosa 1967).
*Lemma ST (stability).* Insert a leaf with bracket length `s`. A removable
leaf `v` with bracket length `r`, other than the vertex receiving the new
leaf, stays removable iff (the new bracket passes over `v`) ⇔ (`r < s`).
*Twin lemma.* For `m ≥ 2`, if `ℓ` is a removable leaf of `u` with length
`r`, a second leaf of `u` goes in at the gap next to `ℓ` on `u`'s side,
with length `r`; both are removable and every removable leaf stays
removable. *Receivers.* In every placement the vertices at 0 and `m` and
every vertex with a removable leaf neighbour can take a new leaf; no other
class of vertex always can (smallest exceptions at 4, 5, 6, 6 vertices,
listed in the report).
*Theorem G (graft).* Let `P` be a buildable placement (reachable from one
bracket by insertions) of a tree `K` with `m ≥ 2`, `z` its 0-vertex, `W`
the vertices with a removable leaf. Then `K` plus any number of extra
leaves at vertices of `W` plus any caterpillar grafted at `z` (as first
spine vertex) has a buildable placement: twins first (interior gaps, `z`
stays at 0), then the caterpillar by end insertions alternating ends.
*Observation* (all trees, `n ≤ 17`, `leafy/scan*.out`, `grow.cpp`): trees
with no buildable placement number 0 for `n ≤ 11`, then 4, 11, 37, 113,
351, 998 at `n = 12…17`; each has at least three non-leaf vertices with no
leaf neighbour (smallest: spider 4,2,2,2,2 shows three is sharp at 13).
**Conjecture L.** Every tree in which each non-leaf vertex has a leaf
neighbour has a buildable placement (no failure among 82, 140, 269, 486,
939, 1765 such trees at `n = 12…17`). **Fails:** twin insertions alone
reach only caterpillars (`n ≤ 15`, `ft.out`), so they cannot prove L;
"at most 6 vertices in the core" as a carried class (one tree at `n = 14`
needs a 7-vertex seed, `route/coresize14.out`: the tree is two forks and a
bare path of 7 edges at one vertex, the seed is the two forks with that
vertex at 0, `4-5 2-4 3-6 0-4 1-6 0-6`). At `n = 15`
(`seeds/hard15.out`, every labelling of each of the 113 trees with no
buildable placement) the smallest core has 5 vertices for 87 trees, 6
for 24 and 8 for two, so the largest seed needed is 6, 6, 7, 8 at
`n = 12…15`.
**The conveyor** (Proved; `src/attack2/explore/leafy2/REPORT.md` with the
wording of referees `referee_leafy2_BN`, `referee_leafy2_BO`, as below).
*Lemma C.* Let gap `g`, `1 ≤ g ≤ m`, be usable with length `r`. After
hanging the new leaf on the left receiver `g−r`, the gap just left of the
new point is usable with length `r` again; after the right receiver
`g+r−1`, the gap just right of it. The fed vertex is a receiver again; for
`r ≥ 2` the other receiver, when it exists, is the vertex at old label
`g+r−2` (left feed) or `g−r+1` (right feed); for `r = 1` it is the new
point. An end insertion keeps every usable interior gap usable with the
same `r`, existing receivers stay the same vertices, and a missing
receiver on that side becomes the new end point. *Proof.* The brackets
that crossed the gap straddle the new point, so they cross both gaps
beside it with lengths `r+1..m+1`; the new bracket crosses the gap on its
own side with length `r`; nothing else crosses. Receivers: relabel. ∎
Picture: two queues, one on each side of the gap; feeding one side pushes
the new point into the other queue and that queue's next vertex becomes
the receiver, so the two receivers walk towards each other.
*Lemma E.* A build using end insertions and one conveyor gap can be
reordered with all end insertions first (the two kinds commute and give
the same placement), so it is a caterpillar followed by one conveyor run.
*Theorem D (diameter 4).* Centre `c` with `β ≥ 0` leaves and `k` arms,
arm `i` a neighbour of `c` with `s_i ≥ 1` leaves, taken in some order.
Let `M` be the largest of the sums `s_2 + s_4 + … + s_{2j−2}` (over the
odd-placed arms `s_{2j−1}`; 0 for `j = 1`) and `s_1 + s_3 + … + s_{2j−1}`
(over the even-placed arms `s_{2j}`); `M = 0` for `k = 0`. If
`β + k ≥ 2M + 1` the tree has a buildable placement with `c` at 0: build
the star with `c` at 0 and `K = β + k` leaves by top insertions, take gap
`r = M+1` (receivers 0 and `2r−1`), and feed right `s_1` times, left
`s_2` times, right `s_3` times, …. The left pointer walks over star
leaves `1..r−1`, the right over `2r−1` down to `r`; the partial sums say
each arm is fed at an original star leaf and `c` never is. One more arm
of any size can then be added by end insertions (Theorem G). Example
`β = 2`, arms 2, 1, 1: `r = 3`, feeds right, right, left, right, result
`0-1 0-2 5-8 2-6 4-9 3-9 0-7 0-8 0-9`. Corollaries: the star with a leaf
added at every vertex, and the spider with an odd number of legs of
length 2, are buildable with the centre at 0. The condition is sharp for
this construction, not for buildability (first tree outside it: `β = 1`,
arms 2, 2, 1, `n = 10`). Gracefulness of diameter-4 trees is Classical
(Zhao 1989; Jin–Meng–Wang 1993; with the centre at 0 for odd centre degree by
transfers, Hrnčiar–Haviar 2001). Theorem D adds buildability; no leaf-by-leaf
statement was found in print (`src/attack2/explore/lit7/REPORT.md`).
*Reduction.* Let Z* say: in a leafy tree every non-leaf vertex, and every
leaf with a sibling leaf, carries 0 in some buildable placement. Z* for
all leafy trees up to a given size follows from Z* at *hard* vertices
(exactly one leaf neighbour, at least two non-leaf neighbours) of those
trees; the other cases peel one or two vertices and re-insert them at the
ends, with base case the single edge.
*Observation* (all leafy trees, `n ≤ 17`, `leafy2/conveyor*.out`): a
caterpillar followed by one conveyor run builds every leafy tree for
`n ≤ 15` and 937 of 939, 1759 of 1765 at `n = 16, 17`; two runs build all
of them for `n ≤ 17`. **Fails** at `n = 18`: the centre with one leaf and
four arms of three leaves needs three runs (`leafy3/cv18.out`); for
`n = 18, 19, 20` the leafy trees needing 0 / 1 / 2 / 3 runs number
826 / 2607 / 12 / 1, 1309 / 5300 / 43 / 0, 2135 / 10856 / 145 / 1, and
none needs more. So the number of runs is not bounded by two, and
Conjecture L is an *Observation* for `n ≤ 20`. Z* holds for `n ≤ 16` (`anchor0.out`). **Fails:** one conveyor
for all leafy trees (two trees at `n = 16`); guaranteed receivers alone
(the star with a leaf at every vertex, `n = 8`). Open step for Conjecture
L: a bounded number of conveyor runs for every leafy tree.
**Three arms** (Proved; statements `src/attack2/explore/leafy3/REPORT.md`,
proofs as written out by referees `referee_leafy3_BP` (T3 in full) and
`referee_leafy3_BQ`). *Ladder lemma.* Let gap `g` be usable with length
`r`, with left receiver `g−r`. After feeding it `x` times, each gap
`g+i`, `0 ≤ i ≤ x`, is usable with length `r+i`; its left receiver is the
fed vertex and its right receiver, when it exists, is label `g+r+2i−1`.
Mirror image for the right receiver. *Proof.* The point at label `g+t`
has bracket `[g−r, g+t]`, crossing gap `g+i` iff `t ≥ i`; the old
crossing brackets now have lengths `r+x..m+x` and cross all these gaps;
nothing else does; so gap `g+i` is crossed by exactly `r+i..m+x`. ∎
Picture: the fed vertex keeps a ladder of gaps and its partner moves out
two labels per rung.
*Theorem 3A.* Every tree made of a centre `c` with `β ≥ 1` leaves and
three arms with `s_1, s_2, s_3 ≥ 1` leaves is buildable from a
caterpillar by at most two conveyor runs. Seed (nested, so built by end
insertions): arm `u_3` with its leaves at `0..s_3−1` and `u_3` on top,
`c = s_3`, `u_1 = c+1`, one centre leaf `c+2`, `u_2 = c+3`, the other
centre leaves above. If some arm is even, call it `u_1`: at gap `c+2`
(`r = 2`) feed right once (to `u_2`), then left `s_1` times (to `u_1`);
rung `s_1/2` of `u_1`'s ladder has `u_2` as partner; feed `u_2` there
`s_2 − 1` times. Otherwise take `s_2` odd: at gap `c+2` feed right `s_2`
times; rung `(s_2−1)/2` of `u_2`'s ladder has `u_1` as partner; feed
`u_1` there `s_1` times. One of the two always applies. Example: centre
with 1 leaf, arms 4, 4, 4: seed `4-5 4-6 4-7 4-8 3-8 2-8 1-8 0-8`, run 1
at gap 6 (right, then left four times), run 2 at gap 9 with `r = 4`
(right three times). *One run* suffices when the smallest arm has at most
`2β+1` leaves (Theorem D with one arm appended, or the construction T3 of
the report); *Observation* (`β ≤ 4`, arms `≤ 10`, 880 trees, `k3.out`):
exactly then.
*Corollary 3S.* Graft any caterpillar at `u_3` (which keeps its
`s_3 ≥ 1` leaves and is the first spine vertex): still buildable, by the two
rules above (which leave `u_3` on top), a flip, and Theorem G.
Not searched for in the literature.
*Observation* (star skeletons, `n ≤ 22`, 1978 trees, `star_8_22.out`):
1862 need one run, 112 two, 4 three; four arms and more are open.
**Bands: equal arms at every size** (argument `src/attack2/explore/arms/PROOF.txt`;
referees `referee_arms_BR/`, `referee_arms_BS/`). F(β,s,k) is a centre c with
β ≥ 1 leaves and k arms, each an arm vertex with s leaves. A *band placement*
has c at 0, the neighbours of c in a bottom block 1..p and a top block, and
every arm leaf in the band between. *Band lemma (Proved):* in a band placement
the c-edges never decide whether a band leaf is removable, and removing a leaf
changes neither which brackets pass over which points nor the order of the
lengths; so removability is a fixed pairwise relation read off the picture. If
leaves of bottom arms have lengths increasing left to right, leaves of top
arms decreasing, and the sets "top leaves that must go before v" form a chain,
the placement is buildable. *Theorem (Proved):* for odd k = 2p+1, every
F(β,s,k) has a buildable placement with c at 0: the band is s copies of the
word T_{p+1} … T_1 B_p … B_1. *Proved:* for even k, F(β,s,k) is buildable (graft
one arm by Theorem G; c lands at label s, not 0 — both referees caught that
the first draft claimed 0). *Theorem (Proved):* for even k = 2p there is also a
buildable placement with c at 0: centre leaf at m−p, T_τ at m−p+τ, band
= s copies of T_p … T_1 B_p … B_1 (recipe found by referee BR; argument
`referee_even_BT/PROOF_even.txt`; checked independently by BR and by
`referee_even_BU/`). So every F(β,s,k) is buildable with c at 0. That these trees are
graceful is Classical (diameter 4: Zhao 1989; Jin–Meng–Wang 1993; centre at 0
for odd centre degree by transfers: Hrnčiar–Haviar 2001). Transfers keep the
number of vertices fixed, so they are not leaf-by-leaf builds; the band lemma,
Lemma IC's criterion, the conveyor results and "buildable" were not found in
print (search and its limits: `src/attack2/explore/lit7/REPORT.md`; the
Zhao and Hrnčiar–Haviar originals were read only through later papers).
*Observation* (lead, crude scheme): the transfer labellings of diameter-4
trees, rebuilt in `lit7/code/`, were buildable in every case tried, unequal
arms included (563 labellings with q ≤ 17 exhaustively; 60 random unequal-arm
trees with q ≤ 68 by greedy removal). *Fails:* dealing the same word
only to arms that still need leaves, for unequal arms (32 variants, 60 random
arm vectors at k = 10, 30, 60: none graceful; `explore/band2/deal.out`).

**Unequal arms** (Proved; argument `src/attack2/explore/band2/PROOF.txt`,
referees of that text `referee_band2_BX/`, `referee_band2_BY/`; earlier
rounds `referee_band2_BV/`, `referee_band2_BW/`). D(β; s_1..s_k) is a centre c
with β ≥ 1 leaves and k arms, arm i a vertex with s_i ≥ 1 leaves, any sizes:
the leafy trees whose non-leaf vertices form a star. *Two-pointer lemma:*
after feeding a receiver at a usable gap, both gaps beside the new point are
usable; choosing one moves the other receiver one label down or up (Lemma C
is the case "always the same side"). *Theorem:* every D(β; s_1..s_k) is
buildable with c at 0, so Conjecture L holds for star skeletons. Build: from
a band star, a staircase walk of the two receivers (odd arms turn with a run
of 1, even arms with a run of 2 or sit on a straight line; leftover leaves by
back-and-forth excursions; one start gadget when all arms are even and their
number is ≡ 3 mod 4). The outer pair of the gadget's nested excursion is not
reversible (referee BX). Replays from the text alone: every arm multiset with
k ≤ 7, sizes ≤ 5, β = 1, 2, and random vectors up to k = 151, m = 2763.
Gracefulness of these trees is Classical (Zhao 1989); no leaf-by-leaf
statement was found in print (`lit7/REPORT.md`; the walk itself was not
searched for separately). Pictures: `band2/gif/`.

**Two checks that came back negative** (kept). *Fails:* "every tree with
no buildable placement lies in a classical family": such trees in no
family of the grid of §15 number 3, 5, 32, 104, 337 at `n = 12…16`
(`overlap/hardcross.out`; smallest `1-0 1-2 0-6 2-3 3-4 3-5 6-7 7-8 7-10
8-9 10-11`). *Observation* (all placements, `n ≤ 8`, `defect/defect.out`):
forcing a leaf onto a blocked vertex and repairing by one swap of two
labels works for about 82% of blocked pairs (2022 of 2460 at `n = 8`),
with no pattern in which labels are swapped.
**Leaf-removability** (*Conjecture*; stated with the gap construction on
MathWorld, "Graceful Tree Conjecture", crediting E. Pegg, and reported
there checked for all rooted trees of order ≤ 22 by E. Weisstein, 2026,
unpublished computation; `lit5/REPORT.md`): every vertex of every tree can
receive a leaf in some placement. Here: *Observation*, all trees
`n ≤ 14` (`unitstep/`).
*Literature for the insertion results* (check of 7 Dec 2026,
`src/attack2/explore/lit6/REPORT.md`, searches listed there). Classical:
the gap-insertion move without a criterion (MathWorld, Pegg 2026; in
matrix form Dagal–Hugo, arXiv:2105.01514); grafting a caterpillar at the
0-vertex, (Huang–Kotzig–Rosa 1982, Lemma 2.1; the result is an α-labelling when both pieces are; Superdock's Thm 2.33–2.34, read
via Superdock 2013); the corona `T ⊙ nK₁` of a graceful tree `T` is
graceful by multiplying labels by `n+1` (Barrientos, Australas. J.
Combin. 33 (2005) 99–107, Thm 1), which is the "doubling" tried in
`leafy/REPORT.md` §7. Not found: the crossing-set criterion of Lemma IC,
the twin step, "nested ⇔ `2^(m−1)` caterpillar placements" as a statement
(the content is in Rosa's caterpillar labelling; Knuth, "Amazing grace",
2021), gracefulness of trees in which every non-leaf vertex has a leaf
neighbour (coronas of arbitrary trees appear to be open), and the count
of buildable placements 1, 2, 4, 10, 26, 76, 224, 694, 2148, 6826, 21580,
69270, 221404 (`n = 2…14`; not in the OEIS). Several sources were not
opened (listed in the report), so no novelty is claimed.
**Leaf-removability, evidence here.** By (i) it can only fail at a vertex
that carries neither 0 nor `m`, which for `n ≤ 15` are the ends of Van
Bussel's exceptional trees (`zero/REPORT.md`). Sampled by local search with every
witness verified (`urem/`, `verify.py`; "undecided" = time limit, not a
failure): random Prüfer trees with a random leaf, 2000 of 2000 at 20
vertices, 928 of 928 at 25, 149 of 150 at 30 (1 undecided); the
exceptional family (failing `D′` end plus one leaf) 535 of 535 up to 28
vertices. In that family (exact search, up to 14
vertices) the new bracket never has length 1, `m−1` or `m`, and no single
length works throughout: length 2 fails for 4 of 35 members, length 3 for
one (`D′(6,3,0)`).

**Which vertices can carry 0** (`src/attack2/explore/zero/REPORT.md` §2
with the wording of referees `referee_zero_BJ`, `referee_zero_BM`, who
found no gap). `D(a,b)`: a vertex `w` joined to the centres of two stars
with `a` and `b` leaves (`m = a+b+2` edges); `D′(a,b,L)`: a path of `L`
edges hung at `w`, considered at its far end (Van Bussel 2004).
*Leaf peel (Proved).* A leaf `v` with neighbour `w` carries 0 in `T` iff
`w` carries 0 in `T − v`: the longest bracket is 0–`m`, so `w` is at `m`;
lift that bracket off and flip what remains. Hence a leaf at the end of a
bare path carries 0 iff the vertex where the path starts carries 0 once
the path is removed.
*Divisor rule (Classical as a statement: Van Bussel's diameter-4
criterion, known to us through secondary sources, his wording not
compared; proof here own, two referees).* `w` carries 0 in `D(a,b)` iff
some `d | m`, `d ≤ m/2`, and some `0 ≤ j ≤ d−1` (`j` even when `d` is
odd) give `a` or `b` equal to `m/d − 2 + j`. *Proof.* One centre is at
`m`; let the other be at `y`, `d = m − y`, with leaf set `Z`. Comparing
with "all leaves at `m`" the lengths are right iff the tent map
`φ(z) = m − |y − z|` carries `Z` one-to-one onto `(Z∖{d}) ∪ {y}` (onto
`Z` when `y = m/2`, where `d = y` is not a leaf). Below `y`, `φ` adds
`d`; above `y` it is the mirror `z ↦ m + y − z` of `(y, m)` to itself.
If `y ≠ m/2`, `d` has no preimage, so its chain `d, 2d, …` must end at
`y` and cannot once it is above `y`: so `d < y`, `d | y`, hence `d | m`,
and the chain is the staircase `d, 2d, …, y − d`. Everything else in `Z`
lies on cycles, which sit in `(y, m)` as mirror pairs and, when `d` is
even, optionally the midpoint: `j ≤ d − 1` further leaves, `j` even when
`d` is odd. If `y = m/2` the staircase is empty. Conversely any such `Z`
gives lengths `1..m`. ∎ Example `D(4,3)`: `m = 9`, `d = 3`, `y = 6`;
centre 9 with leaves 1, 2, 4, 5, centre 6 with leaves 3, 7, 8. `D(2,1)`:
`m = 5` is prime, `d = 1` needs a star with 3 leaves, so `w` cannot
carry 0.
*Corollary (Proved).* The end of `D′(a,b,L)` carries 0 iff `D(a,b)`
passes the divisor rule. *Reduction (Proved).* "Every vertex that cannot
carry 0 is such an end" (**Conjecture**, Van Bussel 2004; *Observation*
here, all trees `n ≤ 15`: 1, 1, 3, 3, 4, 5, 9, 9, 14, 16 exceptional
rooted trees at `n = 6…15`) is equivalent, size by size, to its
restriction to non-leaf vertices: "a non-leaf vertex that cannot carry 0
is `w` in a tree isomorphic to `D(a,b)`".
*Two small constructions (Proved).* `D(a,1)` plus `k ≥ 1` legs of length
2 at `w` is graceful (Theorem P at cut 2; also implied by the Classical
diameter-5 result). If `v–p₁–p₂` starts a bare pendant path and
`T − {v, p₁}` (at least one edge) has a graceful labelling with `p₂` at
1, then `v` carries 0 in `T` plus one leg at `v`.

**Branchy blocks** (Proved; `src/attack2/explore/branchy/REPORT.md`,
referees `referee_branchy_BH`, `referee_branchy_BI`). A *branchy block* at
offset `m` is a set of rooted arms hung at the 0-vertex with labels and
lengths exactly `m+1 … m+N`.
*Lemma G.* A branchy block glues onto any graceful tree with `m` edges at
its 0-vertex, and the result again has 0 there (Classical as a technique:
Bell–Cummins 2019, proof of Thm 3.1; Superdock 2013, Lemma 5.4).
*Theorem Q (charge identity).* Give each non-root vertex the charge
(smaller neighbours − larger neighbours − 1); in a block the charges
weighted by label sum to zero. *Q1:* `k` forks (root with two leaf
children) and `a` leaves form a block only if `k + 2a ≥ 2m+1`.
*Theorem S.* For `c ≥ 1` and `k = 2j+1 ≤ 2m+1` or `k = 2j+2 ≤ 2m`, `k`
stars with `c` leaf children each plus `m − j` leaves form a block.
Example (`m=3, c=3, k=5`): stars `20;4,9,14`, `22;5,10,15`, `24;6,11,16`,
`21;7,12,17`, `23;8,13,18` and the leaf 19. With Q1 this is exact for
forks when `k ≤ 2m+1`.
*Theorem L.* A splitting of `[m+1, m+3k]` into triples `{x, y, x+y}` is a
leafless block of `k` forks (existence of the triples is Classical:
Langford sequences, Simpson 1983, quoted from memory). *Corollary F2:*
for `k ≥ 2m+1`, `k` forks and `a` leaves form a block iff
`k + 2a ≥ 2m+1`, except possibly `a = 0` in two residues of `k` mod 4
(**Conjecture F2′**: there too; blocks found in all 48 cases searched).
*Theorem B1.* One broom needs exactly `3m` leaves. *Theorem C1.* One chair
needs `2m` (`m` even) or `2m−1` (`m` odd).
**Fails:** the charge identity is not sufficient (one chair, `m = 2`,
`a = 3`). Literature: see the check below.

**Literature for this section** (check of 7 Dec 2026,
`src/attack2/explore/lit4/REPORT.md`; searches listed there).
*Classical, to be cited wherever a block is glued at the 0-vertex:*
J. R. Bell and D. F. Cummins, "Graceful pairings", Australas. J. Combin.
75 (2019) 343–356, Theorem 3.1: `2k+1` equal-size gracefully labelled
bipartite graphs glued at their 0-vertices onto any graceful graph with
`k` edges; the proof builds exactly a block at offset `k`, with the same
pairing as Theorem 13. So Lemma G is Classical as a technique (also
Superdock 2013 at offset 0), and every case of Theorem F, BP3, BP4,
Theorem S and the forks with exactly `2m+1` equal arms and no leaves is a
special case of their theorem. *Not found in print:* the exact thresholds
with leaf filler (Theorem F, BP3), Theorem BP with spacing above `b`,
Theorem S for other `k`, the charge identity and Q1, B1, C1, F2; Lemma LR,
the diamond lemma and unique cores; the jump network and Conjecture J.
*Classical:* the leaf swing is the one-leaf case of the Hrnčiar–Haviar
transfer (2001; Superdock, Lemma 2.44); ours is only the remark that a
leaf bracket has no other jump. *Close:* Skolem sequences as graceful
trees (Morgan 2000; Morgan–Rees 2003), pairs as edges, not triples as
forks. The Langford existence statement used for Theorem L is confirmed:
Simpson, Discrete Math. 44 (1983) 97–104; Skolem 1957; O'Keefe 1961.

**Two proved obstructions beyond the coin bound** (Proved; arguments in
`src/attack2/explore/shortleg/REPORT.md` §1–2 as written out in
`src/attack2/explore/referee_shortleg_AJ/REPORT.md`; referees
`referee_shortleg_AJ`, `referee_shortleg_AK`, 7 Dec 2026).

* **Theorem F (one long even leg among `2m` legs of length 2).** The legs
  `(2^{2m}, b)` with `b` even have no top block at offset `m` when
  `b ≥ 4m+4` (`m ≥ 2`) or `b ≥ 10` (`m = 1`, sharp). All legs are even, so the
  block would be an exact ladder and the long leg owns every valley. Measure
  an edge by its *depth* `N+1 −` length. The long leg's edges cover a run of
  depths with one hole for every short leg whose first label lies between two
  of its peaks; the top of the picture forces `m` short legs there, plugging
  their holes uses the other `m`, and the holes those make can only be plugged
  by tip edges, which lie too deep. *Observation:* the true threshold is
  lower for `m ≥ 2`: the largest `b` with a block is 8, 8, 10, 10 for
  `m = 1 … 4` (odd `b` included in `own_longleg.out`).
* **Theorem S2 (`m = 1`, three legs, one of length 2; computer-assisted).**
  If the legs are `(2, a, b)`, each `≥ 2`, a top block at offset 1 forces
  `N ≤ 17`, and `N = 17` occurs (`(2,7,8)`, …). The block is a ladder or one
  coin away from one (two cases, by the coin identity); the three first
  labels are `N+1`, `N` and `N−1` or `N−2`; and near the tips the two long
  legs can make a run of consecutive small lengths of at most 2 … 7, which
  caps the second length of the short leg. Two of the nine corner cases are
  done by hand, seven by a finite search (`shortleg/corner.py`, re-implemented
  by both referees).
* *Observation* (`shortleg/REPORT.md` §0, exhaustive for `N ≤ 40`, 1,461
  multisets): at `m = 1`, `k = 3`, legs `s ≤ a ≤ b`, a block exists exactly
  when `N ≤ 7s+3`, not (`a = s` and `N ≥ 7s`), and `(s,a,b) ≠ (s, s+2, 5s−1)`.
  Not proved for `s ≥ 3`.
* *Observation* (`src/attack2/explore/newshape/own_longleg.out`): with
  `2m+1` legs of length 2 and one leg `b`, no block for every `b ≥ 54, 26,
  24, 22` at `m = 1, 2, 3, 4` (searched to `b = 110, 70, 60, 36`); with
  `2m+2` legs of length 2, none for `b ≥ 44` at `m = 3` (to 64). Referee AJ:
  at `m = 1`, `(2,2,2,30)` is the only multiset of `k ≥ 4` legs with
  `N ≤ 40` and no block (35,476 multisets).

**Theorem 15.1 (legs of length 2 stack at every offset; Proved).** For
every `m ≥ 1` and every `k ≥ 2m+1` there is a top block of `k` legs of
length 2 at offset `m`; for `k ≤ 2m` there is none (Lemma N). Hence: **if a
spider on `m` edges has a valid deal, then adding any `k ≥ 2m+1` legs of
length 2 gives a spider with a valid deal, in particular a graceful one.**
For example the spider with one leg of length `m` and `k` legs of length 2
is graceful for every `k ≥ 2m+1`. Proof: the pieces below. For
`2m+1 ≤ k ≤ 6m+4` the block is explicit — rotation (`2m+1`), the band
(`2m+2 … 4m+2`), family E (even `k` to `6m+4`), R3 (`6m+3`), Q (`6m+1`),
and for `m ≥ 3` family G (odd `4m+3 … 6m−3`) and P (`6m−1`); the one
remaining case `(m, k) = (2, 11)` is a stored block of the offset-2 theorem.
For `k ≥ 6m+5` insert a block with `k − 2m − 2` legs at offset `2m+1` into
the ladder (strong induction on `k`; the inserted block has fewer legs and
at least `2(2m+1)+1`). Every ingredient has two referees with no gap found
(named at each item); the assembly, the coverage table and the induction
were re-derived by referee `src/attack2/referee_windowlast_AB` and the
coverage rebuilt by program by `_AC` (every `3 ≤ m ≤ 80`, `2m+1 ≤ k ≤ 6m+4`:
13,260 blocks; AB: every `m ≤ 60` in the window, and through the reduction
every `m ≤ 8`, `k ≤ 400`). *Observation:* the resulting spiders were rebuilt
and checked as graceful labellings from the definition on over 49,000 trees
(`src/attack2/explore/newshape/`). Whether this family of graceful spiders,
or the stacking problem itself (it is Skolem/Langford-like), is in the
literature has not been searched.

**Top blocks of `k` legs of length 2** (Proved; arguments in
`src/attack2/explore/topblock2/REPORT.md`, referees
`src/attack2/referee_topblock_XX`, `_YY`: no gap found).
* *Lower bound (Lemma N).* A top block of `k` legs of length 2 at offset `m`
  needs `k ≥ 2m + 1`. (Write each leg as a pair `a < b`; the differences are
  the outer labels, so their sum is at most `k²` and at least the sum of the
  `k` smallest labels.) At `k = 2m + 1` the shape is forced: outer labels
  `m+1 … 3m+1`, every leg a zigzag.
* *All-zigzag blocks* need `3 | k(2m + 2k + 1)`.
* *Five explicit families:* `k = 2m+1` (rotation), `2m+2` (ladder), `3m+2`
  for `m` odd (all `m` by the frame below), `4m+1`, `4m+2`.
* *Hole insertion.* If a block has a split at `T` (every leg equation
  `a + b = c` has exactly as many summands above `T` as results above `T`),
  any block at offset `T` can be inserted there. With the ladder (split at
  `2m+1`) this gives *reduction to a window*: a top block exists for every
  `m ≥ 1` and every `k ≥ 2m+1` if and only if one exists for every `m` and
  `2m+3 ≤ k ≤ 6m+4`.
* *Hole obstruction.* No block with `k ≤ 4m+2` contains a top block at a
  higher offset on a sub-interval of its labels, so insertion can never
  produce the band `2m+3 ≤ k ≤ 4m+2`. *Observation* (referees, `m ≤ 5`
  exhaustive): the smallest block containing one has `k = 6m+5`.
* *Observation:* every window case exists for `m ≤ 8` (solver, each block
  re-checked from the definition).

**The band `2m+2 ≤ k ≤ 4m+2`: one sum-permutation problem** (Proved;
`src/attack2/explore/topblock3/REPORT.md`, referees
`src/attack2/referee_topblock3_JJ`, `_KK`: no gap found). For `0 ≤ s ≤ m+1`
let `n = 2m+1−s`, `c = n+1`. `CP(m,s)`: find a permutation `σ` of `1..n`
whose sums `i + σ(i)` are exactly `[c−m, c+m]` minus the comb
`{c−s+1, c−s+3, …, c+s−1}`.
* *Duality.* One solution of `CP(m,s)` gives a top block at offset `m` with
  `2m+1+s` legs (if `s ≥ 1`) and one with `4m+2−s` legs (if `s ≤ m`), by an
  explicit frame of three families of legs; over all `s` these fill the band.
* *Explicit solutions for every `m`:* `s = 0` (rotation), `s = 1` (five
  translation pieces), `s = 2` (seven pieces, `m = 4` or `m ≥ 6`),
  `s = m−1` (one cycle up the even cells and down the odd ones),
  `s = m, m+1` (identity). Resulting explicit lines: `k = 2m+2`, `3m+1`,
  `3m+2`, `3m+3`, `4m+1`, `4m+2` for all `m`; `3m` for `m ≥ 2`; `2m+3` for
  `m ≠ 5`; `4m` for `m ≥ 2`, `m ≠ 5`. (So `3m+2` no longer needs `m` odd.)
* **Theorem (the whole band; Proved).** `CP(h,s)` has an explicit solution
  for every `h ≥ 1` and every `0 ≤ s ≤ h+1`; hence for every `m ≥ 1` and
  every `2m+2 ≤ k ≤ 4m+2` there is an explicit top block of `k` legs of
  length 2 at offset `m`. Write `q = h+1−s = 2Q+e` (`e ∈ {0,1}`),
  `r = 2Q−1+2e`, `p = Q+r`. Three rules, each a list of translation pieces
  `σ(i) = i + d` on intervals: the identity (`q ≤ 1`); *R7*, seven pieces
  with one free length, for `n ≤ 5Q−1+4e` (about `s ≤ h/3`); and the *slide*
  for `n ≥ 5Q−2+4e`: a low end patch, then `m ≥ 0` periods of length `p`
  (`Q` cells shifted by `+2r`, then `r` cells shifted by `−2Q`), then a
  reflected top patch, the patches chosen so that `n` has the right residue
  mod `p`. Proof by interval bookkeeping (domains, images, half-sums of the
  even pieces and sums of the odd pieces each chain into the required
  intervals): `src/attack2/explore/cpsum/REPORT.md` together with the
  verification tables for the patches and the reformulation, gluing and
  residue steps written out in `src/attack2/referee_cpsum_NN/REPORT.md`;
  referees `_NN`, `_OO`: no gap found; rebuilt independently for every
  `h ≤ 500` and, through the frame, every `m ≤ 150`. Picture:
  `src/attack2/explore/cpsum/pictures.svg`. Found from solver output with the
  fewest pieces; not searched for in the literature (the problem is
  Skolem-like).
* **Half of the window (Proved;** `src/attack2/explore/window/REPORT.md`,
  referees `src/attack2/referee_window_QQ`, `_RR`: no gap found, wording
  corrections listed there**).** For every `m ≥ 1` there is an explicit top
  block of `k` legs of length 2 at offset `m` for every even `k` with
  `4m+2 ≤ k ≤ 6m+4` and for `k = 6m+3`. *Family E* (`k = 4m+2+2u`,
  `0 ≤ u ≤ m+1`, `t = 2m+1+u`): the bottom `t` labels `X` are outer labels;
  a mirror-symmetric `t`-set `P` above them is matched to `X` twice, once by
  differences and once (mirrored) by sums; `P` is two combs
  `{m+2i}`, `i ≤ u`, at the two ends and a middle interval matched by a
  solution of `CP(m,u)`, whose missing comb is exactly the teeth. *Family
  R3* (`k = 6m+3`): the block `1→2, 2→4, 4→1` (inner labels 3, 6, 5)
  fattened to width `2m+1` by a rotation.
* **Odd sizes in the window (Proved;**
  `src/attack2/explore/windowodd/REPORT.md`, referees
  `src/attack2/referee_windowodd_SS`, `_TT`: no gap found, wording
  corrections listed there**).** For every `m ≥ 3` there is an explicit top
  block for every odd `k` with `4m+3 ≤ k ≤ 6m−3` (*family G*, `k = 4m+3+2v`,
  `0 ≤ v ≤ m−3`), and for `k = 6m−1` when `m` is even (*family T1*). Both
  are family E's mirror frame with three extra sum legs in a cycle
  `a→b→c→a` (*frame W3*, `k = 2t+3`); in G the gadget is
  `(1, m+1, 2m+2v+5)` above the bottom set and the middle is any solution
  of `CP(m−1, v+3)`.
* **The last two lines (Proved;**
  `src/attack2/explore/windowlast/REPORT.md`, referees
  `src/attack2/referee_windowlast_AB`, `_AC`: no gap found**).** *Family Q*:
  `k = 6m+1` for every `m ≥ 1`. *Family P*: `k = 6m−1` for every `m ≥ 3`.
  Both are R3's three-way rotation with single difference legs added (3 in
  Q, 6 in P): the outer labels are two intervals, `X` at the bottom
  (`[m+1, 5m]` in Q) and `Y` higher up (`[7m+3, 9m+3]` in Q); `X` splits as
  `b1 = [m+1, 3m+1]` and the rest `b2`; legs go `b1 → Y`, `b2 → b1`,
  `Y → b2`, each as two translation pieces whose sums interleave into one
  interval of inner labels. Tables and the interval bookkeeping are in the
  report. This closes the window: with the items above, every
  `2m+1 ≤ k ≤ 6m+4` has an explicit block for every `m ≥ 3` and for
  `m = 1`; at `m = 2` all but `k = 11`, which is a stored block.
  A parity filter found on the way: in every block
  `Σ inner = 2·Σ outer − 2·Σ(d of the difference legs)`.
* **Corollary (a family of graceful spiders; Proved).** The spider with one
  leg of length `m` and `k` legs of length 2 is graceful for every `m ≥ 1`
  and every `k ≥ 2m+1` (Theorem 15.1): centre 0, the long leg as the
  zigzag `0, m, 1, m−1, …`, the short legs as the top block. *Observation:*
  the labelling was rebuilt and checked from the definition for all
  `m ≤ 200`, `2m+2 ≤ k ≤ 3m+2` (20,300 trees,
  `src/attack2/explore/newshape/endtoend.py`) and for all `m ≤ 200`, even
  `4m+2 ≤ k ≤ 6m+4` and `k = 6m+3` (20,700 trees, `endtoend2.py`). Whether these spiders were
  already known to be graceful has not been searched.
  The same holds with any base in place of the long leg: if a spider on `m`
  edges has a valid deal, adding `k` legs of length 2 for any `k` above gives
  a graceful spider (the block sits on top by definition). Literature
  (checked 7 Dec 2026): with a single long leg as base this is contained in
  Shan–Zhong, arXiv:2605.14295, Theorem 4 (one leg of any length, all others
  of length at most 2; Classical); their Theorem 5 allows up to three long
  legs. For odd `k` the single-long-leg case is already in
  Bahls–Lake–Wertheim 2010, Theorem 2. Bases with more than three long legs
  are not covered by the papers found so far. *Observation:*
  checked from the definition on every spider with `m ≤ 12` edges that has a
  deal (267 bases; the four without one are the two-leg spiders `(4,2)`,
  `(3,3)`, `(7,5)`, `(6,6)`) under every explicit block: 6,288 trees
  (`src/attack2/explore/newshape/anybase.py`).
* *Split bound* (Proved; referees `src/attack2/referee_topblock3_JJ`,
  `src/attack2/referee_split_PP`: no gap found; every block with `m ≤ 3`,
  `k ≤ 9` enumerated). A block with `k` legs and a split at `T` has
  `2(T − m) ≥ k`: every leg equation `a + b = c` has at least one summand
  `≤ T`, and each of the `T − m` labels in `[m+1, T]` is a summand at most
  twice. So hole insertion (a block at offset `T` has at least `2T+1` legs,
  Lemma N) always yields at least `6m+3` legs; the ladder (`k = 2m+2`,
  `T = 2m+1`) meets the bound and gives `6m+5`. The window
  `4m+3 ≤ k ≤ 6m+2` therefore needs a direct construction too.

**Offset 1: every `k ≥ 3`** (Proved; `src/attack2/explore/topblock4/REPORT.md`
with the closure argument and the explicit family `H_5` written out in
`src/attack2/referee_topblock4_AA/REPORT.md`; referees `_AA`, `_BB`: no gap
found). A top block of `k` legs of length 2 at offset 1 exists for every
`k ≥ 3`, which is the bound of Lemma N. The tools:
* *Excess and residue.* A split `T` of a block with top label `m + 2k` has
  *excess* `e = m + 2k − 2T`; the labels above a split number three times the
  outer labels above it, so `T ≡ −e (mod 3)`.
* *Merge lemma.* A block with split `T`, and a block at offset `T` with `j`
  legs and split `S`, merge into one block with a split of excess
  `2(j − S) − e` (hole insertion is the case `S` = top).
* *Three families at every offset `T`* with `2T + c` legs and split
  `2T + c − 1`, `c = 2` (ladder), `5`, `8`. Merging sends excess `e` to
  `2 − e` and `T` to `3T + c − 1 + e`; the three values of `c` reach every
  residue, so each larger class block has exactly one predecessor.
* *Base:* 19 stored blocks at offset 1 (solver, each checked from the
  definition); strong induction on `T` over the classes `e = 1, −1, 3`.
* *No constant cap at `e = 1`:* a cap that only shifts at the split and pairs
  new labels among themselves adds `1 − 2e` legs, so none exists for `e = 1`.

**Offset 2: every `k ≥ 5`** (Proved; same reports; both referees rebuilt
every `k ≤ 3000` and closed the induction; it uses the length-2 caps below,
Proved 7 Dec). Offsets `m ≥ 3` were open at this point and are now settled by Theorem 15.1 (explicit window plus insertion); the base blocks needed start near
`6m` (Observation, `m ≤ 4`).

**Offsets 3 and 5: every `k ≥ 2m+1`** (Proved;
`src/attack2/explore/topblock5/REPORT.md`, referees
`src/attack2/referee_topblock5_WW`, `_XX2`: no gap found). A top block of
`k` legs of length 2 exists at offset 3 for every `k ≥ 7` and at offset 5
for every `k ≥ 11`. Same recursion as offsets 1 and 2 (the merge lemma and
the families `H_2`, `H_5`, `H_8` hold at every offset; referee WW re-derived
them for general `m` and `T`): classes `e ∈ {1, −1, 3}`, a class-`e` block
with split `T' ≡ −e (mod 3)` comes from a class-`(2−e)` block with split
`T = (T' − (2−e) − s)/3`, `s ∈ {1, 4, 7}`; once `T' ≥ 3L_{2−e} + 1 − e` the
source lies at or above the class start `L_{2−e}`. The base is finite and
stored (`topblock5/bases5.json`, each block checked from the definition):
class starts `(L_1, L_{−1}, L_3) = (17, 22, 12)` at `m = 3` and
`(29, 34, 24)` at `m = 5`, class blocks up to `T = 63` resp. `99`, and
direct blocks for `k = 7–11, 13, 14, 17` resp. `k = 11–22, 24, 25, 28`
(44 and 75 blocks, found by solver). Rebuilt for every `k ≤ 3000` by both
referees. (Since superseded by Theorem 15.1, which covers every offset with explicit
blocks; this recursion is kept as a second, independent route at `m = 3, 5`.) *Observation:* the class starts are
minimal (solver; partly re-checked exhaustively by WW) and grow by about
`5.4` per unit of `m` for `m ≤ 11` (LP bound), so this recursion needs a
base reaching about `17m`; a formula for the base blocks is not known.

**Top blocks of `k` legs of length 3: the start** (Proved;
`src/attack2/explore/top3/REPORT.md`, referees
`src/attack2/referee_top3_YY2`, `_ZZ2`: no gap found; the equality step is
written out in YY2). A leg is `(x1, x2, x3)` outward, lengths `L1 = x1`,
`L2 = |x1−x2|`, `L3 = |x2−x3|`, `L1 > L2 > L3`.
* *Lower bound (Lemma N3).* A top block of `k` legs of length 3 at offset
  `m` needs `k ≥ 2m+1`, the same bound as for length 2. First labels and
  first lengths are the same set, so `Σ (x2 + x3 − L2 − L3) = 0` over the
  legs; in each of the four up/down types that bracket is at least
  `3·min − max` of the leg (with slack at least 1 unless the leg is a
  zigzag down-up); minima are distinct and maxima are distinct, so
  `0 ≥ 3·(k smallest labels) − (k largest) = 2km + k − k²`.
* *At `k = 2m+1` the shape is forced:* every leg is a zigzag (up, down, up),
  second vertices are the bottom band `[m+1, 3m+1]`, third vertices the
  middle band, first vertices the top band, third lengths the bottom band
  and second lengths the middle band; the blocks are exactly the ordered
  pairs of solutions of `CP(m,0)` (*Observation:* counts 4, 36, 784 for
  `m = 1, 2, 3`, exhaustive).
* *Family F2:* an explicit block with `k = 2m+2` for every `m ≥ 1`
  (legs `(a, b, c)`): `(6m+8−i, m+i, 3m+3+2i)` for `i = 1..m`;
  `(7m+7−j, 2m+2+j, 3m+4+2j)` for `j = 1..m−1`; and three legs
  `(5m+7, 2m+1, 5m+6)`, `(3m+4, 2m+2, 3m+3)`, `(5m+5, 3m+2, 5m+4)`.
* *Hole insertion works for legs of any length* (shift everything above a
  split `T` by the size of the inserted block). For length 3 a split has
  `2k ≤ 3(T − m)`. Since the top of a block is always a split and a block
  with `2m+1` legs exists at every offset, a block exists for every `m` and
  every `k ≥ 2m+1` if and only if one exists for every `m` and
  `2m+1 ≤ k ≤ 16m+7`.
* *Observation:* for `m ≤ 6` and `k ≤ 3m+12` a block exists exactly when
  `k ≥ 2m+1` (exhaustive search and solver). Blocks with a split below the
  top exist (`m = 1`: `k = 6`, `T = 5`), which would shorten the window.
* *Open:* an explicit family for `k = 2m+3` and beyond; a frame that turns a
  range of `k` into one sum-permutation problem, as for length 2; a family
  of blocks with a low split for every `m`.

**Theorem 15.2 (legs of length 3 stack for every odd `k ≥ 2m+1`; Proved).**
For every `m ≥ 0` and every odd `k ≥ 2m+1` there is an explicit top block of
`k` legs of length 3 at offset `m`; for `k ≤ 2m` there is none (Lemma N3).
Also for every even `k ≥ 16m+8`, and for `k = 2m+2` (`m ≥ 1`, family F2) and
`k = 2m+4`. Hence: **if a spider on `m` edges has a valid deal, adding any
odd number `k ≥ 2m+1` of legs of length 3 gives a spider with a valid deal,
hence a graceful spider** (for example one leg of length `m ≥ 1` plus `k` legs
of length 3). Argument: `src/attack2/explore/top3b/REPORT.md` with the
corrections at its end; referees `referee_top3b_AL`, `referee_top3b_AM`,
7 Dec 2026. Literature (read 7 Dec 2026): Bahls, Lake and Wertheim (Involve
3, 2010), Theorem 2 (Classical): a spider with an even number of legs, all
but possibly one of length `m` or `m+1`, is graceful. So the example "one
leg of any length plus an odd number of legs of length 3" was already known
graceful, as was the same with legs of length 2. Their labelling for an odd
number of near-equal legs has centre 0 but is not a valid deal: every second
leg starts with a short edge (in their Figure 1 a leg runs 0, 1, 20, 6, 15;
checked by program, `src/attack2/explore/newshape/own_blw.py`). Not found in
the papers read so far (Gallian's survey, 28th edition 2025, §2.1; this
paper; Shan–Zhong 2026): an odd number of legs of length 3 on top of a base
with two or more other legs. Not read: Jampachon–Nakprasit–Poomsa-ard and
Huamaní et al. (2024–25), which treat further spider families.

* **Family O** (`k = 2m+1+2t`, `m ≥ 0`, `t ≥ 1`; legs `(x1, x2, x3)` outward):

      P1, i = 1..m:      (6m+3+5t−i, m+t+i,     4m+2+3t−i)
      P2, i = 1..m+t−1:  (7m+2+6t−i, 2m+2+2t+i, 5m+1+4t−i)
      Q,  j = 1..t:      (5m+4t+1+j, 2m+2t+2−j, m+j)
      T1:                (7m+6t+2,   2m+2t+2,   5m+4t+1)
      T2:                (7m+6t+3,   2m+t+1,    5m+5t+2)

  P1 and P2 are zigzags sliding one step at a time; Q goes down twice into
  the bottom `t` labels. The labels tile `[m+1, 7m+6t+3]` run by run; the
  second and third lengths are runs in steps of 2 that chain into the two
  parity classes of `[m+1, 5m+4t+1]`, with T2's second length `5m+5t+2`
  filling the one gap among the first labels; `L2 − L3` is `2m+2t+1` (P1, P2,
  T1), `2m−3+4j` (Q), `2m+t+1` (T2). With F1 (`k = 2m+1`) this is every odd
  `k`. Coordinator's check from this table: `m, t ≤ 120`, 14,520 blocks, also
  graceful on the base leg (`src/attack2/explore/newshape/own_famO.py`);
  referees: `m, t ≤ 150`.
* **Even `k ≥ 16m+8`:** F1 at offset `m` (top label `7m+3`) with F1 or O at
  offset `7m+3` on top.
* **`k = 2m+4`** (line L4, every `m ≥ 0`): formulas and interval bookkeeping
  in `top3b/REPORT.md`.
* **Not every `(m, k)` with `k ≥ 2m+1`:** at `m = 0`, `k = 2` there is no
  block (**Fails**, exhaustive).
* **`k = 2m+6`, `2m+8`** (lines L6, L8, every `m ≥ 0`; Proved): formulas in
  `top3b/REPORT.md`, the interval tables are in `referee_top3b_AL/REPORT.md`
  (every run has size `m + c`, `c ≥ 0`, so runs are at worst empty at `m = 0`);
  second referee `referee_top3b_AN`, 7 Dec 2026.
* **Fattening for top blocks (Proved; referees AL, AN):** a top block of `G ≥ 1`
  legs at offset `μ ≥ 0` gives, for every `h ≥ 0` and `w = 2h+1`, a top block
  of `wG` legs at offset `wμ+h` (Theorem 13's map applied leg by leg). With
  the offset-0 deals of Corollary 20.12 this gives `k = (2m+1)G`, `G ≥ 3`.
* **Open:** even `k` with `2m+10 ≤ k ≤ 16m+6` (apart from those lines).
  *Observation* (CP-SAT, `top3b/solved.json`): blocks for every `k` in the
  window at `m = 1, 2`, and even `k ≤ 34` at `m = 3`. Dead ends
  (`top3b/REPORT.md`): layering on the first two labels is impossible (written
  argument), layering on the last two is infeasible in the range tried, a
  CP-type core frame is infeasible at small sizes, and no two-parameter even
  family was found.

**The coin bound: top blocks of legs of any lengths** (Proved;
`src/attack2/explore/topL/REPORT.md` §1 with the corrections at its end;
referees `referee_topL_AD`, `referee_topL_AE`, 7 Dec 2026; not searched in the
literature). Take a top block at offset `m`: `k` legs of lengths `ℓ_i ≥ 1`,
`N = Σℓ_i` edges, labels and lengths both exactly `m+1 … m+N`. Let `E`, `O`
be the numbers of legs of even and of odd length. Then

    2m(N − k) ≤ (k − 1)(N − k) + E·O.

*Proof in the picture.* Every bracket that does not touch the centre puts two
coins on its lower end; every leg puts one coin on its tip. (i) *Coins
balance.* For a bracket `x_{j−1} x_j` not at the centre, length
`= x_{j−1} + x_j − 2·(lower end)`. Summing "label − length" over those
brackets, and using that first labels equal first lengths and that the label
set equals the length set, gives `Σ coins(v)·v = Σ v` over the block's labels.
(ii) *A leg cannot put many coins low.* A label holds at most 4 coins (4 at a
valley, 3 at a tip reached downward, 2 at `x_1` if the leg climbs next), and a
leg of length `ℓ` holds `2ℓ−1` in all, so its `j` lowest labels hold at most
`min(4j, 2ℓ−1)`. (iii) *The ladder.* Hence the `t` lowest labels of the block
hold at most what the *ladder* holds: 4 coins on each of the lowest
`H = (N−k−E)/2` ranks, 3 on the next `E`, 1 on the next `O`, none above.
Coins low means `Σ coins·rank` small, so (i) with `v = m + rank` gives
`m(N−k) ≤ N(N+1)/2 − Σ_ladder coins·rank`, and the right side is
`((k−1)(N−k) + EO)/2`. The decreasing-lengths condition is never used. ∎

Consequences (Proved, same referees):

* **Same parity: `k ≥ 2m+1`.** If all legs have lengths of the same parity
  and some leg has length `≥ 2`, then `EO = 0`, `N > k`, so `k ≥ 2m+1`. This
  holds for `k` legs of any one length `L ≥ 2` (Lemmas N and N3 are `L = 2, 3`)
  and is sharp for every `L` (the stacking block above has `k = 2m+1`; helper's
  check `m, L ≤ 40`, `topL/verify.py`).
* **Mixed parity: `k ≥ 2m+1` Fails.** Smallest (least `m`, then least `N`,
  legs `≥ 2`): `m = 3`, legs `(16,5,10) (14,4,11) (17,8) (15,7) (13,9) (12,6)`,
  `k = 6`; labels and lengths are both `4 … 17`. With all legs `≥ 2` the coin
  bound gives `k ≥ (2+√2)(2m+1)/4 ≈ 0.854(2m+1)` (Proved). *Observation:* the
  integer form of the bound is met by a block of legs of lengths 2 and 3 for
  every `3 ≤ m ≤ 10` (`k = 6, 8, 10, 12, 13, 15, 17, 18`; `topL/sat.py`).
  *Conjecture:* it is met for every `m`.
* **Legs of length 1 allowed:** if some leg has length `≥ 2` then `k ≥ m+1`,
  sharp (the leg `(2m+2, m+1)` and `m` single brackets).
* **Equality** holds exactly for ladder blocks: every leg is a zigzag
  `x_1 > x_2 < x_3 > …`, the valleys are the lowest labels, then the tips of
  even legs, then the tips of odd legs. Every block with `k = 2m+1` legs of
  the same parity is one.
* **Band blocks at `k = 2m+1`** (Proved; argument in
  `src/attack2/explore/referee_band_AF/REPORT.md` with the corrections at its
  end; referees `referee_band_AF`, `referee_band_AG`, 7 Dec 2026). For
  `k = 2m+1` legs of length `L`, call a block a *band block* if each position
  along the legs fills one band of `k` consecutive labels. The bands are then
  forced to be `L, 1, L−1, 2, …` (the band numbers `0, a_1, …, a_L` form a
  graceful path with 0 at an end, and that is unique), the lengths at each
  position fill a band too, and each step between positions is a free choice
  of a solution of `CP(m,0)`. So there are exactly `(#CP(m,0))^{L−1}` band
  blocks. For `L = 2, 3` every block is a band block; for `L ≥ 4` there are
  more (*Observation*, exhaustive: `m = 1`, `L = 4 … 14`: 10, 24, 69, 203,
  617, 1915, 6032, 19122, 61400, 198144, 644810 blocks against `2^{L−1}`;
  `referee_band_AF/bandenum.cpp`). No formula for the total is known.
* *Observation* (`topL/tbl.cpp`, exhaustive): for `L = 4 … 8`, `m ≤ 3`, a
  block of `k` legs of length `L` exists for every `2m+1 ≤ k ≤ 2m+6`.

**Mixed legs below `2m+1`: an explicit family** (Proved;
`src/attack2/explore/mix23/REPORT.md` with the corrections at its end;
referees `referee_mix23_AH`, `referee_mix23_AI`, 7 Dec 2026; not searched in
the literature).

* **Family Rot3.** For `m ≥ 3` and `⌈(6m+3)/7⌉ ≤ n ≤ m` there is an explicit
  top block at offset `m` with `n` legs of length 2 and `n` legs of length 3.
  With `E = O = n` the coin bound reads exactly `7n ≥ 6m+3`, so for `n ≤ m`
  such a block exists **if and only if** `7n ≥ 6m+3`. In ranks (label − `m`),
  with `p = 4n−2m−1`, `q = 2n−p`, `μ = 4n−3m−1`, `d_r(x) = 2x mod r` taken in
  `[1,r]`, and `π` a permutation of `[1,n]` with distinct sums in the window
  of `CP(h,0)` (`n = 2h+1`) or `CP(h,1)` (`n = 2h`): the low ranks `[1,2n]`
  are the second labels; rank `x ≤ p` gets first label `5n−p+d_p(x)`, rank
  `p+y` gets `3n+d_q(y)`; the ranks `v_i = i+π(i)+μ−n−1` are the valleys of
  the length-3 legs, with tips `2n+i`. The two doubling rotations give two
  intervals of lengths, the valley-to-tip steps the interval between them.
  Coordinator's check from these formulas: all 474 admissible `(m,n)`,
  `m ≤ 80`, also graceful on the base leg `0, m, 1, …`
  (`src/attack2/explore/newshape/own_rot3.py`); both referees: 6,493 blocks,
  `m ≤ 300`.
* **Corollary.** For every `m ≥ 3` some mixed block has at most `2m` legs
  (`k = 2⌈(6m+3)/7⌉`, about `6/7` of `2m+1`, against the bound `0.854`). So
  any spider with a deal on `m ≥ 3` edges, plus `n` legs of length 2 and `n`
  of length 3 with `⌈(6m+3)/7⌉ ≤ n ≤ m`, has a deal and is graceful.
* **The lift.** A block of legs of lengths 2 and 3 is *in frame Φ* if its first
  labels are the top `k` ranks, the tips of its length-3 legs the next `O`
  ranks, and every valley has rank `≤ k−m`. From a frame-Φ block at
  `(m', E', O')`, `R' = E'+2O'`, an explicit construction (one doubling
  rotation, two interleaved combs) gives a frame-Φ block at
  `(2R'+m'−1, E'+2R'−1, O'+R'+m')`; it keeps `E − m`.
* **Exactly on the coin bound.** Write `c(m) = ⌈(2+√2)(2m+1)/4⌉`, the least
  `k` the coin bound allows for legs `≥ 2`. If a frame-Φ block at offset
  `m ≥ 1` has `k = c(m)` legs and `E − m ≤ 2`, so does its lift. From four
  small blocks this gives blocks with exactly `c(m)` legs for
  `m = 3, 20, 119, 696, …`; `8, 49, 288, …`; `13, 78, 457, …`;
  `18, 107, 626, …`; at these offsets `c(m)` is the exact minimum.
  *Observation:* a frame-Φ block with `c(m)` legs exists for every
  `3 ≤ m ≤ 40` (CP-SAT, `mix23/framescan_opt.out`). *Conjecture:* for every
  `m ≥ 3`.
* **The coin bound is not the only obstruction** (*Observation*, exhaustive,
  `src/attack2/explore/newshape/own_exceptions.py`): at `k = 2m+1` a short leg
  beside long ones can fail although the bound allows it. `m = 1`, `k = 3`,
  `N ≤ 24`: 68 of the 274 allowed multisets have no block, among them every
  multiset containing a leg of length 2 once `N ≥ 18`. `m = 2`, `k = 5`,
  `N ≤ 20`: 3 of 113 (`(2,2,2,2,b)`, `b = 10, 11, 12`). None among the allowed
  multisets at `(m,k,N ≤) = (1,4,22), (3,6,20), (3,7,21), (4,8,22)`.

**Explicit rules for two more spider families** (written arguments exist in
`src/rules/…`; each was re-implemented and confirmed by a referee on the
ranges shown; the referees judged the arguments free of errors but with gaps
of exposition, so they are recorded here as *verified with a written
argument*, not as Proved in the sense of `CLAUDE.md`).

* *All legs of length 2* (**Proved**, 7 Dec: argument in
  `src/rules/len2/REPORT.txt`, with the cap-by-cap hand bookkeeping for general
  `n` and an `n`-free symbolic check in `src/attack2/referee_len2_GG/REPORT.md`;
  referees `_GG`, `_HH`: no gap; the finite part is eight stored small tables,
  each machine-checked). A recursive rule with no search gives a valid deal
  for every number of legs `k`: a zigzag deal when `k ≡ 0, 1 (mod 3)`, and a
  deal with exactly one leg moving up twice when `k ≡ 2 (mod 3)`, where
  Lemma 11 shows a zigzag deal is impossible. Confirmed for every `k ≤ 6000`
  and spot-checked to `k = 2,000,006` (`src/rules/len2/rule.py`, argument in `REPORT.txt` there).
* *One long leg and `k` legs of length 2.* An explicit rule covers every `k`
  and every long-leg length `r` with `r + k ≡ 1 (mod 3)` above a small
  threshold, and every `r ≥ 2k` when `3 | k`. Confirmed for all `k ≤ 330`,
  `r ≤ 1500` (`src/rules/twolens/rule.py`, `PROOF.txt`).

**Steps that do not work** (from the same run, exhaustive over all valid
deals of spiders with up to 13–16 edges): lengthening one leg by one,
lengthening every leg by one or two, adding one leg of length 2, adding two
legs of length 2. Each fails for some small deal; the smallest failures are
listed in `src/rules/induct/PROOF.txt`.

**Novelty.** Read only as a statement about gracefulness, Theorem 13 is
the identical-copies case of J. R. Bell and D. F. Cummins, "Graceful
pairings", Australas. J. Combin. 75 (2019) 343–356, Theorem 3.1, with the
same pairing (their Lemma 2.2 is `δ`). What is ours is that the labelling
built is a growth placement anchored at the root
(`src/attack2/explore/lit4/REPORT.md`). Whether the spider families
above are new as graceful trees has not been checked against the literature:
equal-leg spiders are known to be graceful (Bahls–Lake–Wertheim), spiders
with legs of two very different lengths in general are not.

**Diameter 4: the classical chain labelling is buildable (Theorem CH).** (**Proved**; argument
`src/attack2/explore/transfer2/PROOF.txt`; referees `referee_CH_A`, `referee_CH_B` found no gap.) Take a diameter-4 tree whose
centre `c` has odd degree, `c` at 0, centre neighbours at `n, 1, n−1, 2, …` (arms outermost), and let each arm vertex keep any
subset of the pool and pass on a remainder symmetric about the next transfer centre (the alternating transfer chain used for
diameter 4 by Zhao 1989 and Hrnčiar–Haviar 2001; that their exact choices lie in this class was not checked against the
papers). Then the labelling is buildable with `c` at 0: remove arm leaves in increasing `K(z) = |r_z − (n − τ_z)/2|`, where
`r_z` is the leaf's bracket length and `τ_z` the step at which it was kept. The proof is the band lemma plus the fact that
the pool's centre of symmetry drops by ½ each step. Not covered: even centre degree; placements halfway through moving a pool
(Observation only, `explore/transfer/inter.out`). *Fails*: "a pair transfer keeps buildability" (m = 7:
`0-7 1-7 2-7 3-4 3-6 3-7 5-7`, move 2 and 5 from 7 to 0). *Observation*: diameter-5 chain labellings (a reconstruction) were
buildable for 100 of 100 random trees on 40–97 vertices (`explore/transfer/REPORT.md`).

**Two leaves at once (move D).** Insert two new points on the rail together and hang one new leaf on each.
*Lemma IC2* (**Proved**; `src/attack2/explore/legmove/PROOF_IC2.txt`; referees `referee_ic2_A`, `referee_ic2_B` each wrote
the argument out independently and found no gap in the statement): give each old bracket the number 0, 1 or 2 of new points
it straddles and read these numbers by length, `1..m`. The stretched lengths are all different exactly when the word is
`0^a (1 | 20)* 2^b`; the two free lengths are then `a+1` and `m−b+2`, and the two new brackets must take them (either way
round). Lemma IC is the one-point case `0^a 1^b`. *Corollary* (**Proved**, same file): a D move using an end gap is two
single-leaf insertions in a row, so every D move that is not is interior–interior.
*Pendant pair, move P* (follows from parts (a), (b) of Lemma IC2; addendum (c′) in the same file, not separately refereed;
brute force `src/attack2/explore/gog/pcheck.py`, all placements `m ≤ 7`): join the two new points to each other and one of
them to an old vertex. Graceful exactly when the word is `0^a (1 | 20)* 2^b` and the two new brackets have lengths `a+1`
and `m−b+2`. So "open two labels, add any two new vertices" has one rule. *Observation* (the 5 trees): L + D + one P builds
each of S(5,20,26), S(6,14,33), S(6,15,32), S(5,16,33), S(6,15,33) (`src/attack2/explore/thirdmove/min_LDP_five.out`).
*Observation* (`src/attack2/explore/gog/ldp.py`, all placements `m ≤ 10`): P rescues 6/24, 68/306, 590/3218 of the
placements with no leaf-only build at `m = 7, 8, 9`. *Observation* (all trees `n ≤ 11`): using only L + D-buildable
placements, 0 can be put on every vertex of every tree except at most one vertex orbit; trees with an exception number
1, 1, 3, 3, 6, 7 at `n = 6..11` (with P: 1, 1, 3, 3, 5, 6; with all graceful labellings 1, 1, 3, 3, 4, 5, matching
Van Bussel 2004, Table 2, **Classical**).
*Observation* (`explore/legmove`, `lfind.cpp`, replayed by `verify.py`): D alone builds every tree on `n ≤ 17` from one edge
(`n` even) or the path 0–2–1 (`n` odd), including the 1,514 trees on 12–17 vertices with no buildable placement. Samples of
16 trees: thin `n = 30, 40, 50` 16 each, thin `n = 100` 9 (search cap), uniform 40 16, leafy 50 16, leafy 80 15.
"D alone builds every tree from one edge or 0–2–1" **Fails**: the spider S(6,13,20) (n = 40) has no D-only build
(two independent exhaustive searches, `src/attack2/explore/dmove/dfind.cpp`, `dexh.cpp`); smallest failing 3-leg spider, other
families not searched for smaller ones; ten more at n = 50 and S(7,75,17) at n = 100. With single-leaf insertion allowed too
(L + D) S(6,13,20) and the ten n = 50 spiders are built. **Observation** (all 4,490 three-leg spiders, 5 ≤ n ≤ 55, searched
to exhaustion, `src/attack2/explore/dmove2/D_5_55_verdicts.txt`): 138 have no D-only build, the first at n = 40, 26 at n = 55; every one has
shortest leg 4..9 and the other two gaps ≥ 6 and ≥ 5; every spider with two legs differing by at most 4 has a D-only build (explicit labellings for
differences 0–3 in `dmove2/blockrule.py`, replayed to n ≈ 1,000; argument in `dmove2/PROOF.txt`, unrefereed). The least number of L steps in an
L + D build of the failures grows with n (65 need 1–2, 49 need 3–4, 19 need 5–8, 5 have none found with ≤ 8), so no recipe with a bounded number of L steps
covers three-leg spiders in this range. "Every tree is built from one edge by L and D moves" **Fails**: the spider S(5,20,26) (n = 52) has no L + D build from any edge
(exhaustive search over all L moves and all D moves at every gap pair, `src/attack2/explore/search2/ldsearch.cpp` with `EXACT=1`; an independently written exhaustive search with exact state keys
and a second, naive move generator agrees, `src/attack2/explore/referee_ld_spiders/`; both programs match a brute-force enumeration on 36 trees with 8–10 vertices). Among the 138 three-leg spiders
on n ≤ 55 with no D-only build, exactly five have no L + D build: S(5,20,26), S(6,14,33), S(6,15,32), S(5,16,33), S(6,15,33); the other 133 builds replay from the definitions
(`search2/verify_chain.py`). S(5,20,26) is the smallest among three-leg spiders; other families were not searched for a smaller one. Spiders are graceful (classical), so this limits the
insertion method, not the conjecture. **Proved** (`src/attack2/explore/dmove3/PROOF.txt`; referees `referee_dmove3_A`, `referee_dmove3_B` found no gap):
*Theorem A* — if `T` is gracefully labelled on `0..t` with `v` at label `t`, and the placement "`T` raised by 1 plus a leaf
0 on `v`" is built by D moves, then so is `T` with two legs of `b` and `b+1` vertices attached at `v` (block zigzag; the two
tips come off together, `b` more D moves). *Theorem B* — every spider S(a, b, b+1) is built by D moves alone from 0–1, 0–2–1
or 2–0–1, in `b + ⌊a/2⌋` moves. Also S(a, b, b) for `b` odd, S(a, b, b+2) for `b` even, S(1, x, b, b+1), and
S(1,…,1, b, b+1). The labelling is Rosa's zigzag slotted into a path labelling (classical device; whether it is the
Huang–Kotzig–Rosa spider labelling was not checked). Theorem A cannot be applied twice (the centre is not at the top label).
Uncovered three-leg spiders start at S(2,2,2);
every spider failure seen has no two legs differing by 1. Paths: Rosa's zigzag minus both ends is the mirrored zigzag, so
paths are D-buildable, each step splitting into two single insertions (`dmove/pathrule.py`; written, unrefereed).
The statement "L + D from one edge builds every tree", which would have implied the Graceful Tree Conjecture, **Fails** at S(5,20,26), n = 52 (above). Literature
(`src/attack2/explore/lit8/REPORT.md`): not found in Gallian's survey (29th ed., trees section), Edwards–Howard, Superdock, Van Bussel or
2015–2026 arXiv. The one-leaf operation itself (open a gap, shift larger labels, add a leaf) is in print: Dagal–Hugo,
arXiv:2105.01514 (Algorithm 3.1, no gracefulness result), and MathWorld "Graceful Tree Conjecture" credits it to E. Pegg Jr.
(2026) with a one-step check through order 22; neither states a chain of steps with free choice of leaf, one or two at a time. No analogue of the conveyor (Lemma C) is known for D: feeding the
same two leaves again works in 2,064 of 4,652 two-gap moves at `m ≤ 6`.
*Fails*: subdividing an edge with the new point inside its bracket (never graceful; `m ≤ 7` and a hand argument);
"L + pendant 2-path" builds 14 of 16 thin trees at `n = 30` with 2 provably impossible.

## 16. Results of the nine-line panel

A multi-agent run attacked the problem along nine independent lines. Every
claim was then given to two referees who had not seen the claimant's code: one
re-implemented the statement from the definitions and tried to break it, one
read the proof line by line. What follows is what survived both, in the
author's summary; the full statements, proofs, programs and verdicts are in
`src/attack/<line>/REPORT.txt`, `src/attack/<line>/` and
`src/attack/REFEREE_VERDICTS.json`. "Proved" below means: a complete written
argument in the cited file, judged complete by the proof referee and
confirmed by brute force by the other. None of this proves the Graceful Tree
Conjecture or Conjecture B.

**Slides (the original picture).**

* *Proved: Conjecture A holds for every spider with legs of length at most
  2.* An explicit placement of the spider with `a` legs of length 2 and `b`
  leaves is reached from the star by an explicit sequence of legal right
  slides. This is the first family beyond caterpillars for which a slide route
  is proved (`src/attack/slides`).
* *Proved: what freezes a bracket.* A bracket of length at least 2 with a leaf
  at one foot has no legal slide; a bracket of length 1 with a leaf foot has
  exactly one. An explicit two-element island exists for every `n ≥ 7`.
* *Proved (Lemma NC, `src/attack2/explore/gog/NONCROSSING.md`): a placement with no two brackets crossing is built
  one leaf at a time.* If no two brackets cross, then label 0 or label `m` is a leaf on the longest bracket, and
  deleting it leaves a non-crossing graceful placement; so every such placement comes from the single edge by end
  insertions (the classical sprouting step, Rosa 1967). *Classical* (Kotzig, Congr. Numer. 44 (1984)
  197–219: Lemma 1 is this leaf step, Theorem 6 gives the count, Remark 3 the caterpillars; our check `m ≤ 9`):
  there are exactly `2^(m−1)` of them and each draws a caterpillar. The converse fails: crossing placements can also be
  built one leaf at a time (2,148 level-1 placements at `m = 9`, 256 non-crossing).
* *Fails:* "every tree shape is drawn by a placement with no legal left
  slide" is false at `n = 4, 6, 8, 12` (one shape missing each time).
* *Observation (`n ≤ 13`):* allowing two brackets to slide at once makes all
  tree placements one island.

**Explicit builds for trees of diameter 4.**

* *Proved:* closed-form growth placements, with no search, for (i) every tree
  made of a centre joined to three stars, and (ii) every tree made of a centre
  joined to `d` stars with `a` leaves each and one more star with at least
  `d − 1` leaves (`src/attack/gamestrategy`).
* *Conjecture (checked for every diameter-4 tree with `n ≤ 26`):* every
  diameter-4 tree has a growth placement of one specific shape, with a largest
  star's centre at the end label ("all-up comb").

**Induction by clean cuts.**

* *Proved:* the clean leaf of Lemma 8 generalises to a *clean set* of labels:
  deleting a clean set leaves a growth placement; disjoint clean sets stay
  clean, so deletions commute; peeling clean leaves in any order ends at the
  same placement. A placement in which every leaf is clean is a staircase.
* *Fails: no bounded step size.* Let `C(K)` be the placements that can be
  dismantled by clean sets of size at most `K`. For each `K ≤ 5` some
  three-legged spider has growth placements but none in `C(K)`; the step
  needed for three legs of length `L = 1..9` is 1, 2, 3, 2, 2, 5, 3, 6, 6. So
  the gap-insertion induction of sections 9–10 needs unboundedly large steps
  (`src/attack/cutinduction`).

**Anchors.**

* *Fails:* "every vertex of degree ≥ 4 is an anchor" (see section 7); by
  search the same family gives non-anchors of every degree from 2 to 9
  (superseded by a written argument for every degree, section 19).
* *Proved here, but the non-anchor half is Classical: non-anchors are arithmetic.*
  (The arithmetic is that of Van Bussel's criterion for 0-centred graceful
  trees of diameter 4, *Discrete Math.* 277 (2004) 193–218, known here only
  through a restatement; what is added is that the labelings can be growth
  labelings.) For the tree "path `c₁ – v – c₂` with
  `p` leaves on `c₁` and `q` on `c₂`", `v` is an anchor exactly when a stated
  divisibility condition on `m = p + q + 2` holds; in particular, if `m` is
  prime and `p, q ≥ 1`, `v` is never an anchor. A similar exact rule holds for
  a second family. This explains why no structural pattern was found in
  section 7 (`src/attack/anchors/PROOFS.txt`).
* *Proved:* any vertex becomes an anchor once enough leaves are attached to
  it, with an explicit (large) bound.
* *Proved (path anchors):* the vertex at distance 2 from the end of a path
  with `m` edges is an anchor when `m = 3s+2`, `5s+4` or `7s+3`; with the
  pendant-path step of section 13 this gives growth placements for the
  three-legged spiders `S(a, 2, c)` for those `a` and every `c`
  (`src/attack/polynomial`). *Conjecture (checked `15 ≤ m ≤ 2500`):* these
  congruences are exactly the cases.

**Composition** (extending Theorem 13; `src/attack/composition`).

* *Proved (core fattening):* the copies in Theorem 13 need not be glued at
  the root: the branches hanging off any subtree containing the root may be
  multiplied `2m + 1` times, including gluing `2m + 1` copies of a
  growth-placed tree along its top bracket.
* *Proved (mixed bunch):* the `2m + 1` copies may be different trees, equal
  in pairs, under stated conditions.
* *Observation (all trees `S` with at most 14 vertices):* in the corona of
  `S` (one new leaf on every vertex) every vertex of `S` is an anchor.

**Where a counterexample to Conjecture B cannot be.**

* *Proved (with a finite computer check):* if a tree has a vertex `v` such
  that removing the leaves at `v` leaves at most 20 vertices, it has a growth
  placement (every rooted tree on at most 20 vertices was checked, then
  Lemma 6).
* *Observation:* about 1.15 million structured trees with `26 ≤ n ≤ 70`
  (all diameter-4 trees to `n = 42`, all diameter-5 trees to `n = 32`,
  symmetric and spider families to `n = 70`) all have growth placements. No
  counterexample was found (`src/attack/counterexample`).

**One spare label.**

* *Proved:* for every tree and every root there is a labeling with distinct
  edge lengths decreasing away from the root that uses labels up to `2n − 2`. (Known and weaker than what is in print: Van Bussel's 2002
  level labelling, in the form given by Okechukwu, arXiv:2611.01340, uses
  fewer labels.)
* *Observation (every tree with `n ≤ 23`, every vertex; extended from 18 in section 19):* with just one spare
  label (`n + 1` labels for `n` vertices) **every** vertex can be the root.
  The anchor obstructions of section 7 disappear completely with one extra
  label (`src/attack/asymptotic`).
* The published probabilistic methods do not adapt directly: fixing the order
  in which edge lengths are used removes the randomness they rely on. A
  one-pass random longest-first process needs about 6–10% spare labels.

**Signs.** *Proved:* for a fixed rooted tree and a fixed order of lengths, two
different valid sign choices must differ in at least two places; for `n ≤ 9`
the valid sign choice is unique (`src/attack/polynomial`).

**Independent re-verification** (`src/attack/reverify`): new programs written
without reading this repository's solvers, including a SAT formulation,
reproduce every number checked in sections 4, 7, 11, 12 and 13 (growth
placements for all trees with `n ≤ 22` under the three-run rule; the skip
tables; the failing trees at 9, 10, 16 and 22 vertices; anchors; Conjecture S
to `n = 31`), with one exception, corrected above: the "one skipped cell on
each side" row.

**What changes.** Three things recorded earlier in this file were wrong or
too optimistic and are now corrected: the degree-4 anchor observation, the
"one on each side" row, and the hope that the clean-cut induction might work
with bounded steps. On the positive side there are now explicit, search-free
growth placements for several infinite families that are not caterpillars,
and the first proved slide routes beyond caterpillars. The conjecture itself
is no closer to proved; what has improved is the map of which approaches are
dead and which statements are sharp.

## 17. Checking

The statements marked proved in sections 2 and 7–9 were re-checked by an
independent pass that tested each one by brute force from the definitions in
section 1 (all placements up to `n = 8..10`, every tree and leaf up to
`n = 12` for the leaf rule). It found no false theorem; it found a wrong
exponent, an under-specified condition in Lemma 8, a false summary sentence
and several unbounded claims, all corrected in this version. At that time the
exhaustive runs for `n ≥ 14` rested on the programs in `src/` alone.

They have since been re-implemented three times, by sessions that did not
read the solvers in `src/`:

* `verify/` (Python reference, Rust searcher, separate certificate checker,
  SAT): a growth placement, checked from the definition, for every tree on
  `n ≤ 25` vertices; the run, skip, anchor, spider and slide tables of
  sections 4, 7, 11, 12, 13 at the sizes listed in `verify/REPORT.md`. Every
  number checked agrees. It found one sentence that was too narrow (the
  shapes of the two-run failures, section 11, corrected), one that was weaker
  than the truth (the 22-vertex tree has a two-run placement) and one loose
  phrase in the section 13 table (corrected). Its tree lists come from
  `networkx`, as do this repository's for `growsolve`; `runsolve_gen` uses the
  separate generator `src/treegen.h`, and the totals agree.
* `src/attack/reverify/` and its two referees (`src/attack/referee_reverify_*`):
  growth placements and the three-run rule for all trees on `n ≤ 22`, the skip
  tables, Conjecture S for `n ≤ 31`. Agreement everywhere except the "one on
  each side" row of section 11, corrected there.
* Sections 9 and 10 (clean cuts, gap splits) have **not** been independently
  re-implemented.

The `n = 26` three-run run (`results/counterexample-hunt/REPORT.md` section 7)
rests on `src/runsolve_gen.cpp` alone.

## 18. Two further reports (not yet refereed)

These came from separate sessions. Their reports are in the repository; their
proofs have been read by one author only, so by the rule in `CLAUDE.md` they
are listed here as *argued*, not as Proved.

**Counterexample hunt** (`results/counterexample-hunt/REPORT.md`). Nothing
found.

* *Observation (`n = 26`):* all 279,793,450 trees have a three-run growth
  placement.
* *Observation:* a growth placement was found and re-checked for each of
  92,409 structured trees with `26 ≤ n ≤ 70` (equal and two-length spiders,
  `k` copies of every rooted tree on up to 9 vertices round a centre,
  spherically symmetric trees, coronas, relatives of the 22-vertex tree).
* *Observation (`n ≤ 16`, exact counts):* the non-caterpillar with the fewest
  growth placements has 6, 10, 14, 8, 14, 16, 18, 18, 24, 28 of them for
  `n = 7..16`. From `n = 11` it is (except at 13) the tree H(m): a centre with
  two legs of length 2 and one neighbour carrying `m` leaves. Its count is
  52 at `n = 26` and 270 at `n = 70`; it is not monotone, and on this range
  shows no downward trend. H(m) has a growth placement for every `m` by
  Lemma 6.
* *Observation (`n ≤ 16`):* non-anchors number 4, 6, 11, 19, 21, 37, 54, 84,
  117, 154 for `n = 7..16`, a falling share of all vertices; only `S(3,3,3)`
  has half its vertices non-anchors. A counterexample to Conjecture B would
  need every vertex to be a non-anchor.

**Composition rules** (`results/composition/REPORT.md`). Rules that build a
growth placement from smaller ones, each with a short written argument and a
brute-force check:

* *transplant:* the last `k` brackets of one growth placement can be moved
  under the first brackets of another when the patterns of used cells agree
  (this is Lemma 10 read backwards: whether a bracket may be placed depends
  only on which cells are used);
* *run filling* and *nesting at a clean cut*, which contain Lemma 6, the
  gluing statement of section 7 and Lemma 8;
* *block designs:* multiply all lengths by `t` and fill the freed residues
  with leaves.
* *Observation (`n ≤ 16`):* starting from staircases, complement, transplant
  and block designs together reach a growth placement of every tree. The
  report's own caution applies: transplant recombines placements that already
  exist, so this does not say how to label a given tree.
* *Fails:* "identify (or join by an edge) an anchor of one tree with an
  anchor of another and the result is anchored there", smallest failure
  `n = 6`.

## 19. Second panel: provenance corrections and new results

Six further lines of work, each checked by two referees (one trying to break
each claim by its own programs, one reading every proof), then a critic. The
full statements and proofs are in `src/attack2/<line>/REPORT.txt`; the
referees' programs are in `src/attack2/referee_*`. **Nothing here proves the
Graceful Tree Conjecture or Conjecture B.**

### What was already in print

Found by a literature search (web only; several primary sources could not be
opened and are marked in `src/attack2/literature/REPORT.txt`).

* **Conjecture B is Horton's edge search conjecture (2003)**, verified by
  Horton for `n ≤ 29`. A **Conjecture**, and Horton's; see section 3.
* *Opened 6 Dec (PDFs supplied by the author), confirming credits given
  elsewhere in this file:* Nowakowski and Whitehead, *Ordered graceful
  labellings of the 2-star* (Discrete Math. 233 (2001)): "ordered" means
  every vertex is a local maximum or minimum (Cahit's "solid graceful";
  the same notion as oriented graceful and Van Bussel's locally bipartite),
  not an order on the edges; the paper counts such labellings of spiders
  with legs of length 2 and the centre at the lowest label, using Skolem
  sequences. Guyer, MSc thesis, Duquesne 2016: describes Horton's search
  (root at 0, edge labels in decreasing order) and Fang's refinement, and
  states no conjecture or theorem about it. Cahit and Cahit, Inform.
  Process. Lett. 3 (1975): caterpillars ("string trees") by an explicit
  algorithm; the scan is too poor to check Horton's remark on it line by
  line. Billey, Jockusch and Stanley 1993, Theorem 2.1 and the note after
  it: 321-avoiding permutations correspond to skew shapes (credit in
  Lemma 21.11 stands). Linek 2001: `{1, …, 2n+3} ∖ {p}` splits into
  differences `1, 3, …, 2n+1` exactly when `p` is odd and `(n, p) ≠ (1, 3)`
  (credit in Theorem 22.25 stands).
* The arithmetic rule for the middle vertex of a double hub (section 16) is
  Van Bussel's 2004 criterion. Classical for the non-anchor half.
* The `2n − 2` bound of section 16 is weaker than a known labelling.
* The gluing statement of section 7 is Huang–Kotzig–Rosa 1982 as a statement
  about graceful labelings.
* Spiders: beyond the results cited in section 5 there is a non-refereed 2026
  preprint on six legs. The published centre-0 spider labelings re-implemented
  here are not deals (Observation).
* *Observation:* an anchor is a stronger notion than "can carry label 0": the
  three middle vertices of the path on 7 vertices can carry 0 in a graceful
  labeling but are not anchors.
* Not found in print by this search: slides and the slide graph, Conjecture
  A, Theorems 9 and 13, the composition theorems, Conjecture B3, Lemmas 10 and 12 (Lemma 11 is Nowakowski–Whitehead 2001, see §12),
  the second arithmetic anchor rule, the one-spare observation, deals. "Not
  found" is not a claim of novelty.
* The published verification record for the Graceful Tree Conjecture is 35
  vertices (Fang 2010). The conjecture is treated as open; one 2024 preprint
  that claimed it as a consequence was withdrawn in September 2026.

### One spare label (`src/attack2/spare`)

`n + 1` labels for `n` vertices, lengths decreasing away from the root.

* *Observation (all trees, `n ≤ 23`):* every vertex of every tree can be the
  root; 341,045,702 (tree, vertex) pairs at `n = 23`. Independently re-run
  only for `n ≤ 20`.
* *Proved:* one spare label suffices for the middle vertex of every double
  hub, for the second arithmetic family of section 16, and for the 24-vertex
  tree of section 7 and its whole family. So every known arithmetic
  obstruction to being an anchor disappears with one spare label. The
  mechanism: with exact labels a chain of forced moves closes on itself, which
  forces a divisibility; one spare cell cuts the chain.
* *Proved:* every vertex of every path outside one case. The case, open: both
  arms of length ≡ 3 (mod 4), the shorter at least 83 (*Observation* there for
  `n ≤ 331`).
* *Conjecture S1:* every vertex of every tree can be the root with one spare
  label. Its relation to Rosa's "nearly graceful" labelings has not been
  checked.
* *No bridge to Conjecture B was found.* S1 gives no control over where the
  spare cell falls. *Fails:* "every leaf can be the one hung by the length-1
  bracket", smallest counterexample `S(2,2,1)` on 6 vertices.

### Non-anchors of every degree (`src/attack2/lfamily`)

`L(l; p, q)`: a vertex `v` with `l` leaf neighbours and one more neighbour
`c`; `c` has two further neighbours carrying `p` and `q` leaves.

* *Proved:* for `p` even, `q` odd, `p < q`: `v` is an anchor exactly when
  `l ≥ p/2`. Hence there are non-anchors of every degree ≥ 2. The smallest
  instance is `L(0; 2, 3)` on 9 vertices.
* *Observation (`n ≤ 23`):* every vertex of degree ≥ 4 is an anchor, and every
  tree has an anchor of maximum degree. At `n = 24` the only non-anchor of
  degree ≥ 4 is `v` in `L(3; 8, 9)`.
* *Dead end:* longest-first depth-first search is not a reliable decision
  procedure on these trees at `n = 24`; a SAT formulation is.

### Trees of diameter 4 (`src/attack2/comb`)

* *Observation:* an all-up comb exists for every multiset of hub sizes
  covering all diameter-4 trees with `n ≤ 44` (63,218 certificates, re-checked
  by both referees with their own checkers).
* *Proved:* explicit all-up combs for paired hubs, "caravans", and (using the
  classical existence of Skolem and related sequences, taken from secondary
  sources) for all hubs of size 1 and all hubs of size 2.
* *Conjecture:* every tree of diameter 4 has an all-up comb. The smallest
  diameter-4 trees covered by no closed-form rule here have 12 vertices.
* *Fails:* mirror-symmetric combs are not universal; smallest counterexample
  hub sizes `(1,1)`, 7 vertices.
* The comparison with Hrnčiar–Haviar 2001 in that report rests on secondary
  sources and should not be relied on.

### Composition rules (`src/attack2/comprules`)

The rules of `results/composition/REPORT.md` (section 18), now refereed.

* *Proved:* rules T (transplant), P (run filling), N (nesting), B (block
  designs), D (mirror windows), with the wording fixes listed in the report.
* *Observation (`n ≤ 19`, extended from 16):* complement, transplant and block
  designs, started from staircases, reach every tree. Referees re-ran only
  `n ≤ 11`.
* *Fails:* "complement, transplant and mirror windows reach every tree on
  `n ≤ 12`" (stated in `results/composition/REPORT.md`): 105 of 106 at
  `n = 10`.
* *Observation, negative:* no combination of these rules with Theorem 13 was
  found that gives a labelling recipe for trees made only of equal branches.

### Folds: how irregular is a build? (`src/attack2/folds`)

Call a step of a longest-first build *plain* if it is a staircase step (the
bracket reaches across the unused run to its far end), and let the *tidiness*
of a tree be the least number of non-plain steps over all its builds.

* *Proved:* tidiness is 0 exactly for caterpillars.
* *Proved (counting):* most trees on `n` vertices need at least about
  `c·n / ln n` non-plain steps for a constant `c < 0.195`. So "a staircase
  plus a bounded number of exceptions" cannot describe all trees.
* *Observation (all trees, `n ≤ 18`):* the largest tidiness is
  1, 1, 1, 2, 2, 2, 2, 3, 3, 4, 4, 4 for `n = 7..18`; no simple invariant of
  the tree tested (leaves, branch vertices, and others) predicts it.
* *Conjecture F33 (checked for all trees `n ≤ 22`, re-run to 20):* every tree
  has a build in which the unused cells are always one run plus single-cell
  holes, and every step either places at an end of the run, skips one cell
  from an end, or fills a hole: at most 12 choices per step. Twenty
  large symmetric trees (66–99 vertices: stems ending in hubs, and the
  spherically symmetric trees (4,4,4) and (9,9)) hit the search cap and are
  undecided; they are possible counterexamples. Three smaller ones that the
  referee's search had left undecided — spherically symmetric (4,12), (6,8)
  and (4,13), on 53, 55 and 57 vertices — do have such a build: a SAT search
  (`src/attack2/f33sat/f33sat.py sph 4 12`, etc.; one to two hours each)
  found one, and each was re-checked by the folds line's own rule checker.
  The same search did not finish on the 66-vertex tree (5 stems of length 2
  ending in hubs of 11) in two hours.
  *Update, 6 Dec:* seven of the twenty now have such a build and are no
  longer undecided: `S(5,2,11)`, `S(5,2,12)`, `S(6,2,14)`, `S(7,2,11)`,
  `S(7,2,12)`, `S(8,2,10)` and 8 stems of length 1 with hubs of 11
  (certificates in `src/attack2/f33sat/found/stems_*.txt`, each re-checked
  by the folds rule checker on a separately built tree; search:
  `src/attack2/explore/rule33/`). Thirteen remain undecided. The explicit
  builds of §20 mostly do *not* obey this rule: only the three-stem builds
  (Theorem 20.3 `J = 3`, Rule U, Rule E; **Observation**, `M ≤ 200`) and
  their one-more-stem versions do; every other §20 family breaks at its
  first mid–hub bracket (`J ≤ 40`, `M ≤ 30`). So F33 and the hub-set rule
  are different ways of building the same trees.
* *Fails:* tighter vocabularies, smallest counterexamples at `n = 10`
  (`S(3,3,3)`), 14 and 18; details and the tie-break convention in the
  report.
* *Observation:* the figure "about 60% of steps are not plain", measured
  earlier with `src/fold_stats.py` on a randomised solver's builds, was an
  artefact of that solver.

## 20. Stems ending in hubs: one tiling builds every hub size

**Result.** For the trees "a centre with `J` stems, each stem a vertex
followed by a hub carrying `M` leaves", a growth placement with the centre at
label 0 can be read off a tiling of the cells `1..2J` by one bracket of each
length `1..J`: the tiling fixes the hubs and their first leaves, and every hub
then deals every `J`-th label upward. One tiling serves every `M ≥ 1`. This
gives growth placements for `J = 3, 4, 5, 6, 7, 9, 12, 13` stems and, by
adding one stem, for `J + 1` stems as well, for every hub size. (Later, Corollary 20.12 below covers **every** `J ≥ 3`.)

Write `S(J,2,M)` for the tree: centre `c`, *mids* `x_1..x_J` joined to `c`,
*hubs* `h_i` joined to `x_i`, and `M` leaves on each hub. It has
`m = J(M+2)` edges. As graceful trees these are **Classical** (banana trees
with equal stars: Sethuraman and Jesintha 2009; symmetrical trees: Bermond
and Sotteau 1976), and graceful labellings with the centre at 0 are in print
(Rofa 2023). What is below is the growth (Horton edge-search) property, which
a literature check (`src/attack2/explore/literature/REPORT.md`, 5 Dec 2026)
did not find for these trees; the Jesintha–Sethuraman 2011 paper, opened
6 Dec, labels them with a method that does not give a growth placement
(§21, literature bullets); their 2009 paper has not been opened. Ranges `t = lo..hi` with `hi < lo`
are empty throughout, so `M = 1` needs no separate case.

**Definition.** An *oriented Skolem sequence of order `J`* is a set of pairs
`(a_i, b_i)`, `i = 1..J`, with `b_i − a_i = i`, that partition `{1..2J}`
(a Skolem sequence: Th. Skolem, Math. Scand. 5 (1957) 57–68), together with
a mark `L` or `U` on each pair, such that the *targets* `v_i = b_i` (mark
`L`) or `v_i = b_i + i` (mark `U`) are exactly the numbers `J+1..2J`.

**Theorem 20.1 (Proved).** Given an oriented Skolem sequence of order `J`,
for every `M ≥ 1` the following is a growth placement of `S(J,2,M)`: the
centre at 0; stem `i` has its hub at `h_i = a_i` (`L`) or `b_i` (`U`), one
leaf at the other end of its pair, further leaves at `v_i + Jt` for
`t = 1..M−1`, and its mid at `JM + v_i`.

*Proof.* There are `1 + J + J + JM = m + 1` vertices.
*Labels.* The cells `1..2J` are exactly the pair ends, i.e. the hubs and
their first leaves. Since `{v_i} = {J+1..2J}`, for each `t` the cells
`v_i + Jt` are exactly `J(t+1)+1..J(t+2)`; over `t = 1..M−1` they tile
`2J+1..JM+J`, and the mids `JM + v_i` are `JM+J+1..m`. (For a `U` pair,
`v_i` is only an offset; the cell `v_i` itself belongs to another pair.)
*Lengths.* In both orientations `v_i − h_i = i`. So hub `i` has leaf lengths
`i` (the first leaf, `b_i − a_i`) and `i + Jt` for `t = 1..M−1`; over all `i`
these are `1..JM` once each. The mid–hub lengths `JM + v_i − h_i = JM + i`
are `JM+1..JM+J`, and the centre–mid lengths `JM + v_i` are `JM+J+1..m`.
*Growth.* By Theorem 7 it is enough that lengths strictly decrease away from
the centre: `JM + v_i > JM + i` because `v_i > J ≥ i`, and every leaf length
of hub `i` is at most `i + J(M−1) < JM + i`. ∎

*Which orders have one (exhaustive enumeration, `src/attack2/explore/centre0/oskolem.cpp`).*
Counting sequences with a valid marking: 1, 1, 0, 3, 40, 96 for
`J = 4, 5, 8, 9, 12, 13`, and none for `J = 2, 3, 6, 7, 10, 11` (no Skolem
sequence exists unless `J ≡ 0, 1 (mod 4)`; Skolem 1957). Two referees
re-enumerated these counts with their own code. The sequences of orders 4 and
5 are `1:(7,8)L 2:(3,5)L 3:(1,4)U 4:(2,6)L` and
`1:(9,10)L 2:(5,7)U 3:(1,4)U 4:(2,6)L 5:(3,8)L`.

**Proposition 20.2 (Proved).** Call a graceful labelling of `S(J,2,M)`
*layered* if the centre is at 0, the mids are the top `J` labels and the leaf
lengths are exactly `1..JM`. Layered labellings exist only for
`J ≡ 0, 1 (mod 4)`. (The growth condition is not used.)

*Proof.* Each centre–mid length equals the mid's label, so those lengths are
`JM+J+1..m`; the leaf lengths are `1..JM`, so the mid–hub lengths are
`JM+1..JM+J`. Hubs and leaves fill
`1..JM+J`, so every mid is above its hub; summing `mid − hub` gives
`Σ mids − Σ hubs = Σ_{k≤J}(JM+k)`, and with `Σ mids = Σ_{k≤J}(JM+J+k)` this is
`Σ hubs = J²`. Then `Σ_leaves (leaf − hub) = Σ_{x≤JM+J} x − J² − M·J²`, while
the leaf lengths sum to `JM(JM+1)/2 = Σ(leaf − hub) + 2D`, where `D` is
`Σ (hub − leaf)` over the leaves labelled below their hub. So
`2D = JM(JM+1)/2 − (JM+J)(JM+J+1)/2 + J²(M+1) = (J² − J)/2`, i.e.
`D = J(J−1)/4`, which must be an integer. ∎

So for `J ≡ 2, 3 (mod 4)` the top has to be bent. The *hooked* families put
the mids at `m, m−1, .., m−J+2` and `m−J`, with a leaf at `m−J+1`.

**Theorem 20.3 (Proved).** For every `M ≥ 1` the following are growth
placements with the centre at 0. Stems are written (mid, hub; leaves), and
`c+J[lo..hi]` means `{c + Jt : lo ≤ t ≤ hi}`.

* `J = 3`, `m = 3M+6`: `(m, 2; 7+3[0..M−1])`, `(m−1, 4; 5+3[0..M−1])`,
  `(m−3, 3; 1, 6+3[0..M−2])`.
* `J = 6`, `m = 6M+12`: A `(m, 5; 1, 9+6[1..M−1])`, B `(m−1, 7; 7+6[1..M])`,
  C `(m−2, 8; 4+6[1..M])`, D `(m−3, 4; 5+6[1..M])`,
  E `(m−4, 9; 6, 8+6[1..M−1])`, F `(m−6, 3; 2, 6+6[1..M−1])`.
* `J = 7`, `m = 7M+14`: `(m, 10; 6+7[1..M])`, `(m−1, 11; 12, 3+7[2..M])`,
  `(m−2, 7; 8+7[1..M])`, `(m−3, 5; 3, 7+7[1..M−1])`, `(m−4, 2; 2+7[1..M])`,
  `(m−5, 6; 1, 4+7[2..M])`, `(m−7, 8; 4, 5+7[2..M])`.

*Proof.* In each case list the labels and the lengths by residue mod `J` and
see that every class is a full arithmetic progression; then compare lengths
along each stem.

`J = 3`. Labels: 1, 2, 3, 4 directly; class 2: `5..3M+2` (hub 4), `3M+5`;
class 0: `6..3M` (hub 3), `3M+3`, `3M+6`; class 1: `7..3M+4` (hub 2).
Lengths: class 0: `3..3M−3` (hub 3), `3M`, `3M+3`, `3M+6`; class 1:
`1..3M−2` (hub 4), `3M+1`, `3M+4`; class 2: `2` (hub 3's leaf 1), `5..3M+2`
(hub 2), `3M+5`. Along the stems: `3M+2 < 3M+4 < 3M+6`;
`3M−2 < 3M+1 < 3M+5`; `max(2, 3M−3) < 3M < 3M+3`.

`J = 6`. Labels: `1..9` are leaves 1, 2, 6 and hubs 3, 4, 5, 7, 8, 9; from 10
up, class 4: `10..6M+4` (C), `6M+10`; class 5: `11..6M+5` (D), `6M+11`;
class 0: `12..6M` (F), `6M+6`, `6M+12`; class 1: `13..6M+7` (B); class 2:
`14..6M+2` (E), `6M+8`; class 3: `15..6M+3` (A), `6M+9`. Lengths: class 0:
`6..6M` (B), `6M+6`, `6M+12`; class 1: `1` (F), `7..6M+1` (D), `6M+7`;
class 2: `2..6M−4` (C), `6M+2`, `6M+8`; class 3: `3` (E), `9..6M−3` (F),
`6M+3`, `6M+9`; class 4: `4, 10..6M−2` (A), `6M+4`, `6M+10`; class 5:
`5..6M−7` (E), `6M−1`, `6M+5`, `6M+11`. Along the stems (largest leaf <
mid–hub < centre–mid): A `max(4, 6M−2) < 6M+7 < 6M+12`; B `6M < 6M+4 < 6M+11`;
C `6M−4 < 6M+2 < 6M+10`; D `6M+1 < 6M+5 < 6M+9`;
E `max(3, 6M−7) < 6M−1 < 6M+8`; F `max(1, 6M−3) < 6M+3 < 6M+6`.

`J = 7`. Labels: `1..12` are hubs 2, 5, 6, 7, 8, 10, 11 and leaves 1, 3, 4,
9, 12; from 13 up, class 6: `13..7M+6` (hub 10), `7M+13`; class 0: `14..7M`
(hub 5), `7M+7`, `7M+14`; class 1: `15..7M+8` (hub 7); class 2: `16..7M+2`
(hub 2), `7M+9`; class 3: `17..7M+3` (hub 11), `7M+10`; class 4: `18..7M+4`
(hub 6), `7M+11`; class 5: `19..7M+5` (hub 8), `7M+12`. Lengths: class 0:
`7..7M` (hub 2), `7M+7`, `7M+14`; class 1: `1` (hub 11), `8..7M+1` (hub 7),
`7M+8`; class 2: `2, 9..7M−5` (hub 5), `7M+2`, `7M+9`; class 3: `3..7M−4`
(hub 10), `7M+3`, `7M+10`; class 4: `4, 11..7M−3` (hub 8), `7M+4`, `7M+11`;
class 5: `5, 12..7M−2` (hub 6), `7M+5`, `7M+12`; class 6: `6..7M−8`
(hub 11), `7M−1`, `7M+6`, `7M+13`. Along the stems, in the order listed:
`7M−4 < 7M+4 < 7M+14`; `max(1, 7M−8) < 7M+2 < 7M+13`;
`7M+1 < 7M+5 < 7M+12`; `max(2, 7M−5) < 7M+6 < 7M+11`; `7M < 7M+8 < 7M+10`;
`max(5, 7M−2) < 7M+3 < 7M+9`; `max(4, 7M−3) < 7M−1 < 7M+7`. ∎

**Lemma 20.4 (one more stem; Proved).** If `S(J,2,M)` has a growth placement
with the centre at 0, then `S(J+1,2,M)` has a growth placement (with a hub
at 0).

*Proof.* Let `m' = J(M+2)` and `m = m' + M + 2`. Shift every label up by 1,
so the old tree sits on `1..m'+1` with the centre at 1. Add a hub at 0 with
leaves `m'+3..m` and a mid at `m'+2` joined to the hub and to the centre.
The labels are `0..m` once. The new lengths are `m'+3..m` (leaves),
`m'+2` (hub–mid) and `m'+1` (mid–centre); the old ones are `1..m'`. Rooted at
the hub at 0, lengths decrease along hub → mid → centre
(`m'+2 > m'+1 > ` every old length) and then as before. ∎

**Corollary 20.5 (Proved).** `S(K,2,M)` has a growth placement for every
`M ≥ 1` when `K ∈ {3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14}`: for
`K = 3..7, 9, 12, 13` by Theorems 20.1 and 20.3 with the centre at 0, and
for `K = 8, 10, 14` by Lemma 20.4 from `J = 7, 9, 13`. (`K = 4` and `5` with
the centre at 1 are the first rules found, "three hubs deal in threes" and
"four hubs deal in fours"; they are Lemma 20.4 applied to `J = 3` and to the
order-4 sequence.)

*Refereeing.* Theorem 20.1, Theorem 20.3 and the counts were examined by two independent referees
(`src/attack2/referee_stems_D/REPORT.md`, `referee_stems_E/REPORT.md`), each
with its own checker and enumerator; neither found a gap. Lemma 20.4 was
examined, in its general form for stems of any length (Lemma 22.4), by referees A and B. The coordinator's own check
(`src/attack2/explore/centre0/coord_check.py`) confirms the `J = 3, 4, 5, 6,
7, 9` formulas for `M = 1..300`.

Proposition 20.2 was examined by referees D and H
(`src/attack2/referee_stems_H/REPORT.md`); neither found a gap, and an
exhaustive search of small cases agrees.

*See it.* Each rule can be stepped through bracket by bracket in
`web/rules.html`.

### Every number of stems

**Result.** `S(J,2,M)` has a growth placement with the centre at 0 for every
`J ≥ 3` and every `M ≥ 2`, and also for `M = 1` when `J ≡ 0, 1 (mod 4)` or
`J ∈ {3, 6, 7}`. The tiling of Theorem 20.1 is loosened: each hub gets a
*slot* (where its dealing starts) and a *first leaf*, and the two no longer
have to be the same distance away.

**Theorem 20.6 (layered hub-set rule; Proved).** Let `H ⊂ [1, 2J]` be a set
of `J` cells with
* a *slot pairing*: a bijection `e: H → [J+1, 2J]` whose differences
  `d(h) = e(h) − h` take each value `1..J` once, and
* a *leaf pairing*: a bijection `f: H → [1, 2J] ∖ H` whose lengths
  `|f(h) − h|` take each value `1..J` once.

Then for every `M ≥ 1` this is a growth placement of `S(J,2,M)` with the
centre at 0: stem `h` has mid `JM + e(h)`, hub `h`, and leaves `f(h)` and
`e(h) + Jt` for `t = 1..M−1`.

*Proof.* *Labels.* `[1, 2J] = H ⊔ f(H)`. For fixed `t` the cells `e + Jt`,
`e ∈ [J+1, 2J]`, are `[J(t+1)+1, J(t+2)]`; over `t = 1..M−1` they tile
`[2J+1, JM+J]`. The mids `JM + e` tile `[JM+J+1, m]`.
*Lengths.* First leaves: `1..J`. The other leaves have lengths `d + Jt`,
`t = 1..M−1`; since `d` runs over `1..J` once, these tile `[J+1, JM]`.
Mid–hub: `JM + d`, i.e. `[JM+1, JM+J]`. Centre–mid: `JM + e`, i.e.
`[JM+J+1, m]`.
*Growth* (Theorem 7, rooted at the vertex labelled 0): `JM + e > JM + d`
because `e − d = h ≥ 1`; `JM + d > d + J(M−1)`; and `JM + d > J ≥` every
first-leaf length. ∎

Theorem 20.1 is the case `f(h) = h ± d(h)` (mark `L`: `f = h + d = e`; mark
`U`: `f = h − d`). The hypotheses force `Σ H = J²` and then, as in
Proposition 20.2, `J ≡ 0, 1 (mod 4)`; this is a condition for the rule to
have a solution, not for the tree to have a placement.

**Theorem 20.7 (hooked hub-set rule; Proved).** Let `J ≥ 3` and `M ≥ 2`. Let
`H ⊂ [1, 2J]` be a set of `J` cells containing `J` and `J+1`, with a slot
pairing as in Theorem 20.6 such that `e(J) = J+1` (so `d = 1`) and
`e(J+1) = 2J` (so `d = J−1`), and an assignment of the cells of
`[1, 2J] ∖ H` as first leaves, none to hub `J`, two to hub `J+1` and one to
every other hub, whose lengths take each value `1..J` once. Then this is a
growth placement of `S(J,2,M)` with the centre at 0:

* hub `J`: mid `JM+J+2`; leaves `J+1+Jt`, `t = 1..M`;
* hub `J+1`: mid `JM+J`; its two first leaves and `2J+Jt`, `t = 1..M−2`;
* every other hub `h`: mid `JM+e(h)+1`; its first leaf and `e(h)+Jt`,
  `t = 1..M−1`.

*Proof.* The other hubs have `e ∈ [J+2, 2J−1]` and `d ∈ [2, J] ∖ {J−1}`.
*Labels.* The class of `J+1` gives `2J+1, .., JM+J+1`; the class of `2J`
gives `3J, .., JM` (empty at `M = 2`); every other class gives rows
`t = 1..M−1`. So the dealt leaves are `[2J+1, JM+J+1]` minus `JM+J`, and
`JM+J` is the mid of hub `J+1`. The mids `JM+e+1` (`e ∈ [J+2, 2J−1]`) are
exactly `[JM+J+3, m]`; with the mid `JM+J+2` this fills `[2J+1, m]`.
*Lengths.* Hub `J`: `1 + Jt`, `t = 1..M`, i.e. `J+1, .., JM+1`. Hub `J+1`:
`J−1+Jt`, `t = 1..M−2`, which is its class up to `JM−J−1`, missing `JM−1`.
Other hubs: `d + Jt`, `t = 1..M−1`. So the dealt leaves give `[J+1, JM+1]`
minus `JM−1`, and the first leaves give `1..J`. Mid–hub: `JM−1` (hub `J+1`,
filling the hole), `JM+2` (hub `J`), and `JM+d+1`, i.e. `[JM+3, JM+J+1]`
minus `JM+J`. Centre–mid: `JM+J`, `JM+J+2` and `[JM+J+3, m]`. The union is
`1..m`. (`J ≥ 3` makes the hubs with `d = 1` and `d = J−1` different.)
*Growth.* Hub `J`: `JM+J+2 > JM+2 > JM+1`. Hub `J+1`:
`JM+J > JM−1 > max(J, JM−J−1)`; `JM−1 > J` is where `M ≥ 2` is used. Other
hubs: `e − d = h ≥ 1`, and `JM+d+1 > max(J, d+J(M−1))`. ∎

Counting hub `J+1` twice and hub `J` not at all, the hypotheses force
`J ≡ 2, 3 (mod 4)` (again a condition on the rule only). The rule has no
solution at `J = 3` or `6` (exhaustive search by two referees), which is why
Theorem 20.3 keeps its own formulas there.

**Theorem 20.8 (the pairings exist; Proved).** The hypotheses of Theorem 20.6
have a solution for every `J ≡ 0, 1 (mod 4)`, `J ≥ 4`, and those of
Theorem 20.7 for every `J ≡ 3 (mod 4)`, `J ≥ 7`, and every `J ≡ 2 (mod 4)`,
`J ≥ 10`.

*Proof.* Four explicit families. In each, (i) the hubs listed are exactly
`H`, (ii) the slots are a bijection onto `[J+1, 2J]` with differences `1..J`
once, (iii) the first leaves are exactly `[1, 2J] ∖ H`, (iv) the first-leaf
lengths are `1..J` once. Within a block the hub goes up by one as the leaf
goes down by one, so lengths step by 2. (The tables and checks below are
referee F's, `src/attack2/referee_stems_F/REPORT.md`; referee G wrote the
same verification independently.)

Convention: a block indexed by j = 1..n with n < 1 is empty, and its hub, leaf and length lists are then empty, whatever the endpoints of the written range "a, .., b" say.

**Family 1:** J = 4s+1, k = 2s, s ≥ 1, so J = 2k+1, H = [k+1, 3k+1] and the slot set is [2k+2, 4k+2].
(ii) Slots.
- For i = 1..k+1, hub 2k+i goes to slot 2k+2i, so d = i. These hubs are [2k+1, 3k+1]; the slots are the even numbers in [2k+2, 4k+2].
- For i = k+2..2k+1, hub i−1 goes to slot 2i−1, so d = i. These hubs are [k+1, 2k]; the slots are the odd numbers in [2k+3, 4k+1].
- So the hubs are exactly H, the slots are exactly [2k+2, 4k+2], and d takes each value 1..2k+1 once.
Leaf blocks:

| block | hubs | leaves | lengths |
|---|---|---|---|
| A | [k+1, k+s] | [k+1−s, k] = [s+1, 2s] | 2j−1: odd 1..k−1 |
| B | k+s+1 | 4k+2−s = 3k+2+s (since k = 2s) | 3k+1−2s = 2k+1 = J |
| C | [k+s+2, 2k+1] | [1, s] | k+2j: even k+2..2k |
| D | 2k+2 | 3k+2 | k |
| E | [2k+3, 2k+2+s] | [4k+3−s, 4k+2] = [3k+3+s, 4k+2] | 2k+1−2j: odd k+1..2k−1 |
| F | [2k+s+3, 3k+1] | [3k+3, 3k+1+s] | k−2j: even 2..k−2 |

(i) The hubs of A..F are consecutive intervals with union [k+1, 3k+1] = H. Their counts are s+1+s+1+s+(s−1) = J.
(iii) The leaves are [1,s] ∪ [s+1,2s] = [1,k] together with 3k+2, [3k+3, 3k+1+s], 3k+2+s and [3k+3+s, 4k+2], which make [3k+2, 4k+2]. This is exactly [1, 4k+2] ∖ H.
(iv) The odd numbers 1..2k−1 come from A and E; the even numbers 2..2k come from F, D and C; and 2k+1 comes from B. Each value 1..J appears once.
Smallest case, s = 1 (J = 5): F is empty. Its hub range [8,7], leaf range [9,8] and length range "0..2" are all empty, and nothing else is affected. The explicit data are 3→2, 4→9, 5→1, 6→8, 7→10, with lengths 1, 5, 4, 2, 3.

**Family 2:** J = 4s, k = 2s, s ≥ 1, so J = 2k, H = [k, 3k]∖{2k} and the slot set is [2k+1, 4k].
(ii) Slots.
- h ∈ [k, 2k−1] goes to 4k−h ∈ [2k+1, 3k], with d = 4k−2h: the even numbers 2k, .., 2.
- h ∈ [2k+1, 3k] goes to 6k+1−h ∈ [3k+1, 4k], with d = 6k+1−2h: the odd numbers 2k−1, .., 1.
- So e is a bijection from H onto [2k+1, 4k] and d takes each value 1..2k once.
Leaf blocks:

| block | hubs | leaves | lengths |
|---|---|---|---|
| A | [k, k+s−1] | [s, 2s−1] | odd 1..k−1 |
| B | k+s | 3k+s | 2k |
| C | [k+s+1, 2k−1] | [1, s−1] | even k+2..2k−2 |
| D | [2k+1, 2k+s] | [4k+1−s, 4k] = [3k+s+1, 4k] | odd k+1..2k−1 |
| E | [2k+s+1, 3k−1] | [3k+1, 3k+s−1] | even 2..k−2 |
| F | 3k | 2k | k |

(i) The hub union is [k, 2k−1] ∪ [2k+1, 3k] = H.
(iii) The leaves are [1, k−1], the single cell 2k, and [3k+1, 4k]. This is exactly [1, 4k] ∖ H.
(iv) The odd numbers come from A and D; the even numbers 2..2k come from E, F, C and B.
Smallest case, s = 1 (J = 4): C and E are empty. Their ranges [4,3] and [6,5] are empty, and the length ranges "4..2" and "0..2" are empty. The explicit data are H = {2,3,5,6}, with slots 2→6, 3→5, 5→8, 6→7, leaves 2→1, 3→7, 5→8, 6→4, and leaf lengths 1, 4, 3, 2.

**Family 3 (hooked):** J = 4s+3, k = 2s+1, s ≥ 1, so J = 2k+1, H = [k+1, 3k+1] and the slot set is [2k+2, 4k+2].
Hooks: J = 2k+1 and J+1 = 2k+2 are both in H. e(2k+1) = 4k+3−(2k+1) = 2k+2 = J+1, and e(2k+2) = 6k+4−(2k+2) = 4k+2 = 2J.
(ii) Slots.
- h ∈ [k+1, 2k+1] goes to 4k+3−h ∈ [2k+2, 3k+2], with d = 4k+3−2h: the odd numbers 2k+1, .., 1.
- h ∈ [2k+2, 3k+1] goes to 6k+4−h ∈ [3k+3, 4k+2], with d = 6k+4−2h: the even numbers 2k, .., 2.
- So e is a bijection onto [2k+2, 4k+2] and d takes each value 1..J once.
Leaf blocks:

| block | hubs | leaves | lengths |
|---|---|---|---|
| A | [k+1, k+s+1] | [k−s−1, k−1] = [s, 2s] | 2j: even 2..k+1 |
| B | k+s+2 | 3k+s+3 | 2k+1 = J |
| C | [k+s+3, 2k] | [1, s−1] | k+2+2j: odd k+4..2k−1 |
| (none) | J = 2k+1 | no first leaf | — |
| D | 2k+2 = J+1 | k = 2s+1 and 4k+2 | k+2 and 2k |
| E | [2k+3, 2k+s+1] | [4k+3−s, 4k+1] = [3k+s+4, 4k+1] (since k−2s−1 = 0) | even k+3..2k−2 |
| F | 2k+s+2 | 3k+s+2 | k |
| G | [2k+s+3, 3k+1] | [3k+2, 3k+s+1] | k−2j: odd 1..k−2 |

(i) The hubs are consecutive and fill [k+1, 3k+1] = H. Hub J has no first leaf, hub J+1 has two, and every other hub has one.
(iii) The left leaves are [1, s−1] ∪ [s, 2s] ∪ {2s+1} = [1, k]. The right leaves are G, F, B, E and 4k+2, which together make [3k+2, 4k+2]. The union is exactly [1, 4k+2] ∖ H.
(iv) The odd numbers 1..2k+1 come from G, F, D, C and B. The even numbers 2..2k come from A, E and D.
Smallest case, s = 1 (J = 7): C and E are empty. Their hub ranges are [7,6] and [9,8]. The leaf range of C is [1,0], and the leaf range of E is [14,13]. Their written length ranges, "7..5" and "4..6", are empty by the j-range. The explicit data are 4→2, 5→1, 6→13, 8→{3,14}, 9→12, 10→11, with hub 7 bare, leaf lengths 2, 4, 7, 5, 6, 3, 1, and leaves {1,2,3,11,12,13,14}.

**Family 4 (hooked):** J = 4r+2, k = 2r+1, r ≥ 2, so J = 2k, H = {k−1} ∪ [k+1, 2k−2] ∪ [2k, 3k] and the slot set is [2k+1, 4k].
- |H| = 1 + (k−2) + (k+1) = 2k.
- The cells k and 2k−1 are not hubs.
- The hooks: J = 2k goes to 2k+1 = J+1, and J+1 = 2k+1 goes to 6k+1−(2k+1) = 4k = 2J.
(ii) Slots, with r−1 ≥ 1 so that no slot row is empty:

| hubs | slots | d |
|---|---|---|
| k−1 | 2k+2 | k+3 (even) |
| [k+1, k+r−1] | [3k+3−r, 3k+1] | even, from 2k down to 2k+4−2r = k+5 |
| [k+r, 2k−2] | [2k+3, 3k+1−r] = [2k+3, 2k+r+2] | odd, from 2k+1−2r = k+2 down to 5 (r of them) |
| 2k | 2k+1 | 1 |
| [2k+1, 2k+r−1] | [4k+2−r, 4k] | odd, from 2k−1 down to k+4 |
| 2k+r | 2k+r+3 = 3k+2−r | 3 |
| [2k+r+1, 3k] | [3k+2, 4k+1−r] | even, from k+1 down to 2 (r+1 of them) |

- The hubs are exactly H.
- In order, the slots are 2k+1, 2k+2, [2k+3, 2k+r+2], 2k+r+3, [3k+3−r, 3k+1], [3k+2, 4k+1−r] and [4k+2−r, 4k]. They tile [2k+1, 4k], using 3k+2−r = 2k+r+3.
- The even d are [2, k+1], k+3 and [k+5, 2k]: all even numbers up to 2k.
- The odd d are 1, 3, [5, k+2] and [k+4, 2k−1]: all odd numbers up to 2k−1.
Leaf blocks:

| hubs | leaves | lengths |
|---|---|---|
| k−1 | k−2 | 1 |
| [k+1, k+r−1] | [k−1−r, k−3] = [r, k−3] | even 4..k−1 |
| k+r | 3k+r | 2k |
| [k+r+1, 2k−2] | [1, r−1] | odd k+2..2k−3 |
| 2k+1 = J+1 | 2k−1 and 4k−1 | 2 and 2k−2 |
| [2k+2, 2k+r] | [4k−r, 4k−2] = [3k+r+1, 4k−2] | even k+1..2k−4 |
| [2k+r+1, 3k−2] | [3k+1, 3k+r−1] | odd 3..k−2 |
| 3k−1 | k | 2k−1 |
| 3k | 4k | k |

Hub 2k = J has no first leaf.
(i) The hubs listed are exactly H∖{2k}, each listed once. Hub J+1 has two first leaves and every other hub one.
(iii) The leaves are [1, k−2] ∪ {k} ∪ {2k−1} ∪ [3k+1, 4k]. This is exactly [1, 4k] ∖ H.
(iv) The even lengths are 2, [4, k−1], [k+1, 2k−4], 2k−2 and 2k: all even numbers up to 2k. The odd lengths are 1, [3, k−2], k, [k+2, 2k−3] and 2k−1: all odd numbers up to 2k−1. Count: 4(r−1) + 6 = J.
Smallest case, r = 2 (J = 10, k = 5): every j-block has exactly one element.
- Slots: 4→12, 6→16, 7→14, 8→13, 10→11, 11→20, 12→15, 13→19, 14→18, 15→17, with d = 8, 10, 7, 5, 1, 9, 3, 6, 4, 2.
- Leaves: 4→3, 6→2, 7→17, 8→1, 11→{9,19}, 12→18, 13→16, 14→5, 15→20, with lengths 1, 4, 10, 7, 2, 8, 6, 3, 9, 5.
- The family does not extend to r = 1 (J = 6): there the leaf block "k+2..2k−3" degenerates. J = 6 rightly stays with Theorem 20.3.
∎

**Corollary 20.9 (Proved).** (a) `S(J,2,M)` has a growth placement with the
centre at 0 for every `J ≥ 3`, `M ≥ 2`, and for `M = 1` when
`J ≡ 0, 1 (mod 4)` or `J ∈ {3, 6, 7}` (Theorems 20.6–20.8 and 20.3).
(b) By Lemma 20.4, `S(K,2,M)` also has a growth placement with a hub at 0
for every `K ≥ 4`, `M ≥ 2`. (c) For `M = 1`, the spider with `K` legs of
length 3 has a growth placement for every `K ≥ 3` except possibly
`K ≡ 3 (mod 4)`, `K ≥ 11`: directly for `K ≡ 0, 1 (mod 4)` and
`K = 3, 6, 7`, and by Lemma 20.4 for `K ≡ 1, 2 (mod 4)` and `K = 4, 7, 8`.
For `K ≡ 0, 1 (mod 4)` this is an explicit deal with the centre at 0 in the
sense of §13.

*Refereeing.* Theorems 20.6–20.8 were examined by two independent referees
(`src/attack2/referee_stems_F/REPORT.md`, `referee_stems_G/REPORT.md`), each
with its own code typed from the tables; neither found a gap. Machine
support: pairing conditions for every `J = 4..3000`, `J ≠ 6` (referee F);
full trees against the definition for `J ≤ 602` (referee G) and for
`J = 4..200`, `M ≤ 40` (`src/attack2/explore/allJ/coord_allj.py`).

*Open.* Longer stems. (The case centre at 0, `M = 1`, `J ≡ 2, 3 (mod 4)`,
`J ≥ 10`, open when this was written, is closed by Theorem 20.11 below.) *Literature* (second check, 5 Dec 2026,
`src/attack2/explore/literature2/REPORT.md`). No result of this section was
found in print as a growth placement. The closest source, opened and
re-implemented, is D. Morgan's MSc thesis "Gracefully labelled trees from
Skolem and related sequences" (Memorial University, 2001) with Morgan and
Rees, J. Combin. Math. Combin. Comput. 44 (2003) 47–63: it also makes the
Skolem pairs the shortest edges, but builds lobsters with a (near-)perfect
matching, which are never `S(J,2,M)` for `J ≥ 3`. Centre-at-0 graceful
labellings of the equal-leg spiders are **Classical** (Poljak and Šura 1982;
Bahls, Lake and Wertheim 2010); the Bahls–Lake–Wertheim labelling was
re-implemented and is not a growth placement. The order-4 and order-5
sequences of Theorem 20.1 are Skolem's own (reversed); the pairings of
Theorems 20.8 and 20.11 differ from Skolem's 1957 and O'Keefe's 1961
sequences. *Observation* (`J = 4..18`, `J ≠ 6`): the classical sequences can
also be used in Theorem 20.6 and Lemma 20.10 with a suitable choice of hub
ends and slots. Not opened: Sethuraman–Jesintha 2009,
Hajnal–Nagy 2010, Nowakowski–Whitehead 2001, Shalaby's handbook chapter.
A related classical fact: Skolem's triples give a growth placement of "root,
`n` children, two leaves each" for `n ≡ 0, 1 (mod 4)` (checked `n ≤ 41`,
`skolem_triples.py`); compare with the diameter-4 results of §19.

### Hub size 1: spiders with legs of length 3, every number of legs

**Result.** With the centre at 0, the spider with `J` legs of length 3
(`S(J,2,1)`) has an explicit growth placement for every `J ≥ 3`. So
`S(J,2,M)` has a growth placement with the centre at 0 for every `J ≥ 3` and
every `M ≥ 1`.

**Lemma 20.10 (hooked rule for `M = 1`; Proved).** Let
`L = [1, 2J−1] ∪ {2J+1}`, `E = {J} ∪ [J+2, 2J]`, `D = [1, J−1] ∪ {J+1}`.
Suppose `H ⊂ L` has `J` cells, with a bijection `e: H → E` whose differences
`d = e(h) − h` take each value of `D` once, and a bijection
`f: H → L ∖ H` whose lengths `|f(h) − h|` take each value `1..J` once. Then
the legs (mid `J + e(h)`, hub `h`, leaf `f(h)`), with the centre at 0, are a
growth placement of `S(J,2,1)`.

*Proof.* *Labels.* The mids `J + E = {2J} ∪ [2J+2, 3J]` are disjoint from
`L`, and `H ⊔ f(H) = L`; with 0 this is `0..3J`. *Lengths.* Centre–mid:
`J + e`, i.e. `{2J} ∪ [2J+2, 3J]`. Mid–hub: `J + d`, i.e.
`[J+1, 2J−1] ∪ {2J+1}`. Leaves: `1..J`. *Growth* (Theorem 7, rooted at the
vertex labelled 0): `J + e − (J + d) = h ≥ 1`, and `J + d ≥ J+1 > |f − h|`. ∎

The hypotheses force `Σ H = J² − 2` and `J ≡ 2, 3 (mod 4)`, `J ≠ 3` (a
condition on the rule, not on the tree). The leaf pairing is a hooked Skolem
sequence (O'Keefe 1961) with a choice of end for each pair. This rule is not
Theorem 20.7: it has solutions at `J = 6` (25 hub sets, exhaustive search by
referee I), where Theorem 20.7 has none.

**Theorem 20.11 (Proved).** The hypotheses of Lemma 20.10 have a solution for
every `J ≡ 3 (mod 4)`, `J ≥ 7`, and every `J ≡ 2 (mod 4)`, `J ≥ 10`.

*Proof* (the written verification is referee I's,
`src/attack2/referee_stems_I/REPORT.md`; referee J verified the same tables
independently).

**Family `J ≡ 3 (mod 4)`.**

Setting: J = 4s+3, k = 2s+1, s ≥ 1, so J = 2k+1.
- L = [1,4k+1] ∪ {4k+3}.
- E = {2k+1} ∪ [2k+3,4k+2].
- D = [1,2k] ∪ {2k+2}: all even numbers 2..2k+2 and all odd numbers 1..2k−1.
- H = {k, k+1} ∪ [k+3, 3k+1], so |H| = 2 + (2k−1) = J.
Convention: a block indexed by h ∈ [a,b] or by j = 1..n is empty when b < a or n < 1, whatever its written endpoints say.

(i)+(ii) Slots. Each row gives the hubs, then the slot e, then d = e−h, then the slots used, then the number of hubs.
- k → 2k+1, d = k+1 (even, since k is odd).
- k+1 → 2k+3, d = k+2 (odd).
- [k+3, k+s+3]: e = 4k+8−h, d = 4k+8−2h runs over the even numbers k+3..2k+2. Slots [3k+5−s, 3k+5]. Count s+1.
- [k+s+4, 2k+2]: e = 4k+6−h, d runs over the even numbers 2..k−1. Slots [2k+4, 3k+2−s]. Count s.
- [2k+3, 2k+s+1]: e = 6k+5−h, d runs over the odd numbers k+4..2k−1. Slots [4k+4−s, 4k+2]. Count s−1.
- [2k+s+2, 2k+s+3]: e = 5k+6−h, d = 3, 1. Slots [3k+3−s, 3k+4−s]. Count 2.
- [2k+s+4, 3k+1]: e = 6k+7−h, d runs over the odd numbers 5..k. Slots [3k+6, 4k+3−s]. Count s−1.

These d endpoints use k = 2s+1, for example 2k+2−2s = k+3 and 2k−1−2s = k.
- Hubs. The ranges after the two singletons follow on without gaps from k+3 to 3k+1, because k+s+3 ≤ 2k+2 ⟺ s ≤ k−1. So the hub column is H.
- Slots. In increasing order they are 2k+1, 2k+3, [2k+4, 3k+2−s], [3k+3−s, 3k+4−s], [3k+5−s, 3k+5], [3k+6, 4k+3−s], [4k+4−s, 4k+2]. These are contiguous from 2k+3, so the slots are exactly E, each once.
- Differences. The even d are k+1, the evens in [k+3, 2k+2] and the evens in [2, k−1]: every even number 2..2k+2. The odd d are k+2, the odds in [k+4, 2k−1], 1, 3, and the odds in [5, k]: every odd number 1..2k−1. So d runs over D once.

(iii)+(iv) Leaves. Each row gives the hubs, then the leaves, then the lengths.
- k → k+2, length 2.
- k+1 → 1, length k.
- Hub k+2+j → leaf k−j, j = 1..s−1. Hubs [k+3, k+s+1], leaves [k−s+1, k−1], lengths 2j+2: the evens 4..k−1.
- k+s+2 → 3k+s+2 = 4k+1−s, length 2k.
- Hub k+s+2+j → leaf k−s+1−j, j = 1..s. Hubs [k+s+3, 2k+1], leaves [2, k−s], lengths k+2j: the odds k+2..2k−1.
- 2k+2 → 4k+3, length 2k+1.
- Hub 2k+2+j → leaf 4k+2−j, j = 1..s. Hubs [2k+3, 2k+s+2], leaves [4k+2−s, 4k+1], lengths 2k−2j: the evens k+1..2k−2.
- Hub 2k+2+s+j → leaf 4k+1−s−j, j = 1..s. Hubs [2k+s+3, 3k+1], leaves [3k+2, 4k−s], lengths k−2j: the odds 1..k−2.

- Hubs. They are k, k+1, then intervals that follow on without gaps from k+3 to 3k+1. That is H, each hub once.
- Leaves.
- Low: 1, [2, k−s], [k−s+1, k−1], which is [1, k−1] (k−s = s+1 ≥ 2), and then k+2.
- High: [3k+2, 4k−s], 4k+1−s, [4k+2−s, 4k+1], which is [3k+2, 4k+1], and then 4k+3.
- L∖H = [1,k−1] ∪ {k+2} ∪ [3k+2,4k+1] ∪ {4k+3}, so the leaves are exactly L∖H, each once.
- Lengths.
- Evens: 2, [4, k−1], [k+1, 2k−2], 2k. That is every even number up to 2k.
- Odds: [1, k−2], k, [k+2, 2k−1], 2k+1. That is every odd number up to 2k+1.
- Together they are 1..J, each once. Count: 2 + (s−1) + 1 + s + 1 + s + s = 4s+3. ∎

Smallest cases:
- s = 1 (J = 7, k = 3): the slot blocks [2k+3, 2k+s+1] and [2k+s+4, 3k+1] are empty, and so is the leaf block j = 1..s−1. The written ranges "2k−1..k+4", "k..5" (= "3..5") and "4..2s" are empty by count and must not be read as intervals of values.
- Data: H = {3,4,6,7,8,9,10}.
- Slots: 3→7, 4→9, 6→14, 7→13, 8→10, 9→12, 10→11, with d = 4, 5, 8, 6, 2, 3, 1.
- Leaves: 3→5, 4→1, 6→12, 7→2, 8→15, 9→13, 10→11, with lengths 2, 3, 6, 5, 7, 4, 1.
- s = 2 (J = 11, k = 5): every j-block has one element.
- Data: H = {5,6} ∪ [8,16].
- Slots: 5→11, 6→13, 8→20, 9→19, 10→18, 11→15, 12→14, 13→22, 14→17, 15→16, 16→21.
- Leaves: 5→7, 6→1, 8→4, 9→19, 10→3, 11→2, 12→23, 13→21, 14→20, 15→18, 16→17, with lengths 2, 5, 4, 10, 7, 9, 11, 8, 6, 3, 1.

**Family `J ≡ 2 (mod 4)`.**

Setting: J = 4r+2, k = 2r+1, r ≥ 2, so J = 2k.
- L = [1,4k−1] ∪ {4k+1}.
- E = {2k} ∪ [2k+2,4k].
- D = [1,2k−1] ∪ {2k+1}.
- H = {1, k} ∪ [k+3, 3k], so |H| = J.

(i)+(ii) Slots, common to both sub-cases:
- 1 → 2k, d = 2k−1.
- k → 3k+1, d = 2k+1.
- h ∈ [k+3, 2k+1] → 4k+3−h. The slots are [2k+2, 3k] and the d are the odds 1..2k−3.
- h ∈ [2k+2, 3k] → 6k+2−h. The slots are [3k+2, 4k] and the d are the evens 2..2k−2.

The hubs are H. The slots are 2k, 3k+1, [2k+2,3k] and [3k+2,4k], which is E. The d are D. This needs only k ≥ 2.

Leaves, common to both sub-cases:
- 1 → k+1, length k.
- k → k+2, length 2.
- Tail: hub 3k−i → leaf 3k+1+i, i = 0..r−1. Hubs [3k−r+1, 3k], leaves [3k+1, 3k+r], lengths the odds 1..k−2.
Then L∖H = [2, k−1] ∪ {k+1, k+2} ∪ [3k+1, 4k−1] ∪ {4k+1}.

Case r = 2q, q ≥ 1 (J ≡ 2 mod 8, J ≥ 10, k = 4q+1):
- Hub k+2+j → leaf k−j, j = 1..r−1. Hubs [k+3, k+r+1], leaves [k−r+1, k−1], lengths the evens 4..k−1.
- k+r+2 → 3k+r+2 = 4k−r+1, length 2k.
- Hub k+r+2+j → leaf k−r+1−j, j = 1..r. Hubs [k+r+3, 2k+1], leaves [2, k−r], lengths k+2j: the odds k+2..2k−1.
- Hub 2k+2+2m → leaf 4k−2−2m, m = 0..q−1. Lengths 2k−4−4m.
- Hub 2k+3+2m → leaf 4k+1−2m, m = 0..q−1. Lengths 2k−2−4m.

- Hubs. The two stride-2 blocks together are [2k+2, 2k+r+1]. The tail starts at 3k−r+1 = 2k+r+2. So the hubs are 1, k and then [k+3, 3k] without gaps: H, each once.
- Leaves.
- Low: [2, k−r] ∪ [k−r+1, k−1] = [2, k−1], then k+1 and k+2.
- High:
  - the tail [3k+1, 3k+r] = [3k+1, 4k−r−1];
  - the even numbers 4k−r, .., 4k−2 (the first stride block, q values);
  - the odd numbers 4k−r+1 (the single 3k+r+2) and 4k−r+3, .., 4k−1 (the second stride block without its first value 4k+1), q values in all;
  - and 4k+1.
  - Together this is [3k+1, 4k−1] ∪ {4k+1}.
- So the leaves are exactly L∖H.
- Lengths. The stride blocks give the evens ≡ 2k−4 and ≡ 2k−2 (mod 4) between k+1 and 2k−2, ending at k+1 and k+3, since 2k−4−4(q−1) = 2k−4q = k+1. These are the two mod-4 classes of the evens in [k+1, 2k−2].
- Evens: 2, [4, k−1], [k+1, 2k−2], 2k.
- Odds: [1, k−2], k, [k+2, 2k−1].
- So the lengths are 1..2k once each. Count: 2 + r + (r−1) + 1 + r + 2q = 4r+2. ∎

Smallest case r = 2 (J = 10, k = 5):
- H = {1,5} ∪ [8,15].
- Slots: 1→10, 5→16, 8→15, 9→14, 10→13, 11→12, 12→20, 13→19, 14→18, 15→17.
- Leaves: 1→6, 5→7, 15→16, 14→17, 8→4, 9→19, 10→3, 11→2, 12→18, 13→21, with lengths 5, 2, 1, 3, 4, 10, 7, 9, 6, 8.

Case r = 2t+1, t ≥ 1 (J ≡ 6 mod 8, J ≥ 14, k = 4t+3; useful identities 2k = k+4t+3 and 4k = 3k+4t+3):
- Hub k+2+j → leaf k−j, j = 1..3t. Hubs [k+3, k+3t+2], leaves [t+3, k−1], lengths the evens 4..6t+2.
- k+3t+3 → 3k+3t+3, length 2k = 8t+6.
- Hub k+3t+3+j → leaf t+2−j, j = 1..t. Hubs [k+3t+4, 2k], leaves [2, t+1], lengths 6t+4+2j: the evens 6t+6..8t+4.
- 2k+1 → 3k+2t+2, length 6t+4.
- Hub 2k+1+j → leaf 4k−j, j = 1..t−1. Hubs [2k+2, 2k+t], leaves [3k+3t+4, 4k−1], lengths 2k−1−2j: the odds 6t+7..8t+3.
- 2k+t+1 → t+2, length 2k−1 = 8t+5.
- Hub 2k+t+1+j → leaf 4k−t−j, j = 1..t. Hubs [2k+t+2, 2k+2t+1], leaves [3k+2t+3, 3k+3t+2], lengths 2k−2t−1−2j: the odds 4t+5..6t+3.
- 2k+2t+2 → 4k+1, length 6t+5.
- Tail: hubs [3k−2t, 3k], leaves [3k+1, 3k+2t+1], lengths the odds 1..4t+1.

- Hubs. They are 1, k and then [k+3, 3k] without gaps, since 3k−2t = 2k+2t+3. That is H, each once.
- Leaves.
- Low: [2, t+1] ∪ {t+2} ∪ [t+3, k−1] = [2, k−1], then k+1 and k+2.
- High: [3k+1, 3k+2t+1], 3k+2t+2, [3k+2t+3, 3k+3t+2], 3k+3t+3, [3k+3t+4, 4k−1], 4k+1. That is [3k+1, 4k−1] ∪ {4k+1}.
- So the leaves are exactly L∖H.
- Lengths.
- Evens: 2, [4, 6t+2], 6t+4, [6t+6, 8t+4], 8t+6. That is every even number up to 2k.
- Odds: [1, 4t+1], 4t+3 = k, [4t+5, 6t+3], 6t+5, [6t+7, 8t+3], 8t+5. That is every odd number up to 2k−1.
- Count: 2 + (2t+1) + 3t + 1 + t + 1 + (t−1) + 1 + t + 1 = 8t+6. ∎

Smallest case t = 1 (J = 14, k = 7): the block j = 1..t−1 is empty. Its written length range "8t+3..6t+7" (= "11..13") and leaf range [28, 27] are empty by count.
- H = {1,7} ∪ [10,21].
- Slots: 1→14, 7→22, 10→21, 11→20, 12→19, 13→18, 14→17, 15→16, 16→28, 17→27, 18→26, 19→25, 20→24, 21→23.
- Leaves: 1→8, 7→9, 21→22, 20→23, 19→24, 10→6, 11→5, 12→4, 13→27, 14→2, 15→25, 16→3, 17→26, 18→29, with lengths 7, 2, 1, 3, 5, 4, 6, 8, 14, 12, 10, 13, 9, 11.

Bounds. The slot pairing needs k ≥ 2, so r ≥ 1. The leaf formulas need r ≥ 2 (q ≥ 1) or r ≥ 3 (t ≥ 1). At t = 0 (J = 6) the formula breaks: it repeats hubs and leaves, as computed. The machine check confirms both sub-cases from their first value (J = 10, J = 14) up to 4000.

**Corollary 20.12 (Proved).** `S(J,2,M)` has a growth placement with the
centre at 0 for every `J ≥ 3` and every `M ≥ 1`: `M ≥ 2` by Corollary 20.9;
`M = 1` by Theorems 20.6 and 20.8 (`J ≡ 0, 1 mod 4`), Theorem 20.3
(`J = 3, 6`) and Theorem 20.11 (the rest). In particular every spider with
equal legs of length 3 has an explicit deal with the centre at 0 (§13), and
by Lemma 20.4 `S(K,2,M)` has a growth placement with a hub at 0 for every
`K ≥ 4`, `M ≥ 1`. This closes the case left open in Corollary 20.9(c).

*Refereeing.* Lemma 20.10 and Theorem 20.11: referees I and J
(`src/attack2/referee_stems_I/REPORT.md`, `referee_stems_J/REPORT.md`), own
code each, no gap found; machine support for every `J ≡ 2, 3 (mod 4)` up to
4000 (I), about 6000 (J) and 3000 (`src/attack2/explore/m1hook/coord_m1.py`).
*Literature.* Not found in the sources searched; the leaf pairings should be
compared with O'Keefe's and Shalaby's explicit hooked Skolem sequences, which
has not been done.

### Three stems: two more builds, and why the obvious opening fails

Written out in `src/attack2/explore/k3/REPORT.md`; examined by referees C and
H (`src/attack2/referee_stems_C/REPORT.md`, `referee_stems_H/REPORT.md`),
neither of whom found a gap. Read that report with referee H's wording fixes.

* **Rule U (Proved).** A second growth placement of `S(3,2,M)` with the centre
  at 0 for every `M ≥ 2`, different from the `J = 3` family of Theorem 20.3
  (same hub cells 2, 3, 4 and mid labels `m, m−1, m−3`, but two hubs take
  alternate labels and the third a solid block). It fails at `M = 1`, where
  label 5 would be used twice. It adds no new tree; it is a different build.
* **Rule E (Proved).** For even `M ≥ 2`, a growth placement of `S(3,2,M)` in
  which the unused labels form one run at every step: each bracket takes the
  highest or the lowest free cell. *Observation* (`M = 2, 4, 6, 8`): up to
  mirror it is the only such placement; odd `M` needs three runs
  (*Observation*, the report's bound).
* **The natural opening (Proved).** For three stems, the opening "hub at 0,
  its leaves on the top labels, then walk down its stem" (the mid and the
  centre are then forced) can be completed to a growth placement only at
  `M = 3`, up to mirror. Searches agree for `M ≤ 40`.

## 21. Inserting a row: hubs of unequal size

**Result.** A finished build can be widened: at a *seam*, a block of new
labels can be inserted with one new leaf on each of a chosen set of hubs, and
the result is again a growth placement. Applied to the builds of §20 this
gives banana trees with hubs of different sizes whenever the sizes are
arranged symmetrically.

`B(M_1..M_J)` is the tree: centre, `J` mids, hub `i` joined to mid `i` and
carrying `M_i` leaves (a banana tree; graceful by Sethuraman and Jesintha
2009, **Classical**). All placements here have the centre at 0.

**Definition.** A *seam* of a placement is a pair `(p, τ)` such that every
hub is `≤ p`, and an edge has its upper end `> p` exactly when its length is
`> τ`. Its *offset* is `c = p − τ`.

**Lemma 21.1 (Proved).** At a seam, `c = J − q`, where `q` is the number of
mids `≤ p`. (Growth is not used.)

*Proof.* The edges with both ends `≤ p` are those with upper end `≤ p`, i.e.
the `τ` edges of length `≤ τ`. In the forest induced on `[0, p]`: every leaf
`≤ p` lies with its hub; a mid `≤ p` joins the centre to its hub; a hub whose
mid is `> p` heads its own component. So there are `1 + (J − q)` components,
and `τ = (p + 1) − (1 + J − q)`. ∎

**Lemma 21.2 (row insertion; Proved).** Let `(p, τ)` be a seam with offset
`c`. Let `b_1..b_k` be hubs (repeats allowed) whose mids are `> p`, and let
`σ, π` be bijections of `[1, k]` with `π(i) − σ(i) = b_i − c`. Shift every
label `> p` up by `k` and add a leaf of `b_i` at label `p + π(i)`. The result
is a growth placement; `(p, τ)` and `(p + k, τ + k)` are seams of it; and
every other seam survives (shifted by `k` if it lay above `p`).

*Proof.* *Lengths.* Every edge meets the centre (at 0) or a hub, all `≤ p`,
so an edge with upper end `> p` has lower end `≤ p` and gains exactly `k`;
edges with upper end `≤ p` are unchanged. So old lengths `≤ τ` stay and old
lengths `> τ` move to `(τ + k, m + k]`. New leaf `i` has length
`p + π(i) − b_i = τ + σ(i)`; these fill `(τ, τ + k]`. The new labels
`p + π(i)` fill `(p, p + k]`.
*Growth.* The map `ℓ ↦ ℓ` (`ℓ ≤ τ`), `ℓ ↦ ℓ + k` (`ℓ > τ`) is strictly
increasing, so decreasing paths stay decreasing. A new leaf has length
`≤ τ + k`, and its hub's mid–hub edge crossed `p`, so it is now `> τ + k`.
(This is where "mid `> p`" is needed.) Apply Theorem 7.
*Seams.* Write `ℓ'` for new lengths. (a) `(p, τ)`: old edges with upper end
`≤ p` are unchanged, `ℓ ≤ τ`; old edges with upper end `> p` have
`ℓ' > τ + k`; new leaves have upper end `> p` and `ℓ' > τ`.
(b) `(p + k, τ + k)`: old edges with upper `≤ p` keep `ℓ ≤ τ`; old edges with
upper `> p` now have upper `> p + k` and `ℓ' > τ + k`; new leaves have upper
`≤ p + k` and `ℓ' ≤ τ + k`. (c) An old seam `(p', τ')` with `p' < p` has
`τ' ≤ τ`: edges with upper `≤ p'` are unchanged; edges with upper `> p'` had
`ℓ > τ'` and only grow; new leaves have upper `> p'` and `ℓ' > τ ≥ τ'`.
(d) An old seam with `p' > p` has `τ' ≥ τ`; take `(p' + k, τ' + k)`: an old
edge with upper end `u ≤ p` has `ℓ ≤ τ ≤ τ' + k`; with `p < u ≤ p'` it has
new upper `≤ p' + k` and `ℓ' = ℓ + k ≤ τ' + k`; with `u > p'` it has new
upper `> p' + k` and `ℓ' > τ' + k`; new leaves have upper `≤ p' + k` and
`ℓ' ≤ τ' + k`. ∎

**Lemma 21.3 (the §20 builds have a seam of offset `J`; Proved).** The
placements of Theorems 20.6 and 20.7 have the seam `(2J, J)`: `[1, 2J]` is
exactly the hubs and the `J` first leaves, whose lengths are `1..J` (also in
the hooked case, two on hub `J+1` and none on hub `J`), and all dealt leaves
and mids are `> 2J`. Theorem 20.3's `J = 3` family has the seam `(5, 2)` and
its `J = 6` family the seam `(10, 4)`, both of offset `J`, for every
`M ≥ 1`. (Its `J = 7` family has only the trivial seam.)

**Lemma 21.4 (explicit rows; Proved).** For hubs at shifts `t = b − c`:
*full interval* `t ∈ [−r, r]` (`k = 2r+1`): `σ = t+1, π = 2t+1` for
`t ≥ 0`; `σ = t+2r+2, π = 2t+2r+2` for `t < 0`. *Punctured interval*
`[−r, r] ∖ {0}` (`k = 2r`): `σ = t, π = 2t` for `t > 0`;
`σ = t+2r+1, π = 2t+2r+1` for `t < 0`. In each case `σ` and `π` are
bijections of `[1, k]` (`π` takes the odd numbers on one half and the even
numbers on the other) and `π − σ = t`.

**Theorem 21.5 (unequal hubs; Proved).** Let `J ≥ 3`, let the distinct hub
sizes be `v_1 > … > v_r` with multiplicities `n_1..n_r`. Then
`B(M_1..M_J)` has a growth placement with the centre at 0 if
(a) `J` is odd and exactly one `n_j` is odd, with `v_r ≥ 2` when
`J ≡ 3 (mod 4)` and `J ≥ 7`; or
(b) `J ≡ 0 (mod 4)` or `J = 6`, and every `n_j` is even.

*Proof.* Hub shifts `h − J` of the §20 bases (Theorem 20.8): Families 1 and 3
have `H = [k+1, 3k+1]`, `J = 2k+1`, shifts `[−k, k]` (full); Family 2 has
`H = [k, 3k] ∖ {2k}`, `J = 2k`, shifts `[−k, k] ∖ {0}` (punctured); `J = 3`:
`[−1, 1]`; `J = 6`: `[−3, 3] ∖ {0}`. (Family 4, `J ≡ 2 mod 4`, `J ≥ 10`, is
not an interval, which is why it is not covered.) Put
`N_j = n_1 + … + n_j` and let `U_j` be the punctured interval of radius
`N_j/2` if `N_j` is even, the full interval of radius `(N_j − 1)/2` if odd.
A full interval contains 0 and a punctured one does not, so
`U_1 ⊂ … ⊂ U_r` exactly when no even `N_j` follows an odd one, which is
condition (a) or (b); and `U_r` is the base's whole shift set. Start from
the §20 placement of `S(J,2,v_r)`. For each `j < r` insert `v_j − v_{j+1}`
rows on the hubs with shift in `U_j`, at the base's offset-`J` seam (Lemmas
21.2–21.4; after each insertion `(p, τ)` is still a seam of offset `J` and
every mid is still `> p`). A hub with shift in `U_j ∖ U_{j−1}` ends with
`v_r + Σ_{i ≥ j}(v_i − v_{i+1}) = v_j` leaves, and there are `n_j` such
hubs. ∎

In particular, for odd `J` every pattern with at most two distinct sizes is
covered (with smallest size `≥ 2` when `J ≡ 3 mod 4`, `J ≥ 7`).

*Refereeing.* Lemmas 21.1–21.4 and Theorem 21.5: referees K and L
(`src/attack2/referee_stems_K/REPORT.md`, `referee_stems_L/REPORT.md`), own
implementations, no gap found. Machine support: all eligible size vectors in
ranges up to `J = 17` and 5,000 random ones up to `J = 201` (K); 37,799
insertions on all placements of 17 small bananas (K); 712 vectors (L).
Found by a helper (`src/attack2/explore/unequal/REPORT.md`).

*Around the theorem.*
* *Observation:* every size vector has a centre-0 growth placement for
  `J = 3` (sizes `≤ 12`), `J = 4` (`≤ 7`), `J = 5` (`≤ 6`), `J = 6` (`≤ 5`),
  `J = 7` (`≤ 4`) (`sweep.py`). For `J = 2`, 71 of the 136 pairs with sizes
  `≤ 16` have none; smallest `(1,1)`.
* *Not covered by the theorem (but see Theorems 21.8–21.10 below):* `J ≡ 2 (mod 4)`, `J ≥ 10`; patterns whose
  multiplicities do not nest (e.g. three distinct sizes at `J = 3`, where a
  search finds placements but there is no rule).
* *Hubs that carry hubs* (centre, `J` mids, `B` hubs per mid, `M` leaves per
  hub): Lemma 21.2 applies unchanged, and with computer-found bases gives
  every `M ≥ 1` for the ten pairs `(J,B)` = (2,2), (2,3), (3,2), (2,4),
  (4,2), (3,3), (5,2), (2,5), (4,3), (3,4) (certificates in
  `src/attack2/explore/unequal/jbm_bases.jsonl`; **Observation** plus the
  lemma; no general formula). A fully layered top is impossible for
  `B ≥ 2` (argument in the report; one referee, K, found no gap).
* *Fails:* the report's claim that "cells `1..2K` hold the hubs and one leaf
  each with lengths `1..K`" is impossible for `B ≥ 2`. Counterexample
  (referee K): `(J,B,M) = (2,2,2)`, mids 13 (hubs 1, 2) and 14 (hubs 4, 7),
  leaves `1:{3,9}`, `2:{5,11}`, `4:{8,10}`, `7:{6,12}`. The claim holds only
  with the extra hypothesis `Σ hubs = K²`.
* *Literature (search of 6 Dec, `src/attack2/explore/literature3/REPORT.md`):*
  that all banana trees are graceful is **Classical** (Hrnčiar and Monoszová
  2007; Sethuraman and Jesintha 2009), and a labelling with the apex at 0 is
  in print for odd apex degree (Hrnčiar–Monoszová, as restated by Superdock,
  arXiv:1402.6570 and arXiv:1403.1564). Rebuilt from Superdock's sketch, that
  labelling is not a growth placement: a mid labelled 1 hangs from the apex.
  Shifting the labels above a threshold to make room is a standard move at
  the boundary of an α-labelling (Maheo–Thuillier 1982, Slater 1982,
  Koh–Rogers–Tan 1981, Huang–Kotzig–Rosa 1982). A seam crossed only by the
  long edges, new leaves placed by `σ, π`, and preservation of growth were
  not found in the sources opened. Not opened: Sethuraman–Jesintha 2009,
  Bhat-Nayak–Deshmukh 1996, Chen–Lü–Yeh 1997, the originals of the
  1982 papers.
* *Opened 6 Dec (PDF supplied by the author):* J. Jeba Jesintha and
  G. Sethuraman, "All arbitrarily fixed generalized banana trees are
  graceful", Math. Comput. Sci. 5 (2011) 51–62. Its Corollary 2.7 (take
  `d = 0`) says: a root, `r` paths of equal length, and a star of *any* size
  at the end of each path, is graceful. So **gracefulness of `S(J,A,M)` for
  every `J`, `A` and every choice of hub sizes is Classical**; Corollary 2.5
  is the banana case and cites the 2009 paper. The method is the
  Hrnčiar–Haviar transfer of pendant edges. For odd `r` the root gets 0 and
  the path vertices are labelled `0, n, 1, n−1, 2, …` level by level
  (formula (2.1)), and transfers never change a label. So for `r ≥ 3` the
  root has a neighbour labelled 1 whose next path vertex is far away (for
  `r = 3` bananas: root edges `n, 1, n−1`, then `n−2, n−3, n−4`): lengths do
  not decrease away from 0, and the labelling is **not a growth placement**
  (read off the formulas; not implemented). Even `r` is reduced to odd `r`
  by gluing a caterpillar. What §20–§22 add to this paper is therefore the
  growth property with the centre at 0, not gracefulness.

### Deals that use a hub more than once

**Result.** Lemma 21.2 allows a hub to appear several times in one
insertion. Used that way it reaches far more size patterns than the nested
windows of Theorem 21.5: it gives the first rule for `J ≡ 2 (mod 4)`, hubs
of size 1 for `J ≡ 3 (mod 4)`, and a rule in which one large middle hub
absorbs any balanced pattern. One linear condition explains almost
everything it misses.

A multiset `X` of `D` integers is a *jump multiset* if
`X = {ρ(x) − x : x ∈ [1, D]}` for a permutation `ρ` of `[1, D]`. At a seam
of offset `c` where every hub is eligible, Lemma 21.2 with `k = D` says:
hub `i` can receive `d_i` new leaves, all `i` at once, whenever the shifts
`b_i − c`, each taken `d_i` times, form a jump multiset (take
`σ(x) = x`, `π = ρ`). Jump multisets are closed under union (consecutive
blocks). In the §20 builds every hub is eligible at the seam of Lemma 21.3
(all mids lie above it), and "mid `> p`" cannot be dropped: a leaf added
to a hub whose mid is `≤ p` is longer than the mid–hub edge, against
Theorem 7.

*Shifts of the bases* (hub minus `J`; `J = 2k` or `2k+1`). Families 1 and
3 and `J = 3`: `[−k, k]`. Family 2 and `J = 6`: `[−k, k] ∖ {0}`. Family 4
(`J = 2k ≡ 2 mod 4`, `J ≥ 10`, base size 2):
`F = [−(k+1), k] ∖ {−k, −1}`. Theorem 20.11 with `J ≡ 3 (mod 4)`, `J ≥ 7`
(base size 1): the placement has the seam `(2J−1, J−1)` of offset `J`
with every hub eligible (cell `2J+1` is a leaf of length `J` on hub
`J+1`; the other `J−1` leaves have lengths `[1, J−1]` and lie below the
seam; all mids are `≥ 2J`), and shifts
`S′ = [−(k+1), k] ∖ {−(k−1)}`. *Observation:* the Theorem 20.11
placements with `J ≡ 2 (mod 4)` have no seam except the trivial one
(`J ≤ 402`).

**Lemma 21.6 (jump multisets; Proved).**
(a) *Sandwich.* If `Y` is a jump multiset of size `v − 1`, then
`Y ∪ {v, −v}` is one.
(b) `{a, …, a, −a, …, −a}` (`e` of each) is a jump multiset if and only if
`a` divides `e`.
(c) *Atoms.* Let `A` be a multiset of nonzero integers with sum 0 and no
proper nonempty sub-multiset of sum 0. Then `A` together with
`(max A − min A) − |A|` zeros is a jump multiset.

*Proof.* (a) On `[1, v+1]` send `1 ↦ v+1`, `v+1 ↦ 1`, and realise `Y` on
`[2, v]`. (b) Every point moves by `±a`, so inside its residue class mod
`a`, which is a path with steps `a`, it moves to a neighbour; such a
permutation of a path is a product of disjoint swaps of neighbours, so
every class has an even number of points. The classes of `[1, 2e]` have
`⌊2e/a⌋` or `⌈2e/a⌉` points, all even exactly when `a | e`. Conversely
swap `x ↔ x + a` in blocks of `2a`. (c) Order `A` as `a_1, a_2, …`: take
a positive element when the running sum is `≤ 0` and a negative one
otherwise. One of the needed sign is always left, because the remaining
elements sum to minus the running sum, and the running sum does not
return to 0 early (that would be a proper zero-sum part). The partial sums
stay in `[min A + 1, max A]` and are distinct (a repeat would give a
zero-sum segment). So the points `x + s_j` form one cycle
`x + s_{j−1} ↦ x + s_j` inside an interval of `max A − min A` points; fix
the other points. ∎

So `{2, 2, 2, −2, −2, −2}` is not a jump multiset, although it passes the
obvious tests (sum 0, and the `j` largest values sum to at most
`j(D − j)`).

**Proposition 21.7 (sum condition; Proved).** If a size vector is reached
from a base of size `b_0` by insertions at seams of offset `J`, the hubs
`h_i` being fixed, then `Σ (h_i − J)(M_i − b_0) = 0`. Hence, whatever `J`:
`(x+c, x, …, x, x−c)` is never reached from a base whose shifts sum to 0;
`(x, …, x, y)` with `y ≠ x` is never reached when 0 is not a shift
(Family 2, `J = 6`); and for `J = 3` (shifts `−1, 0, 1`) the vectors
reached are exactly those with two equal sizes, so three distinct sizes
at `J = 3` are out of reach of deals from this base.

*Proof.* In each insertion `Σ (π(i) − σ(i)) = 0`. For `J = 3` the
condition says the hubs at `±1` get equally many new leaves, and swaps
`{1, −1}` with zeros realise every such deal. ∎

**Theorem 21.8 (unequal hubs, `J ≡ 2 mod 4`; Proved).** Let `J = 2k ≥ 10`
with `k` odd, all sizes `≥ 2`, distinct sizes `v_1 > … > v_r` with
multiplicities `n_j` and partial sums `N_j = n_1 + … + n_j`. Then
`B(M_1..M_J)` has a growth placement with the centre at 0 if
(a) `N_1, …, N_{r−1} ∈ {1, 3, 5, …, k}`; or
(b) `N_1, …, N_{r−1} ∈ {1, 4, 6, …, k−1}`; or
(c) `N_1 = 2`, `v_1 − v_2` is even, and `N_2, …, N_{r−1} ∈ {3, 5, …, k}`.

*Proof.* Start from the Theorem 20.7 placement of `S(J,2,v_r)` (Family 4),
seam `(2J, J)`, shifts `F`. Rows: `R_N = {0, ±2, ±4, …, ±(N−1)}` for odd
`N ≤ k`, the jumps of the reversal of `[1, N]`; they are even and at most
`k−1` in absolute value, so they lie in `F` (`k` is odd).
`Y_4 = {−3, 0, 1, 2}`, the jumps of `1 ↦ 2, 2 ↦ 4, 3 ↦ 3, 4 ↦ 1`, and
`Y_{N+2} = Y_N ∪ {±(N+1)}` by the sandwich, for even `N`; for
`N ≤ k−1` these lie in `F` (`k ≥ 5`, and the largest value is
`N − 1 ≤ k − 2`). And `{2, 2, −2, −2}`, the jumps of
`1 ↦ 3, 2 ↦ 4, 3 ↦ 1, 4 ↦ 2`. The chains are nested:
`R_1 ⊂ R_3 ⊂ … ⊂ R_k`; `{0} ⊂ Y_4 ⊂ Y_6 ⊂ … ⊂ Y_{k−1}`;
`{±2} ⊂ R_3`. Let `U_j` be the chain member with `N_j` hubs, `U_r` all
hubs. For `j < r` deal `v_j − v_{j+1}` copies of the row `U_j` (in case
(c), for `j = 1`, `(v_1 − v_2)/2` copies of `{2, 2, −2, −2}`). A hub in
`U_j ∖ U_{j−1}` ends with `v_j` leaves. ∎

Example: `J = 10`, sizes `6, 4, 4, 3, 3, 2, 2, 2, 2, 2` (`N = 1, 3, 5`).

**Theorem 21.9 (a smallest size of 1, `J ≡ 3 mod 4`; Proved).** Let
`J = 2k+1 ≡ 3 (mod 4)`, `J ≥ 7`, with smallest size `v_r = 1`. If no even
`N_j` follows an odd one (`j < r`) and `N_{r−1} ≤ J − 4`, then
`B(M_1..M_J)` has a growth placement with the centre at 0.

*Proof.* Theorem 20.11 base, seam `(2J−1, J−1)`, shifts `S′`. The windows
of Theorem 21.5 (punctured of radius `N_j/2`, full of radius
`(N_j − 1)/2`) have radius `≤ k − 2`, so they lie in `S′`, and they nest
as in Theorem 21.5. Deal `v_j − v_{j+1}` copies of each (Lemma 21.4). ∎

**Theorem 21.10 (a large middle hub; Proved).** Take a base with shifts
`[−k, k]` and base size `b_0` (`b_0 = 1` for `J ≡ 1 mod 4` and `J = 3`;
`b_0 = 2` for `J ≡ 3 mod 4`, `J ≥ 7`). Put sizes `M_t ≥ b_0` on the hubs
of shift `t ≠ 0` so that `Σ t (M_t − b_0) = 0`. Split the multiset `E` in
which `t` occurs `M_t − b_0` times into atoms `A_1, …, A_s` as in Lemma
21.6(c), and let `z = Σ (max A_i − min A_i − |A_i|)`. Then for every
`M_0 ≥ b_0 + z` the tree with these sizes and `M_0` on the middle hub has
a growth placement with the centre at 0. Always `z ≤ (k−1)|E|`.

*Proof.* Each `A_i` with its zeros is a jump multiset (Lemma 21.6(c));
further zeros are fixed points; insert the union by Lemma 21.2. Each atom
has at least 2 elements and spread at most `2k`. ∎

*How far deals reach.* *Observation:* for every size vector in the ranges
`J = 3` (sizes `≤ 8`), `4` (`≤ 7`), `5` (`≤ 6`), `6, 7` (`≤ 5`), `8, 9`
(`≤ 4`), `10` (`≤ 6`), `11` (`≤ 4`), `12, 13` (`≤ 3`), `14` (`≤ 4`), `15`
(`≤ 3`), a vector is reached by a deal from the §20 bases exactly when
some placement of the sizes on the hubs, all at least the base size,
satisfies the sum condition, except `(2, 2, 2, 1, …, 1)` at `J = 6, 8, 12` (three distinct nonzero
jumps on `[1, 3]` cannot sum to 0) and `(3, 3, 2, …, 2)` at `J = 10, 14`
(`D = 2` forces the jumps `±1`, and `−1 ∉ F`). At `J = 10`, sizes
`2..6`: Theorem 21.5 reaches none of the 1001 vectors, deals reach 996.
At `J = 10, 14` no vector containing a 1 is reached (no base of size 1
with a seam). **Conjecture (interval support):** a multiset with sum 0
whose support together with 0 is an interval is a jump multiset.
Evidence: no failure among all such multisets with `D ≤ 12` (referee DD),
all 671,091 zero-free ones with at most 24 elements, hence any number of
zeros added (`src/attack2/explore/jumps/jm.cpp`; coordinator re-ran sizes
10, 14, 16), and 3,000 random ones with `D` up to about 45 (helper).
It is Proved when one side of the support is within `{1, 2}`
(Theorem 21.12 below). The interval
matters: `{±1, ±5, ±5}` is not a jump multiset. If true, then from a base
with shifts `[−k, k]` or `[−k, k] ∖ {0}` every vector with all sizes
above the base size is reached exactly when the sum condition can be met.

*Refereeing.* Referees CC and DD
(`src/attack2/referee_deal23_CC/REPORT.md`,
`referee_deal23_DD/REPORT_full.md`), own implementations: no gap found in
Lemma 21.6, Proposition 21.7, Theorems 21.8–21.10 or the shift sets; the
hypotheses as printed here include their wording repairs. Machine
support, every placement checked from the tree definition: Theorem 21.8
exhaustively on 341 (CC) and 698 (DD) vectors, `J` up to 38, and 193 +
1,500 random, `J` up to 402; Theorem 21.9 on 721 (CC) and 3,432 (DD)
vectors and 200 + 1,500 random, `J` up to 403; Theorem 21.10 on 150 + 513
random builds; the reach table recomputed by both in every row.
Coordinator: 385 builds. Found by a helper
(`src/attack2/explore/deal23/REPORT.md`). *Literature* (a third search, helper's reading, 6 Dec): jump multisets
are known as the *diagonal X-rays* or *displacement patterns* of
permutations (Bebeacua, Mansour, Postnikov, Severini, ENDM 20 (2005)
193–203; Nordh, Discrete Math. 308 (2008) 1653–1664). **Classical:** the
majorisation condition is necessary and not sufficient (`{2,2,2,−2,−2,−2}`,
Nordh); recognising a jump multiset is NP-complete in general (stated in
both, citing Brunetti, Del Lungo, Gritzmann, de Vries, TCS 406 (2008)
63–71, not opened); for `Z_n` M. Hall's theorem settles it (Proc. AMS 3
(1952) 584–587). The open conjecture there is for multisets without
repeated values. A fourth search (helper, 6 Dec, `src/attack2/lit/REPORT_jumps.md`, which
lists what was opened and what was only seen cited): **Classical**
special cases with every value once: `{−k, …, k}` (extremal Langford
sets; Bermond–Brouwer–Germa, Simpson, as cited by Nordh) and `±[1, a]`
(Nordh, Theorem 28); `±[d, d+t−1]` is a jump multiset on `[1, 2t]`
exactly when `t ≥ 2d − 1` ("signed Langford sequences": Brown–Jordon,
Australas. J. Combin. 79 (2021) 234–249; Jordon–Mitchell, Discrete Math.
345 (2022) 112719, abstract only). For Lemma 21.11: that a 321-avoiding
permutation is coded by two lattice paths is Classical
(Billey–Jockusch–Stanley 1993; Claesson–Kitaev, arXiv:0711.2684), and
Reifegerste (arXiv:math/0212247, Theorem 3.1) reads its positive jumps
as lengths of intervals none inside another; the statement about the
whole jump multiset (columns and rows together) was not found. Nothing
was found on multisets with repeated values and interval support, so
Theorem 21.12 and the two conjectures above have no known source;
several papers could not be opened, and novelty is not established.

**Lemma 21.11 (skew shapes; Proved).** Let `0 ≤ b_1 ≤ … ≤ b_α` and
`0 ≤ c_1 ≤ … ≤ c_α ≤ β` with `b_i ≤ c_i`. Draw column `i` as the cells
of heights `b_i ≤ y < c_i`, and let `w_y` be the number of columns
through row `y` (`0 ≤ y < β`). Then the column heights `c_i − b_i`
together with the numbers `−w_y` form a jump multiset of size `α + β`.

*Proof.* The lower edge of the shape is a lattice path from `(0, 0)` to
`(α, β)` whose `i`-th east step is at height `b_i`; number its steps
`1..α+β`. The `i`-th east step has number `s_i = i + b_i`, and the north
step out of height `y` has number `x_y = y + 1 + #{i : b_i ≤ y}`. For the
upper edge, with east steps at heights `c_i`, the numbers are
`t_i = i + c_i` and `ℓ_y = y + 1 + #{i : c_i ≤ y}`. Each family of numbers
is exactly `[1, α+β]`, so `ρ(s_i) = t_i`, `ρ(x_y) = ℓ_y` is a permutation.
Its jumps are `c_i − b_i` and, since `c_i ≤ y` implies `b_i ≤ y`,
`#{c_i ≤ y} − #{b_i ≤ y} = −w_y`. ∎

A rectangle gives `{u^v, (−v)^u}`; a Ferrers diagram gives a partition
against its conjugate. On the bench: every east step slides up from the
lower path to the upper path, every north step slides back.

**Theorem 21.12 (one side within `{1, 2}`; Proved).** Let `X` have sum 0,
every negative element equal to `−1` or `−2`, and positive elements whose
set of values is `[1, M]`. Then `X` is a jump multiset. The same holds
with the signs exchanged. So the interval-support Conjecture holds
whenever the support on one side is within `{1, 2}`.

*Proof.* Zeros are fixed points; drop them. Let `P` be the positive part
(`α` elements, sum `σ`), `n_1`, `n_2` the numbers of `−1`s and `−2`s, so
`σ = n_1 + 2n_2`, and `r = σ mod 2`.
*Graph.* On vertices `0..K`, `K = ⌊(M+1)/2⌋`, draw for each `h ∈ P` an
edge labelled `h`: `{k, k+1}` if `h = 2k+1`, a loop at `k` if `h = 2k`.
Every label is the sum of its ends, and the path `0–1–…–K` is present.
*Parity.* Every non-loop edge has one even and one odd end, so the number
of odd-degree vertices among the even vertices, and among the odd ones, is
`≡ σ (mod 2)`. Let `F` be the odd-degree set, with `0` and `1` toggled if
`r = 1`; `F` has an even number of vertices of each parity. Pair them
consecutively within each parity. For a pair `u < v` and each
`k = u+1, u+3, …, v−1` replace one loop at `k` (it exists: `2 ≤ 2k < M`)
by the edge `{k−1, k+1}`, label still `2k`. Different pairs use different
`k` (disjoint intervals within a parity, opposite parities of `k` between
them). Afterwards the odd-degree set is `{0, 1}` if `r = 1`, empty if
`r = 0`, and the graph is still connected.
*Trail.* Take an Euler trail `0 = v_0, v_1, …, v_α = r`. Its labels
`h_i = v_{i−1} + v_i` are `P` in some order. Put `o_i = v_i`
(`1 ≤ i < α`); then `Σo_i = (σ − r)/2 ≥ n_2` (as `n_1 ≡ r`). Choose
`0 ≤ o′_i ≤ o_i` with sum `n_2`.
*Shape.* `b_1 = 0`, `c_i = b_i + h_i`, `b_{i+1} = c_i − o′_i`. Both
sequences are nondecreasing (`h_i ≥ o_i`, `h_{i+1} ≥ o_i`), consecutive
columns share `o′_i` rows, and columns `i`, `i+2` share none
(`h_{i+1} ≥ o_i + o_{i+1}`). So every row has width 1 or 2, exactly `n_2`
have width 2, there are `σ − n_2 = n_1 + n_2` rows, and Lemma 21.11 gives
`X`. For the mirror statement take the inverse permutation. ∎

The hypothesis on `P` is needed: of the zero-free multisets with sum 0,
negatives in `{−1, −2}` and `D ≤ 12`, exactly 47 are not jump multisets;
all 47 pass the majorisation test and each misses a value of `[1, M]`.
Lemma 21.11 alone does not prove the Conjecture: **Fails** at 15 elements,
`{5,5,5,4,3,2,1,−6,−5,−4,−3,−2,−2,−2,−1}` is a jump multiset but comes
from no skew shape. For the gadget Conjecture of §22: `P_a ∪ P_b`
(`a < b`) never splits into two interval-support halves (Proved, same
referees), so the interval-support Conjecture would not settle it by the
parity split.
**Conjecture (gaps of at most 2).** If `ΣX = 0`, the positive values of
`X` are exactly `[1, M]`, and the negative sizes `v_1 < v_2 < …` have
`v_1 ≤ 2` and `v_{k+1} − v_k ≤ 2`, then `X` is a jump multiset. This
contains the interval-support Conjecture and Theorem 21.12.
*Observation:* true for all 255,378 zero-free cases with at most 18
elements (helper; coordinator re-ran sizes 8, 12, 14). A gap of 3
**Fails**: `{2,2,2,2,1,−3,−3,−3}` is not a jump multiset. **Proved**
(`src/attack2/explore/jumps2/REPORT.md` Lemma I and Corollary U, with the
repairs of referees JJ and KK, `src/attack2/referee_gadget2_JJ/REPORT.md`,
`referee_gadget2_KK/REPORT.md`): skew shapes without empty rows are the
same as families of nonempty intervals on a line with none strictly
inside another (cells covered = column heights, interval lengths = row
widths); and interval support with `M ≥ 2`, `p_1 ≥ 2` and
`(p_1 − 1) + 2(p_2 − 1) ≥ 3 + Σ_{j ≥ 3} j·q_j` (`p_i`, `q_j` the numbers
of `i` and `−j`) gives a jump multiset, as a union of two cases of
Theorem 21.12.

*Refereeing:* referees GG and HH (`src/attack2/referee_jumps_GG/REPORT.md`,
`referee_jumps_HH/REPORT.md`), own implementations: no gap in either
proof; the construction of Theorem 21.12 run on all 3,334 zero-free
multisets with at most 24 elements and 20,000 (GG) and 6,000 (HH) random
large ones, every output checked; the count 47 reproduced by both.
Coordinator: Lemma 21.11 on 20,000 random shapes. Found by a helper
(`src/attack2/explore/jumps/REPORT.md`, Lemma S and Theorem A there; its
sentence that skew shapes are exactly the order-preserving realisations
holds for derangements only, referee GG, smallest counterexample `321`).
Novelty is not established: 321-avoiding permutations and skew shapes are
a known pairing (Billey–Jockusch–Stanley 1993, not opened), and the
jump-multiset reading may be known.

## 22. Longer stems: a finite core at the two ends

**Result.** For stems of any length `A`, a finite pattern at the two ends of
the label line (a *core*) gives a growth placement of `S(J,A,M)` with the
centre at 0 for every hub size `M ≥ q` at once. Cores have been found by
computer for `A = 3` (`J = 4..40` and 15 further values up to 71) and `A = 4` (`J = 3..22, 24, 26`). For
`A = 4` there is now a formula for every `J` (Theorem 22.16, below); for
`A = 3` there is a formula for every `J ≡ 2, 3 (mod 4)` from `J = 14`
and `19` on (Theorems 22.26, 22.27);
for other `J` the question is reduced to one puzzle on the bottom line
(Lemma 22.22).
*Credit for the whole section.* As graceful trees, everything in this
section is **Classical**; what the section proves is the stronger growth
placement with the centre at 0. Equal hubs: `S(J,A,M)` has the same
number of branches at every vertex of a given distance from the centre,
so it is a *symmetrical tree*, graceful with the root at 0 (Stanton and
Zarnke 1973, as cited by Superdock, arXiv:1403.1564, Thm 2.22; Poljak and
Sûra 1982; explicit formula in Rofa, arXiv:2109.09511, Thm 1). Gallian's
survey attributes this to Bermond and Sotteau 1976, but the scan of that
paper opened by the sixth literature search
(`src/attack2/lit/REPORT_families.md`) contains no statement about trees.
Unequal hubs: `S(J,A,(M_i))` is a *generalized banana tree* (stars joined
to an apex by paths of one fixed length), graceful by Hrnčiar and
Monoszová 2007 (seen via Superdock) and Jesintha and Sethuraman 2011
(section 21). Equal-leg spiders `S(J,A,1)`: Bahls, Lake and Wertheim 2010,
who note it follows from Poljak–Sûra. The "c-symmetrical equidescendent"
class of Poljak and Sûra itself (definitions from Edwards and Howard's
2006 survey, original unopened) does not contain trees with two different
hub sizes away from the root, so for unequal hubs the credit is the
banana papers, not Poljak–Sûra.

`S(J,A,M)`: centre `w_0`, `J` stems `w_0 w_1 … w_A`, each hub `w_A` carrying
`M` leaves; `m = J(A+M)`.

**Coordinates.** `w_k` is *on top* if `k` is odd, *at the bottom* if `k` is
even; a leaf may be on either side. A top vertex with label `x` has coordinate
`u = m − x`; a bottom vertex has coordinate equal to its label; the centre is
bottom coordinate 0. An edge between the two sides has length `m − (u + b)`;
call `u + b` its *co-length*. An edge within one side has length equal to the
difference of coordinates.

**Core data** for `(J, A, q)`: for each stem, path coordinates `c_1..c_A`
(`c_0 = 0`), `q` core leaves on the hub, each marked *same side* as the hub or
*opposite*, and an offset `δ`. Let `s` be the total number of same-side
leaves, `T` the number of top coordinates, `B = J(A+q) − T` the number at the
bottom, `K = J(A+q) − s`. Hypotheses:

* (T) the top coordinates are exactly `[0, T−1]`; (B) the bottom coordinates
  are exactly `[1, B]`;
* (S) the same-side leaf lengths `|c_A − c_f|` are exactly `[1, s]`;
* (K) the co-lengths `c_{k−1} + c_k` (`1 ≤ k ≤ A`) and `c_A + c_f` (opposite
  leaves) are exactly `[0, K−1]`;
* (P) the offsets `δ` are exactly `[s+1, s+J]`, and the values `c_A + δ` are
  exactly the next `J` coordinates on the hub's side: `[T, T+J−1]` if the hub
  is on top, `[B+1, B+J]` if at the bottom;
* (O) `c_k > c_{k−2}` for `3 ≤ k ≤ A`, and `c_f > c_{A−1}` for every opposite
  leaf.

**Lemma 22.1 (core lemma; Proved).** If core data exist for `(J, A, q)`, then
for every `M ≥ q`: put `R = M − q`, give hub `i` the further leaves at
coordinates `c_A + δ_i + Jt` (`t = 0..R−1`) on its own side, and turn
coordinates into labels. The result is a growth placement of `S(J,A,M)` with
the centre at 0.

*Proof.* *Edges.* Sides alternate along a stem starting from the bottom
centre, so every path edge joins the two sides; so does every opposite leaf.
Same-side core leaves and the dealt leaves lie within one side. That is
`JA + (Jq − s) + s + RJ = m` edges.
*Labels.* Top coordinates `[0, T−1]` are labels `[m−T+1, m]`; bottom
coordinates are labels `[1, B]`. By (P) the dealt coordinates fill the next
`R` rows of `J` cells on the hub's side; as `m − T − RJ = B`, in either case
they are the labels `[B+1, m−T]`.
*Lengths.* (S) gives `[1, s]`. Dealt leaves have lengths `δ + Jt`, which by
(P) are `[s+1, s+RJ]`. Co-lengths `[0, K−1]` give lengths `[m−K+1, m]`, and
`m − K = s + RJ`.
*Decrease.* On a stem, edge `k+1` is shorter than edge `k` exactly when
`c_{k+1} > c_{k−1}`; for `k = 1` this is `c_2 > 0`, true for a bottom
coordinate, and otherwise it is (O). The hub's parent edge has co-length
`≤ K−1`, so length `≥ s + RJ + 1`, more than every same-side or dealt leaf.
An opposite leaf is shorter than the parent edge exactly when
`c_f > c_{A−1}` (automatic for `A = 1`), which is (O). Apply Theorem 7. ∎

Theorem 20.6 (the hub-set rule) is the case `A = 2`, `q = 1`, `T = J`.

*Worked core, `A = 3`, `J = 4`, `q = 2`.* Stems `(u_1, b_2, u_h; top leaf,
bottom leaf; δ)`: `(1,5,8; 11,7; 5)`, `(4,1,9; 10,3; 6)`, `(3,4,5; 7,6; 7)`,
`(0,2,6; 2,8; 8)`. At `M = 2` (`m = 20`) the stems are `0–19–5–12` with
leaves 9, 7; `0–16–1–11` with 10, 3; `0–17–4–15` with 13, 6; `0–20–2–14`
with 18, 8.

**Corollary 22.2 (Proved, given computer-found cores).** `S(J,A,M)` has a
growth placement with the centre at 0 for
* `A = 3`, `J = 4..37`, every `M ≥ 2`; and `M = 1` for `J = 4..11, 16, 17`;
* `A = 4`, `J = 3..22, 24, 26`, every `M ≥ 1`.

Each case is Lemma 22.1 applied to a stored core
(`src/attack2/explore/stems3/certs_A3.jsonl`, `certs_A4.jsonl`,
`certs_A3q1.jsonl`; `src/attack2/referee_stems_M/certs_A3q1_mixed.jsonl`).
The hypotheses are finite and were checked by three separately written
programs, and the resulting placements against the tree definition for
`M = q..100` (referee M). For other `J` the search timed out (`A = 3`:
`J = 38, 39`; `A = 4`: `J = 23, 25, 27..30`, all settled since for `M ≥ 2`
by Theorem 22.16); nothing is known to fail. Later cores for `A = 3`,
`J = 38` and `J = 40` (`src/attack2/explore/a3bool/certs_hook.jsonl`,
`certs_u0.jsonl`; SAT solver; helper's two checkers `M = 2..8`, coordinator
`M = 2..100`; referee EE, own program, `M = 2..60`,
`src/attack2/referee_gadget_EE/REPORT.md`) extend the list. Further cores, all with the hooked top of Lemma 22.22
and a fixed pairing of the bottom cells, for `J = 39, 42, 43, 46, 47, 50,
51, 54, 55, 58, 59, 62, 63, 67, 71`
(`src/attack2/explore/bp3/certs_dcc.jsonl`; helper's three checkers
`M = 2..14`; coordinator, own program from the tree definition,
`M = 2..40` and `100`; referee LL, own program, hypotheses and trees for
`M = 2..60`, `src/attack2/referee_bp3_LL/REPORT.md`). So for `A = 3` cores are
known for `J = 4..40`, every `J ≡ 2, 3 (mod 4)` up to 63, and `J = 67, 71`;
`J = 41` and the other `J ≡ 0, 1 (mod 4)` above 40 are undecided.
Example with `M = 1`: `S(4,3,1)`, stems `0–16–5–10–8`, `0–12–2–6–7`,
`0–13–4–11–14`, `0–15–1–9–3`.

**Proposition 22.3 (Proved).** A core for `A = 3`, `q = 1` *in which every
core leaf is on top* exists only if `J ≡ 0, 1 (mod 8)`.

*Proof.* Stems `(u_1, b_2, u_h; u_f)`, `b_2` a permutation of `[1, J]`,
`T = 3J`, `s = J`. (P): `Σu_h = Σ[3J,4J−1] − Σ[J+1,2J] = 2J² − J`. (K):
`2Σu_1 + 2Σb_2 + Σu_h = Σ[0,3J−1]`, so `Σu_1 = 3J(J−1)/4`. (T):
`Σu_f = (7J² + J)/4`, so `Σ(u_f − u_h) = (5J − J²)/4`. With
`Σ|u_f − u_h| = J(J+1)/2` by (S), the sum of `u_h − u_f` over leaves with
`u_f < u_h` is `3J(J−1)/8`, an integer. ∎

This restricts one core form only: cores with leaves on both sides exist for
`J = 4..11` (referee M), which is where `M = 1` in Corollary 22.2 comes from.

*Refereeing.* Lemma 22.1 and Proposition 22.3: referees M and N
(`src/attack2/referee_stems_M/REPORT.md`, `referee_stems_N/REPORT.md`), own
implementations, no gap found; exhaustive comparison of "hypotheses hold"
against the tree definition on 34 small `(J, A, q)` (M) and 5,338 + 300
negative controls. Found by a helper
(`src/attack2/explore/stems3/REPORT.md`, which also records the dead ends:
exact layering of the zigzag, a lift from `A` to `A+2`, reuse of the `A = 2`
hub sets, affine templates in `J`).

*Open.* Explicit cores for every `J` for `A = 3` (`A = 4` is done for
`M ≥ 2`: Theorem 22.16); a rule in `A`
(cores found for `A = 5, 6` only at `J ≤ 5`); `S(3,3,M)` small cases and
`S(2,3,2)`, which has no centre-0 placement. *Literature:* the trees are
symmetrical trees, graceful by Bermond and Sotteau (**Classical**), and
with unequal hubs by Jesintha and Sethuraman 2011 (§21); growth
placements of them for `A ≥ 3` were not found in the sources opened
(`src/attack2/explore/literature3/REPORT.md`, 6 Dec). The *labelling* of
Lemma 22.4 is the Huang–Kotzig–Rosa amalgamation of two α-type labellings
(1982; as restated in Superdock's thesis, arXiv:1403.1564, Theorems
2.33–2.34), identical on every case compared for even `A`; that it preserves
growth, and the converse Proposition 22.5, were not found.

### One more stem, for stems of any length

**Result.** The step "centre at 0 with `J` stems ⇒ hub at 0 with `J+1`
stems" (Lemma 20.4) holds for every stem length, and it is the only way the
natural opening can succeed. So for these trees the whole question is: does
`S(J,A,M)` have a growth placement with the centre at 0?

**Lemma 22.4 (one more stem; Proved).** Let `A ≥ 1`. If `S(J,A,M)` has a
growth placement with the centre at 0, then `S(J+1,A,M)` has a growth
placement with a hub at 0.

*Proof.* Let `N = J(A+M)`, `m = N + A + M`. Put the new hub at `x_0 = 0` and
its `M` leaves at `m−M+1..m`. Walk down the new stem: `x_{2j−1} = m−M−j+1`,
`x_{2j} = j`, for steps `1..A`; step `i` has length `m−M−i+1`, so the walk
uses the lengths `N+1..m−M` in decreasing order and the leaves use
`m−M+1..m`. The walk ends at the centre `x_A`. The unused labels are the
interval `[⌊A/2⌋+1, m−M−⌈A/2⌉]` of `N` cells, and `x_A` is the cell just
below it (`A` even, `x_A = A/2`) or just above it (`A` odd,
`x_A = m−M−(A−1)/2`). Copy the old placement there: old label `y` goes to
`x_A + y` (`A` even) or `x_A − y` (`A` odd). Old lengths `1..N` are kept, so
all lengths `1..m` occur once. From the hub at 0 the lengths decrease along
the walk, every edge at the centre is `≤ N`, and beyond the centre the old
order holds. Apply Theorem 7. ∎

**Proposition 22.5 (the opening is forced; Proved).** Let `A ≥ 2`, `K ≥ 2`.
`S(K,A,M)` has a growth placement with a hub at 0 and all of that hub's
leaves at `m−M+1..m` if and only if `S(K−1,A,M)` has a growth placement with
the centre at 0.

*Proof.* "If" is Lemma 22.4. "Only if": lengths are placed longest first
(Theorem 7). Once the hub's leaves hold `m−M+1..m`, the only placed vertex
with an unplaced neighbour is the end of the walk. The used labels are
`{0..lo} ∪ {hi..m}` with the walk's end at `lo` or `hi`, so of the two
candidates `x ± L` for the next length `L` the outward one is used or off the
line; the first step is `m−M`, the second is 1 because `2m−2M−1 > m`. So the
walk is the one in Lemma 22.4, and what remains is the interval of `N` cells
with lengths `1..N` and the centre next to one end, which after shifting (and
reflecting when `A` is odd) is a growth placement of `S(K−1,A,M)` with the
centre at 0. ∎ (Written out for general `A` by referee A,
`src/attack2/referee_stems_A/REPORT.md`.)

**Lemma 22.6 (Proved).** `S(2,3,2)` has no growth placement with the centre
at 0; hence the opening of Proposition 22.5 fails for `S(3,3,2)`. The proof
is a case analysis by length, 10 down to 2, short enough to follow by hand
(`src/attack2/explore/longstems/REPORT.md`, "S(2,3,2)"); two exhaustive
programs agree.

**Corollary 22.7 (Proved, given the stored cores).** `S(K,A,M)` has a growth
placement (hub at 0) for
* `A = 3`, `K = 5..38`, every `M ≥ 2`; and `M = 1` for `K = 5..12, 17, 18`;
* `A = 4`, `K = 4..23, 25, 27`, every `M ≥ 1` (and every `K ≥ 4`, `M ≥ 2`,
  by Theorem 22.16).

*Refereeing.* Lemma 22.4, Proposition 22.5 and Lemma 22.6: referees A and B
(`src/attack2/referee_stems_A/REPORT.md`, `referee_stems_B/REPORT.md`), no
gap found; brute-force counts of the two sides of Proposition 22.5 agree on
every case run. Coordinator's check of Corollary 22.7
(`src/attack2/explore/stems3/coord_lift.py`): every stored core lifted and
tested against the tree definition for 40 values of `M`, 2,720 placements.

### Stems of length 4: every odd number of stems

**Result.** For stems of length 4 there is an explicit core for every odd
`J ≥ 5`, with two first leaves per hub. Its even-position leaves are a
pairing doubled: the one from §20 when `J ≡ 1 (mod 4)`, a new one (`R`,
below) when `J ≡ 3 (mod 4)`.

**Theorem 22.8 (Proved).** `S(J,4,M)` has a growth placement with the centre
at 0 for every odd `J ≥ 5` and every `M ≥ 2`. (With the stored cores of
Corollary 22.2: every odd `J ≥ 3`, `M ≥ 2`.) By Lemma 22.4, `S(K,4,M)` has a
growth placement with a hub at 0 for every even `K ≥ 4` and `M ≥ 2`.

*The core* (`A = 4`, `q = 2`, both core leaves at the bottom with the hub;
`J = 2k+1`). Stem `j = 0..J−1`:

    u_1 = J−1−j,   b_2 = 2j+1,   u_3 = 2J−1−j,   b_4 = J+1+2j,   δ = 3J−j.

Note `b_4 = 2h` with `h = k+1+j ∈ [k+1, 3k+1]`. Leaves are of two kinds.
*Odd leaves* sit at `2J+1+2t`:
* `J ≡ 1 (mod 4)`: stem `j ≤ k` has `t = 2j`; stem `j > k` has `t = 2j−J`.
* `J ≡ 3 (mod 4)`: stem `j < k` has `t = 2j+1`; stem `k` has none; stem
  `k+1` has `t = 0` and `t = 2`; stem `j ≥ k+2` has `t = 2(j−k)`.

*Even leaves* sit at `2x`, where `x` is the leaf paired with `h = b_4/2`:
* `J ≡ 1 (mod 4)`: `x` is the first leaf of hub `h` in Family 1 of
  Theorem 20.8.
* `J ≡ 3 (mod 4)`, `k = 2s+1`: the pairing `R` below (hub `2k+1` has two
  leaves, hub `2k+2` none; an empty range means no hubs).

| block | hubs `h` | leaf `R(h)` | leaves | lengths |
|---|---|---|---|---|
| A | `k+1 .. k+s+1` | `2k+1−h` | `[s+1, k]` | odd `1..k` |
| B | `k+s+2` | `3k+s+3` | `4k+2−s` | `2k+1` |
| C | `k+s+3 .. 2k` | `2k+2−h` | `[2, s]` | even `k+3..2k−2` |
| D | `2k+1` | `1` and `3k+2` | | `2k` and `k+1` |
| E | `2k+3 .. 2k+s+2` | `6k+5−h` | `[4k+3−s, 4k+2]` | odd `k+2..2k−1` |
| G | `2k+s+3 .. 3k+1` | `6k+4−h` | `[3k+3, 4k+1−s]` | even `2..k−1` |

*Proof.* We check the hypotheses of Lemma 22.1 with `T = 2J`, `B = 4J`,
`s = 2J` same-side leaves, `K = 4J`.
(T) `u_1` fills `[0, J−1]`, `u_3` fills `[J, 2J−1]`.
(K) The co-lengths are `u_1 = J−1−j`, `u_1+b_2 = J+j`, `b_2+u_3 = 2J+j`,
`u_3+b_4 = 3J+j`: four full layers, `[0, 4J−1]`.
(P) `δ` fills `[2J+1, 3J]`; `b_4+δ = 4J+1+j` fills `[4J+1, 5J]`.
(O) `u_3 − u_1 = J`, `b_4 − b_2 = J`; there are no opposite leaves.
*Pairings.* Family 1 and `R` both have hubs in `[k+1, 3k+1]`, leaves exactly
`[1, k] ∪ [3k+2, 4k+2]`, and lengths `1..J` once each: for Family 1 this is
Theorem 20.8; for `R`, the hub ranges in the table are consecutive, the leaf
column unions to `{1} ∪ [2,s] ∪ [s+1,k]` and
`{3k+2} ∪ [3k+3, 4k+1−s] ∪ {4k+2−s} ∪ [4k+3−s, 4k+2]`, and the lengths are
odd `1..k`, `k+2..2k−1`, `2k+1` and even `2..k−1`, `k+1`, `k+3..2k−2`, `2k`
(`k` is odd).
*Odd leaves.* In each case the values of `t` are `0..J−1` once, so the odd
leaves are the odd numbers in `[2J+1, 4J−1]`. The length of a leaf is
`|J − 2j + 2t|`: for `J ≡ 1`, `J+2j` (`j ≤ k`: `J..2J−1`) and `2j−J`
(`j > k`: `1..J−2`); for `J ≡ 3`, `J+2+2j` (`j < k`: `J+2..2J−1`), 1 and 3
(stem `k+1`, hub `2J+2`, leaves `2J+1` and `2J+5`), and `2j−2k+1`
(`j ≥ k+2`: `5..J`). Either way the odd numbers `1..2J−1` once.
(B) `b_2`: odd numbers in `[1, 2J−1]`; odd leaves: odd numbers in
`[2J+1, 4J−1]`; `b_4`: even numbers in `[J+1, 3J−1]`; even leaves: even
numbers in `[2, J−1] ∪ [3J+1, 4J]`. Together `[1, 4J]`.
(S) Odd lengths as above; an even leaf `2x` on hub `2h` has length
`2|h − x|`, so the even lengths are `2·(1..J)`. Together `[1, 2J]`.
Each hub has two core leaves: one of each kind, except for `J ≡ 3` stem `k`
(two even, `h = 2k+1`) and stem `k+1` (two odd, `h = 2k+2`). ∎

*Example, `J = 5`, `M = 2` (`m = 30`).* Stems, centre outward, then leaves:
`0–26–1–21–6: 4, 11`; `0–27–3–22–8: 18, 15`; `0–28–5–23–10: 2, 19`;
`0–29–7–24–12: 16, 13`; `0–30–9–25–14: 20, 17`.

*Refereeing.* Referees O and P (`src/attack2/referee_stems_O/REPORT.md`,
`referee_stems_P/REPORT.md`), own implementations from the written
description, no gap found; hypotheses for every odd `J ≤ 4001`, trees for
odd `J ≤ 801`. Coordinator's own implementation
(`src/attack2/explore/a4family/coord_a4.py`): odd `J = 5..601`. Found by a
helper (`src/attack2/explore/a4family/REPORT.md`, which also records why a
one-leaf-per-hub family was not found, and the dead ends).

### Stems of length 4: most even numbers of stems

For even `J` the build is again a core for Lemma 22.1, in two steps: a
skeleton that fixes everything except half of the leaves, and a pairing
puzzle for that half, of the same kind as the hub puzzle of §20 (one hub
carries two leaves). Theorems 22.13–22.15 give the puzzle a formula for
every large `k`; Theorem 22.16 collects the result.

**Theorem 22.13 (Proved).** Let `J = 2k`. `S(J,4,M)` has a growth placement
with the centre at 0 for every `M ≥ 2` whenever

* `k ≡ 0 (mod 4)`, `k ≥ 8` (`J ≡ 0 mod 8`, `J ≥ 16`), or
* `k ≡ 2, 6 (mod 12)`, `k ≥ 14` (`J ≡ 4, 12 mod 24`, `J ≥ 28`), or
* `k ≡ 1, 9 (mod 16)`, `k ≥ 17` (`J ≡ 2, 18 mod 32`, `J ≥ 34`).

That is 13 of every 24 values of `k`. By Lemma 22.4 the same holds for
`S(J+1,4,M)` with a hub at 0 in place of the centre.

*The skeleton (`J = 2k ≥ 8`, stems `c = 0..J−1`, `q = 2`, both core leaves
at the bottom).* `u_1 = c`, `u_3 = J + c`, `δ = 2J + 1 + c`,
`b_2 = J + r(c) − c`, `b_4 = 2J + w(c) − c`, where
`r = (J−1, 0, J−2, J−3, …, 1)` and `w(c) = J−1−c` except
`w(k−2), w(k−1), w(k) = k, k−1, k+1`. So `b_2` takes the values
`{2J−1, J−1}` and the even numbers in `[2, 2J−4]`, and the hubs `b_4` are
the odd numbers in `[J+1, 3J−1]` with `2J−1, 2J+3` replaced by `2J, 2J+2`.
Leaves fixed by the skeleton:

* *cross:* each odd hub `h` in `[J+1, 2J−3]` gets leaf `2h+2` (length
  `h+2`: odd `J+3..2J−1`); each odd hub `h` in `[2J+5, 3J−1]` gets leaf
  `2h−2J` (length odd `5..J−1`);
* *special, `k` even:* hub `2J` gets `2J+3, 2J+6`; hub `2J+2` gets
  `3J+3, 4J`; hub `2J−3` gets `2J−2`;
* *special, `k` odd:* hub `2J` gets `2J−2, 2J+3`; hub `2J+2` gets
  `3J+3, 4J`; hub `2J+7` gets `2J+6`.

What is left joins odd hubs to odd leaves. Halving by `2t−1 ↦ t` it is the
**pairing puzzle `P(k)`**: give one leaf to each hub in `[k+1, 2k−2] ∪
[2k+3, 3k]` (`k` even) or `[k+1, 2k−1] ∪ {2k+3} ∪ [2k+5, 3k]` (`k` odd), and
two leaves to hub `2k+1`, using each leaf of `[1, k−1] ∪ {3k+1} ∪ [3k+3, 4k]`
once, so that the lengths `|hub − leaf|` are `[1, 2k]` without `{3, 2k−1}`
(`k` even) or without `{1, 2k−1}` (`k` odd), each once.

**Lemma (skeleton; Proved).** For every `k ≥ 4` (that is, `J ≥ 8`), the skeleton together with
any solution of `P(k)` is core data for `(J, 4, 2)`.

*Proof.* `T = 2J`, `B = 4J`, `s = 2J`, `K = 4J`. (T) `u_1` fills `[0, J−1]`,
`u_3` fills `[J, 2J−1]`. (K) the co-lengths are `c`, `J + r(c)`,
`2J + r(c)`, `3J + w(c)`; `r` and `w` are permutations, so these are
`[0, 4J−1]`. (P) `δ` fills `[2J+1, 3J]` and `b_4 + δ = 4J + 1 + w(c)` fills
`[4J+1, 5J]`. (O) `u_3 − u_1 = J`; `b_4 − b_2 = J + w − r ≥ 1`; there are no
opposite leaves. (B) The cross leaves on lower hubs are the numbers
`≡ 0 (mod 4)` in `[2J+4, 4J−4]`, those on upper hubs the numbers
`≡ 2 (mod 4)` in `[2J+10, 4J−2]`; the even leaves left over, `2J−2`, `2J+6`,
`4J`, and the odd leaves `2J+3`, `3J+3`, are the special ones; the leaves of
`P(k)` under `b ↦ 2b−1` are the remaining odd cells `[1, J−3] ∪ {3J+1} ∪ [3J+5,
4J−1]`. With `b_2` and `b_4` this is `[1, 4J]`. (S) Cross lengths are the
odd numbers `5..J−1` and `J+3..2J−1`; special lengths are `1, 3, J+1` and
`2J−2`, and `6` (`k` even) or `2` (`k` odd); the lengths of `P(k)` doubled
are the remaining even numbers. Together `[1, 2J]`. Each hub has two leaves:
a hub of `P(k)` has its cross leaf and its `P(k)` leaf; the hub dropped from
`P(k)`'s list (`2J−3`, `k` even; `2J+7`, `k` odd, which needs `J ≥ 8`) has
its cross and its special leaf; `2J` and `2J+2` have two special leaves;
`2J+1` has two `P(k)` leaves. ∎

*The pairings.* "`X → c`" means every hub `h` in `X` gets leaf `c − h`.

Family I (`k ≡ 0 mod 4`, `k ≥ 8`):
`[k+1, 3k/2] → 2k`; `[3k/2+1, 2k−2] → 2k−1`; `5k/2−1 → 3k−2`;
`[5k/2+1, 3k−1] → 6k+3`; `3k → 6k+1`; `2k+1 → 5k+4`;
even `h` in `[2k+4, 5k/2] → 6k+4`; odd `h` in `[2k+1, 5k/2−3] → 6k`.

Family II (`k ≡ 2, 6 mod 12`, `k ≥ 14`; `h₀ = (k+3)/3` if `k ≡ 6`,
`(k+7)/3` if `k ≡ 2`; `x = (h₀−3)/4`):
`[k+1, 3k/2] → 2k`; `[3k/2+1, 2k−2] → 2k−1`; `5k/2−1 → 3k−2`;
`[5k/2, 3k]` without `3k−1` and `3k+1−h₀` `→ 6k+1`; `3k−1 → 6k+2h₀−3`;
`3k+1−h₀ → 7k+4−2h₀`; `2k+1 → 5k+h₀+1`;
odd `h` in `[2k+1, 5k/2−2x]` and every `h` in `[5k/2−2x+1, 5k/2−2]`
`→ 6k`; even `h` in `[2k+4, 5k/2−2x−1] → 6k+4`.

Family III (`k ≡ 1, 9 mod 16`, `k ≥ 17`; `a = (k−9)/4`, `q = (9k+3)/4`;
`(L, L′) = (2k+6, 2k+1)` if `k ≡ 1`, `(2k+5, 2k+3)` if `k ≡ 9`):
`[k+1, 2k−1]` without `(3k+5)/2` `→ 2k`; `2k+1 → (5k−3)/2`;
`(3k+5)/2 → 5k+5`; `[3k+1−a, 3k] → 6k+3`; `(5k+5)/2 → (11k+7)/2`;
`q → (11k+3)/2`; `q−4 → (11k−3)/2`;
every `h` in `[L, 3k−a]` except `(5k+5)/2` and the `h ≤ q` with
`h ≡ q (mod 4)` `→ 6k+5`; `h ≡ q (mod 4)` in `[L′, q−8] → 6k−3`;
and `2k+3 → 6k+3` (`k ≡ 1`) or `2k+1 → 6k−1` (`k ≡ 9`).

*Proof that each family solves `P(k)`.* Each block is a reflection, so its
hubs, leaves and lengths are intervals or residue classes in intervals, and
the proof is the comparison of end points. For Family I: hubs
`[k+1, 2k−2]` are the first two blocks; `2k+1` is used twice (the sixth and
the last block); in `[2k+3, 5k/2]` the odd hubs up to `5k/2−3` are in the
last block, `5k/2−1` is the third, the even hubs the seventh;
`[5k/2+1, 3k]` are the fourth and fifth. Leaves: the second, third and first
blocks give `[1, k/2−2]`, `k/2−1`, `[k/2, k−1]`; then `3k+1`, `3k+3`,
`[3k+4, 7k/2+2]`, and `[7k/2+3, 4k]` split by parity between the last two
blocks. Lengths: odd `1`, `5..k+1`, `k+3..2k−3` (all but `3`, `2k−1`); even
`2..k`, `k+2`, `[k+4, 2k−2]` (`≡ 0 mod 4` from the even hubs, `≡ 2` from the
odd), `2k`. Families II and III are checked the same way, with `k` written
as `12x'+2`, `12x'+6`, `16n+1`, `16n+9`, in the two referee reports
(`src/attack2/referee_stems_T/REPORT.md`, `referee_stems_S/REPORT.md`); the
tables are in `src/attack2/explore/pk/pk.py`. In Family III the leaf that
the big block omits at hub `q−4t` is taken by the hub `q−8−4t` of the next
block, and the last such leaf, `4k−2`, by `2k+1` when `k ≡ 9`. ∎

*Example, `k = 8` (`J = 16`).* `P(8)`, as (hub, leaf): `(9,7)`, `(10,6)`,
`(11,5)`, `(12,4)`, `(13,2)`, `(14,1)`, `(17,27)`, `(17,31)`, `(19,3)`,
`(20,32)`, `(21,30)`, `(22,29)`, `(23,28)`, `(24,25)`.

*Refereeing.* Referees S and T, own implementations written from the text,
no gap found in the skeleton or in any family; trees built from the
definition for every `k` in the three families up to `k = 600` (S) and
`k = 120` (T), samples to `k = 2010`; the tables for `k ≤ 6000`.
Coordinator's check: every such `k ≤ 300` at `M = 2, 3, 6`, 474 trees;
the tables as printed here against `pk.py` for every such `k ≤ 1200`. The
skeleton was found by one helper (`src/attack2/explore/a4even/REPORT.md`),
the pairings by another (`src/attack2/explore/pk/REPORT.md`; its prose for
Family III has two wrong sentences, corrected in referee S's report; the
tables are right). Referee S notes that Family I also solves `k = 4`
(one referee only).

**Theorem 22.14 (Proved).** Let `J = 2k` with `k` odd. `S(J,4,M)` has a
growth placement with the centre at 0 for every `M ≥ 2` whenever

* `k ≡ 3 (mod 4)` and `k = 27` or `k ≥ 35`, or
* `k ≡ 13 (mod 16)`, `k ≥ 29`, or `k ≡ 5 (mod 16)`, `k ≥ 37`.

With Theorem 22.13 this covers every odd `k ≥ 33`, and 22 of every 24
values of `k`; the class left is `k ≡ 10 (mod 12)`.

*Proof.* By the skeleton Lemma it is enough to solve `P(k)`. One design
serves all odd `k`. *Lower half:* `[k+1, (3k+3)/2] → 2k`;
`[(3k+7)/2, 2k−1] → 2k+1`; `2k+1 → 2k+2` (leaf 1, length `2k`);
`(3k+5)/2 → 5k+1` (leaf `(7k−3)/2`, length `2k−4`). These use the leaves
`[1, k−1]` and `(7k−3)/2`, the even lengths `2..k+3`, the odd lengths `k+6..2k−3`, and
`2k`, `2k−4`. *Upper half, mirrored:* write an upper hub as `3k+1−i` and an
upper leaf as `3k+1+j`; the length is `i+j`, and "`X: d`" means every `i`
in `X` gets `j = i+d`. What is left is: hubs `i ∈ [1, k−4] ∪ {k−2, k}`
(`i = k` is the second use of hub `2k+1`), leaves
`j ∈ {0} ∪ [2, k−1]` without `(k−5)/2`, and sums the odd numbers `3..k+4`
and the even numbers `k+5..2k−2` without `2k−4`.

Table A (`k = 4t+3`): `[1, 2t−4]: 1`; `[2t−3, 2t+1]: 3`; `2t+9: −11`;
`4t−5: −(4t−5)` (that is, `j = 0`); a chain `[2t+2, top]: 4` with holes at
`2t+9+8s`, `0 ≤ s < S`, and the refills `2t+17+8s: −12`, `0 ≤ s < S`, the
last refill being `last = 2t+9+8S` (so the first hole `2t+9` takes `−11`,
every later hole is the refill of the one before it and takes `−12`, and
when `S = 0` there is no hole and `last = 2t+9`); and a top block:

| `t mod 4` | `top` | `last` | top block |
|---|---|---|---|
| 2 | `4t−6` | `4t−3` | `{4t−4, 4t−2}: 4`; `4t−1: 0`; `4t+1: −8`; `4t+3: −2` |
| 0 | `4t−8` | `4t−7` | `{4t−6, 4t−4, 4t−2}: 4`; `{4t−3, 4t−1}: 0`; `4t+1: −12`; `4t+3: −2` |
| 1 | `4t−11` | `4t−9` | `4t−10: 12`; `[4t−8, 4t−6] ∪ {4t−4, 4t−2}: 2`; `4t−3: −10`; `{4t−1, 4t+1, 4t+3}: −2` |
| 3 | `4t−15` | `4t−13` | `4t−14: 16`; `[4t−12, 4t−8] ∪ {4t−6, 4t−4, 4t−2}: 2`; `4t−7: −10`; `{4t−3, 4t−1, 4t+1, 4t+3}: −2` |

`S ≥ 0` is `k ≥ 27, 35, 39, 47` for `t ≡ 2, 0, 1, 3`.

Table B (`k ≡ 5, 13 mod 16`, `m = (k−1)/2`): `[1, m−5]: 1`;
`[m−4, m+1]: 3`; `k−8: −(k−8)` (`j = 0`); a chain `[m+2, top]: 4` with holes at
`m+9+8s`, `0 ≤ s ≤ S`, each hole itself taking `−12`, the last being
`last = m+9+8S`; and a top block: for `k ≡ 13`, `top = k−9`,
`last = k−6`, `{k−7, k−5}: 4`; `k−4: 0`; `k−2: −8`; `k: −2`; for `k ≡ 5`,
`top = k−11`, `last = k−10`, `{k−9, k−7, k−5}: 4`; `{k−6, k−4}: 0`;
`k−2: −12`; `k: −2`.

*Why the chain works (written for Table A; in Table B every hole
`m+9+8s`, `0 ≤ s ≤ S`, takes `−12`, so the first hole takes leaf `m−3` and
the rest is the same).* A chain hub `i` has leaf `i+4` and sum `2i+4`. A
hole at `i` skips leaf `i+4` and sum `2i+4`; the refill at `i+8` takes leaf
`i−4` and sum `2i+4`. So the sum is put back at once, and the leaves
telescope: all of `[2t+5, top+4]` (Table A) are used except `last−4`, which
goes to the top block. The first two blocks and the two single hubs give the
odd sums; the chain gives the even sums up to `2·top+4`; the top block is a
finite check in each of the six cases (it uses the hubs above `top` other
than `last` and the single hub `4t−5` resp. `k−8`, the leaves
`[top+5, k−1] ∪ {last−4}`, and the even sums from `2·top+6` to `2k−2`
without `2k−4`). The single hubs do not meet the chain: `4t−5 > top`,
`4t−5 ≠ last`, and `2t+9 ≠ 4t−5` because `t ≠ 7` (`k = 31` is excluded).
The cases `S = 0, 1` need no change. Full end-point arithmetic: referee
reports U and V. ∎

*Refereeing (22.14).* Referees U and V, own implementations written from the
helper's report, no gap found in any of the six cases; the tables for every
`k ≤ 10000` (U) and `k ≤ 12000` (V) in the classes, 397 and 500 trees built
from the definition. Coordinator: 264 trees (the 87 values `k < 260` in the classes and
`k = 21`, each with `M = 2, 3, 5`), and the tables as
printed here against `pk2.py` for every such `k < 3000`. Found by a helper
(`src/attack2/explore/pk2/REPORT.md`; its count "23 of every 24" is wrong,
22 is right; its wording of the chain step is corrected in both referee
reports, `src/attack2/referee_stems_U/REPORT.md`, `referee_stems_V/REPORT.md`).
Referee V notes that `k = 21` also follows the Table B formulas with an
empty chain (one referee only; `J = 42` is among the stored cores anyway).

**Theorem 22.15 (Proved).** Let `J = 2k` with `k ≡ 6 (mod 8)`, `k ≥ 38`, or
`k ≡ 2 (mod 8)`, `k ≥ 58`. Then `S(J,4,M)` has a growth placement with the
centre at 0 for every `M ≥ 2`. In particular this holds for every
`k ≡ 10 (mod 12)`, `k ≥ 46`, the class left open by Theorems 22.13, 22.14.

*Proof.* Again by the skeleton Lemma it is enough to solve `P(k)`. Put
`u = (k+2)/4`, `N = 3u`. *Lower half ("three crossings"):* each lower hub
`k+a`, `1 ≤ a ≤ k−2`, `a ≠ k/2+3`, takes its mirror leaf `k−a` (lengths: the
even numbers `2..2k−4` without `k+6`); hub `2k+1` takes the leaves `1`
(length `2k`) and `k/2−3` (length `3k/2+4`); the lower hub `3k/2+3` goes up
to leaf `7k/2+1` (length `2k−2`). *Upper half, mirrored* (hub `3k+1−i`, leaf
`3k+1+j`, length `i+j`; "`X: d`" means `j = i+d`): `[N+1, k−2]: 1` gives the
odd lengths `2N+3..2k−3`. What is left is the puzzle `R(u)`: hubs
`i ∈ [1, N]`, leaves `j ∈ {0} ∪ [2, N+1]` without `k/2`, sums `1`, the odd
numbers `5..2N−1`, and the one even number `k+6`.

`u = 2v` (`k = 8v−2`, `v ≥ 5`): `1: −1`; `[2, v]: 1`; `[v+1, 2v−2]: 3`;
`2v−1: 2v+1`; `2v: 3`; `2v+1: 1−2v`; `[2v+2, 3v−3]: 3`; `3v−2: 2v+3`;
`3v−1: 3−2v`; `3v: 1`; `3v+1: 2v+1`; `3v+2: 1−2v`; `[3v+3, 4v−1]: −1`;
`4v: 1`; `4v+1: 1−2v`; `4v+2: 2v−1`; `[4v+3, 5v+1]: −1`; `[5v+2, 6v−1]: 1`;
`6v: 4−4v`.

`u = 2v+1` (`k = 8v+2`, `v ≥ 7`): `1: −1`; `[2, v]: 1`; `[v+1, v+2]: 2v−3`;
`[v+3, 2v−1]: −1`; `2v: 2v−1`; `2v+1: 1−2v`; `2v+2: 2v+3`;
`[2v+3, 3v−1]: −3`; `[3v, 3v+2]: 1`; `3v+3: 2v+3`; `[3v+4, 4v−4]: 1`;
`4v−3: 3`; `4v−2: 1−2v`; `[4v−1, 4v+1]: 3`; `4v+2: 4`; `[4v+3, 5v−3]: 5`;
`5v−2: −2v−1`; `5v−1: 1−2v`; `[5v, 5v+2]: 3`; `5v+3: 1−2v`;
`[5v+4, 6v+1]: 3`; `6v+2: 5−2v`; `6v+3: −2v−5`.

Each row is an interval of hubs with a constant `d`, so its leaves `i+d` and
sums `2i+d` are an interval and an arithmetic progression of step 2; the
rows' hubs are `[1, N]` in order, and listing the leaves and sums row by row
gives exactly the sets required (the list is in the helper's report and is
verified symbolically in the two referee reports). ∎

*In the picture:* the lower hubs reflect straight across `k`, and three hubs
cross between the lower and upper side; what is left above is one long
staircase of steps `±1, ±3` broken at six places.

*Refereeing (22.15).* Referees Y and Z (`src/attack2/referee_stems_Y/REPORT.md`,
`referee_stems_Z/REPORT.md`), own implementations from the helper's report:
no gap found; both wrote out the row-by-row lists of leaves and sums for the
two tables as intervals in `v` and checked that consecutive pieces abut and
no piece has negative length (`v ≥ 4` resp. `v ≥ 7`; so the first table also
solves `k = 30`). Tables for every such `k ≤ 12000` (Y), `≤ 20000` (Z); 210
and 300 trees built from the definition. Coordinator: 282 trees (`k < 420`),
and the tables as printed here against `pk4.py` for every such `k < 4000`.
Found by a helper (`src/attack2/explore/pk4/REPORT.md`; its sentence that two
values of `v` suffice is not the proof, the referees' lists are).

*Small even `J` (Proved, given computer-found cores).* Cores from the same
skeleton with a computer-found pairing, for even `J = 8, 14, 16, …, 80`,
are stored in `src/attack2/explore/a4even/certs_A4even.jsonl` and pass the
coordinator's check of the tree definition and an independent re-check
(`src/attack2/audit_22`, `M = 2, 3, 4`). (Further stored cores, not
needed any more: `certs_k10.jsonl`, `J = 92, …, 212` and `260`.)

**Theorem 22.16 (stems of length 4; Proved, the cases `J ≤ 80` given stored
cores).** For every `J ≥ 3` and every `M ≥ 2`, `S(J,4,M)` has a growth
placement with the centre at 0.

*Proof.* Odd `J`: Theorem 22.8 (`J ≥ 5`) and Corollary 22.2 (`J = 3`). Even
`J ≤ 80`: Corollary 22.2 and the stored cores. Even `J = 2k ≥ 82`, so
`k ≥ 41`: if `k` is odd, Theorem 22.13 (`k ≡ 1, 9 mod 16`) or 22.14; if
`k ≡ 0 (mod 4)`, Theorem 22.13; if `k ≡ 2 (mod 4)`, Theorem 22.15 (`k ≥ 46`
when `k ≡ 6 mod 8`, `k ≥ 58` when `k ≡ 2 mod 8`; the two smaller cases
`k = 42, 50` are `≡ 6, 2 (mod 12)`: Theorem 22.13). ∎

By Lemma 22.4, `S(K,4,M)` then also has a growth placement with a hub at
0, for every `K ≥ 4` and `M ≥ 2`.

As graceful trees these are Classical (Bermond–Sotteau; Jesintha–Sethuraman
2011, §21); what is proved here is the growth placement with the centre at
0, which was not found in the sources opened.

*Hub size 1 (spiders with `J` legs of length 5).* At `M = 1` the hubs carry
no dealt leaves, so condition (P) of Lemma 22.1 is not needed, and without
it the search is quick: explicit placements with the centre at 0 for
`J = 23..47` are stored in `src/attack2/explore/m1a4/certs_m1.jsonl` (leg
`0, 5J−u_1, b_2, 5J−u_3, b_4, f`). **Observation, by explicit placements:**
`S(J,4,1)` has a growth placement with the centre at 0 for every
`3 ≤ J ≤ 47` (helper's checker and the coordinator's own, both from the
tree definition; `J = 48` timed out). No formula: the layered skeletons are
ruled out by counting (`src/attack2/explore/m1a4/REPORT.md`; one referee,
`src/attack2/referee_count_A/REPORT.md`: identities (a)–(d) no gap; (e)
corrected to `Up = J + 5s/2`, same conclusion; the second sentence of (f)
**Fails**, smallest counterexample `J = 5`).

*Open.* `M = 1` for `J ≥ 48` (legs of length 5: no formula); a formula
for stems of length 3; stems of length 5 and more.

### Stems of length 4: hubs of unequal size

**Result.** The leaves beyond a core need not be dealt in full rows of `J`.
Any number of extra leaves can go to any hub, as long as the hubs' shifts,
each counted once per extra leaf, are the jumps `ρ(x) − x` of a single
permutation `ρ`. With the explicit cores above this gives growth placements
with the centre at 0 for many symmetric patterns of unequal hub sizes on
stems of length 4.

`S(J,A,(M_i))`: centre, `J` stems of `A` vertices, hub `i` carrying `M_i`
leaves. Take core data for `(J,A,q)` as in Lemma 22.1, and put `β = B` if
the hubs are at the bottom (`A` even), `β = T − 1` if on top. The *shift* of
hub `i` is `t_i = c_A(i) − (β − s)`. A multiset `X` of `D` integers is a
*jump multiset* if `X = {ρ(x) − x : x ∈ [1, D]}` for a permutation `ρ` of
`[1, D]`. The union of two jump multisets is one (put the permutations on
consecutive blocks). Hypothesis (P) says that the shifts of all hubs, once
each, are a jump multiset.

**Lemma 22.17 (deal; Proved).** Take core data for `(J,A,q)` and
`d_1, …, d_J ≥ 0` with `D = Σ d_i`. If the shifts `t_i`, each taken `d_i`
times, form a jump multiset, then `S(J,A,(q + d_i))` has a growth placement
with the centre at 0.

*Proof.* Write the jump multiset as `π(x) − σ(x)` with `σ, π` bijections
from the `D` new leaves onto `[1, D]`, a leaf `x` of hub `i` having
`π(x) − σ(x) = t_i`. Use the core as in Lemma 22.1 with `D` in place of
`RJ`, and put leaf `x` at coordinate `β + π(x)` on its hub's side. Labels:
the new leaves fill the `D` cells between the two end blocks. Lengths: leaf
`x` has length `β + π(x) − c_A(i) = s + σ(x)`, so the new leaves take
`[s+1, s+D]`; (S) gives `[1, s]`; the co-lengths `[0, K−1]` give the top
`K` lengths. Growth: (O) along the stems, and a hub's edge towards the
centre joins the two sides, so it is longer than `s + D` and hence longer
than every leaf on the hub's side; then Theorem 7. ∎

Lemma 22.1 is the case `d_i = R` for all `i`. Hypothesis (P) is not used.

*Shifts of the two explicit cores for `A = 4`* (`β − s = 2J`).
Theorem 22.8 (`J = 2k+1`): hubs `J+1+2j`, shifts `2h`, `h ∈ [−k, k]`; call
`h` the half-shift, `h = 0` the middle hub. Even skeleton (`J = 2k`):
shifts `w(c) − c`, which are the odd numbers in `[−(J−1), J−1]` with `−1`
and `3` replaced by `0` and `2`; call this set `S_J`.

**Lemma 22.18 (rows; Proved).**
(a) *Parity split.* A multiset `{2h}` of `D` even numbers is a jump
multiset if and only if `{h}` splits into two jump multisets of sizes
`⌈D/2⌉` and `⌊D/2⌋`.
(b) These are jump multisets: `Z = {0}`; `R_n = {n−1, n−3, …, −(n−1)}`
(reversal of `[1, n]`), with `R_{a+1} ∪ R_a = [−a, a]`; `P_a = [−a, a] ∖
{0}` (Lemma 21.4); and, for `a ≥ 2`, `Q_a = S_J ∩ [−(2a−1), 2a−1]`.

*Proof.* (a) A permutation with even jumps maps odd positions to odd and
even to even; restrict to each class and halve. Conversely interleave the
two permutations. (b) The reversal `x ↦ n+1−x` has jumps `n+1−2x`. For
`Q_a`: the reversal of `[1, 2a]` has the odd jumps in `[−(2a−1), 2a−1]`;
change it on four points to `a−1 ↦ a+1`, `a ↦ a`, `a+1 ↦ a+2`,
`a+2 ↦ a−1`, which replaces the jumps `3, 1, −1` by `2, 0, 1`. ∎

**Theorem 22.19 (unequal hubs, odd `J`; Proved).** Let `J = 2k+1 ≥ 5`, all
`M_i ≥ 2`, and let exactly one size `c` occur an odd number of times. Remove
one copy of `c`; the rest form `k` pairs of equal sizes
`p_1 ≥ … ≥ p_k`; put `p_{k+1} = 2` and `O = {a : p_a − p_{a+1} odd}`. If
`O` splits into disjoint parts `O_w, O_1, O_2` with `|O_w| ≤ c − 2` and
`2·|ΣO_1 − ΣO_2| ≤ c − 1`, then `S(J,4,(M_i))` has a growth placement with
the centre at 0. In particular this holds when `|O| ≤ c − 2`, and so
whenever the size that occurs an odd number of times is the largest.

*Proof.* Put `c` on the middle hub and the pair `p_a` on the half-shifts
`±a`. The hubs need `e_0 = c − 2` and `f_a = p_a − 2` extra leaves. By
Lemmas 22.17 and 22.18(a) it is enough to give two jump multisets
`Y_1, Y_2` of half-shifts with `|Y_1| − |Y_2| ∈ {0, 1}` whose union has
`e_0` zeros and `f_a` copies of each of `±a`. Let `Δ_a = p_a − p_{a+1}`.
Put `⌊Δ_a/2⌋` copies of `P_a` into each of `Y_1` and `Y_2`; for `a ∈ O_1`
one more `P_a` into `Y_1`, for `a ∈ O_2` one more into `Y_2`; for
`a ∈ O_w` put `R_{a+1}` into one and `R_a` into the other; finally
`e_0 − |O_w|` copies of `Z`, each into either. Then `±b` occurs
`Σ_{a ≥ b} Δ_a = f_b` times and `0` occurs `e_0` times. The `P` pieces make
`|Y_1| − |Y_2| = 2(ΣO_1 − ΣO_2)`, and each of the `e_0` windows and zeros
moves the difference by `+1` or `−1` as we choose. So the difference can be
brought to `0` (`e_0` even) or `±1` (`e_0` odd) exactly when
`e_0 ≥ 2|ΣO_1 − ΣO_2|` resp. `≥ 2|ΣO_1 − ΣO_2| − 1`, which is the
hypothesis; swap `Y_1, Y_2` if needed. For the last sentence: if `c` is the
largest of `r` distinct sizes, the `p_a` drop at most `r` times down to 2
(`r − 1` times if the smallest size is 2), and `c − 2` is at least that. ∎

Example: `J = 7`, sizes `2; 5,5; 4,4; 3,3`: `O = {1,2,3}`,
`Y_1 = P_1 ∪ P_2`, `Y_2 = P_3`.

**Theorem 22.20 (unequal hubs, even `J`; Proved, the cases `J ≤ 80` given
stored cores).** Let `J = 8` or `J ≥ 14` even, all `M_i ≥ 2`, with distinct
sizes `v_1 > … > v_r` of multiplicities `n_1, …, n_r`. If every partial sum
`N_j = n_1 + … + n_j` is 1 or an even number `≥ 4`, then `S(J,4,(M_i))`
has a growth placement with the centre at 0.

*Proof.* `{0} ⊂ Q_2 ⊂ Q_3 ⊂ … ⊂ Q_k = S_J`, with `|Q_a| = 2a`. Let `U_j`
be the hub of shift 0 if `N_j = 1` and the hubs with shift in `Q_{N_j/2}`
otherwise. Deal `v_j − v_{j+1}` rows on `U_j` (`v_{r+1} = 2`), each row a
jump multiset by Lemma 22.18(b); Lemma 22.17. A hub in
`U_j ∖ U_{j−1}` ends with `v_j` leaves, and there are `n_j` of them. ∎

*How far the two cores reach.* Rows with one leaf per hub are exactly the
centred odd windows `[−a, a]` of half-shifts (odd `J`) and exactly `{0}`
and the `Q_a` (even `J`): a jump multiset on `[1, n]` lies in
`[−(n−1), n−1]`, and counting the available shifts leaves nothing else
(referees: all subsets for `J ≤ 15` odd, `J ≤ 20` even). With the
Theorem 22.8 core the deal lemma cannot give (α) sizes in `{2, 3}` with an
even positive number of 3s, nor (β) sizes `v, v, 2, …, 2` with `v ≥ 3` odd
(a jump multiset with values `±a` only has even size). *Observation:* for
`J = 5, 7, 9, 11` and sizes up to `8, 5, 4, 3`, the vectors with exactly
one odd multiplicity that the deal lemma with this core cannot reach are
exactly (α) and (β) (4, 4, 4, 5 of 196, 80, 45, 12); Theorem 22.19 reaches
178, 65, 34, 7 of them. *Observation:* every size vector has a centre-0
growth placement for `J = 3` (sizes `≤ 10`), `J = 4` (`≤ 7`), `J = 5`
(`≤ 5`), `J = 6` (`≤ 4`), `J = 7` (`≤ 3`), by search
(`src/attack2/explore/unequal4/truth.jsonl`); the theorems cover part.

*Refereeing.* Referees AA and BB
(`src/attack2/referee_unequal4_AA/REPORT.md`,
`referee_unequal4_BB/REPORT.md`), own implementations: no gap found in
Lemmas 22.17, 22.18 and Theorem 22.19; both found that Theorem 22.20 as
first stated lacked "all `M_i ≥ 2`", added here. Machine support, every
placement checked from the tree definition: Theorem 22.19 on all eligible
vectors for `J = 5..13` in small size ranges (626 vectors) and random ones
to `J = 301` (AA 688, BB 298); Theorem 22.20 on 551 (AA) and 2,292 (BB)
vectors, `J` up to 400; Lemma 22.17 with random non-row deals on stored
`A = 3` and `A = 4` cores (AA 414, BB 126). Coordinator: 707 builds, own
checker. Found by a helper (`src/attack2/explore/unequal4/REPORT.md`, where
the row-insertion form, Lemma U.1, is also written out for every stem
length).

**Theorem 22.21 (odd `J`, one odd multiplicity; Proved, with 935
computer-found certificates).** Let `J = 2k+1 ≥ 5`, all `M_i ≥ 2`, exactly
one size `c` of odd multiplicity, and `p_1 ≥ … ≥ p_k`, `p_{k+1} = 2` as in
Theorem 22.19. Let `O` be the multiset in which `b ∈ [1, k]` occurs
`p_b − p_{b+1}` times, and `z = c − 2`. For a multiset `O` of positive
integers write `Q(O)` for the union of the sets `P_b`, `b ∈ O`, and call
`O` a *gadget* if `2·Q(O)` is a jump multiset.
(i) If `z = 0` and either `|O| = 1` (case (α)) or `O = {1, …, 1}` with an
odd number of 1s (case (β)), the vector is not reached by the deal lemma
from the Theorem 22.8 core, in any arrangement on the hubs.
(ii) Otherwise, if `{a, b}` (`a < b`), `{a, b, c}` (`a < b < c`) and
`{b, c, c}` (`(b, c) ≠ (1, 1)`) are gadgets for all entries `≤ k`, then
`S(J,4,(M_i))` has a growth placement with the centre at 0.
(iii) All 935 such multisets with entries `≤ 16` are gadgets. Hence (ii)
holds unconditionally for every odd `J` with `5 ≤ J ≤ 33`.

*Proof.* (ii) With `c` on the middle hub and `p_a` on the half-shifts
`±a`, the half-shifts to deal are `Q(O)` and `z` zeros (`±a` occurs
`Σ_{b ≥ a}(p_b − p_{b+1}) = p_a − 2` times). By Lemma 22.17 it is enough
that twice this multiset is a jump multiset; build it as a union. Two
equal entries `b, b` of `O`: `2P_b ∪ 2P_b` is the interleaving, on odd and
on even positions, of two copies of the shuffle of Lemma 21.4. Remove
such pairs until the rest `O′` has distinct entries. If `|O′| ≥ 2`, split
`O′` into blocks of two and at most one block of three: gadgets. If
`O′ = {b}` and `z ≥ 1`: `2(P_b ∪ {0})` is the jump multiset of the
reversal of `[1, 2b+1]`, using one zero. If `O′ = {b}` and `z = 0`: take
back one removed pair `c, c` with `(b, c) ≠ (1, 1)` and use the gadget
`{b, c, c}`; no such pair exists only if there were no pairs (`|O| = 1`)
or `b = 1` and all pairs are `1, 1`, the excluded cases. If `O′` is empty
nothing more is needed. Remaining zeros are fixed points. All entries are
`≤ k`.
(i) (β): the two hubs of size `v` must sit at `±a` (the shifts sum to 0),
and by Lemma 22.18(a) the half-shifts `±a`, `v − 2` of each, would split
into two jump multisets of size `v − 2`; a jump multiset with values `±a`
only has as many `a` as `−a`, so even size, but `v − 2` is odd. (α): the
`2b` hubs of size 3 have distinct half-shifts, to be split into two jump
multisets of size `b`; such a multiset lies in `[−(b−1), b−1]`, which has
only `2b − 1` values.
(iii) `src/attack2/explore/unequal4b/gadgets_16.jsonl.gz`: for each
multiset a permutation whose jumps are exactly `2·Q(O)` (120 + 560 + 255
of the three kinds). ∎

So for odd `J ≤ 33` the Theorem 22.8 core reaches every vector with one
odd multiplicity and sizes `≥ 2` except (α) and (β). **Conjecture
(gadgets):** the three kinds of gadget exist for all entries; then (ii)
holds for every odd `J`. Evidence: entries `≤ 16`. If every entry of `O`
is even and `O/2` is a gadget, so is `O` (halving: `P_{2c}` is the jump
multiset of the reversal of `[1, 2c]` together with `2P_c`); no uniform
formula was found. *Refereeing:* referees EE and FF
(`src/attack2/referee_gadget_EE/REPORT.md`,
`referee_gadget_FF/REPORT.md`), own implementations: no gap; all 935
certificates valid and the list complete; 7,863 (EE) and about 9,000 (FF)
placements built from the README formulas and checked against the tree
definition, every gadget used in place; exact decision for `J = 5..11` in
small ranges agrees with (i). Coordinator: all 935 certificates. Found by
a helper (`src/attack2/explore/unequal4b/REPORT.md`; its Theorem C is
wrong as written, smallest counterexample `J = 5`, sizes `3, 3, 2, 2, 2`,
corrected in EE's report and not used here).

**Proposition 22.23 (gadgets by formula; Proved).**
(a) `{a, a+1}` is a gadget for every `a ≥ 1`, and so is
`{2^j a, 2^j (a+1)}`.
(b) Let `F(p, q) = {±2, ±4, …, ±2p} ∪ {±1, ±3, …, ±(2q−1)}`. If
`a ≡ b (mod 2)`, then `P_a ∪ P_b` is the union of `F(⌊b/2⌋, ⌈a/2⌉)` and
`F(⌊a/2⌋, ⌈b/2⌉)`, two multisets of equal size; so `{a, b}` is a gadget
whenever both are jump multisets.
(c) `F(p, q)` is a jump multiset if `p = 0`, or `q ∈ {p, p+1}`, or
`p ∈ {2q−2, 2q−1, 2q}`, or `q = 1`. Hence `{1, b}` is a gadget for every
odd `b`.

*Proof.* (a) A Ferrers diagram is a skew shape, so by Lemma 21.11 a
partition `λ` gives the jump multiset `λ′ ∪ (−λ)` (column heights, minus
row lengths). Take the staircases `(a+1, a, …, 1)` and `(a, …, 1)`, which
give `P_{a+1}` and `P_a`, and move the one-cell row from the first to
the second: `λ = (a+1, a, …, 2)` with `λ′ = (a, a, a−1, …, 1)`, and
`μ = (a, …, 1, 1)` with `μ′ = (a+1, a−1, …, 1)`. Both have `2a + 1`
elements, the positives together are `{1, 1, …, a, a, a+1}` and so are
the negatives' sizes: together `P_a ∪ P_{a+1}`. Put one half on odd
positions and one on even (Lemma 22.18(a)). The second statement is
the halving remark above.
(b) `P_n = R_{2⌈n/2⌉} ∪ 2P_{⌊n/2⌋}` (odd and even values); pair the odd
part of each with the even part of the other.
(c) `p = 0`: the reversal of `[1, 2q]`. `q = p`, `p+1`: `F = P_{2p}`,
`P_{2p+1}` (Lemma 21.4). `p = 2q`: `x ↦ 3x mod (6q+1)` on `[1, 6q]`;
`p = 2q−1`: `x ↦ 3x mod (6q−1)` on `[1, 6q−2]` (the jumps are `2x` on the
first third, `2x − N` on the middle third, `2x − 2N` on the last). `q = 1`
(two explicit block patterns, by the parity of `p`) and `p = 2q−2` (two
reversals with a point paired to the centre of the second): formulas in
`src/attack2/explore/gadget2/REPORT.md` §3. For odd `b = 2m+1`,
`P_1 ∪ P_b = F(m, 1) ∪ F(0, m+1)`. ∎

On the bench (a) is a picture: two staircases, one cell moved.
**Conjecture F:** `F(p, q)` is a jump multiset for all `p ≥ 0`, `q ≥ 1`;
then every same-parity pair is a gadget. *Observation:* true for all
`p, q ≤ 30` (961 computer-found designs, helper's check). Not reached by
any formula: pairs of opposite parity with `b ≥ a + 3`, and the triples;
the gadget Conjecture stands. Of the 1,770 pairs with `a < b ≤ 60`, 164
are covered by (a)–(c). *Refereeing:* referees JJ and KK
(`src/attack2/referee_gadget2_JJ/REPORT.md`,
`referee_gadget2_KK/REPORT.md`), own implementations: no gap; every
formula built for parameters up to 120 (JJ) and 150 (KK) from its
smallest case, no missing small exceptions; the count 164 reproduced.
Coordinator: (a) for `a ≤ 79`. Found by a helper (report above; its side
remark that only a one-cell row can be moved is wrong, any row length
`≤ a` works, both referees).

**Lemma 22.24 (folding; Proved).** Let `τ` be a permutation of `[1, n]`
with each `x` marked D or A. Put `ρ(x) = τ(x)` if `x` is D,
`ρ(x) = 2n + 1 − τ(x)` if `x` is A, and `ρ(2n+1−x) = 2n + 1 − ρ(x)`. Then
`ρ` is a permutation of `[1, 2n]` with jumps `±v(x)`, where
`v(x) = τ(x) − x` on D cells and `v(x) = 2n + 1 − τ(x) − x` on A cells;
every centrally symmetric permutation arises this way. If `τ` maps an
interval onto an interval of the same length, reversed and marked D, or
translated and marked A, the values `v` on it form an arithmetic
progression with step 2.

*Proof.* For `y ≤ n` with `τ(x) = y`, the points `x` and `2n+1−x` take
the values `y` and `2n+1−y`, one each; the jump at `2n+1−x` is minus the
jump at `x`. Conversely `τ(x) = min(ρ(x), 2n+1−ρ(x))` with `x` marked D
iff `ρ(x) ≤ n`. On a reversed D block `[u, u+ℓ−1] → [w, w+ℓ−1]`,
`v = (w − u) + (ℓ − 1) − 2t`; on a translated A block,
`v = 2n + 1 − (u + w) − 2t` (`t = 0..ℓ−1`). ∎

On the bench: draw `τ` as dots in a square; a D dot is read along its
diagonal, an A dot along its anti-diagonal.

**Theorem 22.25 (`F(p, q)` in three ranges; Proved).** `F(p, q)` is a jump
multiset (a) for every odd `p ≥ 2q − 1`; (b) for every even `p ≥ 6q − 2`;
(c) for every even `p` with `2q ≤ p ≤ (8q − 8)/3`.

*Proof.* Five lists of four to six blocks as in Lemma 22.24, whose
progressions are, in absolute value, exactly the odd numbers `1..2q−1`
and the even numbers `2..2p`: families A (odd `p`, `2q−1 ≤ p ≤ 4q−1`),
B (odd `p ≥ 4q−3`), C (even `p ≥ 8q−6`), D (even `6q−2 ≤ p ≤ 8q−8`),
E (range (c)). The tables, with sources, targets and values of every
block, are in `src/attack2/explore/confF/REPORT.md`; in each the sources
and the targets partition `[1, n]`, lengths are nonnegative exactly in
the stated range, and all values in a block have one sign. ∎

Example, `F(7, 3)` by family A: `ρ = 15 14 13 12 2 1 5 4 3 11 10 18 17 16
20 19 9 8 7 6`. With Proposition 22.23(c), `F(p, q)` is now proved for
`p = 0`, `q ∈ {p, p+1}`, `q = 1`, `p ∈ {2q−2, 2q}` and the three ranges.
**Classical:** `F(2, q)` for every `q ≥ 2`: `{1, 3, …, 2q−1} ∪ {2, 4}`
is a perfect Skolem set (Linek, Eur. J. Combin. 22 (2001), as cited by
Nordh; Linek's paper not opened; coordinator's search confirms
`q ≤ 12`), and a pairing is a permutation with jumps `±` its
differences. **Open:** every `q ≥ p + 2` with `p = 1` or `p ≥ 3`, odd `p` with `q + 1 ≤ p ≤ 2q−3`
(and the even `p` between `q` and `2q` off the lines above), and even `p`
with `(8q−8)/3 < p < 6q−2`. The same-parity gadgets `{a, b}` need
`F(⌊a/2⌋, ⌈b/2⌉)`, which lies in the open range `q ≥ p + 2` as soon as
`b ≥ a + 4`, so Theorem 22.25 does not yet give new gadgets. On the grid
`p, q ≤ 150`: 5,009 of 22,650 points by these written arguments, 11,892
more by a computer-checked catalogue of 67 block families
(*Observation*, helper's check), 5,749 open. *Literature* (helper's
reading): by Nordh's Theorem 15 (Discrete Math. 308 (2008) 1653–1664),
Conjecture F is a special case of his open Conjectures 8 and 10 on
perfect extremal Skolem sets; novelty of the families is not established.
*Refereeing:* referees MM and NN (`src/attack2/referee_confF_MM/REPORT.md`,
`referee_confF_NN/REPORT.md`), own implementations from the tables: no
gap; symbolic check of every table; all 8,059 instances with `p, q ≤ 200`
built and compared with `F(p, q)`. Coordinator: families A, B for odd
`p < 200`, `q ≤ 60`. One referee (MM): families D and E remain valid with
empty blocks on `6q−4 ≤ p ≤ 8q−6` and `2q ≤ p ≤ (8q−6)/3`, 83 further
instances built. A claim in the helper's report that inserting a block
cannot raise `q` is not shown there and **Fails** in the folded picture
(`F(2,2) → F(2,3)`, referee NN); it is not used.

As graceful trees these are Classical (Jesintha–Sethuraman 2011, §21);
what is proved here is the growth placement with the centre at 0. The
growth statements have not been checked against the literature beyond the
sources of §21.

*Open.* A hub of size 1; `J = 10, 12` (no skeleton core); patterns with
more than one odd multiplicity; the cases (α), (β) (other cores reach
most of them in small cases: Observation in the helper's report); the
gadget conjecture (first cases by formula: Proposition 22.23).

### Stems of length 3: the top is a length-2 rule, the rest is one puzzle

**Result.** A core for stems of length 3 whose first path vertices take the
top cells `[0, J−1]` is the same thing as a hub-set picture for stems of
length 2 (§20) plus a solution of one tiling puzzle on the bottom line. With
the explicit pairings of Theorem 20.8 on top, a core for `J ≡ 2, 3 (mod 4)`
exists exactly when the puzzle `BP_J` below has a solution. `BP_J` has been
solved by computer for some `J` and has no formula yet.

**Lemma 22.22 (top layer; Proved).** Core data for `(J, 3, 2)` with `s = J`
and `{c_1} = [0, J−1]` correspond one to one to the following. Write
`h′ = c_3 − (J−1)`.
*Top:* a set `H′ ⊂ [1, 2J]` of `J` hubs; a bijection `e: H′ → [J+1, 2J]`
with `{e(h′) − h′} = [1, J]`; numbers `t(h′) ∈ {0, 1, 2}` with sum `J`; and
the cells of `[1, 2J] ∖ H′` given as leaves, `t(h′)` to hub `h′`, with
lengths `[1, J]`.
*Bottom puzzle:* a bijection `c_1: H′ → [0, J−1]`, a value `b(h′)` (this is
`c_2`) and a set `L(h′)` of `2 − t(h′)` bottom leaves for each hub, such
that the `b` and the leaves are exactly `[1, 2J]`, every leaf of `L(h′)` is
larger than `b(h′)`, and the sums `c_1 + b`, `b + h′ + J − 1`,
`h′ + J − 1 + ℓ` (`ℓ ∈ L(h′)`) are exactly `[J, 4J−1]`.
The offsets are `δ = J + e(h′) − h′`.

*Proof.* Here `T = 3J`, `B = 2J`, `K = 4J`. With `{c_1} = [0, J−1]`, (T)
says the hubs and top leaves fill `[J, 3J−1]`, that is `[1, 2J]` after the
shift by `J − 1`. (S) is the statement about the top leaf lengths. (P):
`δ ∈ [J+1, 2J]` and `c_3 + δ = e + 2J − 1`, so `{c_3 + δ} = [3J, 4J−1]`
exactly when `{e} = [J+1, 2J]`. (B) and the leaf part of (O) are the first
two conditions of the puzzle; `c_3 > c_1` holds since `c_3 ≥ J`. (K): the
co-lengths `0 + c_1` are `[0, J−1]`, so the others must be `[J, 4J−1]`. ∎

Theorem 20.6 is the top with all `t = 1`, Theorem 20.7 the top with
`t(J) = 0`, `t(J+1) = 2`. *Parity (Proved):* with
`Δ = Σ_{t=2} h′ − Σ_{t=0} h′`, every top has `Δ ≡ J(J−1)/2 (mod 2)` (sum
the leaf lengths modulo 2, using `ΣH′ = J²`); so `J ≡ 2, 3 (mod 4)` needs
a hub with `t ≠ 1`. The puzzle forces `Σb = J² + Δ`. If all `t = 1`, every
bottom pair is consecutive (`ℓ = b + 1`), and that puzzle has no solution
at `J = 8, 9` (**Fails**, solver).

**The puzzle `BP_J`.** Take `J ≡ 3 (mod 4)`, `J ≥ 7`, or `J ≡ 2 (mod 4)`,
`J ≥ 10`, and the top of Theorem 20.7 with the pairing of Theorem 20.8
(Family 3 or 4). With `w = J − 1 − c_1`, find a bijection
`w: H′ → [0, J−1]`, values `b(h′)`, two leaves above `b(J)`, none on hub
`J+1`, one above `b` on every other hub, the `b` and leaves filling
`[1, 2J]`, with `{b − w} ∪ {b + h′} ∪ {ℓ + h′} = [1, 3J]`. By the lemma and
Lemma 22.1, a solution gives `S(J,3,M)` for every `M ≥ 2`. **Observation:**
solutions were found at `J = 10, 14, 15, 18, 19, 22, 23, 26` and at
`J = 38, 40` (the cores of Corollary 22.2 for those two `J` were made this
way). In them `b ≈ 2w + 1` and the gaps `ℓ − b` are mostly 1 to 3 with
some longer; gaps all 1, or all in `{1, 2}`, have no solution at `J = 10`
(**Fails**).

*Refereeing:* referees EE and FF (`src/attack2/referee_gadget_EE/REPORT.md`,
`referee_gadget_FF/REPORT.md`): no gap in the lemma, the parity statement
and `Σb = J² + Δ`. *Further reduction (written, one referee, LL, no gap;*
`src/attack2/explore/bp3/REPORT.md`*):* with the values `b − w` pinned to
`[1, J−1] ∪ {J+1}`, the choice of `w` has an explicit formula, the bottom
cells are paired by a fixed period-6 pattern, and what is left is to give
the `J − 2` pairs distinct shifts so that the shifted pairs tile
`{0, 2} ∪ [6, 2J−1]`. *Observation:* that last step is solvable for every
`J ≡ 2, 3 (mod 4)` from 14 to 63 and `J = 67, 71`; it **Fails** at
`J = 7, 10, 11` (solver; LL's exhaustive search); no formula for the
shifts. Found by a helper
(`src/attack2/explore/a3bool/REPORT.md` §3–4, which also lists the
restrictions that fail). *Open:* a formula for `BP_J` outside
`J ≡ 7 (mod 16)` (Theorem 22.26); a top for `J ≡ 0, 1 (mod 4)`.

**Theorem 22.26 (stems of length 3, `J ≡ 7 (mod 16)`; Proved).** For every
`J ≡ 7 (mod 16)` with `J ≥ 55` and every `M ≥ 2`, `S(J,3,M)` has a growth
placement with the centre at 0.

*Picture.* Write `J = 2k + 1 = 55 + 16i`. On the bottom line `[1, 2J]`
keep the cells `3, 4, 5` fixed, move the single cell `3k + 4` one step
right, and place three long brackets (the *frame*): `(6, 8)` shifted by
`−6`, `(7, k+7)` shifted by `k − 5`, `(k+6, 3k+5)` shifted by `−(k − 4)`.
Every other cell lies in a *domino* `(2u+1, 2u+2)`. The dominoes are
grouped into 32 blocks of consecutive dominoes; each block is reflected
onto a block of consecutive targets (nested brackets), and every end point
of every block is a linear function of `i` (table in
`src/attack2/explore/bp4/REPORT.md` §4, file `fam_K1mod4.json`; 8 of the
blocks grow by two dominoes per step, the others slide).

*Proof.* The complete argument is in `src/attack2/explore/bp3/REPORT.md`
(Lemmas A, B) and `src/attack2/explore/bp4/REPORT.md` (Lemmas F, C), in
four steps. (1) bp3 Lemma A: `BP_J` follows from (I) the shifted cells
tile `{0} ∪ [2, 2J]` with each shift of `[−k, k] ∖ {0, 1}` used by exactly
one pair, and (II) the set of pair minima admits the `s + w` matching.
(2) bp3 Lemma B: (II) holds for the minima
`B0 = {1, 3, 6} ∪ {7, 9, …, 2J−1}`, by an explicit zigzag. (3) bp4
Lemma F: with the frame above, (I) reduces to an index problem on the
dominoes, split by the parity of the shift. (4) bp4 Lemma C: the 32 blocks
solve the index problem for every `i ≥ 0`; since every end point is linear
in `i` and the order of the end points does not change for `i ≥ 0`, the
partition identities are identities of linear functions (`prove.py`;
referee PP's `certify_pp.py` by a different method). Then Lemma 22.22
gives the core and Lemma 22.1 the tree for every `M ≥ 2`. ∎

*Refereeing:* PP and QQ (`src/attack2/referee_bp4_PP/REPORT.md`,
`referee_bp4_QQ/REPORT.md`), each with own code, found no gap in bp3
Lemmas A, B (also LL), bp4 Lemmas F, C and the chain to the tree; PP built
the trees from the definitions for `J` up to 4103. Coordinator:
`explore/bp4/coordinator_check.py`, `J = 55..6439`. The step (4) table was
found by a solver; its correctness for all `i` is the symbolic check, so
this is a proof whose last step is a finite mechanical verification.
*Credit.* `S(J,3,M)` with equal hubs is a symmetrical tree, so that it is
graceful is **Classical** (symmetrical trees; see the credit note at the
head of this section); what is proved here is the growth placement
with the centre at 0 (Horton's edge-search property, section 3).
*Open:* the other residues of `J`; the frame alone is solvable with
dominoes at `J = 31, 35, 39, 43, 47` (**Observation**, solver).

**Theorem 22.27 (stems of length 3, half of all `J`; Proved).** For every
`J ≡ 3 (mod 4)` with `J ≥ 19`, every `J ≡ 2 (mod 4)` with `J ≥ 14`, and every
`M ≥ 2`, `S(J,3,M)` has a growth placement with the centre at 0.

*What is new against 22.26.* (i) The 32-block table of 22.26 still works
with every slope halved, so the step in `K` is 2, not 4. (ii) For even
`J = 2k` (`k = 2K+1 ≥ 7`) there is a second frame, *frame E*: `Q = 4k−5`
(shift 1), `P = {3,4,5}`, long pairs `(6,8)` shift `−6`, `(7,k+5)` shift
`k−3`, `(k+4,4k−4)` shift `−(k−2)`, every other pair a domino; the top is
Theorem 20.8 Family 4, whose shift set is `T∖{0,1}` with
`T = {−(k+1)} ∪ [−(k−1),−2] ∪ [0,k]` (Lemma A of 22.26 read with
`T = H − J`). The cells left for dominoes and the images left for them are
unions of runs of even length, so the target dominoes are forced, exactly
as in 22.26 (*Lemma F2*). (iii) Four tables of reversal blocks, linear in
`i`, solve the forced domino problem: A (`J = 39 + 8i`, 25 blocks), B
(`J = 43 + 8i`, 25 blocks), C (`J = 38 + 8i`, frame E, 19 blocks), D
(`J = 42 + 8i`, frame E, 19 blocks); eleven single solutions cover
`J = 14, 18, …, 34` and `19, 23, …, 35` (*Lemma C5*; tables in
`src/attack2/explore/bp5/`, printed by `tables.py`). The rest of the chain
(Lemma B, Lemma 22.22, Lemma 22.1) is as in 22.26; Lemma B does not need
`k` odd.

*Proof of Lemma C5.* For each table, every index set is walked piece by
piece: each piece starts one past the end of the previous one as an
identity of linear functions of `i` (taken separately for `i` even and
odd, which makes all parities constant), every piece has length at least 1
for all `i ≥ 0`, and the holes keep a fixed order. Such a chain is a
partition for every `i` (`referee_bp5_TT/tt_cert.py`; bp5's own
`prove.py` does the same walk). ∎

*Refereeing.* Referees TT and UU found no gap, each with its own code and
no code from bp3–bp5: TT derived frame E and the index sets by hand,
certified the four tables symbolically, and built 796 trees
(`J` up to 4043, `M = 2..5`); UU built the labelled tree for every `J` in
range from 14 to 1100 and samples to `J = 12007`. Negative controls are
rejected. One repair: bp5's second certificate (`cert5.py`, "check
`i ≤ I0 + 2`") stops too early for its own argument; UU's corrected bound
is `i ≤ 17` and all `i ≤ 150` were checked. Coordinator: both certificates
re-run, trees at `J = 38, 46, 54, 502`.

*Credit.* Search design (halved period, searching next to a known table,
frame E) and tables: helper bp5; the tables come from a constraint solver,
the certificate is by hand-checkable identities. As for 22.26 the trees are
Classical as graceful trees; what is proved is the centre-0 growth
placement. *Open:* `J ≡ 0, 1 (mod 4)` (needs a different top);
`J = 10, 15` have solver solutions only; `J = 3, 6, 7, 11` are not covered
(`7, 11` have no solution of this shape, Fails, bp3); no picture yet for
why the blocks fit.

*Picture for the block tables (22.26, 22.27).* Cut the index line
`0..4K+2` into four quarters. In each quarter, reflect the left half onto
the right half and the right half onto the left, across (nearly) the
quarter's centre: eight fans of nested arcs, which grow with `K`. Every
table found so far has exactly these eight growing blocks (ten tables,
both frames); only their end constants and the constant *repair arcs*
differ. Two counts explain "eight": on the side of sources and targets
there are 4 quarters × 2 halves, and the targets of each parity fill two
whole quarters (pattern e, o, o, e for odd `J`; e, o, e, o for frame E); on
the side of displacements there are 2 parities × 4 classes (sign ×
parity), each the bulk of one mirror, which needs the two forward mirrors
of a part to have mirror sums of opposite parity, and likewise the two
backward ones. The smallest table, `fam_oddK18.json` (every odd
`K ≥ 13`), has 18 repair arcs, and **once its eight mirrors are fixed the
18 repairs are forced**: referee ZZ derives them by hand in seven steps and
finds the completion unique (`K = 13..151`). Its certificate is a walk a
person can follow (`src/attack2/explore/bp4pic/walk_oddK18.txt`; drawing
`fam_oddK18_K21.svg`). Status: the table is certified (helper, coordinator
re-run, referee ZZ, own code, trees built to `J = 4007`); it adds no new
`J`. *Open:* derive the mirrors' end constants, which are still solver
choices.

### Stems of length 3: most of a rule for `J ≡ 0 (mod 16)`

**Observation** (`J = 32, 64, 96, 128, 160, 192, 224`). `S(J,3,M)` has a
growth placement with the centre at 0 for every `M ≥ 1`: a one-sided `q = 1`
core (allowed by Corollary 22.10 since `J ≡ 0 mod 8`) and with it a `q = 2`
core. The cores are stored in
`src/attack2/explore/a3family/certs_Py.jsonl` and pass the coordinator's
check of the tree definition for both core sizes; by Lemma 22.1 the
statement for these seven `J` is Proved given the stored cores.

*How they are made* (helper report `src/attack2/explore/a3family/REPORT.md`;
argument written, not refereed). A one-sided `A = 3`, `q = 1` core is the
same thing as: a Skolem sequence `(p_d, p_d + d)`, `d = 1..J`, on
`[0, 2J−1]`; hubs `h_d` with `{h_d + d} = [2J, 3J−1]` and `p_d < h_d`; and
top leaves `f_d` with `{|h_d − f_d|} = [1, J]`, such that the `p`, `h`, `f`
together are `[0, 3J−1]`. The stem is `(p_d, d, h_d)`, `δ_d = J + d`; adding
the bottom leaf `J + d` to each hub gives the `q = 2` core. For `J = 8k` the
hubs are explicit (three blocks), and for even `k` so are most leaves; what
is left is a Skolem sequence with a prescribed set of left ends, found by
computer each time. That a completion exists for every `k` is a
**Conjecture** (evidence: found at every `k = 4, 8, …, 28` tried; a second
variant at `k = 6, 8, 10, 12, 14, 18`, helper's check only).

*Open.* A closed form for that Skolem sequence; `J ≡ 8 (mod 16)` and
`J ≡ 1 (mod 8)`; all other `J`, where a core must use both sides
(Corollary 22.10) and only the computer-found cores of Corollary 22.2
(`J ≤ 37`) are known.

### What a core must look like: a counting identity

**Result.** In a core whose first leaves all sit on the hub's side, the total
length of the leaves lying below their hub is fixed: `A·J·(J−1)/8`. This
explains the congruence conditions met so far, shows that such cores stop at
stem length 11, and shows that full layers are impossible for odd stem
length.

Throughout, core data for `(J, A, q)` as in Lemma 22.1, `J ≥ 2`. Call a core
*one-sided* if every core leaf is on the hub's side (`s = qJ`). `Dn` is the
sum of `hub − leaf` over the core leaves whose coordinate is below their
hub's.

**Proposition 22.9 (downward-length identity; Proved).** In a one-sided core,
`Dn = A·J·(J−1)/8`, for every `q`.

*Proof.* Write `Σh` for the sum of the hubs, `L` for the sum of the leaf
coordinates, `Σ[x,y]` for the sum of the integers in `[x,y]`. By (S) the
leaf lengths are `[1, qJ]`, so with `U` the total length of leaves above
their hub, `U + Dn = Σ[1,qJ]` and `U − Dn = L − qΣh`; hence
`2Dn = Σ[1,qJ] − L + qΣh`.
*Even `A = 2a`* (hub at the bottom, `T = aJ`, `B = (a+q)J`, `K = AJ`):
(P) gives `Σh = J(B − s) = aJ²`. In (K) every path coordinate except the hub
occurs in two co-lengths and the hub in one, so
`2(P_top + P_bot) − Σh = Σ[0, AJ−1]`, where `P_top, P_bot` are the sums of
the path coordinates on each side. By (T), `P_top = Σ[0, aJ−1]`, so
`P_bot = a(a+1)J²/2`. By (B), `L = Σ[1,(a+q)J] − P_bot`. Substituting, the
terms in `q` cancel and `2Dn = aJ(J−1)/2`.
*Odd `A = 2a+1`* (hub on top, `T = (a+1+q)J`, `B = aJ`): (P) gives
`Σh = J(T − s − 1) = J((a+1)J − 1)`; by (B), `P_bot = Σ[1, aJ]`; by (K),
`P_top + P_bot = (Σ[0,AJ−1] + Σh)/2`; by (T), `L = Σ[0,T−1] − P_top`.
Substituting, the terms in `q` cancel and `2Dn = AJ(J−1)/4`. ∎
((O) is not used.)

**Corollary 22.10 (Proved).** A one-sided core needs `8 | A·J·(J−1)`: for odd
`A`, `J ≡ 0, 1 (mod 8)`; for `A ≡ 2 (mod 4)`, `J ≡ 0, 1 (mod 4)`; no
condition for `A ≡ 0 (mod 4)`. (Proposition 22.3 is `A = 3`; the condition
`J ≡ 0, 1 (mod 4)` of Theorem 20.6 is `A = 2`.) So for `A = 3` and
`J ≢ 0, 1 (mod 8)` a core must put some leaves on the opposite side, as the
cores of Corollary 22.2 do.

**Proposition 22.11 (hole bound; Proved).** A one-sided core with `q ≥ 1`
needs `((12 − A)J − 8)(J − 1) ≥ 0`. So there is none for `A ≥ 12`, and
`A = 9, 10, 11` need `J ≥ 3, 4, 8`.

*Proof.* By (P) each hub is (a cell of the next row) minus (an offset), so it
lies in a window of `2J−1` cells: `[(a−1)J+1, (a+1)J−1]` for `A = 2a`,
`[aJ, (a+2)J−2]` for `A = 2a+1`. Let `W` be its top cell and `w` its bottom
cell. By (O) the path coordinates on the hub's side increase along each stem
up to that stem's hub (`c_2 > 0` holds anyway), so all of them are `≤ W`.
The hub's-side cells `≤ W` number `(a+1)J − 1` in either parity and lie
inside the side because `q ≥ 1`; the path coordinates among them number `aJ`
(even) or `(a+1)J` (odd, counting from cell 0), which leaves exactly `J−1`
cells, the *holes*. Each hole is a core leaf. Then
`Dn ≥ Σ_holes (hub − hole) ≥ (J−1)·w − Σholes` (a hole above its hub
contributes a negative term, which only lowers the middle sum). `Σholes` is
the sum of the cells minus the sum of the path coordinates on that side,
both known from the proof of 22.9: `(a+1)J(J−1)/2` for even `A` and
`((2a+5)J − 4)(J−1)/4` for odd `A`. With `Dn = AJ(J−1)/8`, the difference
`Dn − ((J−1)w − Σholes)` equals `((12−A)J − 8)(J−1)/8` in both parities. ∎

**Proposition 22.12 (no full layers for odd `A`; Proved).** Say a core is
*layered* if for each `k` the co-lengths of the `k`-th path edges (counted
from the centre) are exactly `[(k−1)J, kJ−1]`. For odd `A` there is no
layered core, for any `q` and any choice of leaf sides.

*Proof.* `c_A = Σ_k (−1)^{A−k}(c_{k−1} + c_k)`. Summed over the stems of a
layered core with `A = 2a+1` this is `aJ² + J(J−1)/2`. But (P) gives
`Σc_A = J((a+1)J − 1)` (the hub is on top and `T − s` is the number of path
tops, whatever the leaf sides). These differ by `J(J−1)/2`. ∎
(For even `A` the two sums agree; Theorem 22.8 is a layered core.)

*Refereeing.* Propositions 22.9, 22.11, 22.12 and Corollary 22.10: referees
Q and R (`src/attack2/referee_stems_Q/REPORT.md`, `referee_stems_R/REPORT.md`),
each with its own derivation, no gap found. Machine support: the identity
holds on the 28 stored one-sided cores and on the family of Theorem 22.8
(odd `J < 400`, coordinator); CP-SAT finds no one-sided core where the
congruences or the bound forbid one (`A = 11, 12, 13`, `J = 2, 3`, and the
small cases listed in Q's report). Found by a helper
(`src/attack2/explore/anyA/REPORT.md`).

*One referee so far (Q), not yet Proved.*
* With `n` opposite leaves (sum of their coordinates `X`, of their hubs `H`):
  `4Dn = AJ(J−1)/2 + AJn − n(n−1)/2 + X − 3H` for even `A`, and
  `4Dn = AJ(J−1)/2 + n((A+2)J − 4) − n(n−1)/2 + X − 3H` for odd `A`.
  It holds on all 75 stored cores.
* The path pattern of Theorem 22.8, continued to other `A`, admits a core
  only at `A = 4` (parity count for `A ≡ 2 mod 4`; the hole bound, which
  survives opposite leaves in this pattern, for `A ≡ 0 mod 4`, `A ≥ 8`).
* For even `A ≥ 12` a core needs roughly `(A/2 − 6)J/(A/2 + 1)` opposite
  leaves (stated for `s ≥ J−1`).

*New single cores* (computer-found, `src/attack2/explore/anyA/found_cores.py`,
re-checked by the coordinator for 30 hub sizes each): `A = 6`, `q = 2`,
`J = 5, 9`; `A = 8`, `q = 2`, `J = 5, 7`. By Lemma 22.1 each gives
`S(J,A,M)` with the centre at 0 for every `M ≥ 2` at that `J`.

## 23. Dog-ears: how far a new bracket has to reach

**Result.** The author's "dog-ear" bookkeeping (6 Dec, relayed from the tutor
session) carries the same information as the holes of §11, but it suggests a
new quantity, the *debt* of a build, and that quantity is small: every tree
on `n ≤ 18` vertices can be built with debt at most 2, and the spider with
`k` legs of length 2 needs exactly `⌊k/3⌋` for `k = 3..17`, but only 5 at
`k = 18`. No fixed debt works for all trees: on these spiders the debt
needed is at least `k/16` (Theorem 23.1, Proved).

**The idea.** At any step of a growth placement, *condense*: delete the
unused labels and renumber the used ones. A bracket's condensed length is its
true length minus the unused labels under it, i.e. the length it "should"
have in a graceful picture of the tree so far, plus its **debt**: the number
of unused labels *not* under it. Debts only fall, one each time a missed
label is filled, and are all 0 at the end. The author's picture: a bracket in
debt hangs below the line like a folded page corner until its missed labels
are filled. When a bracket is placed, its debt equals the number of used
labels strictly between its feet (this is the count `j + b` of Lemma 10).
The *debt of a build* is the largest debt of any bracket at the moment it is
placed.

* *Observation (all growth placements, `n ≤ 10`; helper's check):* the debts
  of all brackets at a given time determine the hole tape, and conversely.
  So dog-ears are §11 in another picture, not new information.
* *Debt 0 throughout* is exactly a staircase, so exactly the caterpillars
  (Theorem 9; **Observation** for the "at every time" form, `n ≤ 13`). One
  run throughout is not enough: the spider with three legs of length 2 has
  the one-run build `(6,0),(1,6),(1,5),(5,2),(1,3),(3,4)`, in which bracket
  `1–3` has debt 1 (the tutor session's correction).
* *Observation (all trees, `n ≤ 18`):* every tree has a growth placement of
  debt `≤ 2`. Debt `≤ 1` suffices for all but 1, 1, 1, 8, 22, 97, 368, 1,487
  trees at `n = 10..17`; smallest exception `S(3,3,3)` at `n = 10`.
* *Fails:* "debt `≤ 2` for every tree". Smallest counterexample: the spider
  with 9 legs of length 2 (`n = 19`), which needs 3; it is the only such tree
  at `n = 19`.
* *Observation:* the spider with `k` legs of length 2 needs debt exactly
  `⌊k/3⌋` for `k = 3..12` and `k = 14` (helper, `mindebt.cpp`); the
  coordinator's separate search (`coord_debt.py`) agrees for `k = 3..7`.
  A second helper's solver (`src/attack2/explore/spiderdebt/sd.cpp`)
  extends this to `k = 3..17`.
* *Fails:* "the spider with `k` legs of length 2 needs debt `⌊k/3⌋` for
  every `k`" (this was the Conjecture here until 6 Dec). Smallest
  counterexample `k = 18` (`n = 37`): a growth placement with debt 5, centre
  at 35 (`src/attack2/explore/spiderdebt/REPORT.md` prints it; re-checked
  from the definitions by the coordinator); debt 4 is impossible by two
  solvers. For `k = 19, 20` the least debt is at least 6 (search for a
  debt-6 build not finished).
* *Lower bound:* Theorem 23.1 below (**Proved**). **Conjecture:** the least
  debt of the spider with `k` legs of length 2 is between `c·k` and `k/3`
  for a constant `c > 0`. No build by formula was found.
* *Legs of length 3 (Observation):* least debt `0, 2, 1, 2, 2, 2` for
  `k = 2..7` legs.
* *Not one of the earlier measures:* least debt differs from the least number
  of skips and from runs − 1 on about half the trees at `n = 13`, and from
  the tidiness of §19 on 15 of 1,301.
* *Fails:* "debt intervals nest" (smallest `n = 7`); "needing debt 2 is
  inherited when a leaf is added" (`S(3,3,3)` plus a leaf, `n = 11`).
* *The two-dimensional picture.* Hanging only the newest foot one row (the
  literal proposal) keeps every step graceful only for staircases. Letting a
  whole branch hang by its bracket's debt always works (`n ≤ 10`), but only
  because it restates the tape. What it shows is a motion rule: at each step
  every bracket gets one longer, either by stretching over the new label or
  by its hanging branch rising one row.
* *Induction.* Inserting one label while keeping the order of the brackets
  works exactly when no older bracket owes that label (this is Lemma 8); no
  dog-ear rule was found that does more than §10 already does.
* *Literature:* a web search for condensed/hereditary graceful labellings and
  for graceful labellings in the plane or the Gaussian integers found nothing
  related; MathSciNet was not consulted.

Source: `src/attack2/explore/dogears/REPORT.md` (helper; nothing here has
been to referees, hence no **Proved**). Counts come from
`src/attack2/explore/dogears/debts.cpp` and `mindebt.cpp`.

### No fixed dog-ear size is enough: spiders with legs of length 2

**Theorem 23.1 (Proved).** Let `T` be the spider with `k` legs of length 2
(`m = 2k`). Every growth placement of `T` with debt at most `D` satisfies

`k ≤ 4D + 5 + √(4(D+1)(2k−1) + 4)`.

Hence the least debt is at least `k/16` for every `k ≥ 226`, at least
`((2−√3)/4 − o(1))·k ≈ 0.067·k`, and unbounded on this family.

*Proof.* *Step `L`* is the placement of the bracket of length `L`; after it,
`L−1` labels are unused. The *parent* of a bracket is its foot that was
already used, the *child* the new one. For a used label `z` let `left(z)`,
`right(z)` be the numbers of unused labels below and above `z`; they never
increase.

1. *Few unused labels outside.* A bracket of length `L` has `L−1` cells
   strictly inside, at most `D` of them used, so at least `L−1−D` unused.
   After step `L` there are `L−1` unused labels, so at most `D` lie outside.
2. Hence if the child is above the parent `p`, then `left(p) ≤ D` and
   `right(child) ≤ D` from step `L` on; and mirror-wise.
3. *The centre's long brackets point one way.* If the centre `c` is parent
   upward at step `L₁` and downward at step `L₂`, then after step
   `L* = min(L₁, L₂)` both `left(c), right(c) ≤ D`; they add up to `L*−1`,
   so `L* ≤ 2D+1`. Reflect so that every bracket with parent `c` and length
   `≥ 2D+2` goes up.
4. The centre becomes used once (in the first bracket or as a child), so it
   is the parent of at least `k−1` brackets. Let `A` be the set of their
   lengths that are `≥ 2D+2`: `|A| ≥ k−2D−2`. For `L ∈ A` the mid
   `x_L = c+L` is new at step `L`, so `right(x_L) ≤ D` from then on, and its
   tip is placed later, at a step `ℓ_L < L`, with `x_L` as parent.
5. *Long tips go back.* If that tip went up, then also `left(x_L) ≤ D`, so
   `ℓ_L ≤ 2D+1`. Let `A′ = {L ∈ A : ℓ_L ≥ 2D+2}` and `n = |A′|`; the `ℓ_L`
   are distinct, so `n ≥ k−4D−3`. For `L ∈ A′` the tip is at `c + r_L`,
   `r_L = L − ℓ_L > 0`, and the `r_L` are distinct.
6. *(P).* Let `s_L = min(r_L, ℓ_L)`. If `L′ ∈ A` and `L − s_L < L′ < L`,
   then `r_L < L′ < L`, so the mid `c+L′` lies strictly inside the tip
   bracket `{c+r_L, c+L}`, and `L′ > ℓ_L`, so it is already used when that
   bracket is placed. Hence `A` has at most `D` elements in `(L−s_L, L)`.
7. *Overlap.* If an integer `τ` lies in the intervals `(L_i − s_i, L_i)` of
   `L_1 < … < L_j` in `A′`, then `L_1, …, L_{j−1}` lie in the interval of
   `L_j`; by (P), `j − 1 ≤ D`.
8. *Counting.* The intervals lie in `(0, 2k)`, which has `2k−1` integers,
   and the interval of `L` has `s_L − 1` of them, so
   `Σ (s_L − 1) ≤ (D+1)(2k−1)`. At most `2x` of the `s_L` are `≤ x` (then
   `r_L ≤ x` or `ℓ_L ≤ x`, and both are injective), so the `i`-th smallest
   is at least `⌈i/2⌉` and `Σ s_L ≥ n²/4`. So `n²/4 − n ≤ (D+1)(2k−1)`.
   Put `n₀ = k−4D−3 ≤ n`. If `n₀ < 2` the claim is trivial. Otherwise
   `x²/4 − x` increases for `x ≥ 2`, so
   `(n₀−2)² ≤ 4(D+1)(2k−1) + 4`, which is the claim.

For `D ≤ (k−1)/16` the inequality fails when `k² − 230k + 357 > 0`, i.e.
`k ≥ 229`, and by direct evaluation at `k = 226, 227, 228`. ∎

*In the picture:* a build with small dog-ears keeps almost all unused labels
under the newest bracket. So the centre must throw its long brackets to one
side, the mids must throw their tips back toward the centre, and each tip
bracket then straddles the mids placed between; `D` bounds how many.

*Refereeing.* Referees W and X (`src/attack2/referee_debt_W/REPORT.md`,
`referee_debt_X/REPORT.md`): no gap in steps 1–8; W replaced the helper's
weaker last line by the one above; each tested every step on every growth
placement of the spider for `k = 3..11` (W) and `k = 3..9` (X) with own
code. The coordinator checked the threshold 226 numerically for
`k < 20000`. Found by a helper (`src/attack2/explore/spiderdebt/REPORT.md`).
The gap to the observed `⌊k/3⌋` (`k ≤ 17`) is a factor of about 5.

## 24. Peeling leaves: refereed arguments from the helm session

**Result.** A leaf can be lifted out of a graceful line, and the gap closed, exactly when the brackets around it are
sorted by length; the same test read backwards says where a new leaf may be inserted. This gives explicit build
chains, for every size, for caterpillars and for double stars with a path hanging off the middle vertex in two of
the three residue classes of the path length. The complete arguments, with both referees' verdicts quoted item by
item, are in [`tools/meet/PROOFS.md`](tools/meet/PROOFS.md); reports are in
[`tools/meet/referee/`](tools/meet/referee/), the trail of what was tried in
[`tools/meet/FINDINGS.md`](tools/meet/FINDINGS.md) rows 22–54. Item labels below are those of the proofs file.

Setting: dots on slots 0..m−1, one bracket per edge, lengths 1..m−1 each once. *Peel*: remove a leaf and close its
slot. *Insert*: the reverse. The insert move is the "leaf extension" on MathWorld's Graceful Tree Conjecture page
(suggested by E. Pegg, pers. comm. there, Aug 2026), which reports that every rooted tree through order 22 has some
graceful labeling and gap accepting a new leaf at the root (E. Weisstein); it is not ours and is not called a
conjecture there.
**Attribution, after a literature pass on 21 Dec 2026** (FINDINGS row 63; web only, arXiv and most journals not
reachable). The test of T1 and T2 is Theorem 3 of M. Khalladi, *Gap Extensions of Graceful Labelings*,
[Zenodo 21959907](https://zenodo.org/records/21959907), 16 Aug 2026; it is stated again ("precisely the crossing
lengths must form a suffix"), with the fact that an insert keeps the old lengths in order (the lemma of §25), in
A. Younso, *Graceful trees from prescribed path extensions*,
[hexagon:2612.01478v1](https://hexagonmath.org/2612.01478v1), 12 Dec 2026, p. 4; both predate its appearance here; the same preprint (p. 5) has an exact two-slot test for a pendant two-edge path whose
condition is a word in the blocks 1 and 20, the mechanism of T4. The arguments in the proofs file were written
independently; **Proved** below records that an argument is written and refereed here, not priority. Not found in the
sources opened: the two-separate-leaves rule T4, the band rules of §25,
and any statement or computation that inserts plus a second move build every tree. For T(a,b,L): the cases a = 0,
b = 0 or L = 1 (caterpillars, Rosa), L ≤ 3 (diameter ≤ 5, Hrnčiar–Haviar) and a + b ≤ 3 (at most four leaves,
Huang–Kotzig–Rosa) are **Classical** as statements of gracefulness; for L ≥ 4, a, b ≥ 1, a + b ≥ 4 no covering
theorem was found in Gallian's survey (29th ed.).
**Second pass, same day** (arXiv, OEIS, dml.cz, prideout.net now read; FINDINGS row 65). Nothing opened states the
suffix criterion before Younso's preprint (Khalladi's deposit was found later, on 26 Dec 2026). As a statement of *gracefulness*, most of T(a,b,L) is already covered:
for each fixed (a,b), all but finitely many L (Kotzig 1973, as stated in Superdock, arXiv:1403.1564, Thm 2.74);
every L when the diameter-4 tree on A, w, B has a graceful labeling with w at 0, which includes a = b (Van Bussel
2004 with the Huang–Kotzig–Rosa gluing lemma; the combination was derived by the search, not found stated); and
L ≢ 1 (mod 4) for L large enough otherwise (Shan–Zhong, arXiv:2605.14295, Thm 2). Mishra–Panigrahi (Math. Bohem.
2010) covers none of the family. So what §24–25 and `src/families2` add for T(a,b,L) is the explicit chain, graceful
at every step, not gracefulness. The trees T(a,b,L) with (a,b) failing Van Bussel's test are his set D′, conjectured
by him to be exactly the trees with a vertex that cannot carry 0.
The two-leaf move is the main session's (`src/attack2/explore/zerolive/zb_live.cpp`).

| Item | Statement | Status |
|---|---|---|
| T1 | Bracket rule: a leaf with bracket d on slot x peels iff every longer bracket passes over x and no shorter one does. | **Proved** |
| T2 | Sorted-gap form: a leaf on vertex v fits gap g iff the brackets over g are exactly the k longest and v sits at distance n−k. | **Proved** |
| T3 | For all a, b ≥ 0, the tree with centres A (a leaves) and B (b leaves) joined through w, plus one leaf on w, has an explicit graceful line in which that leaf peels. | **Proved** |
| T4 | Exact two-leaf peel rule (in-between brackets, read by length, form a word in the blocks "1" and "02"). | **Proved** |
| T5, T5b | Charge of a leaf, e = c(x) + d − (m−1); a line with no single peel has only nonzero charges, and a two-leaf peel pairs charges with sum in {−1, 0, 1}. | **Proved** |
| T6a, T6b | The trees built from one edge by inserts at the end slots alone are exactly the caterpillars. | **Proved** (caterpillars graceful: **Classical**, Rosa 1967) |
| T6c, T6d | T(a,b,L), the double star D(a,b) with a bare path of L edges on its middle vertex, has an explicit chain of single and two-leaf inserts for L ≡ 0 and L ≡ 2 (mod 3), all a, b. | **Proved** |
| T6e | The same for every L when a = b or b = a+2. | **Proved** |
| G2 | For any bracket vector, b_j = Σ_{i>j}(δ_i − 1) is the degree sequence of the graph with edges (i, i+d), i < a_d. | **Proved** here by two routes; the statement is Younso's Theorem 1 (hexagon:2612.01473v1) |
| G3b, G4d, G5c | Threshold sequences, k^M and k^a (k−1)^(M−a) have shift-closed realisations. | **Proved** |
| G5a | Fractional form of Conjecture G below. | **Proved**, given the degree-partition polytope theorem of Bhattacharya, Sivasubramanian and Srinivasan ([doi:10.37236/1072](https://doi.org/10.37236/1072)) |

Still open, with their evidence:

* **Conjecture G.** Every graphical sequence, listed nonincreasing on vertices 0..M−1, has a shift-closed
  realisation (an edge (i, j) with i ≥ 1 forces (i−1, j−1)). Exhaustive for M ≤ 12; an exact solver found a
  realisation in 616 of 626 instances up to M = 150 and infeasibility in none (10 undecided). It is equivalent to
  the Robin Hood Lemma of `src/rankdeg/GRAPHICAL.md`, itself a **Conjecture** (the equivalence is item G3c,
  **Proved** given three classical facts listed there).
* **Observation.** Every tree can be built from one edge by single and two-leaf inserts, graceful at every step:
  all trees on n ≤ 14. Sampled beyond that (20 trees at 50 dots, 16 of 20 at 100 with 4 undecided). No rule that
  avoids search is known; fixed orders read from the tree alone **fail** by n = 15.
* T(a,b,L) with L ≡ 1 (mod 3) and b − a odd or at least 4: no chain found; smallest open case (a,b,L) = (1,2,1).

Caveat on sources: the classical citations inside G3c and G5a (Hammer–Ibaraki–Simeone; Peled–Srinivasan; Ruch–Gutman; Muirhead; Bhattacharya–Sivasubramanian–Srinivasan in full text)
were used as stated and not opened by either referee; they are listed at the end of the proofs file.

## 25. One band out of place: the second move, and the decision tree in pixels

**Result.** The two-leaf move of §24 is two single inserts through a line that is graceful except for one *band*
of consecutive bracket lengths shifted by one, and both halves now have exact rules of the same sorted kind as the
single-leaf rule. With them, single inserts plus one explicit *near-miss* move (hang the leaf one dot short of
where the sorted-gap rule wants it, then repair at once) build every tree on n ≤ 16 dots. Arguments:
[`src/bandfix/WRITEUP.md`](src/bandfix/WRITEUP.md), [`src/dmine/WRITEUP.md`](src/dmine/WRITEUP.md),
[`src/dectree/alphabet/WRITEUP.md`](src/dectree/alphabet/WRITEUP.md),
[`src/families1/WRITEUP.md`](src/families1/WRITEUP.md); referee reports
[`tools/meet/referee/band_A.md`](tools/meet/referee/band_A.md) and
[`band_B.md`](tools/meet/referee/band_B.md) (independent, each with its own brute-force code);
trail in [`tools/meet/FINDINGS.md`](tools/meet/FINDINGS.md) rows 55–60.

A *one-band line* on n dots has lengths 1..n−1 except that D is doubled and M is missing. The *shadow* of a gap is
the set of brackets over it.

| Item | Statement | Status |
|---|---|---|
| Lemma | Sorted matching: an insert keeps the brackets in order of length, so the shadow that produces a prescribed set of lengths is forced rank by rank. | **Proved** |
| B1, B2 | Repair: for D < M, a leaf on v at gap g makes a one-band line graceful iff the shadow of g is one of the two D-brackets, every bracket of length D+1..M−1, and the k longest brackets (n − k ≥ M + 1), with v at distance n − k. Dual statement for D > M. | **Proved** |
| B4, B5 | Creation: which inserts on a graceful line give a one-band line (the shadow is a sorted top set with a hole; the hole becomes the band). | **Proved** |
| B3, corollary | Below the new bracket a down band can only shrink, at and above it only grow; a band touching the longest length cannot be repaired by one insert. | **Proved** |
| D-count | In a two-leaf move, each of the two halfway lines has a number of bands equal to the number of runs in an explicit string read off the brackets between the two new lengths (statement, the corrected band directions, the mirror side and two edge cases are written out in referee [`band_B`](tools/meet/referee/band_B.md)); the move needs both leaves at once iff the condition of §24 item T5b holds. | **Proved** |
| Rows | In the longest-first decision tree (row k = the k-th longest bracket, k! nodes, a node red when its bracket closes a loop), row k is the same for all m ≥ 2k−1; the first red is in row 4 for every m ≥ 6; everything below a node is determined by the partition of the slots into connected pieces. | **Proved** |
| R3, R4, F1 | Explicit chains for T(a,b,L), L ≡ 1 (mod 3): every a, b when L = 1 or L ≡ 7, 13 (mod 15); a or b even when L ≡ 1 (mod 15), L ≥ 16; a or b at least d and of the parity of d, d = ⌈(L−1)/6⌉, for every L. | **Proved** |

Checked by computer only:

* **Observation.** Sorted-gap inserts plus the near-miss move build every tree: all trees on n ≤ 16. At most one
  near-miss is needed for n ≤ 14, at most two for n ≤ 16, none for n ≤ 11.
* **Observation.** For every tree and every leaf x there is such a chain whose last move adds x (singly or as one
  leaf of a near-miss): all trees on n ≤ 16. With a single insert required as the last move this **fails** at n = 13.
* **Observation.** The partition is the smallest state that determines the subtree below a node: m ≤ 13.
* **Observation.** Every tree has a growth placement whose four longest brackets form a staircase: all trees on
  5 to 16 vertices. With five brackets this **fails** at n = 7 (spider S(2,2,2)). Requiring such a line at the end
  of a chain of inserts and near-misses **fails** at n = 16 (one tree).
* Rules for choosing the moves without search all **fail**: orders read from the tree (n = 15), near-miss pairs at
  the ends of a longest path (n = 29, spider S(3,4,5,6,10)), at most one near-miss (n = 15, S(4,4,6)), one run of
  free labels (n = 13, S(2,2,8)), greedy scores (4 of 20 random trees at 30 dots). T(a,b,L) with L ≡ 4, 10
  (mod 15) and the wrong parity has no explicit chain; smallest (2,6,4) with a, b ≥ 1, and (0,4,4) otherwise.

The tree-placement counts 4, 12, 40, 164, 752 for 4 to 8 dots are the numbers of gracefully labelled
trees (OEIS A033472 as recorded in this repo); the pictures are drawn by
`src/dectree/rows.py`.

## 26. Ports: a gap that takes leaves forever, and what an insert does to the sorted gaps

A hub with a **port** can take any number of leaves by sorted-gap inserts, and two ports in the right relative
position take leaves of two hubs in any order. With four explicit base lines this gives a chain of single inserts
(plus one two-leaf step in family Z) for every tree T(a,b,L) left open in §24–25 except L ≡ 19 (mod 60), L ≥ 79;
the smallest tree without an explicit chain is T(1,2,79), on 85 dots. The arguments are in
[`src/families2/WRITEUP.md`](src/families2/WRITEUP.md) and [`src/endgame/WRITEUP.md`](src/endgame/WRITEUP.md) §3.2–3.3;
two independent referees found no gap
([`port_A.md`](tools/meet/referee/port_A.md), [`port_B.md`](tools/meet/referee/port_B.md)).
Attribution: found in the helm session, resting on T2 and T4 of §24; that T(a,b,L) is graceful is mostly known
(§24, "Second pass"), and ports were not found in the literature passes of 21 Dec 2026, which is not a claim of
novelty.

Notation as in §24: gap g is the place just before slot g, its *shadow* is the set of brackets over it, and it is
*sorted with count k* when the shadow is exactly the k longest brackets. Gap g is an **H-port** when it is sorted
with count k and a leaf on hub H put in at g has length m − k.

| Item | Statement | Status |
|---|---|---|
| Port lemma | After a leaf on H goes in at an H-port, the gap on the far side of the new dot from H is again an H-port. | **Proved** |
| Two-port lemma | Let an A-port and a B-port have shadows of different sizes, the one with the larger shadow *inner* (gap gi, hub slot hi), the other *outer* (go, ho), with go < gi, ho ≥ gi, hi ≥ go, or the mirror image. After a leaf at either port both are ports again in the same position, so any word in A-leaves and B-leaves goes in. | **Proved** |
| F, G, W, Z | Explicit base lines with two ports: F (fold) is T(0,0,L) for L ≡ 1, 10 (mod 12), L ≥ 10; G is T(1,0,L) for L ≡ 4 (mod 12), L ≥ 16; W (wrap) is T(1,0,L) for L ≡ 25 (mod 30); Z (zigzag) is T(1,0,L) for L ≡ 1 (mod 15), L ≥ 16. | **Proved** |
| Coverage | With R3 of §25 and three fixed bases at L = 4 and L = 19 found by search and replayed by both referees, every open T(a,b,L) has an explicit chain except when L ≡ 19 (mod 60), L ≥ 79 and both a and b are even or odd and below (L−1)/6. | **Proved** |
| Gap evolution | A sorted-gap insert at a gap of count k0 makes the two gaps beside the new dot sorted (counts k0 + 1 on the parent's side, k0 on the other; both ports of the parent). An old sorted gap of count k stays sorted iff k < k0 and the new bracket does not pass over it, or k > k0 and it does, or k = k0. No other gap is sorted. | **Proved** |
| Repair gap | After the first leaf of a near-miss move (one short, at a sorted gap), the gap between the new dot and its parent always has the shadow that rule B1 of §25 asks for. A near-miss can fail only for want of a second parent at the right distance. | **Proved** |

Checked by computer only:

* **Observation.** Coverage count: 11,396 of 11,396 open triples with a, b ≤ 30, L ≤ 40
  (`python3 coverage2.py 30 40` in `src/families2`); with L ≤ 200, 52,740 of 54,538, the other 1,798 all at
  L ∈ {79, 139, 199} (`python3 coverage2.py 30 200`).
* **Observation.** Search finds a chain for each of the 7 trees tried in the remaining class.
* **Observation.** Gap evolution: 0 mismatches on 78,849,023 single inserts (every insert from every line reachable
  with sorted-gap and near-miss moves, all trees on 12 dots).
* Correction kept on record: families1's rules R4 and F1 miss two odd stars both below (L−1)/6 when L ≡ 1 (mod 15);
  the first such tree is T(1,5,76) (both referees), not L = 91 as first written. Families G and Z cover these.
* Counting arguments built on sorted gaps (Hall-type: more waiting parents than sorted gaps, and five variants) all
  **fail** on live lines at n = 12; "a hub on an end slot" as a reserve **fails** at n = 6, two compatible ports at
  n = 7 ([`src/endgame/WRITEUP.md`](src/endgame/WRITEUP.md)).

## 27. A dot on the end can stay on the end: builds are about rooted trees

If a line with a dot v on an end can be built at all, it can be built with v on that end from the first edge to the
last move. So the question "which lines can be built" is a question about rooted trees with the root pinned to
slot 0, and an induction on leaves may assume the root never moves. The argument is in
[`src/whyend/WRITEUP.md`](src/whyend/WRITEUP.md) §2, written out class by class in
[`end_A.md`](tools/meet/referee/end_A.md) and [`end_B.md`](tools/meet/referee/end_B.md); two independent referees
found no gap. Attribution: found in the helm session (21 Dec 2026), resting on T2 and T4 of §24 and the one-band
rules of §25; not found in a literature pass of 21 Dec 2026 (`tools/meet/FINDINGS.md` row 75, which lists what was read and what could not be opened); that is not a claim of novelty.

A *chain* is a sequence of lines from a single edge to the final line, each step one move. The four classes of
moves, each containing the one before: **T** sorted-gap inserts only (§24, T2); **N** also the near-miss move (§25);
**B** also any two-leaf move whose halfway line is a one-band line (§25); **A** also any two-leaf move of §24, T4.

| Item | Statement | Status |
|---|---|---|
| Ends are joined | On a graceful line of m dots the bracket of length m − 1 joins the two end dots. So a new end dot hangs on the opposite end, and a two-leaf move that makes a new end can be split into two single inserts. | **Proved** |
| Fixed-end lemma | Let X be T, N, B or A. If a line L with v on an end dot has a chain in X, it has a chain in X with v on that end on every line. The last move is the same unless it places v; if it places v together with a leaf y, the new last move adds y alone. | **Proved** |
| Two-end form | Let X be T, N, B or A. Every line with a chain in X has a chain in X that starts from the edge joining its two end dots (the *outer bracket*) and keeps both dots on the ends on every line, halfway lines of two-leaf moves included. The new chain is a reordering of the old one; in N and B it uses the same pairs. | **Proved** |

*Why, in one picture.* Take the last time v became an end: it was hung on the opposite end u, outside a smaller line
L′. Build L′ by induction with u pinned to its end, and draw the bracket v–u over every line of that chain. It is
one new longest bracket over every gap, so the count k of longest brackets over a gap and the number of dots m both
go up by one: every distance m − k, every doubled and missing length, and every halfway line keep their type, and
each move stays in its class.

The two-end form was written by referee B and checked by two further referees
([`end_C.md`](tools/meet/referee/end_C.md), [`end_D.md`](tools/meet/referee/end_D.md)). Consequence: the buildable
lines of a tree split into disjoint classes, one per edge, and each is built strictly inside its outer bracket.

Checked by computer only, or not kept:

* **Observation.** Lines buildable from the outer bracket with both ends pinned equal all buildable lines:
  0 differences, all trees on n ≤ 14, each class (referee D's own code).
* **Observation.** Lines buildable with v pinned equal buildable lines with v on an end: 0 differences, all trees and
  all v on n ≤ 14, each class (referee A's own code); n ≤ 13 by a second method (referee B).
* The lemma does not preserve state rules: the new chain passes through other lines, so a chain obeying "a dot of
  largest remaining demand sits on an end" need not stay one.
* "The dot of largest demand passes its role only to its own child" **fails** at n = 6 (edges 0-1 0-4 0-5 1-2 1-3:
  the role passes back from child to parent). True version: the role sits on an end dot and moves along tree edges.
* "Every tree has a class A chain on which, at every line, a dot of largest remaining demand sits on an end"
  (rule M; true for all trees on n ≤ 17, [`src/opening`](src/opening/WRITEUP.md)) **fails**: smallest known
  counterexample the spider S(4,12,12), 29 dots, which has class A chains but none obeying M; also S(3,13,13),
  S(4,9,19), S(5,14,14), S(6,14,14), S(13,18,22). Three-legged spiders to 28 dots all obey M; other trees on
  18 to 28 dots were not searched in full ([`src/mine/WRITEUP.md`](src/mine/WRITEUP.md); two programs sharing no
  code exhaust the first two; ledger row 79).
* **Observation** (the induction candidate this serves, not proved): if v has at least two leaf children, any other
  leaf can be the last dot added with v on its end throughout, class A: all trees on n ≤ 15. With one leaf child
  this **fails** at n = 12.

## 28. Twins: a leaf that comes off cleanly can be doubled in place

If a leaf can be taken off a graceful line by itself, a twin can be slid in beside it, and everything that could be
taken off before can still be taken off. This is the half of an induction step that adds a leaf next to an
existing leaf of the same dot; the other half (a first leaf on a dot that has none) is open. The argument is in
[`src/laststep/WRITEUP.md`](src/laststep/WRITEUP.md) §4, with two steps written out in
[`sib_A.md`](tools/meet/referee/sib_A.md); two independent referees found no gap
([`sib_A.md`](tools/meet/referee/sib_A.md), [`sib_B.md`](tools/meet/referee/sib_B.md)). Attribution: found in the
helm session (21 Dec 2026), resting on the port lemma of §26 and the sorted-matching lemma of §25; not found in a
literature pass of 21 Dec 2026 (`tools/meet/FINDINGS.md` row 75; the order-keeping ingredient is in Younso, §24); that is not a claim of novelty.

A leaf y *peels alone* from a graceful line L when L − y, with the slot closed up, is graceful (rule T1 of §24).
A pair of leaves {p, q} *peels* when L − p − q is graceful and the two go back in as a two-leaf move of §24, T4.
v is on slot 0 throughout (§27).

| Item | Statement | Status |
|---|---|---|
| Sibling lemma | Let y be a leaf on w that peels alone from a graceful line L. Put a second leaf y₂ of w in the gap beside y, on the side away from w, giving L⁺. Then L⁺ is graceful; y and y₂ peel alone from it; every other leaf that peels alone from L peels alone from L⁺; and a pair {p, q} without y that peels from L peels from L⁺ if and only if y peels alone from L − p − q. | **Proved** |
| Buildable form | In classes T, B and A of §27 the same holds with "the rest is buildable" in place of "the rest is graceful", and a pair that was a legal last move stays one. All three classes; two steps missing from the write-up were supplied by referee [`sib_A`](tools/meet/referee/sib_A.md). | **Proved** |
| Two short legs | Let T be v with two legs of length 2, v–u₁–y₁ and v–u₂–y₂, and any number of leaves on v. No graceful line of T with v on slot 0 lets both y₁ and y₂ peel alone. | **Proved** |

*Why the lemma holds, in one picture.* The gap beside y on the side away from w is a port of w (§26): the brackets
over it are exactly those over y, the longest ones, and w is at the right distance. Taking any other leaf out keeps
all brackets in order of length (§25), so the same picture is still there, and the twin fits again.

Checked by computer only, or not kept:

* **Observation.** The lemma: 0 violations on every sibling step of every graceful line on n ≤ 12 (1,053,960
  steps, referee A's own code; referee B's count agrees to within 3).
* In class N the buildable form **fails**: smallest 5 dots, brackets 0-4 0-3 2-4 0-1, y on slot 2, pair on slots
  1 and 3 (the pair stops being a near-miss).
* Call a line *par-universal* when every dot w ≠ v that carries a leaf has a leaf that can be the last one added,
  alone or in a pair. **Observation**, with an argument written by referee A and one reader so far: a sibling step
  keeps a line par-universal exactly when each such dot has a leaf that peels alone, or in a pair {l, q} such that
  y peels alone from L − l − q (classes T, B, A; 125,997 of 129,692 steps at n ≤ 12 in class A).
* The same claim for lines that are *universal up to symmetry of the rooted tree* **fails** at 7 dots (brackets
  0-6 0-5 0-4 2-5 1-3 0-1, double the leaf on slot 3: the twin breaks the symmetry that let one leaf stand for
  another).
* "Two-leaf moves cannot be avoided in a universal line of the two-short-legs trees" **fails** on the same 7-dot
  line; it is true for par-universal lines.
* The hypothesis this served, "every rooted tree whose root v has at least two leaf children has a par-universal
  line with v on slot 0, class A", **fails**. In the up-to-symmetry form (every leaf other than v's own is served,
  leaves exchanged by a symmetry fixing v counting as one) it is true for all rooted trees on n ≤ 15 (worker's
  count, 12,486 at 15). In the strict form (every leaf-carrying dot) it fails earlier: 1, 2, 3, 7 rooted trees at
  n = 12, 13, 14, 15, for example v with two leaf children and five legs of length 2 (13 dots, 337 lines, none
  par-universal; `src/bigpar` early note, ledger row 80, not yet pushed by the worker). For both forms the
  smallest known counterexample has 17 dots (16 was not searched in full):
  `(()()((((((())(()(()()()()))))))))`, v with two leaf children and a stem of 5 edges to a dot c; c carries a dot
  with one leaf, and a dot d with one leaf and a child that has four leaves. It has 3,497 graceful lines with v on slot 0, 50 of them buildable,
  none universal or par-universal; the best serves 2 of the 3 leaf-carrying dots
  ([`src/bareleaf/WRITEUP.md`](src/bareleaf/WRITEUP.md) §9, confirmed by the worker's separate code; ledger rows
  77, 78). With three leaf children on v it fails at 18 dots; four to seven repair this tree. With one leaf child
  it **fails** from n = 8.
* Later exact sweeps (`src/bigpar`, interim, ledger row 87; key cases confirmed by a second program sharing no
  code): the up-to-symmetry form **fails** first at 16 dots, on exactly one tree,
  `(()()((((((()((())(()())))))))))` (41 lines, none universal), on one tree at 17 and on 2 of 235,381 at 18. "Every leaf is last on
  some buildable line" (LAST(2)) is true for all rooted trees with two leaf children on v, n ≤ 18, and **fails**
  at 22 dots: v with two leaf children and two bare legs of 4 and 15 edges has exactly one buildable line. At 23
  dots, v with two leaf children and bare legs of 5 and 15 edges has no class A buildable line with v on an end.
  The failures are thin trees with long bare paths.
* **Observation** (the form still standing): if a leaf only has to come off leaving a *graceful* line, not a
  buildable one, every rooted tree whose root v has at least two leaf children has one line with v on slot 0
  serving every leaf not on v, up to symmetry, alone or in a true pair: all such trees on n ≤ 18 (two workers'
  separate counts agree, `src/bigpar` and `src/thin`, ledger rows 94, 96). No counterexample is known; on the 59
  two-leg trees that fail LAST(2) a line was found for 34, the other 25 undecided.
* Still an **Observation** on that tree and on 800 stars and hooks with two or three leaf children on v, n ≤ 20:
  every leaf is last on *some* buildable line (LAST(2)). On the 17-dot tree there are 114 lines that serve every
  leaf when the rest is only asked to be graceful, not buildable; that form has not been run over all trees.

## 29. What a new leaf spoils, the throat, and the path law

Three statements about a graceful line of a tree (dots on slots 0..m−1, one bracket of each length 1..m−1, the
brackets forming a tree). Each argument is written in the file cited and was read by two independent referees.

* **Survival rule. Proved** ([`src/bareleaf/WRITEUP.md`](src/bareleaf/WRITEUP.md) §2; referees
  [`throat_A`](tools/meet/referee/throat_A.md), [`throat_B`](tools/meet/referee/throat_B.md)). Let a leaf y go in
  at a port of w (§26), and let l ≠ w be a leaf that peeled alone before. Then l still peels alone iff exactly one
  of these holds: the gap lies under l's bracket; l lies under y's bracket. A leaf that did not peel alone before
  does not start to.
* **Throat lemma. Proved** (same file §3; the pairs step and the buildable form as repaired by both referees, the
  repairs read by a third, [`path_B`](tools/meet/referee/path_B.md) Job 2). A *throat* is a gap that every bracket
  passes over (such lines are Rosa's α-labelings, 1967). Let L be a buildable line with a throat and w ≠ v a dot
  beside it. Put a leaf y of w into the throat. Then the new line is graceful and buildable (classes T, N, B, A),
  y peels alone, every other leaf except w that peeled alone still does, every pair that peeled together still
  does, and there is again a throat, between w and y.
* "No peel is lost, so a universal line stays universal" **fails**: 7 dots for universal, 8 dots for par-universal
  (brackets 0-7 0-6 1-6 3-7 2-5 3-5 4-5, w on slot 4). It can be lost only when w was itself a leaf; it is kept iff
  every dot other than v carrying a leaf other than w has a leaf other than w that peels last (both referees; the
  two forms of the condition shown equal by the third).
* **Path law. Proved** ([`src/mine/PATHLAW.md`](src/mine/PATHLAW.md); referees
  [`path_A`](tools/meet/referee/path_A.md), [`path_B`](tools/meet/referee/path_B.md)). Take any dot v and hang a
  bare path on it one dot at a time, each new dot on the one before, each by a sorted-gap insert (§24). Either the
  path can grow for ever or it stops after at most 2 dots. It grows for ever exactly when v is an end dot, or some
  gap lies under every bracket and v is one of the two dots of the length-1 bracket. Without "the brackets form a
  tree" it fails at 4 dots (0-3, 0-2, 2-3). Found by mining the scratch store.
* **Observation.** Path law: 0 exceptions on every graceful line on m ≤ 14 (73,547,332 lines at 14, referee A's
  own code) and on random lines to 200 dots (referee B). Throat lemma: 0 violations on 60,358 throat steps,
  m ≤ 13 (both referees).
* Consequences in `PATHLAW.md` with no gap found by either referee: a line lacking only one bare path of 3 or
  more dots can be finished exactly when the path hangs at a special place; a buried dot stays buried in every
  class; depth bounds 4h ≤ 3r + 2 (3h ≤ 2r + 2 in class T) for live lines.
* Any fixed bound on the number of placed dots waiting for a branch **fails** in every class, since it bounds the
  pathwidth of the tree (argument in [`src/mine/WRITEUP.md`](src/mine/WRITEUP.md), no gap found by either referee).
  "Some class A chain never has more than pathwidth + 1 dots waiting" is true for all trees on n ≤ 15; referee B
  argues it **fails** on a 70-dot tree of pathwidth 3 by counting (one reader so far).
* **Two-stars lemma. Proved** ([`src/pieces/WRITEUP.md`](src/pieces/WRITEUP.md) §4; referees
  [`path_A`](tools/meet/referee/path_A.md), [`path_B`](tools/meet/referee/path_B.md) §9). Let T be v with
  neighbours u₁ and u₂, a ≥ 1 leaves on u₁, b ≥ 1 leaves on u₂, and any number of leaves on v. In a graceful line
  of T with v on slot 0, a leaf of u₁ and a leaf of u₂ never both peel alone. With v inside it **fails** at 5 dots
  (0-4 0-3 1-3 1-2, v on slot 3); with three stars it **fails** at 12 dots (0-11 0-10 2-11 1-9 0-7 0-6 0-5 0-4
  3-6 6-8 0-1). **Observation:** 0 exceptions on every graceful line of every such tree on 5 to 19 dots (68,642
  lines at 19, referee A's own code). The pieces worker's; so "every leaf is last, alone" cannot be asked of one
  line, and the twin step (§28) cannot carry a bounded-leaves hypothesis to all trees.
* **Clone lemma. Proved** ([`src/f2/WRITEUP.md`](src/f2/WRITEUP.md) §1 (a)–(c); referees
  [`clone_A`](tools/meet/referee/clone_A.md), [`clone_B`](tools/meet/referee/clone_B.md)). Let D be a set of
  leaves of a graceful line. For a bracket β let c(β) be the number of dots of D it passes over and r(β) the number
  of D's brackets shorter than β; D is *clean* when c(β) = r(β) for every bracket, D's own included (one leaf: rule
  T1 of §24). A clean set comes off together leaving a graceful line; it can be doubled in place, each copy
  immediately beside its original on the side away from the parent (the word "immediately" is referee B's
  repair, needed for 3 or more leaves); and every other clean set stays clean. No condition on v or on the size
  of D. One leaf gives the sibling lemma (§28); a clean pair on one star gives a step b → b + 2 that no single
  leaf gives. Buildable form: for sets of at most 2 leaves, class A only (3 leaves **fail** at 7 dots; pairs in
  class N fail at 7 dots). **Observation:** 0 violations on every graceful line on m ≤ 12, all clean sets
  (1,112,032 lines at 12 by referee A's count, 1,296,234 lines to 12 by referee B's), and on random lines to
  200 dots.
* With it ([`src/f2/WRITEUP.md`](src/f2/WRITEUP.md) §2, §4, no gap found by either referee in the family table):
  v with two leaf children, a stem of 1 to 4 edges and two stars of a and b leaves has a buildable line serving
  each star, for all a, b ≥ 1 (F(2; 1, 4) by its own line); the hooks H(1; a, 1) are open for a = 5, 6, 7 and
  a ≥ 10. All lines of F(j; 1, b), j ≤ 2, are listed for every b (a computer-assisted case list, each referee's
  own solver agreeing); with one leaf child on v no line serves both stars for any even b ≥ 6.
* **Gluing lemma. Proved** ([`src/thin/WRITEUP.md`](src/thin/WRITEUP.md) §2; referees
  [`glue_A`](tools/meet/referee/glue_A.md), [`glue_B`](tools/meet/referee/glue_B.md)). Let L be a graceful line
  with a throat and w a node beside it, and H a graceful line with w on slot 0. Glue H into the throat at w. The
  result G is graceful (**Classical**: Huang, Kotzig and Rosa 1982). Added here: for any sets of leaves S_L of L
  and S_H of H not containing w, G minus both is graceful iff L − S_L and H − S_H both are; so a leaf comes off G
  exactly when it comes off its own part, and no true pair crosses the parts. When w was a leaf of L its own peel
  is lost. "A spider rooted at its centre does not split at a node of a leg" **fails** at 5 nodes, S(1,1,2); it
  splits exactly when all other legs are single edges. **Observation:** 0 violations on every pair of lines with
  at most 13 nodes in total (3,823,458 pairs, referee A's own code) and on random gluings to 200 nodes.
* **Observation** (candidate PD, [`src/thin/WRITEUP.md`](src/thin/WRITEUP.md) §4; it implies the conjecture; no
  step is proved): for every tree and every node v of largest degree there is a graceful line with v on slot 0
  from which every leaf, up to symmetries fixing v, comes off, alone or in a true pair, leaving a graceful line.
  All trees on n ≤ 20, every node of largest degree (197,291 pairs at 18, where the worker's count and referee
  A's own code agree and referee B's own code reaches 17; 508,427 pairs at 19 and 1,319,530 at 20 by the finder
  of [`src/pdfind`](src/pdfind/WRITEUP.md), one code, every line passed a separate checker). With a node of
  degree one less than the largest it **fails** at 6 nodes (Van Bussel 2004, Fig. 1). Beyond 20: no
  counterexample; every case earlier left undecided now has a line (the two 24-node combs, S(3,4,5,6,10), all
  814 of referee B's); 15 kinds of attack trees: found 319 of 319 at 30 nodes, 319 of 327 at 40, 286 of 330 at
  50, 84 of 171 at 70, 34 of 171 at 100, the rest undecided (the finder cannot answer NO). With sorted pairs
  only (no block 02 of the pair rule T4) PD **fails** at 10 nodes, tree `((())(()())(()(())))` (checked RUP
  proof; one code), so an induction has to carry block 02. The plain step back (remove
  a leaf not on v and keep a good line) has 1, 1, 3, 4, 4, 3 exceptions at 9 to 14 nodes.
* **Observation:** every tree has a leaf l and a graceful line with l on slot 0 from which every other leaf, up to
  symmetries fixing l, comes off leaving a graceful line: all trees on n ≤ 16 (19,320 at 16, both referees' own
  code). No rule tried picks the leaf.
* Attribution: the survival rule and throat lemma are the bare-dot worker's, the path law the store miner's, the
  repairs the referees', the two-stars lemma the pieces worker's. Literature pass of 21 Dec 2026 (ledger row 86,
  partial: Gallian DS6, MathWorld, arXiv hits): the gracefulness part of the throat lemma is **Classical**
  (Huang, Kotzig and Rosa, Utilitas Math. 21C (1982) 31–48, Lemma 2.1, p. 32, read 23 Dec 2026; earlier as quoted in
  [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) Lemma 1: an α-labeled graph and a gracefully labeled graph
  glued at the right labels are graceful); that peels are kept was not found. The survival rule, path law and
  two-stars lemma were not found. Not a claim of novelty.
  Literature pass of 22 Dec 2026 (ledger row 101, partial, primary sources read only through quotations): PD,
  the clone lemma and the leaf part of the gluing lemma were not found. Relatives: Van Bussel, Discrete Math. 277
  (2004) 193–218, on which vertices can carry label 0 (0-centred, 0-rotatable trees), as quoted in
  [arXiv:1403.1564](https://arxiv.org/abs/1403.1564); growing a graceful tree by leaves at the vertex labelled 0
  ([arXiv:2312.16235](https://arxiv.org/abs/2312.16235) §1), the one-leaf end case of the clone lemma; the
  Hrnčiar–Haviar transfer; MathWorld's "Leaf extensions". Not a claim of novelty.

## 30. Edges as nodes: the loops of a graceful line, and why they cannot stay short

Put a node v on slot 0 of a graceful line with nodes on slots 0..N. Every other node c owns one bracket, the one
towards v; write π(c) for its length. Since the lengths are 1..N once each, π is a permutation of 1..N. (π is the
"permutation basis" of Gnang and Wass, [arXiv:1808.05551](https://arxiv.org/abs/1808.05551), and Gnang,
[arXiv:2202.03178](https://arxiv.org/abs/2202.03178); the idea of mapping edges to nodes is also the author's
fifth piece in [`INTUITION.md`](INTUITION.md).) Picture: [`src/pdstep/pic/loop.gif`](src/pdstep/pic/loop.gif).

* **Loop move. Proved** ([`src/pdstep/WRITEUP.md`](src/pdstep/WRITEUP.md) §1; referees
  [`cycle_A`](tools/meet/referee/cycle_A.md), [`cycle_B`](tools/meet/referee/cycle_B.md)). Let Z be a set of nodes
  other than v. Re-hanging every node of Z straight onto v leaves a graceful line exactly when π maps Z onto
  itself, that is, when Z is a union of cycles of π ("exactly when" is referee B's addition). Folding the cycles
  one after another ends at the star. Needed: a graceful line of a tree and v on an end slot; v need not have the
  largest degree.
* **Observation.** 0 violations on every graceful line on 3 to 12 nodes and on random lines to 3000 nodes (the two
  referees' own code).
* "Every tree and every node v of largest degree has a graceful line with v on slot 0 and all cycles of π of
  length at most 5" (C5) is true for all trees on n ≤ 18 and **fails**: on the path with 148 nodes every line has
  a cycle of length 6 or more, for every position of v (referee A, linear program, the NO answers re-checked in
  whole numbers by separate code); independently, no line at 149 nodes (referee B, integer certificate checked by
  a separate program). Neither is shown to be the smallest. Smaller bounds: 2 fails at 7 nodes, 3 at 9, 4 at 22
  (path, v next to its end; exhaustive). Bound 4 with v of degree 3 fails for every three-legged spider on 101
  nodes with v the centre (referee B).
* **No fixed bound holds. Proved** (the author's prediction of 22 Dec 2026; arguments by referees
  [`cycle_B`](tools/meet/referee/cycle_B.md) §2 and [`cycle_A`](tools/meet/referee/cycle_A.md) §2, §4, with the
  repairs written out in [`growth_C`](tools/meet/referee/growth_C.md) and
  [`growth_D`](tools/meet/referee/growth_D.md), the two independent referees of those arguments). Let T be a
  tree with n ≥ 3 nodes and L leaves, on a graceful line with any node v on an end slot. If every cycle of π has
  length at most k, then n ≤ 6 Q_k² (L − 1) + 2, where Q_k = 2, 4, 10, 22, 52, 106 for k = 1..6 and
  Q_k ≤ 2^(k+1) − 2. Hence the longest cycle is more than ½ log₂(n / L) − 2.3.
  Tool: for any labeling f of any graph and any c, Σ over edges (f_u + f_w − c)² = ½ Σ_u deg(u)(2f_u − c)² −
  Σ over edges (f_u − f_w)² (the parallelogram law summed over the edges; gracefulness fixes the last sum). On a
  path this makes π close to the folding map c ↦ |2c − N| on average (not bracket by bracket).
* Paths, any v: no line with all cycles of length at most 2, 3, 4, 5 exists from 10, 20, 51, 148 nodes on, at
  every size (linear-programming certificates in whole numbers, checked by both growth referees with their own
  code; these are not shown to be the smallest failures, and exhaustive search gives 7, 9, 22 for bounds 2, 3,
  4 with v next to the end). Leaf rule for bound 5: at least 0.00412(n − 1) − 2.73 leaves, so every tree with at
  most 3 leaves fails from 1,388 nodes on (growth_D; growth_C argues 645). Upper side: with v at the end of a
  path on 2^s + 1 nodes the zigzag has longest cycle at most s + 1.
* Open: trees in which a fixed share of the nodes are leaves. Combs and sampled cubic trees to 20 nodes need
  cycles of length only 2 or 3, and neither argument reaches them. Also open: a logarithmic upper bound for
  every tree.
* Attribution: the loop move and C5 are the PD-step worker's; the failure, the identity and the bounds are the
  referees'. Literature pass of 22 Dec 2026 (ledger row 103, moderate): the loop move was not found; Gnang's
  Composition Lemma is the closest relative. The identity in (B) is elementary: with x_u = f(u) − N/2,
  (x_u + x_w)² = 2x_u² + 2x_w² − (x_u − x_w)²; sum over brackets, use Σ (x_u − x_w)² = Σ k² (graceful) and
  Σ x_u² = N(N+1)(N+2)/12 (each label once). It holds for any graceful graph and was not found written down
  (ledger rows 106, 108; not in Vietri, Util. Math. 89 (2012) 275–287, whose conditions are mod 2; his
  Australas. J. Combin. 73 (2019) 261–273 not opened). No bound on the cycles of π and no leaf bound of this kind was found. Not
  a claim of novelty.

## 31. Closed builds (Van Bussel's question) and the two-ended rule

Van Bussel ([Discrete Math. 277 (2004) 193–218](https://doi.org/10.1016/S0012-365X(03)00152-3), Def. 10,
Lemma 11) builds a labeling node by node, keeping the unused labels one block and the unused bracket lengths one
block (a *closed* partial labeling), and asks (p. 217) whether every tree has a graceful labeling reachable
through closed partial labelings. Work: [`src/closed/WRITEUP.md`](src/closed/WRITEUP.md); referees
[`closed_A`](tools/meet/referee/closed_A.md), [`closed_B`](tools/meet/referee/closed_B.md).

* With one node per step, starting from a single node on label 0: true for all trees on n ≤ 15; **fails** at 16
  nodes (3 of 19,320 trees; 3 at 17, 17 at 18). Adding several children of one node at once still leaves 14 of
  those 23 trees. With 0 on a node of largest degree it **fails** at 11 nodes, on the spider S(2,4,4). (The
  worker's exhaustive search; not repeated by the referees.) A one-run growth placement (§11) is a closed build
  that never takes the shortest bracket.
* **Two-stack lemma. Proved** (WRITEUP §2 with the repair in closed_A; two referees). Steps that hang a new node
  on a node carrying Van Bussel's parameter x or y never involve the size of the tree, every stage is a graceful
  line, and the last node of a closed build comes off alone exactly when every step was of this kind. The
  method is the transfer method of Hrnčiar and Haviar (Discrete Math. 233 (2001)) taken one leaf at a time
  (referee A, from memory); the "comes off" statement was not found.
* **A class built with no search. Proved** (WRITEUP §5 with the repairs in closed_A; two referees; exact class
  in closed_B). Simplest case: all leaves at one depth and every non-leaf node with an odd number of children;
  this case is **Classical** (Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564) Lemma 3.34, odd
  radial rooted trees, by the same transfer order; Balbuena, García-Vázquez, Marcote, Valenzuela, Appl. Math.
  Lett. 20 (2007) 370–375, not opened). The general class allows extra leaves at depths 1 to h − 1. Closest
  relative: Superdock, [arXiv:1402.6570](https://arxiv.org/abs/1402.6570) Thm 4(d), (e), which allows leaves
  only on the last two levels and forbids leaf siblings there; an 18-node member not covered by it is given in
  closed_A and is an instance of Superdock's open Conjecture 6.1. The general class was not found (ledger row
  115, moderate search; not a claim of novelty). Tested by the referees' own code to 60,899 nodes, 0 failures.
* Candidate TE (two-ended rule): v on 0, one node per step, each new bracket the longest or the shortest left,
  unused labels in at most two blocks, from every node of degree ≥ 3. True for all trees on n ≤ 18 (largest
  degree: n ≤ 20). **Fails** at 36 nodes: the spider S(1,3,31) from its centre (referee B, two exhaustive
  programs; not shown smallest over all trees). "Some node can start a two-ended build" is not refuted.
* "If every non-leaf node has a leaf, the two-stack machine works from every non-leaf node" is true for all
  such trees on n ≤ 17 and **fails** at 18 nodes: the comb with 9 spine nodes, one leaf each, started from the
  middle node (4 failing pairs of 21,514; `src/leafy`, interim, ledger row 116).

## 32. The zigzag trap: no tower of leaves and pairs

Work: [`src/pdtower/WRITEUP.md`](src/pdtower/WRITEUP.md) §4; referees
[`trap_A`](tools/meet/referee/trap_A.md), [`trap_B`](tools/meet/referee/trap_B.md), who found no false step and
wrote out the repairs. Step (d) is computer-assisted: the worker's program with the size r as an unknown, referee
A's own solver, and referee B's formulas in whole numbers closed by two SMT solvers, all agree, and agree with
plain exhaustive search (r = 11 to 420).

* **Proved** (computer-assisted). Let C be any set of graceful lines with v on slot 0 such that every line of C,
  except those on finitely many trees, has a leaf or a true pair whose removal, slots closed up and nothing else
  moved, leaves a line of C. Then infinitely many pairs (T, v) with v of largest degree have no line in C: all
  paths with legs a, 8 and a large enough, and all spiders with v the centre and legs a, 7, 1 with a ≥ 94 (the
  centre is then the only node of largest degree).
* So no induction whose step is "take the line of the smaller tree that the hypothesis gives, put in one leaf or
  a true pair, v stays on slot 0" reaches all trees from finitely many, however strong the hypothesis.
* Why: (a) a line with a gap under every bracket and a leaf on the length-1 bracket cannot be reached again once
  left; (b) for paths and for spiders with v the centre those lines are exactly the zigzags; (c) outside them
  one leg cannot run ahead (path law, §29); (d) on a path a tower that leaves the zigzag at r ≥ 11 nodes adds at
  most 6 more nodes, in at most 4 steps (referee B), for every r.
* Smallest known failures of such towers: 22 nodes, v with bare legs 14, 6, 1 (the weak tower S, true for every
  v of degree ≥ 3 in all rooted trees on n ≤ 17); 23 nodes for degree 4, legs 15, 5, 1, 1. Allowing any three
  nodes per step only delays it (paths fail at 42 nodes, legs 24, 17; the worker's search, not refereed).
* Not ruled out: PD, E and the conjecture (they ask for one step from a line one may choose); steps that choose
  a new line for the smaller tree; steps that move v; loop folds (§30) and gluing (§29); steps of unbounded
  size; infinitely many base trees.
* **Observation** (candidate E, `src/pdtower` §5): for v of largest degree and every leaf y not on v, some
  graceful line with v on slot 0 has y coming off alone. Two exceptions, `(((()()))(())(()))` at 9 nodes and
  `(((()()))((()()))(()))` at 11; none among all trees on 12 ≤ n ≤ 18 (622,641 cases at 18); 1,348 of 1,348
  cases from 15 attack families at 30 to 100 nodes (one further case, on 36 nodes, is undecided; ledger row 125). It is the leaf-extension statement of
  [MathWorld](https://mathworld.wolfram.com/GracefulTreeConjecture.html) with v pinned on 0; it implies the
  conjecture.
* **Observation** (candidate PD4, `src/pdmine`): every node v of degree ≥ 4 has a PD line (§29), whatever the
  rest of the tree: all rooted trees on n ≤ 17 (72,791 pairs at 17); two workers' enumerations agree to 15.
  Every known failure of PD has v of degree 1, 2 or 3.

## 33. Two brackets at a time: the jump graph is connected in steps of two

Work: [`src/loopstep/WRITEUP.md`](src/loopstep/WRITEUP.md) §1, §2; referees
[`twobr_A`](tools/meet/referee/twobr_A.md), [`twobr_B`](tools/meet/referee/twobr_B.md). This continues §3
(Observation D, the notebook's form of Kotzig's conjecture that one bracket at a time suffices).

* **Two-bracket step. Proved.** Take any graceful line of a tree with v on slot 0, not the star. Let μ be the
  smallest slot not joined to v, a the node whose bracket towards v has length μ, and x the node whose bracket
  towards v has length a. Move the bracket of length a to 0–a. If a is not in the branch at x, also move the
  bracket of length μ to (m − μ, m), where m is the smallest slot of that branch. The result is again a graceful
  line of a tree, and v has gained a child. So every graceful line is at most N − deg(v) such steps from the
  star, and any two graceful lines of trees on the same slots are at most 2(N − 1) steps apart, through graceful
  lines of trees throughout.
* **Observation:** 0 wrong on every graceful line of every tree on n ≤ 13 (8,733,628 lines at 13; each
  referee's own code) and on random lines to 1,000 nodes run to the star.
* The two brackets cannot always be moved one after the other with a tree in between: smallest line, 4 nodes,
  brackets 0-3, 1-3, 2-3; at 13 nodes 3,896,390 of 6,844,718 two-bracket steps are of that kind. So this does
  not give Kotzig's one-bracket conjecture, and it gives no line for any new tree: it starts from a line in
  hand, and the trees on the way are not subtrees of the target.
* **Folds only. Proved** (with the repairs in the two reports). With loop folds and unfolds (§30) as the only
  steps, the step size needed is exactly the longest cycle of π off v. For a path with v at its end the zigzag
  is the only line and its longest cycle k satisfies k ≥ 1 + log₂(N − 1), with equality at N = 2^s + 1; along
  powers of 5 it exceeds 0.79 N from N = 63 on. So no fixed fold size reaches every path.
* Leaves, true pairs and folds of at most K nodes: for all rooted trees on n ≤ 12 with v of degree ≥ 3, K = 0
  is enough; paths, exact to 23 nodes: K = 1 fails from 20 nodes at the latest, K = 2 has a line for every
  position of v. Samples suggest every fixed K fails on long paths; not proved (the worker's runs, not
  refereed).
* Attribution and literature: the step is the loopstep worker's. Kotzig (Congr. Numer. 44 (1984) 197–219, read
  23 Dec 2026, ledger row 197) studied the graph whose vertices are the gracefully labelled trees with m edges, joined when one edge
  changes its endpoints, proved that an edge of value 1 can always be exchanged, and left connectedness as a
  conjecture (as described in Van Bussel's MSc thesis, Toronto 2000, §1.2.3, read by the helm). Closest
  relative read: Gnang and Wass, [arXiv:1808.05551](https://arxiv.org/abs/1808.05551) §4, which lists graceful
  graphs at edit distance one with no connectedness claim. The two-bracket statement was not found (referee B,
  moderate search), and the reading of Kotzig's paper (partly from OCR) reports none. Not a claim of novelty.
* A stronger relative in what moves: Younso, [hexagonmath.org/2612.01471v1](https://hexagonmath.org/2612.01471v1)
  (12 Dec 2026, not peer reviewed; read in full by the helm's reader, `tools/meet/referee/younso_read.md`): on fixed
  slots all graceful trees are joined by moves that change at most one bracket longer than 1 and possibly the
  bracket of length 1. It does not keep v on slot 0 and gives no route to the star in N − deg(v) steps.

## 34. The ring rule: a step that leaves the zigzag trap

Work: [`src/escape/WRITEUP.md`](src/escape/WRITEUP.md) §3–§5, built on the search of
[`src/renumber/WRITEUP.md`](src/renumber/WRITEUP.md); referees [`ring_A`](tools/meet/referee/ring_A.md),
[`ring_B`](tools/meet/referee/ring_B.md). §32 shows that a step which inserts a leaf or a true pair and moves
nothing else cannot reach long paths and thin spiders. Here the step may also re-number: a *3-step* changes a
graceful line of the same tree, v kept on slot 0, by moving at most 3 brackets.

* **Core and depth.** A *core* is the last m nodes of a bare leg sitting on m neighbouring slots, joined to the
  rest by a bracket of length m, every other bracket passing over them. Its *depth* t is the number of slots
  between the edge of the core and its first node. Depth 0 is the zigzag.
* **Ring rule. Proved (computer-assisted: a finite table of 8 turns and 16 start towers, checked by the
  worker's checker and by each referee's own).** Let a host have a graceful line with v on slot 0 and a throat
  (a gap under every bracket), and let w be a node at depth t, 1 ≤ t ≤ 8, carrying a bare leg of at least
  5, 9, 9, 11, 13, 15, 17, 19 nodes (t = 1, …, 8) in core form. Then the leg can be grown for ever by single
  leaf inserts and 3-steps, all inside the core: after 2t + 1 leaves the longest brackets of the core form a
  ring t, M − t + 1, t − 1, M − t + 2, …, 0 (M the top slot of the core) with a core of the same shape and
  depth inside, and the turn repeats. Nothing outside the core is touched. The host is arbitrary: only the
  lengths of its brackets and the throat are used (referee B).
* From the single edge: legs a, b and legs a, b, 1 for every b = 2 to 17 and every a ≥ a₀(b), a₀ = 9, 12, 9,
  11, 13, 15, 17, 19 for the pairs b = (2, 3), …, (16, 17). This includes legs a, 8 and a, 7, 1, the two
  families of §32.
* **Depth law. Proved.** Laying the longest brackets first leaves a core of depth t at depth t exactly while
  the inner core has more than t nodes; while two legs grow, their depths together rise by one per two nodes.
  So every turn at depth t needs at least 2t + 1 leaves, and the table's turns are the shortest possible. With
  v kept on slot 0, a frozen leg grows for ever only at depth 0.
* **Observation:** 0 wrong on whole lines for every b = 2 to 17 to 400 nodes, four values of b to 1,200 nodes,
  and about 900 random hosts with legs to 200 nodes (the two referees' own checkers).
* **Observation (2-steps):** from every core of at most 20 nodes, at every depth 1 to 19, growth by leaves and
  2-steps stops after at most 5 leaves; paths with b = 2 to 8 started from every line on 18 nodes also stop.
  Not proved for larger cores.
* What it gives: a step that provably works where frozen steps provably fail, with a hypothesis of finite size
  read off the line (the depth and one of finitely many core shapes). What it does not give: any new graceful
  tree (paths and three-legged spiders are Classical; a host with a throat plus a leg is graceful by the gluing
  lemma of §29). Not covered: depth 9 or more (no turn found for t = 9 to 12, undecided); one rule for all b;
  hosts without a throat; bushy branches (no line with a core of 2 or more nodes for 292 of 1,970 rooted trees
  on 13 nodes).
* Attribution: the ring rule and the depth law are the escape worker's. No literature search has been made.
  Not a claim of novelty.

## 35. Rings with bushes: long spines as a finite check

Work: [`src/blocks/WRITEUP.md`](src/blocks/WRITEUP.md); referees [`bush_A`](tools/meet/referee/bush_A.md),
[`bush_B`](tools/meet/referee/bush_B.md). This widens §34 from a bare leg to a spine carrying small pieces.

* **Ring lemma. Proved.** Any branch (a piece of tree; "bush" below) with a throat line can serve as a ring; a ring hands exactly one
  number to the next, the depth of its last node. (Classical in method: Younso,
  [hexagonmath.org/2611.01156v1](https://hexagonmath.org/2611.01156v1), 27 Nov 2026, not peer reviewed, opened
  in full by referee B, has the ring lemma and a closed finite table for lobsters of largest degree 3.)
* **Spine theorem. Proved (computer-assisted).** Every tree that has a path such that at most 3 further
  nodes in total hang at each path node, any shapes in any order, is graceful. The path need not be a longest path (at
  11 nodes there is a member where no longest path works). A fixed finite table is committed
  ([`src/blocks/table/`](src/blocks/table/README.md): 307,999 rings and 2,236 last pieces of at most 22 nodes,
  654,760 cases, 0 unserved) and replays from the definitions with `src/blocks/replay.sh` (76 s on 4 cores).
  Other runs of `src/blocks/spine.cpp` give other tables; each referee regenerated one and checked that it
  closes with an own checker. v on slot 0 is not claimed.
* **Observation:** every order of bushes to 21 nodes built and tested (9,183,405 at 21), every member to 18
  nodes, random members to 300 nodes (referee A) and whole trees to 2,951 nodes (referee B): 0 wrong.
* What was known: caterpillars (Rosa 1967), trees with at most 4 leaves (Huang–Kotzig–Rosa 1982; so
  four-legged spiders of all lengths), the members of largest degree 3 by Younso's preprint (4 of the 8
  bushes), and all trees on at most 35 nodes by computer (Fang). For all 8 bushes together no result was found
  (referee B, moderate search: Ng 1986, Wang–Jin–Lu–Zhang 1994 and Morgan 2002 seen only as citations; some
  hosts blocked). Smallest member in no structural class found: 12 nodes; smallest not covered by anything
  found: 36 nodes. Not a claim of novelty.
* **Exact depth law. Classical** (the "tip identity", Lemma 2 of Younso,
  [hexagonmath.org/2612.01789v4](https://hexagonmath.org/2612.01789v4), 13 Dec 2026, pp. 4–5, not peer reviewed;
  found here independently, proof also in `bush_B`). For every throat line, Σ over nodes of (2 − degree) ×
  (distance to the throat) = (n + 2 + D²)/2, D the difference of the two sides. So two bare legs cannot grow
  together at bounded depth in any order; with a finite list of bushes, an end that waits sinks.
* **Two combs. Classical in all but wording** (referee B): a graceful line of the bare path with the end on
  the last slot N (Rosa), node on slot i sent to 2i and its leaf to 2(N − i) − 1 (smallest case of
  Stanton–Zarnke), then glued into the throat (Huang–Kotzig–Rosa).
* One bare spine with one bush of 4 to 9 nodes repeated: 474 of 482 bushes (8 open, the search gave up;
  smallest a hub with three 2-legs). The worker's table; not checked by referee B.
* Not reached: the hard shape (v between four big branches); the ring size needed with v of largest degree
  grows from 3 to 7 between 7 and 13 nodes, so one fixed table for all trees looks false (Observation); three
  or more open arms; unlimited leaves on a spine node.

## 36. Arms one at a time: the any-slot theorem

Work: [`src/hub/WRITEUP.md`](src/hub/WRITEUP.md) (with one fixed table); referees
[`slot_A`](tools/meet/referee/slot_A.md), [`slot_B`](tools/meet/referee/slot_B.md). This is the first
treatment here of a hub between several big branches. Method: finish the arms one at a time; after each arm the
hub lies deeper under the throat, so the next arm must be able to start at that depth.

* **Any slot. Proved (computer-assisted: a step table and a base check, re-done by each referee's own
  programs).** Take a caterpillar whose spine nodes are alternately bare and carrying 0, 1 or 2 leaves, in any
  pattern, with 11 or more nodes. It has a throat line with its first spine node on every slot of that node's
  side, except perhaps the exact middle slot, and except six listed words. The middle slot is impossible for
  some words at 11, 13 and 17 nodes.
* **Consequences. Proved (same status).** (1) A hub with at most 2 leaves and four such arms of any four
  lengths, each with at least 10 spine nodes and 6 leaves, is graceful; smallest 65 nodes. (2) Five such arms,
  if each has at least 7 more leaves than nodes at even distance; smallest 141 nodes. A general rule for k arms
  gives 36 nodes for k = 3, 47 for k = 4, 71 for k = 5. (3) Hanging such an arm on any node (leaves included)
  of ANY graceful tree on N nodes gives a graceful tree when the arm's side count o satisfies o ≥ N + 1, or o
  even and o ≥ (N + 1)/2 (referee B's stronger form, argued in full in `slot_B`); repeated, this gives trees
  with any number of branch nodes.
* **Observation** (referees' own checkers, 0 wrong): every word to 36 nodes at every slot (4,493,432 words);
  all 11,293,128 four-arm trees with 10 spine nodes per arm; all 127,512 five-arm trees with 14 to 17; random
  trees to 8,101 nodes.
* Six equal arms 0202…0 work from 79 nodes on (referee A, one reader; 84 of 84 built); seven stop the method.
* Several arms open at once: closed rounds with finitely many depths exist for k = 2 to 6 one-leaf combs
  (replayed by referee B); entering the round from the hub and closing arms at different times are missing.
* "Two free ends" (start slot and end depth of a leafy arm chosen independently) **fails** as first worded
  (corner pairs are missing at every size); with the corners added, Observation, exact to 17 nodes.
* Literature (referee B, then literature pass 9, [`lit9`](tools/meet/referee/lit9.md)): Classical for bare
  limbs: a prescribed label on a bare path is Kotzig's *depth set* (1973), Cattell 2007 and Flandrin–Fournier–
  Germa (through Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564); all three read since, §39); hanging bare paths on any node
  of a graceful graph, Shan and Zhong, [arXiv:2605.14295](https://arxiv.org/abs/2605.14295), Theorem 2
  (opened). Known for leafy limbs: all limbs alike but one, and two bare limbs with one caterpillar (Rosa 1967);
  limbs of equal diameter with inner degrees of one parity (Sethuraman and Jesintha); four caterpillars of
  equal size and about equal diameter at a common root (Barrientos and Minion 2020, seen through the survey and
  a snippet, not opened), so consequence (1) is **partly known**. A classical route exists for three and four
  limbs: put v on 0 in two two-limb caterpillars and glue (Huang–Kotzig–Rosa 1982); it builds the examples
  below but no all-sizes proof that v can carry 0 was found (that is Van Bussel's conjecture for caterpillars),
  and it stops at four limbs. Not found: any slot other than label 0 near an end for caterpillars with leaves,
  and three or more unlike leafy limbs of any lengths. Smallest tree not found: 36 nodes (three limbs,
  words `01010101`, `0101020`, `01020100`); 65 nodes for four limbs of equal size and unequal diameter. The two
  papers named earlier as risks do not cover this (one is on unicyclic graphs; the other attaches copies of one
  caterpillar); Lapierre and McGuinness 2015, since read in full, does not
  cover it either ([note](notes/new_trees_from_placement_26dec.md), §7). Not a claim of novelty.
* Not reached: unlimited leaves on one node; up to 3 leaves per spine node; at most one leaf on any spine node
  in any pattern (Observation for words of 14 to 31 nodes; missing the drift lemma of the write-up's §6).

## 37. One bracket at a time: the last third is a sort

**Theorem (Proved; referees [`stair_A`](tools/meet/referee/stair_A.md), [`stair_B`](tools/meet/referee/stair_B.md)).**
Take a graceful line on slots 0..N in which the brackets N, …, λ + 1 form a staircase, leaving λ free slots in a
row with L outer slots to their left and R to their right. A *jump* lifts one bracket and puts it down at the same
length, a tree before and after ([picture](figures/gloss_staircase.png)).

* (a) If R ≥ λ (or L ≥ λ), any two fillings of the free slots are joined by jumps of brackets of length at most λ.
* (b) If the larger side has at least λ − 1 slots, every filling reaches one from which λ continues the staircase.
  This always holds when λ ≤ (N + 4)/3. Hence from such a line, jumps alone reach the star.

Argument in [`src/stairstep/WRITEUP.md`](src/stairstep/WRITEUP.md) §2: every inner bracket can be pushed to the
right until each free slot owns one bracket; such fillings are words; two jumps trade neighbouring letters; sort.
Repair from referee A: for λ = N there are no margins and nothing to do.

* This concerns Kotzig's conjecture (§3, §33), not the Graceful Tree Conjecture. Kotzig's conjecture stays a
  **Conjecture**: open for (N + 4)/3 < λ ≤ N − 2 with both sides at most λ − 2. Alone the theorem settles all
  lines only to 6 nodes.
* The bound is exact for the argument, not known to be for the statement: the procedure first breaks at N = 7,
  λ = 4, two slots each side, where all fillings are still joined (referee A).
* Referees' own checks, every jump tested from the definition, 0 wrong: every eligible line for N ≤ 15
  (8,029,440 lines at 16 nodes; referee A); every eligible line to 13 nodes and 1,356 random lines to 200 nodes
  (referee B).
* Open range, Observation (referee B): every box tried is joined, to λ = 11 with (L, R) = (1, 2), 36.8 million
  trees. Trading words alone Fails at R = λ/2 (smallest: λ = 8, R = 4, owners 4 8 3 7 6 2 5 1).
* Two reductions, argued and checked by referee A: either of the write-up's Claim E′ or Claim X gives Kotzig's
  conjecture. Neither claim is proved.
* Unrefereed additions by the referees: seven trades with lengths 1 and 2 swap neighbouring longer lengths
  (O(N³) jumps to the star); Claim X needed only for boxes (λ; 1, 2) and (λ; 0, 2); the *stuck swap* as exactly
  what separates Kotzig's statement from the two-bracket theorem of §33.
* Literature: one web search by the worker found no statement of the theorem; Kotzig 1984 read (23 Dec 2026): nothing of the kind in it. Not a claim
  of novelty.

## 38. The current candidates: W3, R and the legs-first order

Words and pictures: [`GLOSSARY.md`](GLOSSARY.md) ([root](GLOSSARY.md#root), [ready](GLOSSARY.md#ready),
[comes off alone](GLOSSARY.md#comes-off-alone), [W3](GLOSSARY.md#w3), [R](GLOSSARY.md#r)). Here v is the root,
on slot 0; T = T′ + y with y a new leaf on p.

* **W3. Observation** (every tree and every v of degree ≥ 3, to 21 nodes, `src/exhaust`: `out/ready W 21`; no
  counterexample in sampled trees to 49 nodes). *Let v have degree ≥ 3 and T not be a star at v. Then some graceful line with v on 0 has a leaf,
  not on v, that comes off alone.* W3 implies the Graceful Tree Conjecture. It **Fails** at degree 2 (7 nodes).
  ![W3](figures/w3_example.png)
* **R. Observation.** *Let v have degree ≥ 3 and p be any node other than v that is not a leaf of T′. Then some
  graceful line of T′ with v on 0 is ready at p.* With the exception below (R*): every row with T′ to 20 nodes (35,551,533 rows
  at 20; `src/exhaust`: `out/ready R 21`); independently all T′ on 5 to 16 nodes and all 1,454,456 rows at 17 nodes
  (referee B); 21,148 larger cases to 110 nodes (worker); 22,802 awkward trees on 17 to 60 nodes (referee A).
  When p is a leaf of T′ it **Fails**: 10 cases with T′ ≤ 15 nodes, all with deg v = 3 and another node, not v,
  carrying two or more leaves. **R*** is R with that exception written in.
  ![R](figures/r_example.png)
* **Root on 0. Observation** (all trees to 26 nodes; [`src/exhaust/WRITEUP.md`](src/exhaust/WRITEUP.md),
  `out/zero 26 3 99`; not refereed, except the counts to 24 nodes, recounted independently in
  [`oeis_recount`](tools/meet/referee/oeis_recount.md)). *Every node with 3 or more neighbours can carry 0 in a
  graceful labelling* (1,729,924,110 pairs of tree and node at 26 nodes alone). For nodes with 1 or 2 neighbours,
  searched in full to 25 nodes (`out/zero 25 2 2`; one neighbour follows by the leaf peel): the only nodes that
  cannot carry 0 are those of Van Bussel's class D′ ([Discrete Math. 277 (2004)
  193–218](https://doi.org/10.1016/S0012-365X(03)00152-3), Conjecture 6, which he checked to 14 nodes). Number of
  trees with such a node, 15 to 25 nodes: 16, 19, 19, 26, 26, 34, 34, 39, 43, 53, 53 (extends OEIS
  [A373721](https://oeis.org/A373721), which stops at 14). The scarcest case (v with a leaves, one bare node, then
  a node with b > a leaves) has exactly one graceful labelling with v on 0 (argued for all sizes; one writer, one
  independent referee, [`three_C`](tools/meet/referee/three_C.md): no gap).
* **Proved** (referees [`r_A`](tools/meet/referee/r_A.md), [`r_B`](tools/meet/referee/r_B.md); arguments in
  [`src/count/WRITEUP.md`](src/count/WRITEUP.md) §4 and [`src/w3/WRITEUP.md`](src/w3/WRITEUP.md) §3, §5–§8, with
  the referees' repairs):
  * Lemma 1: a new leaf on v or on p never lowers the number of lines ready at p (for v, the gap left of slot 0
    is excluded).
  * R* implies W3, and W3 implies the conjecture. Neither step is an induction; R* has no induction yet.
  * The shape of a smallest counterexample to R*, with the case both referees added: the parent of p is not v
    and carries one leaf.
  * Big-leaf-count lemma (§7): holds for every large enough number of leaves on a neighbour of v. Block lemma
    (§8). The explicit one-ready-line family of §5.
  * **Computer-assisted:** R for T′ with one more leafy node w of any size, when at most 12 nodes remain after
    the leaves of v, p and w are cut to the least R allows (the 12 includes up to 5 leaves that stay); 3,821
    cases, 3,638 by the sibling lemma (§28), 183 by formulas checked by both referees.
* **Fails** as stated in the write-up: "the fifth rule is R* in other words" (referee B: R* implies the rule,
  not the converse; nothing rests on it).
* **Legs first, leaves last. Proved** (referees [`join_A`](tools/meet/referee/join_A.md),
  [`join_B`](tools/meet/referee/join_B.md); [`src/join/WRITEUP.md`](src/join/WRITEUP.md) with their repairs;
  ![order](figures/join_order.png)):
  * Order lemma. Taking leaves off in the order "a leaf, not on v, whose node has another branch if there is one,
    else any tip not on v" keeps deg v and makes every tip step happen in a tree where no node but v has two
    leaves, the part of R* without exceptions (used for deg v ≥ 3).
  * If R holds, every tree with two or more branch nodes, one of them carrying a leaf, is graceful.
  * Hanging rule with v kept on 0 (the write-up's Theorem 4): into an α-labelling with v on 0, a branch q–x–y
    with l leaves on y can be hung at any node q of depth at most l, repeatedly. Referees: 108,881 lines (every
    build to 14 nodes), 9,000 grown trees to 430 nodes, 0 wrong. Partly in print and stronger for one family:
    Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), Theorem 4.1; in general not found (moderate
    search; unopened: Sethuraman–Ragukumar 2017; Koh–Tan–Rogers 1979 is read, §39, but was not compared for this
    rule). Not a claim of novelty.
  * A bare leg of m nodes can go in last at any q of depth at most m − 1. It uses: for every m and every slot the
    path of m nodes has a graceful labelling with an end on that slot (Classical, Flandrin–Fournier–Germa 1983,
    Theorems 1 and 2, read 23 Dec 2026; referee A also gives a full argument and checked every m ≤ 160).
  * A and B below together give a graceful labelling with v on 0 for every branch node v of every tree.
  That every step of the order has a ready line stays an **Observation**: every tree with deg v ≥ 3 to 16 nodes;
  14,663 steps toward random trees of up to 103 nodes. "Tips last" **Fails** at 9 nodes. **Fails** as worded in
  the write-up: "doubling a leg of 2 in place fails for every k ≥ 2" (6-node counterexample found by both
  referees), so that route to many short legs is not closed.
* **Many short legs on one node. Proved** (referees [`tips_A`](tools/meet/referee/tips_A.md),
  [`tips_B`](tools/meet/referee/tips_B.md); [`src/tips/WRITEUP.md`](src/tips/WRITEUP.md) §1–3 with their repairs;
  ![nested pairs](figures/gloss_short_legs.png)). Let H have an α-labelling with v on 0 and let q be next to,
  or one slot from, the gap with every arc above it.
  * Nest: any number K ≥ 1 of legs of 2 nodes can be hung on q, v staying on 0 (nested pairs; even lengths
    from q, odd lengths inside the pairs). By hand. Referees ran K to 800 and to 1,500.
  * Pair swap: a legs of 2 nodes and b legs of 3 nodes fit when a ≥ 7b/2 + 22 (referee A's argument gives
    7b/2 + 13). The bound limits the rule only: every (a, b) with 2a + 3b ≤ 17 has a filling.
  * A tip of H other than q that comes off alone still does after the legs go in, exactly when it is not
    strictly between q and that gap.
  * Statement (B) below for infinite families: v with leaves, a path of m nodes to q, K legs of 2 nodes on q,
    and on v one leg of 2 nodes (all m except 2, 3, 6) or of 3 nodes (all m except 1, 2, 5): by hand plus six
    printed diagrams. With legs 5 and 3, 7 and 3, 3 and 3, or one leg of 4 to 10 nodes: **computer-assisted**
    (tables for depth 2 and 3 checked by both referees for all K). The excluded m are limits of the method;
    all 20 have a labelling by search for K ≤ 10.
  * Literature (referee B, moderate search): as statements "this tree is graceful" every one of these families
    is **Classical** (gluing, Huang–Kotzig–Rosa 1982, with Rosa's caterpillar labellings; the referee rebuilt
    7,527 of the trees that way). The nested pairs at depth 0 are in print: Shan and Zhong,
    [arXiv:2605.14295](https://arxiv.org/abs/2605.14295), proof of Theorem 4. Not found: the nest at depth 1,
    the pair swap, and any statement about a tip coming off alone with v on 0. Unread risk: Dumas, aiXiv
    2612.03218. Not a claim of novelty.
  * Not reached: v with no bare leg when 3 does not divide 2K + 2t + 1; trees with no crowded node; q deeper
    than 3 without a table. The worker's builder made 45 of 100 random trees with one crowded node at 50 nodes
    and 54 of 100 at 100 nodes.
* **R for small shapes, any numbers of leaves. Proved (computer-assisted)** (referees
  [`ready_A`](tools/meet/referee/ready_A.md), [`ready_B`](tools/meet/referee/ready_B.md);
  [`src/ready/WRITEUP.md`](src/ready/WRITEUP.md) §1, §2, §4 with their repairs; ![cone](figures/ready_cone.png)).
  * Cone lemma: if a line is ready at p, doubling a clean set of leaves in place (clone lemma, §29), the copies
    put immediately beside the originals, keeps it ready at p. So one line settles a cone of leaf numbers.
  * R holds for every T′ with at most 5 inner nodes, whatever the numbers of leaves: 39 skeletons (1, 3, 9, 26
    with 2, 3, 4, 5 inner nodes), 824 stored lines in `src/ready/cert`, each checked from the definition;
    coverage shown by three independent solvers (z3, cvc5, and referee B's exact solver) and a filled box. What
    remains to trust is the solvers. Also 43 of the 75 skeletons with 6 inner nodes; 32 open.
  * A single leaf is never enough as the step back for the family v with one leaf, a node with A leaves, p with
    one leaf (both referees rewrote the argument); a pair always works.
  * **Fails** as worded in the write-up: "asking for both is the same as a line of T from which y and z each
    come off alone" (8-node line; smallest whole row 11 nodes, `((())(())(())(()[()]))`).
  * Literature (referee B, moderate search): that these trees are graceful is **Classical** (diameter ≤ 5,
    Hrnčiar–Haviar; caterpillars, Rosa). A branch node on 0 is partly known (diameter ≤ 4 outside Van Bussel's
    family D′; near the ends of caterpillars). "Ready at p" was not found. Relatives, preprints of Nov–Dec 2026,
    proofs not checked here: Younso hexagon:2611.01141, Wu aiXiv:2612.04431, Liu arXiv:2612.24069 (graceful
    when leaves are many relative to the number of inner nodes). Not a claim of novelty.
  * Missing: the step from skeletons with s inner nodes to s + 1.
* **In Lean** ([`lean/README.md`](lean/README.md); no `sorry`, no new axioms; `cd lean && lake build`):
  [`lean/Nest.lean`](lean/Nest.lean), `Nest.nest_tree`: the nest at depth 0 with the explicit labelling, for
  every K; `nest_below`, `nest_above` add depth 1; `fill_graceful`: any filling of the opened slots that uses
  each new slot and each length 1..2K once is graceful. [`lean/LegsFirst.lean`](lean/LegsFirst.lean),
  `LegsFirst.order_lemma`: the legs-first order lemma for trees. Not in Lean: tables for deeper q, legs of 3
  nodes, a tip coming off alone, and that every step has a ready line. Rebuilt from nothing on a fresh machine by an independent session
  ([`lean_rebuild`](tools/meet/referee/lean_rebuild.md)): `lake build` passes, the theorems use only `propext`,
  `Classical.choice`, `Quot.sound`, and the statements match the prose (the 5-node host with K = 3 reproduces the picture).
* **What is missing for a proof:** (A) R for a leaf added at a node that keeps another branch; (B) every tree
  with deg v ≥ 3 whose leaves off v all sit on nodes of degree 2, other than a star, has a line in which some tip comes off
  alone. Referee B looked for a closed stronger statement to carry an induction and found none: R* plus a
  throat Fails at 6 nodes; one line ready at every inner node, at 7; a ready line from which any other leaf
  comes off alone, at 11 nodes, tree `((()()())(())[(()())])`, so no one-leaf-at-a-time induction reaches that
  tree whatever the hypothesis.
* Literature ([`lit9`](tools/meet/referee/lit9.md)): Van Bussel's Conjecture 6 implies the "v on 0" half; a leaf
  coming off alone with v on 0 was not found. Not a claim of novelty.

## 39. Slot sets: carry the set of places, not one labelling

**Found.** Tested end to end at 30 to 200 nodes, the plan of §38 breaks early and not at the leaves: it builds
85 to 100% of random trees at 30 nodes and 0 to 17% at 200. Keeping, for each branch, the *set* of slots its root
can take in a line with a gap that has every arc above it brings this to 87 to 100% at 200 nodes
([`src/e2e/WRITEUP.md`](src/e2e/WRITEUP.md); ![rates](figures/e2e_rate.png)). Words: [slot set](GLOSSARY.md#slot-set),
[full branch](GLOSSARY.md#full-branch).

* **Slot set, joining rule. Classical.** The slot set is Kotzig's depth set (1973; Definition 2.6 in Superdock,
  [arXiv:1403.1564](https://arxiv.org/abs/1403.1564)). The joining rule (if d is in the slot sets of X and C, then
  with C hung on the root of X the root can stand on far(X) − 1 − d and on near(C) + d) is Kotzig 1973, Lemma 5
  (p. 273); again in Koh, Tan and Rogers 1979, *Interlaced trees*, Theorem 8 (via our notes). ![joining](figures/e2e_join.png)
* **Theorem J. Proved** (referees [`e2e_A`](tools/meet/referee/e2e_A.md), [`e2e_B`](tools/meet/referee/e2e_B.md)).
  If X and C are full, near(C) ≤ far(X) and far(X) ≤ far(C), then C hung on the root of X is full. By hand, given
  full branches. Neither condition can be dropped (smallest failures 5 nodes). Reach is small: it is the last
  step for 810 of the 25,049 full branches on 14 nodes.
  Wider form, same proof. **Proved** (machine-checked as `theoremJ` in [`lean/Graceful`](lean/README.md), statement read
  independently; ledger rows 209, 218, 222): C need not be full; it is enough that its slot set contains 0, …, far(X) − 1. Then 836 instead of 810.
* **Corollary V. Proved** (same referees). v can carry 0 when the branches of v can be ordered so that each needed
  slot t_i lies in the slot set of C_i (fullness is not needed; exact condition in the write-up). Never wrong on
  all trees to 14 nodes; the slot form covers 3,567 of the 4,766 pairs (tree, v) at 12 nodes.
  Wider form, **Proved** in the same way (`corollaryV`): the last branch only needs a graceful
  labelling, with or without a gap, with its root on label t_m. That step is Chen–Lu–Yeh 1997, Theorem 1. It covers
  4,407 of the 4,766 pairs. Proofs of both: [note](notes/note_root_positions/note.md) §2.
* Literature (referee B, moderate search): "full and full gives full" and Corollary V for arbitrary branches were
  not found; bare legs with fast-growing sizes are in Shan and Zhong,
  [arXiv:2605.14295](https://arxiv.org/abs/2605.14295), Theorem 3. Chen, Lu and Yeh 1997, *Operations of
  interlaced trees and graceful trees* (Southeast Asian Bull. Math., pp. 337–348; copy kindly sent to the author
  by H.-I. Lu, read 22 Dec 2026 from its text layer, formulas partly unreadable): their Theorem 1 (Construction J)
  is the joining rule, and generalises Koh–Tan–Rogers Theorem 8 in that the second tree need only be graceful;
  their proof that banana trees are interlaced (Theorem 5) is one instance of the method of Corollary V. The
  paper has no notion of the set of positions a node can take; Theorem J and Corollary V as statements are not
  in it. Not a claim of novelty.
* **Observation** (search, n = 12): of 4,766 rooted branches, 3,051 are full, 360 miss only the middle slot, 285
  have no slot (both referees' counts agree).
* **Observation** (rates; 60 trees per cell, 30 at 200 nodes; not re-run by the referees), built at 30 / 50 / 100 /
  200 nodes: caterpillar-like 100 / 100 / 100 / 100; uniform 100 / 100 / 97 / 97; many nodes of degree 2
  98 / 95 / 95 / 97; crowded 100 / 100 / 97 / 87; legs only 98 / 97 / 87 / 87; lobsters 100 / 100 / 90 / 70.
  Classical gluing alone on the same trees: 0 to 7% at 200 nodes outside caterpillar-like trees.
* **Fails** as written in the write-up (referee A): "a branch with no slot can never be reached by gluing"
  (9 nodes: v with one leaf and the branch `((((())(()))))`); "two at once works for every t ≤ M − 2 for two
  arbitrary branches" (a leaf and a leg of 3 nodes at t = 1; 93 of 4,235 pairs fail at M = 12). For two bare legs
  of 2 or more nodes it is an **Observation**: every t works for M ≤ 18 and M = 20 except legs 2, 2 and 3, 3 at
  the top t.
* Where the builder stops (53 failures at 26 to 200 nodes): no order of v's middle-sized branches fits, 27
  (smallest 26 nodes, legs of 4, 5, 7, 9 nodes); a branch with no known slot, 15; crowds of leaves, 6; other, 5.

**Literature check completed, 23 Dec 2026.** Huang, Kotzig and Rosa, *Further results on tree labellings*, Utilitas
Math. 21C (1982) 31–48, read in full from a library scan supplied by the author (statements checked against page
images, pp. 31–42 and 44–47). It has no notion of depth or of the set of labels a node can take, and never joins two
trees by an edge; its Lemma 2.1 identifies two nodes that both carry 0. Theorem J and Corollary V are not in it.
With Kotzig 1984 (§3) these papers have now been read: Koh–Tan–Rogers 1979,
Chen–Lu–Yeh 1997, Rosa–Širáň 1995, Brinkmann et al. 2012, Shiue–Lu 2012, Rosa 1967, Kotzig 1984,
Huang–Kotzig–Rosa 1982. Not found in any. Cattell, *Graceful labellings of paths*, Discrete Math. 307 (2007) 3161–3176,
[doi:10.1016/j.disc.2007.03.046](https://doi.org/10.1016/j.disc.2007.03.046) (read 23 Dec 2026 from its text layer, figures not seen),
restates Kotzig 1973 with attribution: depth and the depth set (his Definitions 5, 6), and the joining rule itself
(his Lemma 3, "Two representations can be joined by inserting an edge between vertices of equal depth", credited
to Kotzig). So the joining rule is **Classical, Kotzig 1973**, before Koh–Tan–Rogers 1979. Cattell's own
"complete depth set" is our "full"; his Theorem 2 gives the depth set of every node of every path, by an
induction that joins two paths at equal depth, which is Theorem J for paths only. As printed that theorem is wrong at
two nodes: the centre of the path of 5 nodes takes only depth 1 (he allows 1 and 2), and the centre of the path of 9
nodes takes only depths 0, 2, 4 (he lists no exception). With both added it holds for every path to 17 nodes (ledger
rows 208, 218). He writes that the joining is
"just one of several constructions that Kotzig developed", so Theorem J could not be excluded from Kotzig 1973
until that paper was read:
**Read in full, 23 Dec 2026 (ledger rows 212, 215, 221):** Kotzig, Utilitas Math. 4 (1973) 261–290; Rosa, Ars Combin. 3 (1977) 67–74; Flandrin, Fournier, Germa, Ars Combin. 16 (1983) 149–181. Kotzig 1973 defines depth and the depth set (p. 269), proves the joining rule (Lemma 5, p. 273: if the depth sets of x′ and x″ meet, the graph with the new edge x′x″ has an α-labelling) and gives the depth set of the end node of a path (Theorem 4). It does not state what the depth set of a node is after joining: Theorem J and Corollary V are not in it, nor the balance rule for trees (the degree-weighted count appears inside two proofs, for degrees 1 and 2 only, pp. 276, 281), nor the wide-node rule, the end lemma, or depth sets of caterpillars or of inner nodes of paths. Nearest statements: Lemma 8 and Remark 12 (a depth passes from a node to the far end of an attached path). With this the literature check of this section is ended for the papers we set out to read: Theorem J and Corollary V were found in none of them. That is the result of a search, not a proof that they are new.

## 40. Leafy lobsters: handing leaves to the arms

**Found.** A lobster with at least two spine nodes, each carrying at least one arm (a node with leaves of its own;
any sizes, any number of arms) and enough single leaves, is graceful, and the labelling has a gap with every arc
above it. "Enough" depends only on the arms in the same group of two or three spine nodes, not on the length of
the spine. By hand; no table. ([`src/lobster/WRITEUP.md`](src/lobster/WRITEUP.md);
![leaf hand-over](figures/lobster_hand_over.png); words: [leaf hand-over](GLOSSARY.md#leaf-hand-over).)

* **Leafy lobster theorem. Proved** (referees [`lobster_A`](tools/meet/referee/lobster_A.md),
  [`lobster_B`](tools/meet/referee/lobster_B.md); Theorem 1, Steps 0 to 4, and the end piece of the write-up, with
  the referees' corrections). Explicit "enough" (referee B): in a group with m arms, g the gcd of their sizes and
  M the largest size divided by g, C = (g+1)(2M²+1)^(m−1) leaves on each node of the group suffice; a bare middle
  node of a group of three needs C leaves too. Far from best.
* **Theorem 2. Proved** (same referees). Two neighbouring spine nodes with one arm each, of a and b leaves, g a
  common divisor: b/g − 1 leaves on the first and a/g − 1 on the second suffice.
* **Fails** as first worded: the gap for a spine of one node. One node with three arms of one leaf each (7 nodes)
  has no labelling with such a gap, whatever number of leaves is added.
* Argued by each referee separately, not yet cross-read: for one arm each, the numbers of Theorem 2 are exactly the
  least for a ring (search agrees: 508 cases below the bound have no ring, 25 of 25 at it do; 312 of 312).
* **Observation** (referee A; all 9,746 spine words with an arm on every spine node, to 17 nodes): outside the
  leaf condition 6,510 still have a labelling with such a gap, 1,201 have none, 17 undecided. The condition is
  needed for the gap in some form; nothing shows it is needed for gracefulness.
* Literature (referee B, moderate search): **partly known.** Ghosh 2013
  ([arXiv:1306.2932](https://arxiv.org/abs/1306.2932)): neighbouring pairs with equal arms and any leaves have the
  gap (Cor. 4.12, 4.14); pairs with the same arms of mixed sizes under conditions (Thm 4.2, Cor. 4.3). The leaf
  hand-over is an instance of his Example 4.15 (shift 1s in the matrix, keep the set of lengths); it is not the
  Hrnčiar–Haviar transfer. Mishra and Panigrahi 2010 overlaps the family; neither contains the other. The general
  theorem (arms of unequal sizes) was not found. Not opened: Barrientos 2019, the 2014–2021 Mishra papers,
  Wang–Jin–Lu–Zhang, Morgan, and others listed in the report. Not a claim of novelty.
* Not reached: lobsters with few leaves, lone armed spine nodes between bare ones, all lobsters (Bermond's
  conjecture stays a **Conjecture**). The finite table without a leaf condition did not close (62 of 64 and 120 of
  128 patterns).

## 41. Which slots: the balance rule

**Found.** In a labelling with a gap that has every arc above it, the nodes that are not leaves must balance
around the middle of their own side: the sum of (edges − 1) × (distance from the middle of the node's side,
positive towards the gap) is 0. For branches with at most 3 edges at every node this is, on the evidence, almost
the only thing that decides which slots the root can take. ([`src/slots/WRITEUP.md`](src/slots/WRITEUP.md);
![balance](figures/slots_balance.png); words: [balance rule](GLOSSARY.md#balance-rule),
[marked slot set](GLOSSARY.md#marked-slot-set), [wide node](GLOSSARY.md#wide-node).)

* **Balance rule. Proved** (referees [`slots_A`](tools/meet/referee/slots_A.md),
  [`slots_B`](tools/meet/referee/slots_B.md)). It is the sum of the edge lengths written out; the edge above the
  root is not counted. Checked on every such labelling of every tree to 14 nodes (304,847 labellings). A shorter proof
  is in [`backlog_23dec`](notes/proofs/backlog_23dec.md) §4, and it is machine-checked (`balance` in
  [`lean/Graceful`](lean/README.md)). The same count appears inside two proofs of Kotzig 1973, for paths and circuits
  only (pp. 276, 281).
  Literature: taken mod 2 it is Theorem 1.1 of Brinkmann, Crevals, Mélot, Rylands and Steffen, DMTCS 14:1 (2012)
  159–174 (edge parity = vertex parity; generalises Huang–Kotzig–Rosa 1982, Theorem 3.3). For general trees the exact identity was
  not found; the paper itself (read 23 Dec 2026 from a library scan, statements checked against page images) uses the
  exact count for one family, the double star with every edge subdivided (Lemma 3.1, eq. (1), giving |r − s| ≤ 1), and
  states nothing for general trees. Rosa and Širáň, *Bipartite labelings of trees and the
  gracesize*, J. Graph Theory 19 (1995) 201–215, read 22 Dec 2026 from page images: the same degree-weighted sum
  appears inside the proof of their Theorem 7, for comets with the centre on a fixed label only; no statement for
  general trees, nothing on which labels a chosen node can take, no wide-node bound. Closest known form: Shiue and Lu,
  *Trees which admit no α-labelings*, Ars Combin. 103 (2012) 453–463 (read 22 Dec 2026 from its text layer, proofs
  partly unreadable): equation (3) in the proof of their Lemma 2.3 is the same two-way count for the s shortest
  edges of any such labelling; taken over all edges it is the balance rule, though they do not state it. It is strictly stronger than their parity property,
  first at 11 nodes (the spider with five legs of 2 nodes). Not a claim of novelty.
* **Proved** (same referees): a root with one branch can stand on slot 0 exactly when its child can; a bare tail on
  a branch whose root cannot stand on slot 0 misses exactly the two end slots, at every size; a family with L
  leaves on one node whose root has only the first and last slot, for every L; the joining rule for a marked leaf
  (a lower bound for the marked slot set, for "a given leaf comes off alone" only).
* **Wide-node rule. Proved** (referees `slots_A` §6b, `slots_B` Part 3). A node c with f nodes on its side, k
  nodes of the other side not joined to it and h neighbours that are not leaves needs h ≤ 2 + k + √(2k(f − 1))
  (the last step is the Cauchy–Schwarz inequality). Never wrong on all 32,507 trees with 2 to 16 nodes. So a tree
  of diameter 4 has such a labelling exactly when it is a caterpillar: **Classical** (proved as Huang–Kotzig–Rosa 1982, Theorem 4.1,
  pp. 40–41: no tree of diameter 4 that is not a caterpillar has one; paper read 23 Dec 2026). Shiue and Lu 2012 credit the diameter-4 statement
  to Rosa 1967 (their Corollary 2.1), and that is right: Rosa, *On certain valuations of the vertices of a graph*,
  Theory of Graphs (Rome 1966), pp. 349–355 (read 22 Dec 2026 from its text layer), Theorem 2 (a tree whose
  base is a path has an α-valuation) and Theorem 3 (no tree of diameter 4 whose base is not a path has one;
  stated without proof) together give it. So the first statement is Rosa 1967 and the first printed proof Huang–Kotzig–Rosa 1982. The wide-node bound for k > 0 is in neither. Their Theorem 2.3 (a centre whose branches are all stars or single nodes,
  any two of them small together: no such labelling) is a different necessary condition: it gives "a centre with
  p legs of 2 nodes and one leg of 3 nodes has none for p ≥ 3" by hand for every p, where the wide-node bound
  decides only from p = 6, and it forbids trees the bound cannot (five legs of 3 edges, 16 nodes). The bound for
  k > 0 is not in their paper and was not found elsewhere (light search). Their Lemma 2.6 is a condition we did
  not have: the s shortest edges never form two or more separate stars. Not a claim of novelty.
* With at most 3 edges at every node, "balance allows no slot at all" is the same as the parity property of
  Brinkmann et al., at every size. **Proved** (first argued by referee `slots_B`, Part 3; referees `three_C` and
  [`backlog_A`](tools/meet/referee/backlog_A.md); clean proof in [`backlog_23dec`](notes/proofs/backlog_23dec.md) §7;
  checked on all degree data to 66 nodes). Without the degree limit it is not: the spider with five legs of 2 nodes.
* **Fails:** "from 19 nodes on, the root of a branch with at most 3 edges per node reaches every slot balance
  allows, tails aside." Smallest counterexample, found by both referees independently, 19 nodes:
  `((()((()())(()())))(()((()())(()()))))`; balance allows slots 0, 2, …, 12; slots 2 and 10 are impossible.
* Why the 19-node branch misses slots 2 and 10, by hand: with the root on slot 2 the balance rule pushes both
  busy nodes of the root's side away from the outer end, so places 0 and 1 hold leaves; then the
  [end lemma](GLOSSARY.md#end-lemma) joins one node of the other side to both leaves and to the root, and no child
  of the root has two leaves. **Proved**, and so is the end lemma for n ≥ 2 (referees `three_C`, `backlog_A`; clean
  proofs in [`backlog_23dec`](notes/proofs/backlog_23dec.md) §5, §6; first written in
  [`src/deg3/WRITEUP.md`](src/deg3/WRITEUP.md) §2). The same file tries a proof by taking away a
  [corner leaf](GLOSSARY.md#corner-leaf) and records where it stops.
* **Conjecture** (slots): for branches with at most 3 edges at every node there is a size from which the root
  reaches every slot the balance rule allows, except bare tails on a branch whose root cannot stand on slot 0.
  Evidence: every branch at 20 nodes (676,157) and 21 nodes (1,563,372); exceptions that are not tails at 16 to
  21 nodes: 34, 10, 3, 1, 0, 0; samples to 26 nodes. If it holds from size N on, it gives a yes to Question 6.2.1 from N on (short argument in `slots_B`,
  Part 3; the converse does not follow). That is Question 6.2.1 of Brinkmann et
  al. (for maximum degree 3 and at least 15 nodes, is the parity property the same as having no such labelling?),
  whose data to 36 nodes agree with yes: trees of maximum degree 3 with no such labelling occur only at 7, 8, 9,
  10, 12, 15, 23, 31 nodes (1, 1, 1, 2, 1, 1, 2, 6 trees). Their data do not bear on root positions.
* **Observation** (all rooted branches, any degrees): full 64% at 12 nodes, 86.4% at 16; no slot 6% and 1.5%.
  Totals of trees with no such labelling at 7 to 14 and 16 nodes (1, 2, 5, 11, 22, 44, 82, 147; 432) equal
  Appendix A of Brinkmann et al. With at most 4 edges per node the exceptions still grow at 17 nodes.
* **Fails** (write-up's side remark): "Rosa's parity condition is contained in the balance rule" as argued; the
  true statement is the mod 2 one above.
* Where an induction stops: joining needs one more marked node than it gives back when two marked nodes are
  neighbours, one at the outer end and one beside the gap (10.6% of such requests can be met at 14 nodes).

## 42. Every place of every node: classes of caterpillars

Several theorems for all sizes (the latest, for every node with no side condition, at the end of this section). Three theorems for all sizes, all by the same method (*halving*: cut the spine near the middle, label the two
halves, lay one inside the other with the joining rule of §39). Each says that in a class of caterpillars **every
node takes every place of its side in some α-labelling**, so in particular every node can get the number 0 in a
graceful labelling, and two trees of the class joined by any edge have an α-labelling.

* **Evenly leafed caterpillars (Proved, with a computer-checked base; ledger rows 225, 226, 228).** 16 or more
  nodes; every spine node carries at most one leaf; at most 2 bare spine nodes in a row and at most 3 leafed in a
  row; in every stretch of the spine the bare nodes at even and at odd steps differ by at most 2. Proof:
  [`notes/proofs/catpos_23dec.md`](notes/proofs/catpos_23dec.md); referee A:
  [`tools/meet/referee/catpos_A.md`](tools/meet/referee/catpos_A.md); picture:
  [`figures/catpos_even.png`](figures/catpos_even.png).
* **Bare spine nodes all on one side (Proved, with a computer-checked base; rows 230, 234, 235).** 15 or more
  nodes; at most 3 edges at every node; the spine nodes with exactly two neighbours, the two spine ends aside, all
  on the same side. One exception: if v is the only node with exactly two neighbours, v takes exactly the places
  0, 2, 4, …. By hand from 96 nodes on, by two or more separate programs from 15 to 95. Proof:
  [`notes/proofs/sameside_24dec.md`](notes/proofs/sameside_24dec.md); referee A:
  [`tools/meet/referee/sameside_A.md`](tools/meet/referee/sameside_A.md); picture:
  [`figures/catpos_sameside.png`](figures/catpos_sameside.png).

* **Bare spine nodes on both sides, neither side more than one ahead (Proved, with a computer-checked base;
  rows 236, 244–248).** 16 or more nodes; at most 3 edges at every node; among the spine nodes with exactly two
  neighbours (spine ends aside) never three in a row, and the two sides can be named so that in every stretch of
  the spine those on the second side outnumber those on the first by at most 1. Same single exception. This
  contains the class just above. By hand from 98 nodes on, by programs from 16 to 97. Proof:
  [`notes/proofs/wide_24dec.md`](notes/proofs/wide_24dec.md); referee A:
  [`tools/meet/referee/wide_A.md`](tools/meet/referee/wide_A.md); pictures:
  [`figures/catpos_wide.png`](figures/catpos_wide.png), [`figures/wide_cuts.png`](figures/wide_cuts.png).

The first two classes do not contain each other, and from 21 nodes on no tree is in both (`src/catpos/overlap.py`).
**Observation (16 ≤ n ≤ 24, referee A):** among all caterpillars with at most 3 edges at a node, the only trees in
which some node misses a place, the exception above aside, are the paths of 17 and 21 nodes (for paths of 4k+1
nodes: Classical, Cattell 2007).

**A fourth theorem, of a different kind: the two ends of the spine, with no condition on the sides.**
**Proved**, with a computer-checked base (24 Dec 2026; ledger rows 249 to 254). *Let a caterpillar have at most 3
edges at every node, no three bare spine nodes in a row, and n ≥ 28 nodes. With one end of the spine on place 0 or
1, the other end takes every place q of its side with q ≥ ⌊8n/25⌋ − 3 in an α-labelling, unless a parity rule
excludes it (stated in §2 of the proof).* By hand from 66 nodes on; programs for 18 to 65 nodes and for a lemma on
end pieces of 25 to 32 nodes (three separate programs agree on its 3,818,662 demands). Proof of record:
[`notes/proofs/aprime_24dec.md`](notes/proofs/aprime_24dec.md) (reader B), attacked by referee A
([`tools/meet/referee/base_A.md`](tools/meet/referee/base_A.md), §7); found in
[`src/catpos/SUM.md`](src/catpos/SUM.md) and [`BASE.md`](src/catpos/BASE.md). Method: cut the spine where the
count on the far end's side reaches q; the request reproduces itself in the two pieces.
![one tree, two requests, two cuts](figures/aprime_cuts.png)
**The fourth theorem, strengthened: from 26 percent along.** **Proved**, with a computer-checked base (25 Dec 2026;
ledger rows 264, 265, 269). *Same caterpillars, n ≥ 27: with the first spine node on place 0 or 1, the last spine
node takes every place q of its side with q ≥ ⌊26n/100⌋ − 3, unless the parity rule excludes it; for 17 to 38
nodes, every q ≥ 4* (q ≥ 3 **Fails**: seven trees, the smallest of 17 nodes). By hand from 85 nodes; base 17 to 84
nodes by three programs sharing no code (writer, referee A, reader B), and the Tail Lemma at 28 to 35 nodes
(13,305,134 demands) likewise. Proof of record: [`aprime26_25dec.md`](notes/proofs/aprime26_25dec.md) (reader B,
self-contained), attacked by referee A ([`slope_A.md`](tools/meet/referee/slope_A.md)): stands, no repair. Found
in [`src/catpos/SLOPE.md`](src/catpos/SLOPE.md); picture [`figures/slope26.png`](figures/slope26.png). Reader B's
shorter argument for 58 to 84 nodes has one reader; that range is also covered by the other two programs. Not a
claim of novelty. Slope 0.24: **Conjecture** (hand part and Tail Lemma go through by program; base not run).

**One side may be two ahead (Theorem U₂).** **Proved**, with a computer-checked base (25 Dec 2026; ledger rows
256, 263, 266). *Caterpillar, n ≥ 16, at most 3 edges at every node, no three bare spine nodes in a row, and in
every stretch of the spine the bare nodes of one side exceed the other's by at most 2: every node takes every
place of its side in an α-labelling, with the one parity exception.* The wider-class theorem above is the case
"at most 1". By hand from 98 nodes; 16 to 97 nodes by two sets of programs sharing no code (writer, referee A),
31 nodes also by search alone (352,180,592 demands, 0 open). Proof of record:
[`surplus2_25dec.md`](notes/proofs/surplus2_25dec.md) (reader B; its own program follows the text on 30,202,519
pairs at 65 to 300 nodes, 0 failures; 67,995 labellings built, 0 wrong), attacked by referee A
([`surplus2_A.md`](tools/meet/referee/surplus2_A.md)): stands, no repair. Picture:
[`figures/surplus2_words.png`](figures/surplus2_words.png). Not a claim of novelty. **Observation** (readers' lead):
outside this class, at 25 to 28, 30 and 31 nodes, every allowed demand of every caterpillar with no three bare
nodes in a row is met; at 24 nodes 8 joint demands in 4 trees are impossible (two complete searches).

**With the near end left free, the far end takes every place.** **Proved**, with a computer-checked base (24 Dec
2026; ledger row 258). *Same caterpillars, n ≥ 18: the last spine node takes every place of its side in an
α-labelling; the only limited word is the spine whose first node is bare and all others leafed, where it takes
exactly the even places.* By hand from 95 nodes given the theorem above; programs for 18 to 94 nodes (two
separate ones). Written by reader B ([`aprime_24dec.md`](notes/proofs/aprime_24dec.md) §8), attacked by referee A
([`base_A.md`](tools/meet/referee/base_A.md) §8): holds, no repair. **Observation** (complete tables, referee A):
the same already holds at 13 to 17 nodes and fails at 12.

It is about the two ends of the spine only. For an inner node the same route reaches about three quarters of
the pairs (node, place) on samples, so Conjecture H ([`src/catpos/HALF.md`](src/catpos/HALF.md)) stays a
**Conjecture**. The idea first tried, a demand carrying the exact sum, **Fails** as the key: it excludes nothing
beyond parity when no three bare spine nodes are in a row (**Observation**: all such caterpillars at 20 and 24
nodes). Not a claim that the result is new.

**Prior work, corrected after a literature search (25 Dec 2026; [`notes/literature_inner_25dec.md`](notes/literature_inner_25dec.md),
ledger row 274).** None of the statements of this section, nor a stronger one, was found in the sources searched
(listed there; MathSciNet, zbMATH and several papers were not reachable, so this is "not found in", not a claim
of novelty). Partly known, and wider than the "one tree per size" credited further down: for the caterpillars of
our class that have a perfect matching (words made of blocks 1 and 00, with ends 1), every node can get 0 by
Luiz, Campos and Richter 2020, Thm 16 ([doi](https://doi.org/10.1007/s00373-020-02226-0)); "one tree per size" is
right for Chung and Hwang 1981 only. **Conjecture** (one writer, not refereed): when 4 divides n, every node of
such a tree takes every place, by Cattell 2007 with the Broersma–Hoede doubling; checked by
[`src/libcheck/pm_lift.py`](src/libcheck/pm_lift.py) at 6 to 20 nodes. For paths, outside our class, the places
of the two ends are tied together (Kotzig 1973; Abrham 1993).

**Luiz's thesis, read 25 Dec 2026** ([`notes/literature_luiz_thesis_25dec.md`](notes/literature_luiz_thesis_25dec.md), ledger
row 276; A. G. Luiz, *Graceful labellings and neighbour-distinguishing labellings of graphs*, Unicamp 2018). None
of the statements of this section is in it. Its prescribed-label results for caterpillars give the one label 0,
in graceful and not α form (Thm 3.7, p. 73: perfect matching); "any vertex, any label" appears only for paths,
cited. **Classical**, to credit: its Thm 4.13 (p. 106) proves that doubling keeps α on a balanced contree, the
step used in the Conjecture two paragraphs up. It states as Conjecture 3.5 (p. 72; Conjecture 2 of the 2020
paper): "Every caterpillar with diameter at least five is 0-rotatable." The theorems of this section give place
0 to every node (0 is an even place, so the parity exception keeps it), hence settle that conjecture, in α form,
for the caterpillars they cover: the one-ahead and two-ahead classes from 16 nodes, and every caterpillar
with at most 3 edges per node and no three bare spine nodes in a row from 14,000 nodes. Not a claim of novelty
beyond "not found in the sources searched".

**Every node, with no condition on the sides, for large trees.** **Proved**, computer-assisted (25 Dec 2026;
ledger rows 267 to 273). *Every caterpillar with n ≥ 14,000 nodes, at most 3 edges at every node and no three
bare spine nodes in a row: every node takes every place of its side in an α-labelling; only if the tree has a
single two-neighbour node does that node take exactly the even places.* This is Conjecture H of
[`src/catpos/HALF.md`](src/catpos/HALF.md) with an explicit size. One direct cut, no induction on the node: a short
piece round v from an exact table, the two ends by the far-end theorem, at most two long pieces by the 26 percent
theorem, stacked in one of eleven orders; trees in the two-ahead class are taken from Theorem U₂. The sizes are
settled by about 210,800 linear certificates verified in exact fractions by two checkers. Proof of record:
[`inner_25dec.md`](notes/proofs/inner_25dec.md) (reader B; whole labellings built and tested to 39,842 nodes, 0
wrong), attacked twice by referee A ([`inner4_A.md`](tools/meet/referee/inner4_A.md): the writer's text stands
with repairs; reader B's final text holds, with three repairs to a checker and to two citations, none touching
the argument). Found in [`INNER3.md`](src/catpos/INNER3.md) and [`INNER4.md`](src/catpos/INNER4.md), where seven
false lines were found and repaired on the way. Picture: [`figures/inner_lift.png`](figures/inner_lift.png).
Known limits: the certificates come from one search (verified, not re-found); tests on whole trees are samples;
below 14,000 nodes the statement is open (the printed layouts do miss a few pairs below about 3,000 nodes), and
complete tables exist only to 31 nodes (two programs, ledger row 281). **No literature search has been made for this statement: not a claim of
novelty.**

**Credit and prior work.** Built on Kotzig 1973 (Lemma 5, p. 273; Theorem 4, pp. 275–276). "Every node can get 0"
for all caterpillars of diameter at least five is Conjecture 2 of Luiz, Campos and Richter (Graphs Combin. 36,
2020); these theorems settle it for the two classes. Not found in the 22 works of
[`notes/library_check_23dec.md`](notes/library_check_23dec.md) (row 233). **Classical, overlapping in one tree per size:** Chung and Hwang (Ars Combin. 11, 1981, 239–250) prove that in a
caterpillar whose spine nodes all carry the same number t of leaves (the two spine ends one more) every node can
get 0 in a graceful labelling; t = 1 is in the second class, so for that tree the corollary is theirs (row 241).
Their labellings, rebuilt from the description, are in fact α-labellings in every case tried (5,568 of 5,568, up
to 60 spine nodes and t ≤ 6; row 242), though the paper does not say so; "every place" is not in it.
**Read 24 Dec 2026, no overlap** (rows 237–240): Cahit 2002 (trees of diameter less than 5 only); Makadia,
Karavadiya, Kaneria 2019 (defines *universal α-graceful*: every node gets 0 or the largest number in some
α-labelling, which is what both theorems show for their classes); Barrientos and Minion 2017, 2018. **Not opened:**
Barrientos and Minion 2019, 2020. No claim that either theorem is new. Neither is in Lean.

**Open here.** Bare tails: the rule of [`src/catpos/TAIL.md`](src/catpos/TAIL.md) (insertion in a tail; tested,
not refereed, row 231). **Observation:** with exactly one bare spine node on the other side every node still
takes every place at 16 ≤ n ≤ 26 (reader B's search, `notes/proofs/check_sameside`).

## 43. Lobsters: the two spine ends of a long tail

**Theorem (Proved, computer-assisted; 26 Dec 2026).** Take a lobster whose spine, read from one end, has at most 3
steps of any kind, then at least 4 steps "bare, with a leg of 2 nodes, bare, with a leg, …", then again at most 3
steps of any kind; a step is a spine node that is bare, or has one leaf, or has one leg of 2 nodes; no three bare
spine nodes follow each other. Let it have n ≥ 19 nodes. Ask for the first spine node on place p of its side and the
last on place q of its side, where one of p, q is at most 2 from an end of its side, and p, q are not both below 4
and not both within 4 of the top. Then some α-labelling does it, unless the count mod 2 with forcing excludes the
pair; an excluded pair is impossible.

![the same block of 8 arcs used once, then twice](figures/lobster_tail_repeat.png)

Proof: [`notes/proofs/lobster_tails_26dec.md`](notes/proofs/lobster_tails_26dec.md) (reader B; check in
`notes/proofs/check_lobster_tails/`, about a minute). Three parts: a cut (Kotzig 1973, Lemma 5, **Classical**) when
the far place is at least 12; for far places 4 to 11 one labelling with a repeatable block of 8 arcs, pasted to give
n, n + 8, n + 16, …; the sizes 19 to 72 by computation. First writer [`src/lobster/TAILS.md`](src/lobster/TAILS.md);
referee A [`tools/meet/referee/lobster_tails_A.md`](tools/meet/referee/lobster_tails_A.md) (stands with repairs);
referee on the clean proof [`tools/meet/referee/lobster_tails_onB.md`](tools/meet/referee/lobster_tails_onB.md)
(stands, one wording repair, made). Three separate programs agree on the tables: 1,025,193 pairs at 19 to 72 nodes;
119,552 pairs at 73 to 80 nodes (119,549 by a block, three by a cut); 199,180 cuts at 47 to 54 nodes. Ledger rows
282, 287, 289, 290. The count mod 2 is Theorem 1.1 of Brinkmann, Crevals, Mélot, Rylands and Steffen 2012
(**Classical**), here with forcing. No statement of this kind for lobsters was found in our searches of 25 and 26
Dec 2026 ([`notes/literature_inner_25dec.md`](notes/literature_inner_25dec.md)); no claim that it is new beyond
that. Not in Lean.

**Observation with a hand step (one program, one reader, not refereed).** For n ≥ 47 the first condition may be
replaced by: p and q differ by at least 14 (§7 of the proof file; base 427,401 pairs at 47 to 64 nodes).

![which pairs of places are settled, for one tail of 51 nodes](figures/lobster_tail_pairs.png)

**Observation (one program; row 288).** With blocks of 16 nodes a set of 38 states can be kept for ever whatever
steps the spine has (no three bare in a row): the middle of every long lobster of this kind can be built without
getting stuck. Not yet a statement about whole lobsters (closing and starting steps open).

### 43.1 Every spine pattern

**Theorem (Proved, computer-assisted; 26 Dec 2026).** Take any lobster in which every spine node is bare, or has one
leaf, or has one leg of 2 nodes, with no three bare spine nodes in a row, and with n ≥ 19 nodes. Colour the nodes in
two colours so that every edge joins two colours (the two sides). Ask for the first spine node on place p of its side
and the last on place q of its side, both counted from the bottom or both from the top, where the smaller of p, q is
at most 4 and it is not the case that one is 0 and the other at most 4 (and p ≠ q if the two ends are on one side).
Then some α-labelling does it, unless the count mod 2 with forcing excludes the pair; an excluded pair is impossible.

![one step of the induction, and the promised pairs](figures/lobster_anyletters.png)

Proof: [`notes/proofs/lobster_anyletters_26dec.md`](notes/proofs/lobster_anyletters_26dec.md) (reader B; check in
`notes/proofs/check_lobster_anyletters/`, which contains no search). Induction on the number of nodes: remove a block
at both spine ends that carries the longest arcs, or cut a short piece off one end (Kotzig 1973, Lemma 5: Classical);
the step from 47 nodes on is by hand, finitely many cases of the step and the sizes 19 to 37 are by program. First
writer [`src/lobster/ANYLETTERS.md`](src/lobster/ANYLETTERS.md); referee A
[`tools/meet/referee/anyletters_A.md`](tools/meet/referee/anyletters_A.md); referee on the clean proof
[`tools/meet/referee/anyletters_onB.md`](tools/meet/referee/anyletters_onB.md). Ledger rows 291, 293, 298, 299.

| Computation | Count | Programs |
|---|---|---|
| Step, 38 nodes and more | 276 cases of places, 1,096,214 branches, 0 open | writer, referee A, reader B; for q ≥ 12 reader B and second referee |
| Count mod 2 | 259 words of 19 to 46 nodes, 0 open | writer, referee A, reader B |
| Base, 19 to 25 nodes | 83,466,258 pairs, 1,424 excluded, 0 open | writer, referee A, reader B |
| Base, 26 to 37 nodes | every word, 0 open | writer, referee A, reader B |
| Whole labellings built and tested | 35,796 at 38 to 164 nodes | reader B |

19 is the right start: at 18 nodes the word 0 0 2 0 0 1 2 2 2 with (0, 6) is impossible and not excluded (referee A).
The theorem does not contain the one above: the tail theorem also promises (0, 4). That such lobsters are graceful is
not new (Luiz 2018, Thm 4.4; Morgan 2005 and Krop 2014 for those with a perfect or almost perfect matching); no
statement placing the spine ends was found in the literature read to 26 Dec (`notes/literature_inner_25dec.md` §1–13).

**Observation** (one program, samples; ledger row 297): with this theorem for the pieces, one cut, four pieces or a
core of at most 12 nodes met every pair (p, q) not excluded and outside the corners, in 420 random such lobsters of
40 to 100 nodes (about 544,600 pairs asked).

### 43.2 Both spine ends in the middle

**Middle theorem (Proved, computer-assisted; 26 Dec 2026).** Take a lobster in which every spine node is bare, or has
one leaf, or has one leg of 2 nodes, with no three bare spine nodes in a row. Write its spine as a word (0 = bare,
1 = leaf, 2 = leg) and suppose the word contains none of 1 1 1 1 1 1, 2 0 2 0 2 0, 0 2 0 2 0 2. Choose a place for the
first spine node and one for the last, each at least 1,000 places from the lowest and from the highest place of its
side (two different places, if both ends are on one side). Then some α-labelling puts the two ends there. No pair is
excluded.

**Part 1 (Proved, computer-assisted).** For any lobster of this kind, with regular stretches or without: let both
spine ends be on one side, with A nodes, and ask for the places p < q. The pair is met if q ≥ p + 2, p ≥ 16 and
q ≤ A − 17, provided no beginning and no end of the word with at least 25 nodes is parity-type; and if q = p + 1,
p ≥ 36 and q ≤ A − 36, provided no part of the word with at least 25 nodes is parity-type.

![one lobster cut into four pieces, each labelled by itself, then stacked](figures/lobster_middle_stack.png)

Proof: [`notes/proofs/lobster_middle_26dec.md`](notes/proofs/lobster_middle_26dec.md) (reader B; check in
`notes/proofs/check_lobster_middle/`, no search). The pieces are labelled by the theorem of 43.1 and joined by
Kotzig's rule (1973, Lemma 5: Classical): one cut, or four pieces stacked, or a finite table for the end of the word.
By hand: the cut, the four pieces, "of 7 neighbouring windows one is good", "one of the two readings has room" (six
sums of inequalities), the end of the word once 38 nodes follow the last heavy window. By program: a finite list of
short words, the end table for 0 to 37 nodes, the table for q = p + 1. First writer
[`src/lobster/middle/MIDDLE.md`](src/lobster/middle/MIDDLE.md); referees
[`lobster_middle_cut_A.md`](tools/meet/referee/lobster_middle_cut_A.md),
[`lobster_middle_A.md`](tools/meet/referee/lobster_middle_A.md),
[`lobster_middle_onB.md`](tools/meet/referee/lobster_middle_onB.md). Ledger rows 300 to 307.

| Computation | Count | Programs |
|---|---|---|
| End table, 0 to 37 nodes after the last heavy window | 38 sizes, 408,706 layouts, 0 failures | reader B; referee A's end check (all sizes 0 to 145, 0 open) |
| q = p + 1 at a jump | 3,463 layouts, 0 open | referee on the cut, reader B |
| Window lemma (now by hand) | 296 states, longest bad run 6 | writer, referee A; brute force to 14 letters by the last referee |
| Whole labellings built and tested | 8,223 at 3,822 to 5,978 nodes, places 1,000 from an extreme; 0 wrong | reader B (2,744 more by referee A) |

**From 23 places (Proved, computer-assisted; 26 Dec 2026).** In the Middle theorem 1,000 can be replaced by 23, and by 17 when both spine ends are on one side (32 was entered first, the same day).
Proof: [`notes/proofs/lobster_middle_low_B_26dec.md`](notes/proofs/lobster_middle_low_B_26dec.md) (reader B, by a
simpler stopping rule and a three-layer stack; check in `notes/proofs/check_lobster_middle_low/`), after the first
writer's [`lobster_middle_low.md`](notes/proofs/lobster_middle_low.md), which stands by its own route (two end
tables, 302,688 and 1,735,000 layouts in the referee's own search, 0 open). Referees
[`lobster_middle_low_A.md`](tools/meet/referee/lobster_middle_low_A.md),
[`lobster_middle_low_onB.md`](tools/meet/referee/lobster_middle_low_onB.md). Machine-only in reader B's route: end
pieces of 11 to 18 nodes (251,039 labellings), 5,248 endings (16,926 layouts), 130 layouts of the jump; each has
two programs. Whole labellings at distance exactly 32: 65,532 built and tested by the last referee, 0 wrong.
At 23: 61,584 whole labellings built and tested by the last referee, 0 wrong; reader B's check runs at 23 and 17 and refuses 21 and 16.
Ledger rows 317 to 321. The room lemma stops at 22.

Not covered: places between 5 and 22 from an extreme with ends on opposite sides (the lines below were written for the bound 1,000); words with a regular stretch of
6 letters and ends on opposite sides; the corners. **Conjecture** (one writer each, not refereed): 1,000 can be 250
(referee A) or 125 (reader B: 69,552 labellings at distance 125 on 537 to 1,051 nodes, 0 wrong). **Observation**
(two programs, ledger rows 297, 301): in 420 random such lobsters of 40 to 100 nodes every pair outside the corners
and not excluded was met. No statement of this kind was found in the literature read to 26 Dec
(`notes/literature_inner_25dec.md` §1–13); that these lobsters are graceful is not new (43.1).

### 43.3 Every lobster with at most 3 edges per node: which have an α-labelling

**Theorem (Proved, computer-assisted; 26 Dec 2026).** Every lobster with at least 3 nodes and at most 3 edges per
node has an α-labelling, bare stretches of the spine of any length included, except five trees (`0PL`, `0CL`, `LCL`,
`00CL`, `0PCL`, with 8, 9, 10, 10 and 12 nodes) and the family `(0P)^k 0` with k odd (7, 15, 23, … nodes). None of
these has one.

![the five trees and the first members of the family](figures/subcubic_alpha_exceptions.png)

**Corollary (Proved).** Among lobsters with at most 3 edges per node and at least 15 nodes, the ones without an
α-labelling are exactly the ones with the parity property of Brinkmann, Crevals, Mélot, Rylands and Steffen (2012):
a yes, for lobsters, to their Question 6.2.1 (in our words; we have the question through Luiz's thesis, p. 92). The
question for all trees with at most 3 edges per node stays open.

**The method is Younso's** ("A finite certificate for graceful labelings of subcubic lobsters", hexagon 2611.01156v1,
27 Nov 2026, not peer reviewed): four-letter words, the ring lemma, numbered exits, a finite table of labelled blocks.
His paper claims *graceful* for these lobsters. His table of 6,104 blocks (Zenodo record 23932907, checksum as
printed in the paper) was checked here with separate programs: every row is right and it closes, with his two state
counts (ledger rows 309, 324: one session, **Observation**). His Lean files were read, not compiled. Added here: the gap with every arc above it
survives the ring step, so α start blocks give α; the exceptions; a table of 1,031 rows.

Proof: [`notes/proofs/subcubic_lobster_alpha_26dec.md`](notes/proofs/subcubic_lobster_alpha_26dec.md) (reader B;
`check_subcubic_lobster_alpha/check.py`, no search, 2 s). First written in
[`younso_table_check.md`](tools/meet/referee/younso_table_check.md); referees
[`subcubic_lobster_alpha_A.md`](tools/meet/referee/subcubic_lobster_alpha_A.md),
[`subcubic_lobster_alpha_onB.md`](tools/meet/referee/subcubic_lobster_alpha_onB.md). Ledger rows 309, 313 to 315.
By hand: the ring lemma with α, the five trees (a count of edge sums), the parity argument for the family. By
program: the closure of a finite graph (19,619 states in the proof; 1,203,425 unmerged and 63 merged in the last
referee's own program; one loop, reading 0P0P) and the 1,044 stored labellings.

| Check | Count | Programs |
|---|---|---|
| Every tree with at most 3 edges per node, 3 to 20 nodes, searched to the end | 96,838 trees; exceptions exactly the listed lobsters | referee A |
| Lobsters of the class, 3 to 16 nodes, search built from the labels | exceptions: the five trees, `0P0`, `0P0P0P0` | last referee |
| Closure on the table | every word served but the family and 30 words (19 stored, 11 readings of the five trees) | reader B, last referee; referee A on two larger tables |
| Whole trees built from the 1,031 rows and tested | all words to 8 letters: 87,367 built, 13 exceptions; 1,944 of 2,000 long words to 1,999 nodes, 56 exceptions; 0 wrong | last referee |

This theorem gives an α-labelling; it does not place a chosen node (43.1 and 43.2 do, for their classes).

Prior work. Younso's paper proves the weaker statement (graceful) and does not treat α-labellings. Luiz, Campos and
Richter (report IC-17-14, Unicamp 2017, Theorem 3; Luiz's thesis 2018, Theorem 4.4) already give α-labellings for the lobsters with at most 3 edges per node that have no forked branch,
with at most one forbidden ending; so the part of this theorem that is not in print, as far as we have read, is the
forked branches, the complete list of exceptions, and that the exceptions have none.

**Corollaries (Proved; 27 Dec 2026).** (a) Read against the thesis's definitions, the Theorem answers its Question 7.2
(no forked branch, two forbidden endings) and its Question 7.3 (with forked branches) with yes at every size; the
bound of 15 nodes in the questions can be 13 for 7.3, and 10 for 7.2 (if "without Y-legs" is read as "for some
spine"; read as "for every spine", 7.2 is yes at every size). Both answers were known by computer for 15 to 36 nodes
(Brinkmann et al. 2012, as quoted on p. 91 of the thesis). (b) Every lobster with at most 3 edges per node and a
perfect matching has an α-labelling: each of the five exceptional trees has two leaves on one node, and the
exceptional family has an odd number of nodes. This is Conjecture 4.2 of the thesis (Brankovic, Murch, Pond and
Rosa) for these lobsters; the cases with a balanced contree or at most one forbidden ending are Luiz, Campos and
Richter's (report 2017, Theorem 3 and Corollary 6; thesis Theorem 4.4 and Corollary 4.7). Proof: [`notes/proofs/luiz_questions_27dec.md`](notes/proofs/luiz_questions_27dec.md) (reader B; check
`notes/proofs/check_luiz_questions/run.sh`); referees [`luiz_questions_A.md`](tools/meet/referee/luiz_questions_A.md),
[`luiz_questions_onB.md`](tools/meet/referee/luiz_questions_onB.md) (all 6,868 such lobsters with a perfect matching
to 22 nodes, an α-labelling found for each). Whether (a) or (b) was settled in print after 2018 is not known to us:
of the article of Luiz, Campos and Richter (2019) only the abstract has been seen (their 2017 report, read, answers
neither: [`notes/ic_17_14_read_27dec.md`](notes/ic_17_14_read_27dec.md)); Gallian's survey (December 2023 edition) still lists
the conjecture as open. Ledger rows 326, 328, 338, 340.

![a lobster with a perfect matching](figures/luiz_perfect_matching.png)

We have not found the α statement in the literature read to 26 Dec 2026. One paper that may contain part of it has not been read:
Luiz, Campos and Richter 2019, "On α-labellings of lobsters and trees with a perfect matching".

### 43.4 Forked branches too: every lobster with at most 3 edges per node, no three bare spine nodes in a row

**Theorem (Proved, computer-assisted; 27 Dec 2026).** Take a lobster in which every spine node, the two ends included, carries at most one branch, no node has more than 3 edges and no
three bare spine nodes follow each other, with n ≥ 22 nodes. Colour the nodes in two colours so that every edge joins
two different colours; a side is the nodes of one colour, and a place is a position 0, 1, 2, … on a side. Ask for the
first spine node on place p of its side and the last on place q of its side (different places, if the same side), where
the smaller of p, q is at most 4 and, if the smaller is 0, the larger is at least 5. Then some α-labelling does it,
unless the count mod 2 of the proof file (§2) excludes the pair, or the lobster is 3 1 3 1 3 1 3 (22 nodes) with the
places 2 and 4 or 3 and 5, or 3 1 3 1 0 1 3 1 3 (25 nodes) with the places 2 and 3. An excluded pair is impossible,
and so are those three. The same holds with p and q both counted from the top of their sides. (Letters: 0 a bare spine
node, 1 with a leaf, 2 with a leg of 2 nodes, 3 with a node that carries two leaves.)

![the four things a spine node may carry, and one step of the induction](figures/lobster_deg3.png)

*Repaired 31 Dec 2026:* "at most one branch" was missing from this statement (the proof always assumed it). A [deciding read](tools/meet/referee/deciding_D.md) found a tree of 22 nodes, with two branches at an end of the spine, for which the longer claim is false.
It confirmed the rest, and labelled or refuted every pair for all 1,072,506 words with 22 and 23 nodes. No lobster is lost: run the spine on into one of the two branches.

**Corollary (Proved).** Cut such a lobster into two pieces of at least 22 nodes each, each with a letter from {0, 2}
and one from {1, 3} among its inner letters. Then every pair with p at least 2 below the cut and q at least 1 above it
is met: no condition near the extremes, no exclusion by the count mod 2 (proof file §10; the referee's report §4 for 22).

**Method.** The induction of 43.1 (the same statement without the letter 3): take a block off both ends, or cut a
piece off one end by the joining rule (Kotzig 1973, Lemma 5; Classical), and ask a shorter lobster of the same kind
for a pair of the same kind. **Prior work.** Luiz, Campos and Richter 2017, Theorem 3 (= thesis Theorem 4.4; α for part of the class, no chosen places);
Younso's preprint of November 2026 (graceful for the class, neither α nor chosen places). No statement placing both
spine ends was found in what we have read; the 2019 article of Luiz, Campos and Richter is unread (its 2017 report places
no chosen node in any statement).

Proof: [`notes/proofs/lobster_deg3_27dec.md`](notes/proofs/lobster_deg3_27dec.md) (reader B; check
`notes/proofs/check_lobster_deg3/run.sh`); first writer [`src/lobster/DEG3.md`](src/lobster/DEG3.md); referees
[`lobster_deg3_A.md`](tools/meet/referee/lobster_deg3_A.md) and
[`lobster_deg3_onB.md`](tools/meet/referee/lobster_deg3_onB.md). By hand: the count mod 2 and which words it can
touch, the two tools, the bridge between base and step. Machine-only: the finite reading of the step from 54 nodes
(three programs: 0 open), the base at 22 to 53 nodes (at least two programs at every size), the tests of the lists of
pieces, the last search for the three impossible pairs. The last referee built 18,811 whole labellings at 54 to 120
nodes, 0 wrong. Ledger rows 308, 330 to 332.

Not covered: three bare spine nodes in a row with chosen places; both ends more than 4 from an extreme outside the
Corollary (q − p ≤ 4, pieces with a regular middle).

### 43.5 Inner nodes: every node of such a lobster on almost every number its side allows

**Theorem (Proved, computer-assisted; 28 Dec 2026).** Take a lobster in which every spine node, the two ends included, carries at most one branch, no node has more than 3 edges and no
three bare spine nodes follow each other. Colour the nodes in two colours so that every edge joins two different
colours; let R be the number of nodes with the colour of the chosen node v, and a place a position 0, 1, …, R − 1 on
that side. Suppose neither part of the lobster beside v is stiff (a regular stretch with one of a few endings, §2 of
the proof file).

1. If v is a spine node with at least 50 nodes before it and 50 after it along the spine, then for every t with
   59 ≤ t ≤ R − 60 some α-labelling puts v on place t.
2. If v is any node with at least 920 nodes before and after, the same holds for 1,455 ≤ t ≤ R − 1,456.

**The condition is needed (Proved).** There are such lobsters of every size, both parts stiff, in which every
α-labelling puts v on places of one fixed parity. With only one part stiff, nothing is decided.

**Corollaries (Proved), v as in 1.** Joined by an edge at v to v′ of a second such lobster, the tree has an
α-labelling once R, R′ ≥ 119 (true from 356 nodes on each). Joined at v to any node of any graceful tree B with
119 ≤ |B| ≤ R − 59, the tree is graceful (|B| = 119: true from 533 nodes on).

![a lobster of 24 nodes cut into three pieces, each labelled alone](figures/lobster_every_node.png)

**Method.** Cut the lobster into three to five pieces, label each by the theorem of 43.4, and stack the labellings, as
for caterpillars in §42; the joining rule is Kotzig 1973, Lemma 5 (Classical). Nearest results: 43.4 (the two spine
ends), and Luiz, Campos and Richter 2017, who place no chosen node.

Proof: [`notes/proofs/lobster_every_node_B_27dec.md`](notes/proofs/lobster_every_node_B_27dec.md) (reader B; check
`notes/proofs/check_lobster_every_B/run.sh`); first writer
[`lobster_every_node_27dec.md`](notes/proofs/lobster_every_node_27dec.md); referees
[`lobster_every_node_A.md`](tools/meet/referee/lobster_every_node_A.md) and
[`lobster_every_node_onB.md`](tools/meet/referee/lobster_every_node_onB.md). Machine-only: the theorem of 43.4, and a
list of 1,020 labellings of short pieces (needed for 2 only; tested by the writer's and reader B's programs). Ledger
rows 345, 348, 349, 353, 354.

### 43.6 Lobsters with nodes of 4 edges: which have an α-labelling, for a first large class

**Theorem (Proved, computer-assisted; 28 Dec 2026).** Take a lobster in which what hangs at each spine node is nothing, or
one branch with at most 3 leaves on it, or two branches of which one is a single leaf and the other has at most 2 leaves
on it (so at most 4 edges per node). It has an α-labelling, at every size, except when it has the parity property of
Brinkmann, Crevals, Mélot, Rylands and Steffen (2012) or is one of 24 trees of 8 to 14 nodes. None of these has one.

![what may hang at a spine node, and the 24 trees](figures/lobster_deg4_oneleaf_class.png)

**What it answers.** Their Question 6.2, part 1, asks whether the parity property is the only obstacle for trees with at
most 4 edges per node and at least 26 nodes. For these lobsters: yes, from 15 nodes on. It contains the theorem of 43.3
(at most 3 edges per node); its exceptions with at most 3 edges per node are the five trees listed there. The other
lobsters with at most 4 edges per node, those with two larger branches at a spine node, are open
([`DEG4.md`](src/lobster/DEG4.md), Conjecture).

**Method.** The ring step of Younso (hexagon 2611.01156) and a join at a shared spine node (idea: the degree-four
repository of sparklesviii23; none of its code or data) build long lobsters from a table of 1,943,698 labelled stretches.
Whether the table reaches every lobster of the class is a question about one automaton, settled for all lengths at once
by antichains (De Wulf, Doyen, Henzinger and Raskin 2006).

Proof: [`notes/proofs/lobster_deg4_one_file_B.md`](notes/proofs/lobster_deg4_one_file_B.md) (reader B; own check
passed); first written in [`ALPHA4.md`](src/lobster/ALPHA4.md); referee
[`alpha4_onA.md`](tools/meet/referee/alpha4_onA.md). By hand: the joins, the parity obstruction, the reduction to a finite
check. Machine-only: the table (each row tested from the definition), the finite check (4,862,922 states in reader B's
program; the author's two programs and the referee's agree that nothing is refused), and the 236,456,826 words with at most 27 nodes. The table is in this
repository, with the commands: [`lobster_deg4_table`](notes/proofs/lobster_deg4_table/README.md) (10.9 MB). A smaller table of 14,096 rows does the same work and is checked by one command in a minute
([`small`](src/lobster/deg4/small/README.md)). In Lean ([`lean/Lobster4`](lean/Lobster4/README.md)): the theorem as a statement about
trees (`theorem_43_6_trees`), with the corollary on Question 6.2 and that the 24 trees differ; no `sorry`; the finite parts
by `native_decide`, which trusts the Lean compiler. Ledger rows 362 to 369.

**One more branch pair (Proved, computer-assisted; 29 Dec 2026).** The same holds when the larger of two branches may have 3
leaves on it: at each spine node nothing, one branch with at most 3 leaves on it, or a single leaf and a branch with at most 3
leaves on it. The exceptions are then the parity trees and **30** trees of 8 to 15 nodes (the 24, and six that need the new
pair), and the answer to the question is yes from 16 nodes on.

![the nine things that may hang on a spine node, and the 30 trees](figures/lobster_deg4_nine_letters.png)

Proof: [`lobster_deg4_nine_letters_B.md`](notes/proofs/lobster_deg4_nine_letters_B.md) (reader B; own check passed); first
written in [`ALPHA4_2.md`](src/lobster/ALPHA4_2.md) and [`ALPHA4_3.md`](src/lobster/ALPHA4_3.md); referee
[`alpha4_2_onA.md`](tools/meet/referee/alpha4_2_onA.md). Table: 31,166 labelled stretches (278 KB). Machine-only: the table, the
finite check, the trees of at most 27 nodes. One command: `sh tools/meet/referee/work_alpha4_2_B/run.sh` (15 minutes).
In Lean ([`lean/Lobster4Nine`](lean/Lobster4Nine/README.md)): the theorem as a statement about trees, no `sorry`, with `native_decide`. Ledger rows 367, 382, 388, 392.

### 43.7 Beyond lobsters: every tree within 3 steps of a path, at most 3 edges per node

**Theorem (Proved, computer-assisted; 29 Dec 2026).** Take a tree with at most 3 edges per node that has a path such that
every node is within 3 steps of it. It has an α-labelling, at every size, except when it has the parity property or is one
of five lobsters of 8, 9, 10, 10 and 12 nodes. None of these has one.

![the eleven things that may hang on a spine node](figures/cubic3_eleven_letters.png)

![the five exceptions](figures/cubic3_eleven_exceptions.png)

**What it answers.** For these trees, the half of Question 6.2, part 1, of Brinkmann, Crevals, Mélot, Rylands and Steffen
(2012) about at most 3 edges per node has the answer yes, from 13 nodes on. The class contains all lobsters with at most 3
edges per node (43.3), and the exceptions are the same five: going one step further from the spine adds none.

**Method.** That of 43.6 with the ring step alone (Younso, hexagon 2611.01156), a table of 17,610 labelled stretches, and
antichains (De Wulf, Doyen, Henzinger and Raskin 2006) to settle all lengths at once.

Proof: [`notes/proofs/cubic_three_steps_eleven_B.md`](notes/proofs/cubic_three_steps_eleven_B.md) (reader B; own check
passed); first written in [`THREE_STEPS.md`](src/cubic3/THREE_STEPS.md) and [`K.md`](src/cubic3/k/K.md); referee
[`three_steps_k_onA.md`](tools/meet/referee/three_steps_k_onA.md). By hand: the words, the ring join, the parity trees, the
reduction to a finite check. Machine-only: the table ([`rows11.txt.xz`](src/cubic3/k/rows11.txt.xz), 147 KB, each row tested
from the definition), the finite check (404,660 states) and the 368,386 trees of 2 to 22 nodes. One command:
`sh tools/meet/referee/work_three_steps_k_B/run.sh` (3 minutes). Ledger rows 375, 379, 383.

**First form, the same day.** Without the full fork (a branch that splits in two, each half splitting in two again) at a
node of the path: [`cubic_three_steps_one_file_B.md`](notes/proofs/cubic_three_steps_one_file_B.md), 11,610 stretches, ledger
rows 370 to 374.

**In Lean: the theorem above, all of it** ([`lean/ThreeSteps`](lean/ThreeSteps/README.md), on the 17,610-row table). It is a
statement about trees (`theorem_43_7_trees`), with no `sorry`: a tree with at most 3 edges per node that has a path from a
leaf to a leaf with every node within 3 steps of it has an α-labelling exactly when it does not have the parity property and
is not one of the 5 listed trees; from 13 nodes on the parity property is the only obstacle (`question_6_2`). The 5 trees
are in the class, have no α-labelling and are all different. The one-node tree has no two leaves and is outside the Lean
class. It uses `native_decide`, so it trusts the Lean compiler as well as the kernel.

**Both spine ends on chosen places, for the four deepest branches (Proved, computer-assisted; 30 Dec 2026).** Take a spine that carries at every node one of these: a leg of 3 nodes (d), or a node with two arms of 1 and 2 nodes (g),
of 2 and 2 nodes (i), or of 2 nodes and of a node with two leaves (j), with at least 22 nodes in all. Then there is an α-labelling with the first spine node on place p of its side and the last on place q of its side, whenever both places exist,
the smaller of p, q is at most 4, the larger is at least 5 if the smaller is 0, and p ≠ q if the two ends are on one side; and the same counted from the tops. No exceptions. This is the statement on which
43.8 to 43.10 rest for lobsters (43.4, Statement D), for a first class that goes 3 steps deep; carrying 43.8 to 43.10 over to it is not done.

![the four branches and one labelling](figures/ends11.png)

Method: Kotzig's joining rule, with blocks taken from both ends of the spine. By hand: the reduction and why the search covers every length. By machine, two separate programs each: the closure of the search for all 65 pairs of places, and
2,956,846 labellings of the trees with 22 to 43 nodes. Proof: [`ends11_B_30dec.md`](notes/proofs/ends11_B_30dec.md); referee [`ends11_A.md`](tools/meet/referee/ends11_A.md), who found and mended a gap in the first version
([`ENDS11.md`](src/cubic3/ENDS11.md)).

### 43.8 Spines that branch any number of times: one heavy stretch at each junction

**Theorem (Proved, computer-assisted; 29 Dec 2026).** Take a tree with at most 3 edges per node whose spine may itself branch,
any number of times. A *junction* is a spine node with three neighbours on the spine; a *stretch* is the piece of lobster from a
junction to the next junction or to a free end. Every stretch has at least 75 nodes and is mixed: no three bare spine nodes in a
row, and no 8 spine nodes in a row that each carry a leaf or a branch with two leaves, or that are in turn bare and with a leg of
2 nodes. Suppose each junction can choose one of its stretches and, in another direction, everything on that side (a branch), so
that the stretch has at least 22 nodes more than the branch; a stretch chosen from both its ends must have at least as many nodes
as both branches together, plus 44. Then the tree has an α-labelling.

![the chosen stretches, and the order in which the pieces are stacked](figures/long_arms4_orient.png)

*Example.* An H: a middle stretch of 80 nodes and at each end arms of 300 and 100 nodes. Each junction chooses its long arm.

**Why it matters.** The constants do not depend on the number of junctions, the stretches have free lengths, and such trees lie
within no fixed distance of a path. The labelling is written down by a rule, without a search for the order of the pieces.

**Method and prior work.** Statement D (43.4) labels the long pieces; Kotzig's joining rule (1973) stacks them, with one edge
that skips a piece. Trees with α-labellings and many long arms are known when the arms match in size (Barrientos and Minion 2016;
Barrientos 2025); here the lengths are free.

**The ends need no heavy stretch (Proved, computer-assisted; 29 Dec 2026).** An *end junction* has two stretches (its arms) that
run to free ends. End junctions may be exempt from the choice above, and nothing is then asked of their arms beyond the 75 nodes
and the mixing asked of every stretch, provided that (i) where the third stretch of an exempt junction is chosen by the junction
at its other end, it has at least 100 nodes more than the branch chosen there, and (ii) if two or more are exempt, some free end
of the tree lies neither on their arms nor in a chosen branch. Example: one junction with three equal arms of 75 nodes.
Theorem D of [`long_arms_short_B_29dec.md`](notes/proofs/long_arms_short_B_29dec.md).

**Open.** Many balanced junctions, where no stretch outweighs either other branch by 22 (see 43.9 and 43.10); short
stretches; stretches that are not mixed; bare paths.

Proof: [`long_arms_4_B_29dec.md`](notes/proofs/long_arms_4_B_29dec.md) (reader B; own check passed; it needs only Statement D);
first written in [`LONG_ARMS_4.md`](src/lobster/LONG_ARMS_4.md); referee
[`long_arms_4_onA.md`](tools/meet/referee/long_arms_4_onA.md). By hand: everything except Statement D. Checks: 240, 1,500 and 980
random trees by three programs, to 30 junctions and 99,847 nodes. One command: `sh notes/proofs/check_long_arms_4_B/run.sh`
(about 10 minutes). Ledger rows 389 to 391.

### 43.9 Three long arms at one node, of any lengths, and arms on arms

**Theorem (Proved, computer-assisted; 29 Dec 2026).** Join three lobster arms at one node: at most 3 edges per node, and in each
arm no three bare spine nodes in a row. If two of them are *long* and the third is a mixed stretch of at least 26 nodes, the
tree has an α-labelling. **There is no condition on how the three lengths compare**, so equal arms are included. An arm is long
if, for example, it has at least 96 nodes, does not begin with two bare spine nodes, and has no three spine nodes in a row that
each carry a leaf or a branch with two leaves, or that are in turn bare and with a leg of 2 nodes. (The exact condition, which
asks less, and "mixed" are in the proof file, §0 and §1.)

![one join with a real labelling](figures/long_arms_graft.png)

![the two orders in which three arms are stacked](figures/long_arms2_orders.png)

**Shorter arms (Proved, computer-assisted; 29 Dec 2026).** It is enough that, with no three bare spine nodes in a row, one arm
is a mixed stretch of at least 26 nodes *after its first 6 spine nodes* (so 34 nodes can do), and the other two are mixed
stretches of at least 26 nodes. Here *mixed* only means: apart from the first three and the last three spine nodes, they do not
all carry a leaf or a branch with two leaves, and are not in turn bare and with a leg of 2 nodes. The three lengths are again not
compared. Theorem A of [`long_arms_short_B_29dec.md`](notes/proofs/long_arms_short_B_29dec.md) (reader B; own check passed);
first written in [`LONG_ARMS_SHORT.md`](src/lobster/LONG_ARMS_SHORT.md) and
[`LONG_ARMS_4_ENDS.md`](src/lobster/LONG_ARMS_4_ENDS.md); referees
[`long_arms_short_A.md`](tools/meet/referee/long_arms_short_A.md) and
[`long_arms_short_B_A.md`](tools/meet/referee/long_arms_short_B_A.md) (the statements as they now stand). By hand: everything
except Statement D and a table of 210 starts. One command: `sh notes/proofs/check_long_arms_short_B/run.sh` (about 10 minutes).
Ledger rows 421, 425.

**Arms on arms, to any depth.** The proof gives rules that build further: such trees can be used as arms again, under conditions
on node counts written in the proof file; and any tree with a graceful labelling that puts 0 on a node can be hung on at that
node (the tree is then graceful).

**Against 43.8.** 43.8 takes any number of junctions, but each needs a heavy stretch; here one junction needs none. For many
junctions without a heavy stretch see 43.10.

**Method and prior work.** Kotzig's joining rule (1973) stacks the pieces, with one edge that skips a piece; Statement D (43.4)
labels them. Trees with α-labellings and many long arms are known when the arms match in size (Barrientos and Minion 2016;
Barrientos 2025). Pakpahan, Mursidah, Novitasari and Sugeng (2017) state that three caterpillars joined at a node are graceful;
the labelling they give needs a condition on the sizes.

Proof: [`long_arms_B_29dec.md`](notes/proofs/long_arms_B_29dec.md) (reader B; own check passed); first written in
[`LONG_ARMS.md`](src/lobster/LONG_ARMS.md) and [`LONG_ARMS_2.md`](src/lobster/LONG_ARMS_2.md); referees
[`long_arms_onA.md`](tools/meet/referee/long_arms_onA.md) and
[`long_arms_2_onA.md`](tools/meet/referee/long_arms_2_onA.md). By hand: everything except Statement D. One command:
`sh notes/proofs/check_long_arms_B/run.sh` (about an hour). Ledger rows 376 to 378, 381, 399.

### 43.10 Balanced junctions, to any depth

**Theorem (Proved, computer-assisted; 29 Dec 2026).** Take a tree with at most 3 edges per node, built by joining long lobster
stretches three at a time, the joins stacked to **any height** H. At each junction two branches hang below one *parent stretch*; the
parent stretch of the top junction has its other end free. The other stretches with a free end are the *end stretches*; let ℓ be the
fewest nodes on one of them (the top parent stretch is not counted). Suppose:

1. the two branches below each junction are comparable: the bigger has at most 2.9 times the nodes of the smaller;
2. the stretch above a junction (its parent stretch) is short: at most ℓ/(100·8^H) nodes, and at least 8 times as many as the
   next parent stretch above it;
3. the stretches are mixed and even: no three bare spine nodes in a row; no 15 spine nodes in a row that each carry a leaf or a
   branch with two leaves, or that are in turn bare and with a leg of 2 nodes; and the two colours never differ by more than e
   in any initial part of a stretch;
4. every parent stretch has at least 2^H (320e + 1200) nodes.

Then the tree has an α-labelling.

![the rule that joins two branches](figures/long_arms6_rule.png)

**Why it matters.** 43.8 asks each junction for a stretch that outweighs a whole branch, and 43.9 does one balanced junction. Here
every junction may be balanced and there may be any number of them. The proof is one rule that repeats itself: if a branch can
have its root on top with an open gap above it, so can the branch one level up. Only the lengths matter for the rule; a rounding
step then gives the real tree.

**Second theorem (Proved, computer-assisted; 29 Dec 2026): sizes free of the height.** Let S and B be the node counts of the smaller
and the bigger branch at a junction, and W the most nodes on a parent stretch. If at every junction B − S ≥ 6W and
B ≤ 2S − 10W (and B ≤ 1.5S − 6W when the smaller branch is an end stretch), then 1 and 2 above can be replaced by: parent stretches
have at most ℓ/100 nodes, and each at least 4 times as many as the next one above it. The reason is a picture: each of the four
ways of ordering two branches leaves small holes in the places the root can take, and when the lengths differ a little, the
holes of one order are filled by another.

![the four orders at one junction, and what each leaves out](figures/long_arms10_rows.png)

**Third theorem (Proved, computer-assisted; 29 Dec 2026): equal or nearly equal branches, sizes free of the height.** With S, B, W as
above, let every junction be of one of two kinds: *different*, 50W ≤ B − S ≤ S/4; or *nearly equal*, B − S < 50W, where each of its
two branches is an end stretch or a junction of the first kind. If parent stretches have at most ℓ/400 nodes, each at least 4 times
as many as the next one above it, and at least 2^H (400e + 1500), and the stretches are mixed and even as in 3, then the tree has an
α-labelling. The new step: an end stretch cut in **three** pieces can have its root at every place except near its two ends, so
the hole at the middle, which kept equal branches apart, is gone.

![an end stretch in three pieces, root on top at the middle](figures/long_arms12_three.png)

**The top node (Proved, computer-assisted; 29 Dec 2026).** Three branches as in the first theorem, each of height at most H and at
least one of them a junction, may be joined at one new node, **whatever their relative sizes**, and no short stretch is needed there:
the tree has an α-labelling, if condition 4 is read with 2^(H+1) for 2^H (ℓ and the longest parent stretch are then taken over all
three branches). The new node has no length, so nothing in the three branches has to move. The size conditions cannot simply be
dropped: three legs of 2 nodes at one node (7 nodes) have no α-labelling.

![the top junction](figures/what_stops_top.png)

**Lopsided junctions (Proved, computer-assisted; 30 Dec 2026).** In the first theorem, and in the top node over such branches, some
junctions may be lopsided: one branch a single end stretch S, the other a junction B over two end stretches X > Y. There the 2.9 is not
asked, and **nothing bounds how many times B outweighs S**. With v the nodes of the stretch between the two junctions, what is asked
instead is S + 5v ≤ X − Y ≤ Y − 2S − 6v and Y ≥ 4S + 12v. The new step: S, with its joining stretch, is slipped *inside* B's block, just
above B's root, and every edge of B it pushes on has room to give way.

![a lopsided junction, a real tree of 67 nodes, and its linear diagram](figures/long_arms15_example.png)

**Size.** The trees are very large: for H = 3 and e = 5 the parent stretches have at least 22,400 nodes and the end stretches
about 10^11 in the first theorem. In the second and third the smallest trees still grow with H, more slowly. A tree of
height 2 at the third theorem's own size, 51,087,213 nodes, was labelled by the proof's rule and tested from the definition.

**Lopsided junctions above one another (Proved, computer-assisted; 30 Dec 2026).** Lopsided junctions may be stacked, any number of them.
The big side of each is then a *stack* (one end stretch, or a junction of two, with any number of lopsided junctions above it) or a balanced
junction of two stacks with lopsided junctions above it. With ℓ the fewest nodes on an end stretch that is not a small S, what is asked is:
each S has at most ℓ/(100·8^H) nodes, at most ℓ/(300·8^H) when there is a top node; the small stretches at least halve going up; the
conditions of the first theorem hold (with ℓ there taken over all end stretches, the small S included), the 2.9 only at unmarked junctions, with 400e + 1500 in place of 320e + 1200. Nothing bounds how many
times a big side outweighs its S. The step past the single case: the big side may be put upside down, so S always has a place inside it.

![a stack of lopsided junctions, a real 28-node tree of that shape, and its linear diagram](figures/long_arms16_example.png)

**Open.** The top node over branches of the second and third theorems (likely the same argument; not written). Without the 8^H: a
nearly equal junction directly over another nearly equal one, and B − S between S/4 and the range of the second theorem. Parent stretches as long as what is below them; junctions neither balanced (here) nor with a heavy stretch (43.8);
stretches that are not mixed; bare paths.

**Method and prior work.** Kotzig's joining rule (1973), with edges that skip pieces; Statement D (43.4) labels the pieces.
Known trees with many long arms and an α-labelling have arms that match in size (Barrientos and Minion 2016; Barrientos 2025).

Proof: [`long_arms_8_B_29dec.md`](notes/proofs/long_arms_8_B_29dec.md) (reader B; own check passed); first written in
[`LONG_ARMS_8.md`](src/lobster/LONG_ARMS_8.md); referee [`long_arms_7_A.md`](tools/meet/referee/long_arms_7_A.md), Verdict 1, and a
further reading of both theorems, told to break them, that found no gap: [`long_arms_8_C.md`](tools/meet/referee/long_arms_8_C.md).
By hand: everything except Statement D. Checks: the rule and the rounding at the theorem's own sizes by two programs; whole trees
only at smaller sizes than the theorem asks (heights 1 and 2, to 474,742 nodes). The second theorem is §7 of the same proof file;
first written in [`LONG_ARMS_10.md`](src/lobster/LONG_ARMS_10.md), referee's Verdict 3. The third:
[`long_arms_12_B_29dec.md`](notes/proofs/long_arms_12_B_29dec.md) (reader B; own check passed), first written in
[`LONG_ARMS_12.md`](src/lobster/LONG_ARMS_12.md), referee [`long_arms_12_A.md`](tools/meet/referee/long_arms_12_A.md); `sh notes/proofs/check_long_arms_12_B/run.sh`
(20 minutes; `run.sh big` for the large tree, 10 minutes and 1 GB), rows 420, 422, 428. The top node:
[`top_junction_B_29dec.md`](notes/proofs/top_junction_B_29dec.md) (reader B; own check passed, whole trees to 385,309 nodes, below the
theorem's sizes), first written in [`WHAT_STOPS.md`](src/lobster/WHAT_STOPS.md) §1, referee
[`what_stops_A.md`](tools/meet/referee/what_stops_A.md); `sh notes/proofs/check_top_junction_B/run.sh`; rows 423, 424, 429. Lopsided junctions:
[`long_arms_15_B_29dec.md`](notes/proofs/long_arms_15_B_29dec.md) (reader B; own check passed: the stacking at the theorem's sizes, whole trees
only far below them, to 301,981 nodes, against at least 311 million on one end stretch), first written in
[`LONG_ARMS_15.md`](src/lobster/LONG_ARMS_15.md), referee [`long_arms_15_A.md`](tools/meet/referee/long_arms_15_A.md);
`sh notes/proofs/check_long_arms_15_B/run.sh` (40 minutes); rows 442, 447. Stacked lopsided junctions:
[`long_arms_16_B_30dec.md`](notes/proofs/long_arms_16_B_30dec.md) (reader B; own check passed: the rows at the theorem's size ratios, whole
trees only far below its sizes, to 608,213 nodes), first written in [`LONG_ARMS_16.md`](src/lobster/LONG_ARMS_16.md), referee
[`long_arms_16_A.md`](tools/meet/referee/long_arms_16_A.md); `sh notes/proofs/check_long_arms_16_B/run.sh` (20 minutes). Commands for the first two:
`sh notes/proofs/check_long_arms_8_B/run.sh` (about 15 minutes) and `run2.sh` beside it. Ledger rows 402, 406, 410 to 418.

*Reading (30 Dec 2026):* the later pages of 43.8 to 43.10 have had a [deciding read by the stronger model](tools/meet/referee/deciding_43_later.md): no gap; Statement D (43.4) was not re-examined in it.

### 43.11 Small trees of any shape on a long stretch

**Theorem (Proved, computer-assisted; 30 Dec 2026).** Take a lobster stretch with at most 3 edges per node, and let some of its spine
nodes belong to other trees, the *guests*: **any** trees that have an α-labelling, joined at **any** of their nodes, with nodes of any
degree. Let M be the most nodes in a guest. If between two guests, before the first and after the last there are at least
max(67, 3M + 16) nodes of ordinary stretch, mixed as in 43.8, then the whole tree has an α-labelling. (When M is 12 or more, two
neighbouring guests that are both joined deep inside need about twice that between them; proof file, §2.) The two spine ends can stand
on chosen places near the ends of their sides, or the last one almost anywhere above the guests.

*Example.* Five stars with 9 leaves, hung by any node on a stretch with 67 nodes between neighbours and at both ends.

![the pieces stacked, and one real tree of 30 nodes with its linear diagram](figures/guests_B.png)

**With junctions (Proved, computer-assisted; 30 Dec 2026).** The theorem of 43.8 holds with guests on its stretches, if a chosen stretch
is free of guests for 3|B| + 2 max(67, 3M + 16) + 50 nodes from its junction, |B| the nodes of the branch it outweighs, and is long enough
where it is chosen from both ends (proof file, §5).

**Why it matters.** Everything before this in §43 has at most 3 edges per node and a short list of twigs. Here the hung trees are of any
shape, down to a few nodes, and there may be any number of them; the price is the distance between them.

**Method and prior work.** A guest is rigid; the runs on its two sides put their ends where it needs them (Statement D, 43.4), and
Kotzig's joining rule (1973, Lemma 5) stacks the pieces. Nearest results: Kotzig 1973, Theorem 6 (a long enough path added to any
tree), and Barrientos and Minion 2016 (α-trees of matching sizes). Unread: Barrientos 2020 on α-graphs with pendent paths.

**A larger tree on every end stretch (Proved, computer-assisted; 30 Dec 2026).** In the three theorems of 43.10, and with the top node over
them, every end stretch may end in a *tip*: any tree with an α-labelling in which the joining node is within 4 places of an end of its side,
with at most 9/10 as many nodes as the stretch and its two sides differing by at most d, a number fixed in advance. The parent stretches
must be longer in proportion to d (exact numbers in the proof file, §1). Method: the tip travels as one block with the cut parts of its
stretch. Open here: a tip as large as its stretch; the proof file's §7 shows that three parts are not enough in the small cases tried.

![the orders of the blocks, and one real tree of 18 nodes](figures/tips_B.png)

Proof: [`tips_B_29dec.md`](notes/proofs/tips_B_29dec.md) (reader B; own check passed), first written in
[`GUESTS.md`](src/lobster/GUESTS.md), third part; referee [`guests_tips_A.md`](tools/meet/referee/guests_tips_A.md). By hand: everything
except Statement D. `sh notes/proofs/check_tips_B/run.sh` (about 12 minutes). Ledger row 452.

**Open.** Guests closer together; guests in the middle of stretches under the many balanced junctions of 43.10.

Proof: [`guests_B_29dec.md`](notes/proofs/guests_B_29dec.md) (reader B; own check passed); first written in
[`GUESTS.md`](src/lobster/GUESTS.md), first part; referee [`guests_A.md`](tools/meet/referee/guests_A.md). By hand: everything except
Statement D. Checks: 1,130 whole trees to 78,046 nodes, 0 wrong, and other trees by two further programs. One command:
`sh notes/proofs/check_guests_B/run.sh` (about 12 minutes). Ledger rows 436, 440, 443.

### 43.12 Deeper branches in the forked trees of 43.8 to 43.10

**Theorem (Proved; computer-assisted; 30 Dec 2026).** The theorems of 43.8, 43.9 and 43.10 (first, second, third theorem and the top node) also hold when stretches are made of the four deeper branches of 43.7 (d: a leg of 3 nodes; g: a node with arms of 1 and 2 nodes; i: arms of 2 and 2; j: a 2-node arm and a node with two leaves), one kind per stretch, old and new stretches in one tree.
43.10 keeps every constant. In 43.8 and 43.9 a chosen deep stretch has to begin, at its junction, with d or g, or to meet a count of colours.

![stacking at a junction, and the two small facts behind the condition](figures/bricks11_B.png)

* **Why the condition:** a bare node in front of i or of j has no α-labelling (7 and 8 nodes). Whether the theorems fail without the condition is not known.
* **Rests on:** Statement D (43.4), both spine ends for d, g, i, j (end of 43.7), and a small exhaustive table; the rest is by hand.
* **Proof:** [`bricks11_B_30dec.md`](notes/proofs/bricks11_B_30dec.md) (reader B; `sh notes/proofs/check_bricks11_B/run.sh`; 807 whole trees to 415,081 nodes, those for 43.10 with relaxed sizes); first writer [`BRICKS11.md`](src/cubic3/BRICKS11.md); referee [`bricks11_A.md`](tools/meet/referee/bricks11_A.md).
* **Not covered:** the lopsided junctions of 43.10; the addendum of 43.8 on ends.

## 44. Graceful trees obtained by joining at a chosen node

**Theorem (Proved; 26 Dec 2026).** Let A be a caterpillar with at most 3 edges at every node from the classes of §42
(no three two-neighbour spine nodes in a row; at least 14,000 nodes, or at least 16 with the balance condition of
§42), x any node of A other than its only node with exactly two neighbours (if it has only one), and s the number of
nodes of A with the colour of x. Join x by one new edge to any node y of any graceful tree B with |B| ≤ 2s. The new
tree is graceful. If B has an α-labelling in which y's colour has at most s nodes, the new tree has an α-labelling.

**Corollaries (Proved).** The step can be repeated: rows of such caterpillars with equal sides, sizes never
decreasing, each joined to the one before by any edge, have α-labellings (Theorem 2 (i) of the proof file). If a tree
has equal sides and every node can be given every number its side allows in an α-labelling, every tree with a perfect
matching that contracts to it has the same property (Theorem 5). A smallest tree that is not graceful has no edge
cutting off such a caterpillar with about 3/5 of the nodes.

![a 40-node tree built by joining](figures/new_trees_join.png)

**Method and credit.** The joining rule is Classical (Kotzig 1973, Lemma 5; with B only graceful, Chen, Lu and Yeh
1997, Theorem 1). Doubling is Broersma and Hoede 1999; that it keeps α-labellings is Luiz 2018 (Theorem 4.13), and
Theorem 5 is a short corollary of Luiz (pp. 67–68). Added here: the supply of places. §42 says a chosen node can
take the number the rule asks for.

**Prior work.** Not found in Lapierre and McGuinness 2015, Barrientos and Minion 2019, Broersma and Hoede 1999,
or Sethuraman and Murugan 2016, as read (the nearest statement read: Shan and Zhong 2026, Theorem 2, a path joined by its
end). Unread: Luiz, Campos and Richter 2019, "On α-labellings of lobsters and trees with a perfect matching".

Proof: [`notes/proofs/new_trees_B_26dec.md`](notes/proofs/new_trees_B_26dec.md) (reader B; check in
`notes/proofs/check_new_trees/`); first writer
[`notes/new_trees_from_placement_26dec.md`](notes/new_trees_from_placement_26dec.md); referee
[`new_trees_A.md`](tools/meet/referee/new_trees_A.md) (112,730 (node, place) requests on all such caterpillars of 16
and 17 nodes and samples at 18 and 24, each joined at |B| = 2s, 2s + 1 and in α form, 0 wrong). No step of the proof
file is machine-only; the theorems of §42 it cites are computer-assisted. Ledger rows 310 to 312, 322, 323.

**Stronger forms (Proved; 26 Dec 2026).** Here a lobster means one of §43.1: every spine node bare, with one leaf,
or with one leg of 2 nodes, no three bare spine nodes in a row, at least 19 nodes. Rows may shrink when a piece hangs
by both spine ends (Theorem 2 (ii)). Such a lobster, under condition (M) of the proof file, may stand between a
caterpillar and a graceful tree much smaller than itself (Theorem 3). Lobsters hung by a spine end, with an exact
table of exceptions by n mod 8 (Theorem 4). A lobster between an α-labelled tree and a graceful tree, by §43.2
(Theorem 6). Second referee: [`new_trees_onB.md`](tools/meet/referee/new_trees_onB.md) (Lemma 4 against every word
of 19 to 40 nodes; Theorem 4's table against all 22,415,201 words of 19 to 30 nodes; 600, 2,400 and 951 trees built
for Theorems 2 (ii), 3 and 6; two wording repairs). The trees of Theorem 4 are not among those of Lapierre and
McGuinness 2015 (all nine pages read by the referee). Further credit for the joining rule: Van Bussel 2000,
Theorem 3.5. Ledger row 327.

**Fails** at 15 nodes (complete search, one program): "every node of every tree can get a number at distance 0 or 1
from an end of the line in some graceful labelling". A node joined to the centres of two stars with 9 and 3 leaves
needs distance 2. **Observation**: it holds for all trees on n ≤ 14 nodes (53 of 72,139 (tree, node) pairs need
distance 1). **Observation**: a node joined to the centres of two stars, any sizes, always gets a number at distance
at most 3, up to 117 nodes (`src/enddist/twostars.cpp`; an independent complete search agrees to 17 nodes). From 29
nodes on the worst distance is 0, 1, 2, 3 as n leaves 1, 2, 3, 0 on division by 4.

### 44.1 Three long legs on any tree with a 0

**Theorem (Proved; 30 Dec 2026).** Let a < b and b + 6 ≤ c ≤ 2a − 5. Let H be any tree with a graceful labelling that gives the node w the number 0. Hang three legs of a, b and c nodes at w. The new tree is graceful.

**Corollaries (Proved).** A spider with six legs is graceful if its legs split into two such triples (smallest: legs 12, 13, 19 twice, 89 nodes). A smallest tree that is not graceful is never such an H with three such legs hung at w.

![legs of 12, 13 and 19 nodes](figures/three_legs_B.png)

* **Method:** the three legs with their centre get an α-labelling with the centre on 0, by Kotzig's stacking (1973): cut two of the legs once, stack the six pieces, and five numbers have to fit. The joining is Lemma 2.1 of Huang, Kotzig and Rosa 1982. By hand throughout; nothing is machine-only.
* **Known, and more:** Sato, [*Rooted three-arm α-labelings and graceful six- and seven-arm spiders*](https://zenodo.org/records/24315259) (18 Nov 2026; preprint, computer-assisted, with Lean), already has an α-labelling with the centre on 0 for every three legs with a longest leg of at least 7 nodes, and from it every spider with six or seven legs is graceful; [the repository](https://github.com/stksk310/graceful-spider) goes on to eleven legs. With the joining lemma that theorem contains the one above. What is ours is a short proof by hand of a special case.
  Our own machine proof of the full three-leg statement (all but twelve small triples), found without knowing Sato's and by another method, is in [`THREELEGS.md`](src/largetrees/THREELEGS.md); a referee's separate program agrees, and finds the same twelve as Sato.
* **With an outside theorem:** Panpa, Imnang and Wasuanankul 2025 (Theorem 3.2: every spider with three legs has a graceful labelling with the centre on 0; known to us from our notes) lets the other three legs of the spider be arbitrary, for example 1, 1, 1, 12, 13, 19 (48 nodes). They settle all spiders with at most five legs.
  Related: Dumitru and Nacu, [arXiv 2607.12597](https://arxiv.org/abs/2607.12597), Proposition 3.8 (six legs follow if every five-leg spider has a graceful labelling with the centre on 0).
* **Limits:** three legs of 4 nodes have no α-labelling with the centre on 0, so nearly equal legs need something else.
* **Proof:** [`three_legs_B_30dec.md`](notes/proofs/three_legs_B_30dec.md) (reader B; `sh notes/proofs/check_three_legs_B/run.sh`, 15 s: all 457,310 triples with a ≤ 150); first writer [`FEWLEAVES.md`](src/largetrees/FEWLEAVES.md); referee [`fewleaves_A.md`](tools/meet/referee/fewleaves_A.md).

## 45. Every tree is graceful modulo 6 and modulo 7

![a tree with a piece cut off and put back, and its linear diagram](figures/gracious6_B.png)

**Theorem (Proved; 30 Dec 2026).** Let k = 6 or 7. Every tree is k-gracious: its nodes can be numbered with remainders modulo k so that the numbers contain each
remainder as often as 0, 1, ..., m do and the lengths (upper colour minus lower colour) as often as 1, 2, ..., m do, m being the number of edges.
Using the method of Grannell, Griggs and Holroyd ([*Modular gracious labellings of trees*](https://doi.org/10.1016/S0012-365X(00)00318-6),
Discrete Math. 231, 2001), who proved it modulo 2, 3, 4 and 5: detach a piece that uses every remainder equally often, label what is left, put the piece back.

* The lists have 109 pieces (k = 6) and 236 pieces (k = 7). That every tree with at least k edges contains one is a written argument for every size; two separate programs confirm that half
  (one with the first, longer lists of 2,301 and 1,943 pieces). **Machine-only:** the 519 and 1,148 labellings of these pieces, checked by more than one program.
* **Modulo every k**, for large trees: section 46.
* For k more than twice the number of edges, k-gracious is gracious (their Proposition 1), so no fixed k gives the conjecture.

Proof: [`gracious6_B_30dec.md`](notes/proofs/gracious6_B_30dec.md) (reader B, check in `notes/proofs/check_gracious6_B/`); first writer
[`src/gracious/WRITEUP.md`](src/gracious/WRITEUP.md); referee [`gracious6_A.md`](tools/meet/referee/gracious6_A.md). Ledger rows 484, 489, 491, 494.

## 46. For each k, "every tree is k-gracious" is a finite check

**Theorem (Proved; 30 Dec 2026).** Let k ≥ 2, and let T be a tree with m edges and at most c leaves at every node, where **m ≥ max(5·10⁴·k·ln(32k²), 144·c·k·ln(8k²))**. Then T is k-gracious (section 45), and T is A-cordial for every abelian group A with k elements.
(For groups that are a product of 85 or more cyclic groups the size has a third term; see the file.)

**Corollary.** A smallest tree that is not k-gracious, or not A-cordial, has fewer edges than this with c = k − 1: about 3.1·10⁶ for k = 8. So for each k, and each A, "all trees" is a finite check.

![five leaves added at once, mod 5](figures/add_leaves.png)

* **Method:** number most of the tree at random and keep separate nodes free; place the small excess one by one; fill the rest in blocks of k free nodes. The picture is one block: if k nodes of one colour have numbers adding to 0 mod k, then k new leaves can be hung on them (M. Hall 1952);
  such blocks exist by Erdős, Ginzburg and Ziv 1961. Where leaves are few, the free nodes have two neighbours, which are given the same number, or numbers one step apart. By hand throughout, no Fourier analysis.
* **Proof:** [`short_B_30dec.md`](notes/proofs/short_B_30dec.md) (reader B; check in `notes/proofs/check_short_B/`, at the theorem's own size); first writer [`BOUND.md`](src/gracious/BOUND.md), sections 8 and 9;
  referees [section 8](tools/meet/referee/bound_sec8.md), [section 9](tools/meet/referee/bound_sec9new.md), [the final text](tools/meet/referee/bound_short.md).
* **Related work:** as listed below. For k much larger than the largest degree, Müyesser and Pokrovskiy ([arXiv 2509.05280](https://arxiv.org/abs/2509.05280), section 6) say that their methods confirm Hovey's conjecture (sums mod k), without a written proof.
* **What it does not reach:** the conjecture is about k above twice the number of edges; here k is at most about m / ln m, and that only when the leaves at a node are bounded.

### 46.0 All large trees, with no condition

**Theorem (Proved; 30 Dec 2026).** For every finite abelian group A with k elements there is a size, of the order k³ ln k, from which on **every** tree is A-cordial; for A = Z_k it is also k-gracious. For k = 8 the size is 5.5·10⁷ edges.

**Corollary (Proved).** For every abelian group A, all but finitely many trees are A-cordial. This is Conjecture 6.3 of [Erickson and others 2022](https://arxiv.org/abs/2211.10044), who proved it for Z₂×Z₂ (exactly the paths of 4 and 5 nodes fail).

![inner nodes on 0](figures/inner_zero.png)

**Theorem (Proved; 30 Dec 2026).** There is a constant C such that every tree with at least C·k·ln k nodes that are **not leaves** (k ≥ 2) is A-cordial for every abelian group A with k elements, and k-gracious, however its leaves are arranged. So from the order **k² ln k** nodes on, every tree is.

* **Method:** one leaf per parent is kept for the small corrections; all other leaves are numbered in blocks of k by theorems of Hall and of Erdős, Ginzburg and Ziv, and a block uses every value once, so large bunches never matter. This one proof gives the corollary above on its own.
* **Proof:** [`smaller_B_30dec.md`](notes/proofs/smaller_B_30dec.md) (reader B; `sh notes/proofs/check_smaller_B/run.sh`; no computation in the proof); first writer [`SMALLER.md`](src/alltrees/SMALLER.md); referee [`smaller_A.md`](tools/meet/referee/smaller_A.md). The case of few parents of leaves has a shorter proof, section 4 of the [paper draft](paper/cordial/draft.md) ([referee A](tools/meet/referee/section4_gadget_A.md), [second reader](tools/meet/referee/section4_gadget_B.md)); with it C is the same for all groups (the longer version needs one more ln k when A has many cyclic factors). The constants are explicit and large: it gives a smaller size than k³ ln k only from k = 1359 on.
* **Where it stops:** trees with few inner nodes and fewer than about k leaves at each.

![one leaf per parent, the others in blocks](figures/smaller_B.png)

Both theorems:

* **Checked in Lean, whole and with nothing assumed** (30 Dec 2026): the corollary, `Cordial.conjecture_6_3` in [`lean/Cordial/`](lean/Cordial), about 5,400 lines in all, no `sorry`, only Lean's three standard axioms; built twice in separate containers and replayed by Lean's own checker. A second statement of the theorem, written without the first writer's definitions, follows from it ([`SecondStatement.lean`](lean/Cordial/SecondStatement.lean)). The k-gracious statement too: `Cordial.all_large_trees_gracious`, for every k. The sizes there are far larger than the ones here ([`STATEMENTS.md`](lean/STATEMENTS.md)).
* **Method:** by the theorem above, a huge tree is good unless a fixed share of its edges are leaves at one node. Then k of these leaves at a time can be taken off (the standard reduction: Hovey 1991) and the rest is again a tree that is not good. After about ln m such rounds little is left, so the tree has very few inner nodes; and then 0 on every inner node works (the picture).
* **Proof:** [`alltrees_B_30dec.md`](notes/proofs/alltrees_B_30dec.md) (reader B; `sh notes/proofs/check_alltrees_B/run.sh`), resting on [`short_B_30dec.md`](notes/proofs/short_B_30dec.md); first writer [`ALLTREES.md`](src/alltrees/ALLTREES.md); referees [`alltrees_A.md`](tools/meet/referee/alltrees_A.md) and, for both files the result rests on, [`cordial_deciding.md`](tools/meet/referee/cordial_deciding.md).
* **Related work:** [Cichacz, Krupińska and Woźniak 2025](https://arxiv.org/abs/2507.15083) write that the conjecture is not true for general trees; their trees have exactly |A| nodes, so for each A there are finitely many, and there is no conflict (section 0 of the proof). Hovey's conjecture (Z_k, no exceptions at all) is known for k ≤ 7 and stays a finite check for each larger k.
* **What it does not reach:** the size of the tree is far above k; graceful labellings need k above it.

**Conjecture.** Every tree with at least |A| + 2 nodes is A-cordial.

* **Evidence:** all trees with n ≤ 23 nodes for Z₂³, Z₄×Z₂, Z₃×Z₃, n ≤ 22 for Z₆×Z₂, Z₂⁴, Z₄×Z₄, Z₄×Z₂×Z₂, Z₈×Z₂, n ≤ 14 for Z₂×Z₂: every failing tree has |A| − 1, |A| or |A| + 1 nodes. Two programs agree on every failure ([`EXCEPTIONS.md`](src/alltrees/EXCEPTIONS.md)). For cyclic groups Hovey's conjecture says more: no tree fails.
* **Sharp if true** for each of these nine groups: each has a failing tree with |A| + 1 nodes, two stars joined through one node (for Z₂×Z₂ it is the path of 5 nodes).

![failing trees](src/alltrees/fig_exceptions.png)

### 46.1 With a limit on the edges at each node: a fixed number of uses

**Theorem (Proved; 30 Dec 2026).** For every Δ there is a number C such that, for every k ≥ 2, every tree with at most Δ edges at each node and at least C·k nodes is k-gracious, and A-cordial for every abelian group A with k elements.
More: any evenly spread counts of the numbers and of the differences (or sums) can be prescribed, as long as one necessary condition on their sums holds (section 0 of the proof).

![copies of one small piece that balance each other](figures/balanced_copies.png)

* **Method:** cut the tree into small pieces; a fixed list of shapes, so nearly all pieces have many copies. Copies of one shape are numbered together so that they balance exactly (the picture; M. Hall 1952). The few nodes left are numbered one at a time, and the finish is as in the theorem above.
  Where leaves are few, five nodes in a row serve: changing the number of the middle one changes two lengths and nothing else. No probability, no computation. C is astronomically large; test runs worked at about 600.
* **Proof:** [`constant_B_30dec.md`](notes/proofs/constant_B_30dec.md) (reader B; check in `notes/proofs/check_constant_B/`, 176 whole trees over 16 groups); first writer [`CONSTANT.md`](src/gracious/CONSTANT.md); referees [`constant_A.md`](tools/meet/referee/constant_A.md) and, for the new section 4, [`gadget.md`](tools/meet/referee/gadget.md).
* **Related work:** for sums mod k, bounded degree and large k, Müyesser and Pokrovskiy ([arXiv 2509.05280](https://arxiv.org/abs/2509.05280), section 6) say that their methods give this, without a written proof. [Search record](notes/lit_constant_30dec.md).
* **What it does not reach:** the conjecture uses every number once; here each is used at least C times.

**The earlier, larger sizes of the same day**, by a local limit theorem, are kept below.

![a 21-node tree mod 4: random numbers, then five separate nodes changed](figures/mod_step.png)

**First form (Proved; 30 Dec 2026).** Let k be any whole number. Every tree with at least 10²⁴·k⁴ edges and fewer than k leaves at every node is k-gracious (section 45).

**Corollary.** A smallest tree that is not k-gracious has fewer than 10²⁴·k⁴ edges, so for each k the statement "every tree is k-gracious" is true for all trees as soon as it is true for finitely many.
(If k leaves hang at one node, take them off, label the rest, and put them back with each remainder once.)

* **Method:** number most of the tree at random; the counts come out nearly even. Keep a set of separate nodes free. The counts they can still reach form a lattice; one sum modulo k decides whether the wanted counts lie on it,
  and that sum can always be met. A lattice local limit theorem then shows the wanted counts are reached. The proof is by hand; programs only check its steps at small sizes.
* **Related work:** Grannell, Griggs and Holroyd 2001 (the question, k ≤ 5). For sums in place of differences (Hovey's k-cordial trees) the finite check is Hovey's own lemma, as quoted by Driscoll, Krop and Nguyen ([arXiv 1604.02105](https://arxiv.org/abs/1604.02105)).
  Müyesser and Pokrovskiy ([arXiv 2509.05280](https://arxiv.org/abs/2509.05280)) treat sums with k of the order of the tree and bounded degree.
* **What it does not reach:** the conjecture is about k above twice the number of edges; here k is at most about the square root of that number (fourth root in the first bound).
* **The same for sums (Proved; 30 Dec 2026).** Let A be any abelian group with k ≥ 2 elements. Every tree with at least 10²⁴·k⁴ edges and fewer than k leaves at every node is A-cordial: its nodes can be labelled by A so that the
  elements are used equally often, within 1, on the nodes and as the sums on the edges. So for each A it is a finite check; some small trees do fail for some groups (the paths of 4 and 5 nodes for Z₂×Z₂,
  [Pechenik and Wise 2012](https://eudml.org/doc/270879)). Section 9 of the proof file; referee [`step_sec9.md`](tools/meet/referee/step_sec9.md).

**A much smaller size (Proved; 30 Dec 2026).** Every tree with at least **10⁷·k²·ln(16k)** edges and fewer than k leaves at every node is k-gracious: about 3.1·10⁹ edges for k = 8, where the first bound asks for 4.1·10²⁷. The same method, with the third and fourth
moments averaged instead of bounded at the worst point; by hand throughout. Proof: [`bound_fourier_B_30dec.md`](notes/proofs/bound_fourier_B_30dec.md) (Theorem 1); first writer [`BOUND.md`](src/gracious/BOUND.md); referee [`bound_A.md`](tools/meet/referee/bound_A.md).
The same file has the version for sums (Theorem 2) and one without the logarithm (Theorem 3); no second reader has passed these two, so they carry no status (sums are now covered by the theorem above).

First bound. Proof: [`step_B_30dec.md`](notes/proofs/step_B_30dec.md) (reader B, with a separate attempt to break it, section 12; check in `notes/proofs/check_step_B/`); first writer
[`src/gracious/STEP.md`](src/gracious/STEP.md); referee [`step_A.md`](tools/meet/referee/step_A.md).

### 46.2 Long bare paths come off

**Theorem (Proved; 30 Dec 2026).** Let k ≥ 1. In a tree with a k-gracious labelling, 2k new nodes can be put on any edge and numbered so that the longer tree is k-gracious, with no old number changed. The same for k-cordial.
So a smallest tree that is not k-gracious (or not k-cordial) has no 2k nodes of degree 2 in a row. For sums in Z₂×Z₄ and Z₂³ the same holds with 16 nodes.

![eight new nodes put into an edge, modulo 4](figures/path_insert.png)

* **Method:** the cycle 0, 0, 1, −1, 2, −2, …, k−1, −(k−1) uses every remainder twice on its nodes and twice on its edges; cut it at the number of one end of the edge and splice it in. By hand, for every k.
* **Proof:** [`paths_B_30dec.md`](notes/proofs/paths_B_30dec.md) (reader B; `sh notes/proofs/check_paths_B/run.sh`); first writer [`MOD8.md`](src/gracious/MOD8.md); referee [`mod8_A.md`](tools/meet/referee/mod8_A.md). Cutting a piece off and putting it back is the method of Grannell, Griggs and Holroyd 2001.
* **Not reached:** "every tree is 8-gracious"; trees with many branch nodes and short paths are not touched.

### 46.3 A smallest tree that fails is small

**Theorem (Proved; 30 Dec 2026).** There is a constant C such that, for every k ≥ 2 and every abelian group A with k elements, every tree with **at most k leaves at each node** and at least C·k·ln k nodes is A-cordial, and k-gracious.
So **a smallest tree that is not A-cordial (or not k-gracious) has fewer than C·k·ln k nodes.**

![stuck, and the same after swapping along a path](figures/klnk_B.png)

* **Method:** number the inner nodes at random; when a number and a length that are still wanted fit no free leaf, swap along a chain of leaves that are already placed. A short chain always exists, because the random numbers beside the leaves make an expanding graph (Alon and Roichman). The rest in blocks of k, as in 46.0.
* **Proof:** [`klnk_B_30dec.md`](notes/proofs/klnk_B_30dec.md) (reader B; `sh notes/proofs/check_klnk_B/run.sh`; no computation in the proof), on Theorem 1 of the [paper draft](paper/cordial/draft.md); first writer [`KLNK.md`](src/alltrees/KLNK.md); referee [`klnk_A.md`](tools/meet/referee/klnk_A.md). With the explicit constants it is our smallest size from k = 40 on.
* **Related work:** for sums mod k, Hovey 1991 (as quoted by Driscoll, Krop and Nguyen) has a sufficient test with trees and rooted forests of k nodes; it does not bound a smallest failing tree.
* **Not reached:** "every tree from order k ln k on": larger trees with huge bunches of leaves at a few nodes are not covered.

**Without the logarithm, for trees with large bunches (Proved; 31 Dec 2026).** Let T have i nodes that are not leaves. Add up, over the nodes with at least 500·ln k leaves, the smaller of their number of leaves and k/ln k. If this is at least 10⁶·(i + k), then T is A-cordial, for every abelian group A with k elements. So for this class a constant times k nodes is enough, with no limit on any degree. It covers trees only from k = 16,626,527 on, and only sums.
The inner nodes are numbered one at a time, with a cap on how often a number is used; the extra uses are given to well-chosen numbers. Proof: [`linear_B_31dec.md`](notes/proofs/linear_B_31dec.md) (reader B); first writer [`LINEAR.md`](src/alltrees/LINEAR.md); referee [`linear_A.md`](tools/meet/referee/linear_A.md). Open: trees whose leaves are spread thinly, or sit on a few nodes only.

## 47. Nearly graceful, on the line: the k-th shortest edge has length about k

Sections 45 and 46 count modulo k. Here the numbers are 0, 1, …, n − 1, each used once, and the lengths are the real lengths.

**Theorem: every tree is graceful up to an error below every power of n (Proved; 31 Dec 2026).** For every ε > 0 there is a K(ε) such that the nodes of every tree on n ≥ 2 nodes can be numbered 0..n−1, one-to-one, with **the k-th shortest edge within K(ε)·n^ε of k, for every k.** Explicitly, for every whole D ≥ 1: within n^(1/D)·(K·D·log₂ n)^((2D+2)(2^(D+2)+1)), K one constant; so within n^((1+ε)/log₂ log₂ n) for large n. By hand, and **the first statement is also checked by [Lean](lean/SmallPower/PLAN.md)** (the explicit bound is not). Error 0 is the conjecture. **It is a statement about growth:** the bound is below n itself only for enormous n (even with K = 1 only from about 10^750 nodes on). At every size a program will ever see, the √n bounds further down (4√n, and about 1.77·√n) are the ones with content.

![a tree of 32 nodes cut three times, and its linear diagram with every length within 2](figures/small_power.png)

* **Cutting:** take out about n^(1/D) nodes so that the parts left are smaller by that factor and each touches at most two of the nodes taken out; repeat inside every part. After D + 1 rounds nothing is left: every tree is a tree of small node *sets* with a fixed number of layers.
* **Placing:** a set is placed at one moment, one colour from the low end, the other from the high end. Sets are sorted into families in which no quantity sits on a few sets only; families go in groups, the two orientations in turn, on a timetable that is set again after each family.
* **Counting:** a set of s nodes with e edges inside is s − 1 − e edges short, and the parts hanging at it bring exactly s − 1 − e edges too many ([picture](figures/small_power_B.png)).
* **Runs** with small groups, which test the counts and not the bound: errors 72 to 872 on trees of 60,000 to 900,220 nodes.
* **Nearest in print:** Letzter, Pokrovskiy and Williams, [arXiv:2511.11331](https://arxiv.org/abs/2511.11331): (1−ε)n different lengths in every large tree, hence error εn. Claims that all large trees are graceful (Gnang; Younso) would contain it for large n; not checked by us.
* [Proof](notes/proofs/small_power_B_31dec.md) (reader B, self-contained, with own check), read afresh by a [reader who had seen none of it](notes/proofs/small_power_fresh_31dec.md); [referee A](tools/meet/referee/small_power_A.md); first writer [`SMALL_POWER.md`](src/blurred/SMALL_POWER.md). All readers are AI models.

**Theorem (Proved; 31 Dec 2026).** Let a tree have n nodes and at most Δ ≥ 3 edges at a node. It can be numbered by 0..n−1, one-to-one, so that for every k **the k-th shortest edge has length between k and k + w − 1**, with w ≤ (Δ−2)·log_{Δ−1} n + 1 (for Δ = 3: log₂ n + 1). In a graceful labelling the k-th shortest edge has length exactly k.

![a tree of 20 nodes, its linear diagram, and its lengths in order](figures/exact_B_lengths.png)

* **The numbering:** walk through the tree from a leaf, depth-first, smaller branches first. Colour the nodes in two colours so that every edge joins both. One colour gets 0, 1, 2, … in the order met, the other n−1, n−2, ….
* **Why it works:** cut the walk after K nodes. The K − 1 edges among them are longer than n − 1 − K, every edge outside is not, and only the edges across the cut are in doubt. More generally w can be the largest number of edges between "met" and "not yet met", for any walk in which each new node hangs on an earlier one.
* **Checked in Lean** (31 Dec 2026; [`lean/Nearly`](lean/Nearly), [statement](lean/STATEMENTS.md)), with w = (Δ−2)·log₂ n + Δ − 1: three standard axioms, no `sorry`; two runs. Exact blocks and constant blocks are not in Lean.
* **Lobsters** and trees within a fixed number of steps of a path: the error does not grow with n (lobsters: at most Δ − 2). Paths and caterpillars: error 0, the α-labellings of Rosa 1967 (Classical).

**Every tree, no condition (Proved; 31 Dec 2026).** Every tree on n nodes, however many edges meet at a node, can be numbered by 0..n−1, one-to-one, so that for every k **the k-th shortest edge has length within 4√n of k**.

![a tree of 21 nodes cut into six pieces, and its linear diagram](figures/every_tree_B.png)

* **The numbering:** remove about √n nodes so that only pieces of about √n nodes are left. Take the pieces one after the other; each puts one of its two colours on the next free numbers at the left end and the other on the next free numbers at the right end. So its edges are about as long as the stretch still free, and the pieces together fill the lengths evenly.
* **[Proof](notes/proofs/every_tree_B_31dec.md)**, one page, by hand, nothing cited (reader B; check: `python3 notes/proofs/check_every_B/fill.py`). First writer, with 17√n + 22: [`EVERY_TREE.md`](src/blurred/EVERY_TREE.md); [referee A](tools/meet/referee/every_A.md) and reader B found no gap in it. The constant 4 is reader B's; its page was then followed line by line by the helm.
* **Checked in Lean** with the same 4√n ([`lean/Nearly`](lean/Nearly), [statement](lean/STATEMENTS.md)): three standard axioms, no `sorry`; two runs.
* **What was known:** by [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331) every large tree has a numbering with at least (1−ε)n distinct lengths, which gives "within εn of k" for large n. Added here: 4√n in place of εn, for every n, by an explicit recipe. Their lengths are distinct; here lengths may repeat.
* For at most Δ edges at a node the first theorem is sharper while Δ is below about √n / log n.

**A family with an error that does not grow, whatever the degrees (Proved; 31 Dec 2026).** A root, any number of nodes joined to it, and at each of these any number (at least one) of branches of exactly g ≥ 2 nodes, of any shape: the k-th shortest edge can be given length within g + 4 of k. [Proof](notes/proofs/hubs_B_31dec.md) (reader B), first writer [`BELOW_SQRT.md`](src/blurred/BELOW_SQRT.md) with g + 8, [referee A](tools/meet/referee/hubs_A.md). Method: the nodes at the root are numbered against the order of filling, and each branch chooses the end that keeps two counts in step.

**Every tree, a better constant (Proved; 31 Dec 2026).** For every tree on n ≥ 3 nodes the k-th shortest edge can be put within **(5/4)·√(2n) + 3n^(1/3) + 8n^(1/6) + 20** of k; the first term is less than 1.77√n. Better than 4√n from n = 1,233 on; 2,168 against 4,000 at a million nodes. The cut nodes get numbers at both ends, and the small pieces run alongside the big ones. [Proof](notes/proofs/tighter_B_31dec.md) by hand (reader B; `sh notes/proofs/check_tighter_B/run.sh`, under a minute); first writer: [`TIGHTER_CONSTANT.md`](src/blurred/TIGHTER_CONSTANT.md); [referee A](tools/meet/referee/tighter_A.md).

![a tree of 15 nodes cut into five pieces and its linear diagram, error 1](figures/tighter_B.png)

**Every fixed depth: a power of log n (Proved; 31 Dec 2026).** If all nodes are within D steps of one node, the nodes can be numbered with **the k-th shortest edge within 2 + (K·D·log₂ n)^((2D+2)(2^(D+1)+1)) of k**, K one constant for all D and n, whatever the degrees. So for each fixed diameter all trees are graceful up to an error of a power of log n; and D may grow, up to (1−ε)·log₂ log₂ n, with the error still below every fixed power of n. With a set U of nodes in place of the one: 2|U| in place of 2. By hand; the powers are very large, so this is a statement about growth.
Nodes are sorted into families in which no quantity sits on a few nodes only, from the bottom up; a child keeps its family, whichever family its parent is in. The families are placed one after another, in groups, low and high in turn, and after each the timetable is set again so that y nodes are planned before time y. On trees with up to 2.2 million nodes the plan with small groups gave errors 72 to 1,956.
[Proof](notes/proofs/depth_log_B_31dec.md) (reader B), read afresh by a [further reader](notes/proofs/depth_log_fresh_31dec.md); [referee A](tools/meet/referee/depth_log_A.md); first writer [`DEPTH_LOG.md`](src/blurred/DEPTH_LOG.md). For diameter 6 the next result is much better.

![two families of parents feed one family of children; a real tree of 38 nodes numbered so](figures/depth_log.png)

**Every tree of diameter at most 6: a power of log n (Proved; 31 Dec 2026).** If no path has more than 6 edges, the nodes can be numbered with **the k-th shortest edge within 60,000·(log₂ n)⁴ + 2 of k**, whatever the numbers of children. More generally within 2|U| + 60,000·(log₂ n)⁴, if a set U of nodes can be taken out so that every component left has a neighbour of U within 2 steps of all its nodes. By hand.
Nodes next to U are placed in groups, a group at one moment and one end, low and high in turn. The groups are chosen (order and sign lemmas of Steinitz, Grinberg–Sevastyanov and Bárány–Grinberg) so that their children, lined up, can be cut once into a part for the time before the group and a part for the time after it, with equal amounts at both ends of the line.
The constant is large: below n only from about n = 2³⁷. The plan with small groups, on trees of 748,178 and 2,859,864 nodes, gave errors 36 and 54. *Classical:* diameter at most 5 is graceful (Hrnčiar and Haviar 2001); diameter 6 is open.
[Proof](notes/proofs/uneven_B_31dec.md) (reader B), read afresh by a [further reader](notes/proofs/uneven_fresh_31dec.md), who adds a short proof of the choice lemma; [referee A](tools/meet/referee/uneven_A.md); first writer, with power 7, [`UNEVEN.md`](src/blurred/UNEVEN.md).

![a real tree of diameter 6 numbered by the plan](figures/uneven.png)

**Few kinds of nodes: an error that does not grow with the tree (Proved; 31 Dec 2026).** Sort the nodes of a rooted tree into T classes so that, for every class but the root's, all parents lie in one other class and have equally many children in it; a class may instead be a path, and any class may be left irregular at the price of 1 for each of its B edges upward. Then the nodes can be numbered with **the k-th shortest edge within 12T + B − 4 of k**: no n, no degrees, no depth. By hand, explicit.
Every class runs at a steady beat, alternating between the two ends, and each beat fits into the one above it. A path of b nodes with b children each and b leaves at each child: at most 32 for every b (2 and 5 in the runs), where the method of the next but one result cannot go below order n^(1/3). [Proof](notes/proofs/layers_B_31dec.md) (reader B), [referee A](tools/meet/referee/layers_A.md), first writer [`LAYERS.md`](src/blurred/LAYERS.md).
Classical, and stronger for its trees: equal child counts on each whole level give *graceful* (Bermond and Sotteau 1976).

![the timetable of three classes, and a real tree of 14 nodes numbered so, error 2](figures/layers.png)

**Leaves cost only logarithms (Proved; 31 Dec 2026).** Every tree on n ≥ 2 nodes of which N are not leaves can be numbered by 0..n−1, one-to-one, with **the k-th shortest edge within 61·√(N·log₂ n) + 56·(log₂ n + 2)² of k**, whatever the shape and however many leaves hang where. By hand, with its constants.
Two inner nodes, one numbered from each end, share a stretch of numbers for their leaves and use every length there once. With N = √n the error is about n^(1/4). [Proof](notes/proofs/exact_split_B_31dec.md) (reader B), [referee A](tools/meet/referee/split_A.md), first writer [`EXACT_SPLIT.md`](src/blurred/EXACT_SPLIT.md).
For enormous leaf counts more is known: [Liu 2026](https://arxiv.org/abs/2612.24069) has *graceful* from 10^1500 edges per inner node on.

![two hubs share a stretch; a real tree of 23 nodes numbered so, error 1](figures/shared_leaves.png)

**Every tree, n^(6/13) (Proved; 31 Dec 2026).** There is a constant K so that every tree on n ≥ 2 nodes can be numbered by 0..n−1, one-to-one, with **the k-th shortest edge within K·n^(6/13)·(log₂ n)³ of k** (6/13 = 0.4615…). Nothing is assumed about the tree; K is not computed: growth, not sizes one can draw. By hand.
Sort the pieces of the tree into classes of equal pieces and run all classes side by side, each at a constant speed. [Proof](notes/proofs/exponent_down_B_31dec.md) (reader B), [referee A](tools/meet/referee/down_A.md), first writer [`EXPONENT_DOWN.md`](src/blurred/EXPONENT_DOWN.md). It rests on the lemmas of the next result. This way of counting cannot go below order n^(1/3) (section 8 there).

![classes of equal pieces run side by side, and a real tree of 20 nodes numbered so](figures/exponent_down.png)

**Every tree, below √n (Proved; 31 Dec 2026).** There is a constant K so that every tree on n nodes can be numbered by 0..n−1, one-to-one, with **the k-th shortest edge within K·n^(1/2 − 1/320) of k**. Nothing is assumed about the tree. The gain is tiny and K is not computed, so this is about growth; at sizes one can draw, 4√n above is the better statement.

![a low and a high node that share a stretch of numbers, the row of pieces, measured errors](figures/below_half.png)

* **Method:** a node numbered from the low end and one from the high end share the numbers between them: the branches of the one take one part of the lengths, those of the other exactly the rest. Pieces of the tree are put in an even order (Steinitz; Grinberg and Sevastyanov; signs after Bárány and Grinberg) and paired with pieces nearby; the lengths of the steps come from the maximum of a concave function and Brouwer's fixed point theorem; fractions are rounded after Beck and Fiala.
* **[Proof](notes/proofs/below_half_B_31dec.md)** by hand, no step by machine (reader B; `sh notes/proofs/check_half_B/run.sh` tests the mechanism, about 30 s). First writer: [`BELOW_HALF.md`](src/blurred/BELOW_HALF.md); [referee A](tools/meet/referee/half_A.md): stands, small repairs, answered on the proof page. A [third, fresh reader](tools/meet/referee/half_C.md): stands; one missed case (a star), mended in a line.

**Error of order (log n)², whatever the degrees, unless some node has many heavy branches (Proved; 31 Dec 2026).** Root the tree, take h ≥ 2, and let d be the largest number of children with at least h nodes below them (themselves included) at any one node. Then the k-th shortest edge can be given length within **d·log₂ n + 56h(log₂ n + 2)²** of k. So, for trees where every node has at most d children that are not leaves, d fixed, the error is of order (log n)²; and a tree whose error must be a power n^a has, under every root, a node with more than about n^a children that carry n^a nodes each.

![a tree of 14 nodes and its linear diagram, error 1](figures/even_branches_B.png)

* **Method:** a node placed at some moment spreads its small branches at a constant rate over all the numbers still to come; then its edges come out evenly long, with no error at all in a plan that allows fractions of nodes. The fractions are rounded by the method of Beck and Fiala (1981).
* **[Proof](notes/proofs/even_branches_B_31dec.md)** by hand (reader B; check `sh notes/proofs/check_even_B/run.sh`). First writer, one logarithm more: [`EVEN_BRANCHES.md`](src/blurred/EVEN_BRANCHES.md); [referee A](tools/meet/referee/even_A.md). The constant is large: for h = d = 2 this beats 4√n from about 2³⁰ nodes. With random spreading the measured errors are far smaller (28 against 999 for a path of nodes with many legs of 2, a million nodes).

**Exact blocks (Proved; 31 Dec 2026).** With w ≥ 2 as above and any whole number C ≥ 56Δ²w, there is a numbering in which each of the blocks 1..C, C+1..2C, … of lengths holds **exactly C** edges, and the last, shorter block as many edges as it has lengths. For lobsters of bounded degree C is a constant. C = 1 is the conjecture. Method: a few trades of numbers near each boundary; by hand.

**Constant blocks, nearly full (Proved; 31 Dec 2026).** For every Δ and ε there is a K, not depending on n, and a numbering in which every interval of lengths I holds |I| edges up to ε|I|/4 + K. The constants are enormous (about 10⁵⁸). Method: small pieces numbered from both ends of the line, reshuffled in smaller and smaller groups with the Lovász local lemma. [Proof](notes/proofs/blurred_B_31dec.md) (reader B); first writer [`CONSTANT.md`](src/blurred/CONSTANT.md); referee [`blurred_A.md`](tools/meet/referee/blurred_A.md).

**Proof of the first two:** [`exact_blocks_B_31dec.md`](notes/proofs/exact_blocks_B_31dec.md) (reader B; `sh notes/proofs/check_exact_B/run.sh`, which runs the theorem at its own constants; no computation in the proof); first writer [`EXACT.md`](src/blurred/EXACT.md); referee [`exact_A.md`](tools/meet/referee/exact_A.md).

**Related work.** Level-by-level numberings of this kind with gaps, so that all lengths differ and the numbers go beyond n: [Van Bussel 2002](https://doi.org/10.37236/1621), [Barrientos and Krop](https://arxiv.org/abs/1402.0196). Most lengths distinct: Rosa and Širáň 1995 (at least 5/7 of them, one colour low and one high); [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577) (all distinct, numbers up to (1+γ)n); [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331) (at least (1−ε)n distinct, every large tree). Those count distinct lengths; the theorems here count edges per stretch of lengths.

**What it does not say.** Lengths may repeat inside a block. And a numbering with one colour low and the other high cannot come close for all trees: for the spider with k legs of 2 nodes the error is at least (k−2)/6 ([`BOUNDED_ERROR.md`](src/blurred/BOUNDED_ERROR.md); [referee A](tools/meet/referee/bounded_A.md) passed it, no second reader yet), though that spider is graceful. Rosa and Širáň 1995 proved for the same spider and the same numberings that about k/3 lengths are always missing.

**Observation.** After further trades the error was at most 1 in 8 trees of 30,001 to 131,071 nodes, with 3 to about 15 edges at a node (`src/blurred/flat.cpp`). That an error depending on Δ only is always possible is not proved.

## 48. All lengths different, with few spare numbers

**Theorem (Proved; 31 Dec 2026).** There are constants C and c > 0 (c = 1/91 works) so that every tree on n nodes can be given different numbers from 0, …, n + C·n^(1−c) with **all its edge lengths different**. No condition on the degrees. With no spare numbers at all, that is the conjecture.

**Theorem (Proved, computer-assisted; 31 Dec 2026).** Every tree on n nodes, at every size, can be numbered 0, …, n−1 so that its edges have **at least min(n−1, ⌈10n/13⌉) different lengths**. In print: 5n/7 ([Rosa and Širáň 1995](https://doi.org/10.1002/jgt.3190190207)), whose two gluings and induction this uses.
Cut the tree at an edge with no small exceptional side, number both parts with one colour low, nest one inside the other. If there is no such edge, all branches at one node are small: give that node 0, nest the branches, and its own edges take lengths the nesting leaves unused.
[Proof](notes/proofs/climb_B_31dec.md) (reader B; own program), [referee A](tools/meet/referee/climb_A.md), first writer [`CLIMB.md`](src/blurred/CLIMB.md). Machine-only: 32,500 trees to 16 nodes, 5,094 mixes of branches, 129 larger trees (to 95 nodes).
An earlier step of the same day: ⌈3n/4⌉ ([proof](notes/proofs/sevenths_B_31dec.md)). Numberings with one colour low cannot pass about 5n/6 (Rosa and Širáň, Theorem 10).

![two numbered trees joined by an edge, one inside the other](figures/five_sevenths.png)
![a centre numbered 0 with four nested branches: the dashed edges take lengths no branch uses](figures/climb_ten_thirteenths.png)

**Theorem (Proved; 31 Dec 2026).** Every tree on n nodes can be numbered by 0..n−1, one-to-one, so that all but at most C·n^(8/9)·ln n of its lengths are different (in the literature's word: its *gracesize* is at least n − C·n^(8/9)·ln n). The first version had n^(9/10) and 1/101; the better powers come from the third reader's lead ([its referee](tools/meet/referee/strip_A.md), [the last step's](tools/meet/referee/strip_C.md)).

![one piece of a real tree in its places, and the share of edges that get a length of their own](figures/distinct.png)

* **Method:** the random "nibble" (Rödl; Pippenger; Kahn; Molloy and Reed). Cut the tree into small pieces and number them one layer at a time; each node goes to a random stretch of numbers opposite its parent; an almost perfect matching gives nearly every edge a length of its own; a reserve serves the rest.
* **[Proof](notes/proofs/distinct_B_31dec.md)** by hand (reader B; it uses only Bernstein's and Freedman's inequalities). A [third, fresh reader](tools/meet/referee/distinct_C.md) found no gap. First writer: [`DISTINCT.md`](src/blurred/DISTINCT.md). [Referee A](tools/meet/referee/distinct_A.md): stands, small repairs, made. The matching lemma in it is reader B's and had [a reader of its own](tools/meet/referee/matching_A.md): correct, small repairs. The exponents cannot be tested by a program: the estimates begin to speak far beyond any size that can be run.
* **Before:** at least 5n/7 different lengths for every tree ([Rosa and Širáň 1995](https://doi.org/10.1002/jgt.3190190207)). [Letzter, Pokrovskiy, Williams 2025](https://arxiv.org/abs/2511.11331) have at least (1−ε)n different lengths for every large tree, without a rate, and call the first theorem (with o(n) spare numbers) "a natural next step"; [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577) have it for at most ηn/ln n edges at a node.
* **A stronger claim from outside, not checked by us:** [Gnang, arXiv:2202.03178v4](https://arxiv.org/abs/2202.03178) (27 Dec 2026), after [Younso](https://hexagonmath.org/2612.01789v4), says that every tree with at least n₀ nodes is graceful, checked in Lean, n₀ not computed. If right, it contains both theorems for large n.

## 49. Exactly graceful: almost every tree, every large tree with enough leaves and no busy node, every large tree with comparable stretches and no busy node, and every tree with long stretches

**Every large enough tree is graceful (Classical: F. Folz, [21 Dec 2026](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf)).** The Lean proof was built and re-checked here on 1 Jan 2027, and gives the statement with our own definition ([record](notes/folz_lean_check_1jan.md)); by the author's own account no human specialist has reviewed it. *No size is given; as written it would be astronomically large ([map](notes/cutoff_map.md)).* So the conjecture is open for trees from 36 nodes up to an unknown size. What this section has beyond that theorem: α-labellings for trees with many leaves or long paths, stated sizes, and constructions that were run. Earlier claims of the same theorem: Gnang; Younso, with a [Lean proof](https://github.com/walidelkersh/large-trees-graceful) by another hand (not run here).

**Theorem (Proved, partly by computer; 31 Dec 2026).** Of the n^(n−2) labelled trees on n nodes, **the share that is graceful tends to 1 as n grows**. More precisely, for every δ > 0 there are c > 0 and n₀ such that every tree on n ≥ n₀ nodes with these five properties is graceful, and a random tree has them (δ = 10^(−15)):

1. two neighbouring nodes u, v with at least 5 leaves at u and 6 at v;
2. at least δn nodes with 13 neighbours, 12 of them leaves;
3. at least δn nodes with two neighbours, one of them a leaf;
4. at least (1/3 + δ)n leaves (a random tree has about n/e);
5. no node with more than n^c neighbours.

n₀ is astronomically large and not computed. Nothing is said about the other trees: **the conjecture stays open.**

![which pairs of numbers are joined near the two ends, and the share of numbers left for the last leaves](figures/almost_law.png)

* **Four steps:** small stars supply exactly the longest lengths; a law on whole numbers says how often each pair of free numbers should be joined; most of the tree is placed at random by that law, piece by piece; the last third, all leaves, is placed exactly. The first and the last step are the theorems on small stars and on plain leaves below; [a real tree with such a front](figures/no_stars_front.png), [one of the pairs of leaves that make the finish exact](figures/switches.png).
* **By computer:** the law near the ends, a table of about 12,500 whole numbers, checked by four programs in whole numbers. By hand: everything else. No run of the whole construction exists; it starts at enormous n.
* **Prior work:** [Dumas](https://github.com/udoj/almost-all-trees-are-graceful) (preprint, 9 Dec 2026) claims the same for trees counted up to isomorphism, with any chosen node at 0, by another route; its Proposition 3.2, if it holds, also gives the theorem here for labelled trees. Its text outlines the key lemma and refers to a Lean project for the proofs, which we have not run ([our reading](notes/dumas_second_read_31dec.md)). Nothing of it is used here. Graceful up to a small share of repeated labels: [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577), whose random placing is the method of the third step. The finish uses theorems of [Ehard, Glock, Joos](https://arxiv.org/abs/1907.09946) and [Montgomery](https://arxiv.org/abs/1405.6559) as printed.
* [The whole proof](notes/proofs/almost_all_B_31dec.md) (reader B, with own check), read afresh by a [reader who had seen none of it](notes/proofs/almost_all_fresh_31dec.md); referees [A1](tools/meet/referee/almost_all_A1.md) (who found and mended an error in the middle of the line) and [A2](tools/meet/referee/almost_all_A2.md); first writer [`ALMOST_ALL.md`](src/blurred/ALMOST_ALL.md). All readers are AI models; no mathematician has read it yet.

### Large trees with a share of leaves and no busy node

**Theorem (Proved; 31 Dec 2026).** For all Δ and all δ > 0 there is n₀ such that every tree on n ≥ n₀ nodes in which **no node has more than Δ neighbours and at least δn nodes are leaves** is **graceful**.

So for each Δ, all but finitely many of the trees with at most Δ neighbours at every node and no node with exactly two neighbours are graceful; likewise if every stretch of nodes with two neighbours has at most C nodes. Every such large tree, not almost every one. By hand. n₀ is astronomically large and not computed. Not covered: trees with few leaves (path-like), trees with busy nodes, and all trees below n₀. **The conjecture stays open.**

![a graceful tree of 40 nodes and its linear diagram, in three colours](figures/middle.png)

*A real graceful tree, to show the order of the work: longest lengths first (blue), the rest at random (green), a few leaves kept back for the exact finish (orange).*

* **Layer by layer:** a short path takes the very longest lengths by hand. Then each layer uses all lengths in one range, about a fixed percentage more each time, and the tree is ordered so that every beginning has few edges to the rest. In each layer the plan is computed anew from the numbers and lengths really left, so **errors do not pile up** ([the layers](figures/scales.png), [the start](figures/corner.png)).
* **The last layer** goes to the middle of the line; leaves, numbers and lengths set aside there take in what is left over, by the exact finish for plain leaves below.
* **Method:** random placing that keeps the rest even, [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577), who proved the nearly graceful version; the matching of [Ehard, Glock, Joos](https://arxiv.org/abs/1907.09946) and the pattern of [Montgomery](https://arxiv.org/abs/1405.6559), used as printed. Related: large trees of bounded degree are harmonious ([Müyesser, Pokrovskiy](https://arxiv.org/abs/2509.05280)). That *every* large tree is graceful is claimed by [Gnang](https://arxiv.org/abs/2202.03178) and by [Younso](https://hexagonmath.org/2612.01789v4); proofs not checked by us, nothing of them used.
* [The whole proof](notes/proofs/leafy_B_31dec.md) (reader B, who found and mended a mistake in the coins of the finish), read afresh by a [reader who had seen none of it](notes/proofs/leafy_fresh_31dec.md); seven referees' reports in [`tools/meet/referee`](tools/meet/referee) (scales, stage, corner, middle). All readers are AI models; no mathematician has read it yet.

### The share of leaves may shrink to nothing

**Theorem (Proved; 31 Dec 2026).** For every Δ there are c > 0 and n₀ such that every tree on n ≥ n₀ nodes in which **no node has more than Δ neighbours and at least n^(1−c) nodes are leaves** is **graceful**.

The theorem before this one needs a fixed share of leaves, say 1 node in 100. Here the share may be 1/n^c: it tends to 0 as the trees grow, for every shape. By hand. c is tiny and n₀ astronomically large; neither is computed. Not covered: large trees with fewer leaves than n^(1−c), trees with busy nodes, and all trees below n₀. **The conjecture stays open.**

![a graceful tree of 41 nodes whose longest lengths go to three short paths and their side edges](figures/vanishing.png)

*A real graceful tree, to show the start on a small scale ([script](src/figs/vanishing_fig.py), which checks the labelling).*

* **New is the start:** the longest lengths go to very many short paths laid from both ends of the line by turns. Each time a new path begins, one length is skipped; a side edge of an earlier path takes it. The far ends of these side edges are chosen in pairs, one near each end of the line, and beyond a certain point they look like coin throws, so the layers of the theorem above can take over.
* **Method:** as above, [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577), [Ehard, Glock, Joos](https://arxiv.org/abs/1907.09946), [Montgomery](https://arxiv.org/abs/1405.6559). Larger claims, for all large trees: [Gnang](https://arxiv.org/abs/2202.03178), [Younso](https://hexagonmath.org/2612.01789v4); proofs not checked by us, nothing of them used.
* [The whole proof](notes/proofs/vanishing_B.md) (reader B, who found a false step and mended it by the rule of pairs), read afresh by a [reader who had seen none of it](notes/proofs/vanishing_fresh_31dec.md); [referee A](tools/meet/referee/vanishing_A.md); first writer [`VANISHING.md`](src/blurred/VANISHING.md). All readers are AI models; no mathematician has read it yet.

### Every edge replaced by a long path

**Theorem (Proved; 31 Dec 2026).** Every tree with N edges in which **every stretch** (a bare path between two nodes that are leaves or have three or more neighbours) **has at least 30,000·√N edges** has an [α-labelling](GLOSSARY.md#alpha-labelling), so it is **graceful**.

**Corollary.** Take *any* tree with m edges and replace each edge by a path with ℓ edges, the same ℓ for all. If ℓ ≥ 900,000,000·m, the result is graceful.

There is no condition on the number of leaves or on the number of neighbours of a node, and the bound is explicit. By hand, no computation. Not covered: every tree with a shorter stretch, so in particular every tree with two leaves at one node. **The conjecture stays open.**

![a tree with seven edges; each edge replaced by a path of four edges; the same tree on the number line](figures/longstretch.png)

*The statement on a small scale ([script](src/figs/longstretch_fig.py); a solver found this α-labelling, not the construction, which needs far longer paths).*

* **The construction:** the numbers are laid in rows, by turns from the two ends of the line, and every edge joins neighbouring rows, so a path is as long as the number of rows it passes ([picture](figures/weave.png)). Leaves and branch nodes sit in special rows near the first row. Each stretch gets its share of the strands in all rows, and small differences are passed on from each stretch to the next, so that every length comes out exactly.
* **For few leaves,** shorter stretches are enough: for every L there is K_L such that a tree with at most L leaves and all stretches at least K_L long has an α-labelling (**Proved**, [`weave_B.md`](notes/proofs/weave_B.md)).
* **Prior work:** one stretch long enough: [Kotzig 1973](LITERATURE.md), Theorem 6. Spiders with nearly equal legs: Bahls, Lake, Wertheim 2010. Each edge of a tree *known to be graceful* replaced by a path of one length: Burzio, Ferrarese 1998. [Zhang](https://hexagonmath.org/2612.06107v1) (22 Dec 2026) claims an α-labelling, with no condition on the stretches, when N is at least about the 50,001st power of the number of leaves; that contains the statement for few leaves and not the theorem. [Younso](https://hexagonmath.org/2612.01789v4) claims all large trees. Neither proof is checked by us, and nothing of them is used.
* [The whole proof](notes/proofs/spread_B.md) (reader B, who removed the bound on the degrees and a logarithm), read afresh by a [reader who had seen none of it](notes/proofs/long_stretches_fresh_31dec.md); [referee A](tools/meet/referee/sorting_A.md) (who found and mended a wrong step); first writer [`SPREAD.md`](src/blurred/SPREAD.md). All readers are AI models; no mathematician has read it yet.

### Long paths, and any number of leaves at the nodes between them

**Theorem (Proved; 31 Dec 2026).** Let T be a tree, and T′ what is left when some of its leaves are taken away; N′ is the number of edges of T′. Call a node of T′ special if it is a leaf of T′, has three or more neighbours in T′, or lost a leaf. If **every path of T′ between two special nodes with no special node inside has at least 90,000·√N′ edges, and at most one end node of T′ lost leaves**, then T has an [α-labelling](GLOSSARY.md#alpha-labelling), so it is **graceful**.

**Corollary.** Take *any* tree with m edges, replace each edge by a path with ℓ ≥ 8,100,000,000·m edges, and hang any numbers of leaves on any of the old nodes that are not ends, and on one end. The result is graceful.

The number of leaves plays no part in the bound, so nodes may be as busy as one likes. By hand. 

**Theorem (Proved; 1 Jan 2027): leafy nodes may be close together.** In the theorem above a whole piece of caterpillar may stand where a single node with leaves stood: a path in T′, inside a long path or at the one end, any of whose nodes lost any numbers of leaves. All these pieces together may have at most λ/10,000,000 edges of T′, where λ ≥ 90,000·√N′ is the length of the shortest long path between them ([proof, §7](notes/proofs/leafy_ends_B.md)).

**Theorem (Proved; 1 Jan 2027): few nodes with leaves.** For every m there is a number n_m such that every tree with at most m nodes next to a leaf, and at least n_m nodes that are not leaves, has an α-labelling. *No condition on how many leaves these nodes have, on degrees, or on the lengths of the paths.* It contains the next theorem. "Large without its leaves" is needed (diameter 4: Rosa 1967), and n_m must grow at least like m² (many equal legs at one node, by Folz's argument). By hand; n_m is enormous; no whole tree was built by it. ([Proof](notes/proofs/few_leaves_B.md), [referee A](tools/meet/referee/few_leaves_A.md); picture there.) *Nearest:* trees with few leaves altogether: claims of Zhang and of [Folz](https://github.com/Altifina-Dev/graceful-tree-lean), who has at most c√N leaves, at every size; Barrientos, Minion 2017 (any leaves at one side, for one tree with four legs).

**Theorem (Proved; 1 Jan 2027): leaves at every end.** For every m there is a number K_m such that: if T′ has at most m of these long paths, each with at least K_m edges, then T has an α-labelling, so it is graceful. *Leaves may have been taken away anywhere, any number of them, at all ends too.* K_m is not computed. ([Proof](notes/proofs/leafy_ends_B.md), by hand; [fresh reader](notes/proofs/leafy_ends_fresh_1jan.md); no whole tree of this kind was built by its method, as the rows are too wide to write out.)

![a tree with leaves at the centre and all four ends; the same tree on the number line; three rows of numbers](figures/leafy_ends.png)

Not covered: leaves on many ends when the number of long paths is large against their length, and short paths next to a node with three or more neighbours. **The conjecture stays open.**

![a small tree with leaves added at three nodes; the same tree on the number line; the new row of the construction](figures/pendant.png)

* **Why leaves are free:** when a node is placed, all edges so far end among the finished numbers of the other side; that side can be opened at one point and filled with the node's leaves, and everything later moves up together. This asks the node to stand in the middle of its row; a node with an odd number of long paths needs an exchange of six edges besides.
* **Prior work:** the construction is that of the theorem above. Any number of leaves at node 0 and at the first node above the gap of an α-labelling: Chen, Lu, Yeh 1997. A tree of 13 nodes that takes any number of leaves at five of its nodes: Barrientos, Minion 2017 ([doi](https://doi.org/10.20429/tag.2017.040103)). Many leaves against few inner nodes: Liu, [arXiv:2612.24069](https://arxiv.org/abs/2612.24069).
* [The whole proof](notes/proofs/pendant_B.md) (reader B, own check on whole trees of 14.6 million edges); [referee A](tools/meet/referee/pendant_A.md); first writer [`PENDANT.md`](src/blurred/PENDANT.md). All readers are AI models; no mathematician has read it yet.

### Large trees with no busy node and comparable stretches

A *stretch* is a bare path between two nodes that are leaves or have three or more neighbours; its length is its number of edges.

**Theorem (Proved; 31 Dec 2026).** Let a tree have N edges, m stretches and at most Δ ≥ 3 edges at every node. If every stretch has length at least 10⁸·Δ²·(ln N)³ and at least 10⁵·Δ·√((N/m)·ln N), where N/m is the average length, then the tree has an [α-labelling](GLOSSARY.md#alpha-labelling), so it is **graceful**.

**Corollary (Proved).** For each Δ there are c > 0 and n₁ such that **every tree with n ≥ n₁ nodes, at most Δ edges at every node, whose longest stretch is at most n^c times its shortest, is graceful.** So: take the trees with at most Δ edges at every node in which no node has exactly two neighbours, and replace every edge by a path of the same length, any length. For each Δ all but finitely many of the trees made in this way are graceful.

The theorem is by hand, and its construction can be run. The corollary rests besides on "The share of leaves may shrink to nothing" above, a much longer proof by random choices that cannot be run, so its confidence is that of both together. n₁ is not computed. Not covered: large trees with short stretches next to very long ones, trees with fewer than n₁ nodes, busy nodes. **The conjecture stays open.**

![a spider with three legs in rows of 1, 2, 3, 3, 3, 4, …, 9 numbers, the same tree, and its linear diagram](figures/below_root.png)

* **What is new against "Every edge replaced by a long path":** there the rows of the construction grow by one number at a time, which costs about w² edges for rows of w numbers and forces stretches of about √N. Here branch nodes make the rows grow: one of them, in the middle of its row, starts the growth again (node 5 in the picture), and g of them side by side make every row g numbers longer than the one before.
* **How far this can go:** a beginning with ℓ leaves that ends in a row of w numbers has at least (w² − 1)/(4ℓ) edges, however it is built ([§9 of the proof](notes/proofs/below_root_B.md); one reader only). So with few leaves √N is a real limit of this method.
* **Prior work:** equal subdivision of a tree already known to be graceful: Burzio, Ferrarese 1998. One long stretch: Kotzig 1973. The sister result, all large trees of bounded degree are harmonious: Müyesser, Pokrovskiy, [arXiv:2509.05280](https://arxiv.org/abs/2509.05280). Claims for all large trees (Younso, [hexagon 2612.01789v4](https://hexagonmath.org/2612.01789v4)) are not checked by us and not used.
* [The whole proof](notes/proofs/below_root_B.md) (reader B; own check on 12 whole trees); [referee A](tools/meet/referee/below_root_A.md); first writer [`BELOW_ROOT.md`](src/blurred/BELOW_ROOT.md). No tree with stretches below √N was built by program: that range rests on the written proof. All readers are AI models; no mathematician has read it yet.

### Large trees with two leafy nodes

**Theorem (Proved; 31 Dec 2026).** For every γ with 0 < γ ≤ 1/10 there are c > 0 and n₀ such that every tree on n ≥ n₀ nodes with these three properties is **graceful**:

1. two nodes u, v have at least n^(1−c) leaves each;
2. at least n^(1−c) other nodes have two or more leaves each;
3. every other node has at most n^(1/2−2γ) neighbours, and u, v have at most that many neighbours that are not leaves.

**Corollary.** Take a large tree in which no node has more than n^(1/2−2γ) neighbours and a fixed share of the nodes, however small, have two or more leaves. Hang on any two nodes new leaves, on each any fixed share of n, however small. The result is graceful. By hand. The constants are not computed; n₀ is enormous.

![a tree of 15 nodes, its graceful line, and the strip in which the other edges lie](figures/exact.png)

* **Most of the tree** is placed at random, in small pieces, with the two numbers of every edge adding up to nearly n; free numbers and free lengths stay evenly spread. The longest lengths are missing; leaves of u and v supply them.
* **The finish is exact.** u has number 0, v the largest number M (even). A leaf of u has length equal to its number, a leaf of v has M minus its number, so any untouched pair {y, M−y} can be filled by either. A node numbered a takes leaves y and a−y, with lengths a−y and y. Each left-over number and length is repaired by two such nodes, with many choices.
* **Runs:** 12 of 12 trees of 1,000,000 to 2,000,000 nodes, a quarter of the nodes at each star, came out graceful, checked from the definition; with fewer leaves, fewer spare numbers or 40,000 nodes the program got stuck.
* **Nearest results:** two nodes of *any* tree, with at least 1680 times as many new leaves on each as the tree has nodes ([Liu, arXiv:2612.24069](https://arxiv.org/abs/2612.24069), who quotes 1568 from Wu). [Dumas](notes/papers_read_7.md) (preprint, not checked by us): almost all trees, under other conditions. Claims for all large trees (Gnang; Younso) would contain it; not checked by us. [Search](notes/lit_two_stars_31dec.md).
* **Methods:** random placing that keeps what is left even, [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577); the leaves y, a−y, Liu; the leaf at 0, [Superdock](https://arxiv.org/abs/1403.1564).
* **Checked by Lean** (31 Dec 2026): the theorem, `two_leafy_nodes_graceful`, and the corollary, `TwoStars.hang_graceful`: [what it says and how it was checked](lean/STATEMENTS.md#large-trees-with-two-leafy-nodes-are-graceful).
* [Proof](notes/proofs/two_stars_B_31dec.md) (reader B, with own check), read afresh by a [reader who had seen none of it](notes/proofs/two_stars_fresh_31dec.md); [referee A](tools/meet/referee/two_stars_A.md); first writer [`TWO_STARS.md`](src/blurred/TWO_STARS.md), which also says what is missing without the two stars. All readers are AI models.

**Theorem: small stars supply the longest lengths (Proved; 31 Dec 2026).** Let N ≥ 20·3^K. If a tree on N + 1 nodes contains, apart from each other, two neighbours with 5 and 6 further neighbours, 3^K − 1 nodes with 12 neighbours each and (3^K − 1)/2 single edges, with no other edges among them, then these parts can be numbered so that their edges have **exactly the 12·3^K longest lengths** and a few shorter ones. One block of 25 edges, tripled again and again: no big star is needed for the longest lengths.

**Theorem: high degree sits near the ends, on balance (Proved; 31 Dec 2026).** In every graceful labelling with numbers 0, …, N, for every whole X ≤ N/2: Σ (degree − 2)·min(distance of the node's number from the nearer end, X) ≤ −X, the sum over all nodes.

![the block, its tripling, and a graceful tree of 61 nodes that contains it](figures/no_stars_front.png)

[Proof of both](notes/proofs/no_stars_front_B_31dec.md) (reader B, with own check), by hand; [referee A](tools/meet/referee/no_stars_A.md); first writer [`NO_STARS.md`](src/blurred/NO_STARS.md), whose sections 3 to 7 (runs, and what is missing for almost every tree) are not refereed. In a short search neither was found in print; perfect systems of difference sets are unread.

**Theorem: an exact finish with plain leaves (Proved; 31 Dec 2026).** Number a large tree on n nodes except for m leaves, m at least about n^(1−c) for a small fixed c > 0. If the free numbers, the free lengths and the numbers next to the waiting leaves are evenly spread (four kinds of counts, S1 to S4 on the page), and the sum of all of them is even, then the leaves can be placed so that **every number and every length is used exactly once**. Random sets pass the counts. The placing of a whole tree delivers them for almost every tree (top of this section).

![one switch: two leaves that can take in a third one, or not](figures/switches.png)

* **Idea:** pairs of leaves prepared beforehand, which use the same numbers and lengths with or without one more leaf, one more number and one more length. Enough of them, in a fixed pattern, absorb whatever a random matching leaves over.
* **Method:** absorption with the pattern of [Montgomery](https://arxiv.org/abs/1405.6559) as used by [Kwan](https://arxiv.org/abs/1611.02246); the random matching is Theorem 1.2 of [Ehard, Glock, Joos](https://arxiv.org/abs/1907.09946) (both Classical, statements compared with the print). Ours: the switch for lengths on a line, its parities, and the exact correction of the weights.
* [Proof](notes/proofs/switches_B_31dec.md) (reader B, with own check), by hand; [referee A](tools/meet/referee/switches_A.md); first writer [`SWITCHES.md`](src/blurred/SWITCHES.md).

**Theorem: few leaves keep every edge near the middle (Proved; 31 Dec 2026).** Take any graceful labelling, with 0, …, N, of a tree with L leaves. For an edge x–y let its offset be |x + y − N|: 0 if the midpoint of the arc is the middle of the line. Then

> Σ over nodes of (2 − neighbours)·x(N − x) = N(N−1)/4 + ½·(sum of the squared offsets), so **the squared offsets add up to at most L·N²/2 − N(N−1)/2.**

A path of 10 nodes: at most 45, and 44 occurs. In a tree with few leaves (a share tending to 0) almost all edges have offset below any fixed share of N.

![a real tree with three legs, and its linear diagram with the offset of every edge](figures/offsets_real.png)

* **What it rules out:** any random method that gives each pair of numbers a chance of at most C/n, a few fixed edges apart, needs a fixed share of leaves. So the method for almost every tree cannot be carried over to path-like trees; a method for them must stay in a narrow strip around the middle.
* **With a fixed share of leaves** there is no such obstacle: a plan by hand has the right totals at every number outside the middle and the ends (Proposition 3 on the page; densities only, no labelling).
* [Proof](notes/proofs/offsets_B_31dec.md) (reader B, with own check, by hand); [referee A](tools/meet/referee/offsets_A.md); first writer [`BEYOND.md`](src/blurred/BEYOND.md). The identity is short and may be folklore; not found in a quick search.

**Theorem: forks on a path supply the longest lengths, forks alone do not (Proved, one table by computer; 31 Dec 2026).** A fork is a node with two leaves and one further edge. (a) In a graceful labelling in which all edges of the Z longest lengths belong to forks and bare paths, the sum of 1/(t + 1) over the forks at distance t < Z from the nearer end is at most 13, whatever Z: forks are sparse there. (b) A start of 15 edges and (3^K − 1)/2 copies of one piece, **eight forks on a path**, can be numbered so that they have the 15·3^K longest lengths and (3^K − 1)/2 further ones, each once. The same with paths whose nodes carry 2, 3, 4 or 5 leaves. (c) Any tree with at least six leaves has room for this *on average*; from average to exact is open.

![a graceful tree of 67 nodes, eight forks on a path in red, and its linear diagram](figures/fronts.png)

* **Why it matters:** the longest lengths do not need stars with 12 leaves. Every large tree with a share of leaves and no busy node is now reached by a start that does not need forks either (above).
* [Proof](notes/proofs/fronts_B_31dec.md) (reader B, with own check); [referee A](tools/meet/referee/fronts_A.md); first writer [`FRONTS.md`](src/blurred/FRONTS.md).

## 50. What a fixed rule can put back: small steps are shifts, one large step exists

A step of an induction is handed a labelling it did not choose. Suppose it moves the old numbers by a fixed rule (old number x gets the new number φ(x), whatever the tree and the labelling).

* **Theorem (small rules; Proved, 1 Jan 2027, [proof](notes/proofs/fixed_rules_B.md) §§1 to 3).** Let the smaller trees have m nodes and let the step add s, with m ≥ 3s + 3. If the new lengths are different in every graceful tree on m nodes, then φ is a shift or a mirror image. If v stays on 0, the only thing it can add is **s leaves on v**.
* **Scope.** It says nothing about a step that looks at the tree or its labelling first, that treats the two sides differently, that is only asked to work on a narrower kind of labelling, or that adds more than about a third of the small tree.
* **Theorem (stretch; Proved, same page §4).** From any graceful labelling with v on 0: multiply all numbers by an odd k and fill the numbers between, edge by edge, by a recipe that does not depend on the labelling. The construction is that of fattening (§15), which asked for a growth placement; what is added is that any graceful labelling with v on 0 will do, and that each edge may have its own recipe. Blowing up into blocks: Koh, Rogers and Tan; Burzio and Ferrarese. ![stretch by 3](figures/fresh_eyes.png)
* Both by hand. Readers: [A](tools/meet/referee/fresh_eyes_A.md), [B](notes/proofs/fixed_rules_B.md), [fresh](tools/meet/referee/fixed_rules_fresh.md) (all AI).
* **Theorem (a hole for an unknown tree; Proved, 1 Jan 2027, [proof](notes/proofs/holes_B.md), by hand).** Cut a tree at a node w into P and an unknown tree T′ with t edges. If P is numbered so that it leaves free the numbers c + k, …, c + tk (or c − k, …, c − tk; w on c) and the lengths k, 2k, …, tk, then every graceful labelling of T′ with w on 0 fits: y gets c ± k·g(y). P has at least as many edges as T′, unless it has an α-labelling. The case k = 1 with an α-labelled P is Classical (Koh, Tan and Rogers 1979, Theorem 7, from our notes). ![one numbered part, two different trees in its hole](figures/large_rules.png)
* **Its limit (Proved, same page).** Two holes of this shape, t₁ and t₂ edges, need P to have at least t₁t₂ − max(t₁, t₂) edges. So two unknown parts that are each a fixed share of a large tree cannot both be fitted this way, and such cuts cannot be repeated side by side. Holes of other shapes are not excluded. Readers: [A](tools/meet/referee/holes_A.md), [B](notes/proofs/holes_B.md), [fresh](tools/meet/referee/holes_fresh.md) (all AI).

## 51. Spare pieces for the finish, whatever the degrees

Aim: a stated size from which every tree is graceful. Folz's theorem (§49) gives none, and as we read it the size comes out as a tower whose height itself depends on other constants ([map](notes/cutoff_map.md)). The first piece of a repair:

* **Theorem (the count; Proved, 1 Jan 2027, [proof](notes/proofs/supplies_B.md) §2, by hand).** Every large tree with at least ηn leaves and ηn non-leaves, after a few nodes are set aside, still has at least ηn/600 separate *windows* (a leaf with its parent of degree at most 320/η, or 4 nodes in a row of degree 2), and a set of *exchange nodes* whose degrees add to at least η²n/50000, with at least ηn/10 leaves to trade with. The shares depend on η alone, not on the degrees.
* **Theorem (the exchange; Proved, same page §3).** By swapping the numbers of an exchange node and a leaf with small chances, the average use of all lengths can be made even, with exchange nodes of every degree at once. A node of degree d does d times the work at the cost of one swap. This is a statement about averages; by itself it labels no tree. The swaps are from F. Folz (§14.2 of the paper), who follows Younso; the count, the recipes for every degree and their mixture are ours.
* Readers: [A](tools/meet/referee/supplies_A.md), [B](notes/proofs/supplies_B.md), [fresh](tools/meet/referee/supplies_fresh.md) (all AI). How it fits into Folz's proof (§5 of the page) is a reading, not proved.

![a window and two exchange nodes in a real tree, and its linear diagram](figures/supplies.png)

## 52. The longest edges first, whatever the degrees

The second piece of the repair of §51.

* **Theorem (opening; Proved, 1 Jan 2027, [proof](notes/proofs/opening_B.md) §§2 to 6, by hand).** Let a large tree have at least ηn leaves and at least ηn non-leaves, whatever the degrees of its nodes. Then its S longest lengths, S a fixed share of n, can be placed first, once each: the outer numbers on both sides are filled, few others are used, a fixed share of S of placed nodes can still supply each of the next lengths, and all other edges between placed nodes join nodes placed early at low numbers. Any small set of nodes given beforehand can be among those. All constants depend on η and the allowed error only and are chosen in one order.
* **Before this** F. Folz (§§13.2, 13.3 of the paper) had two routes, hubs or long branching paths, with a wide gap in the degrees between them. Folz's frame and both routes are used. Ours: three routes that overlap, so that no gap is needed, and the start from a path of 5 nodes.
* **Fails:** that every such opening can be completed. If one node only has even degree, its number is even in every graceful labelling; smallest example recorded: a node with three leaves and a fourth neighbour that has two leaves (7 nodes). The theorem allows for it (all early nodes on even numbers when needed).
* Readers: [first](tools/meet/referee/opening_A.md), [second](tools/meet/referee/opening_v2_A.md), [B](notes/proofs/opening_B.md), [fresh](tools/meet/referee/opening_fresh.md) (all AI). Programs on real trees of up to 10⁶ nodes with small constants: no failure ([report](notes/opening_second_program.md)). How it fits into Folz's proof is not proved.

![a real tree with its opening coloured, and its linear diagram](figures/opening_all_degrees.png)

## 53. Choosing without clashes, with numbers in place of limits

The third piece of the repair of §51.

* **Theorem (Lemma Q; Proved, 1 Jan 2027, [proof](notes/proofs/contacts_B.md) §§2, 3, by hand).** Many proposals each ask for a few things that can be used once (a part of the tree, a number, a length), and each thing may be open or closed by chance. If no thing is asked for more often than it is open, and any two things are asked for together at most c·λ^(K+2)/b² of the time, then almost everything asked for can be granted with no clash. Here K is the number of things in one proposal, λ the smallest share of a busy node, b how far the random choices are tied together, and c is written out. The statement is about proposals only, not about trees.
* F. Folz's Lemma 2.1 is the same statement with "tends to 0" in place of the number, and the method of proof is Folz's. Ours: the explicit bound, and that things at a busy node (number and length asked for as one pair) are allowed.
* **What it is for.** Edges at busy nodes, whatever their shares, can be handled by one of two passes with finitely many lists of constants (Lemma C, same page). That argument passed a referee, reader B and a fresh reader, but it takes sections of Folz's proof as given; no status yet.
* Readers: [A](tools/meet/referee/contacts_A.md), [B](notes/proofs/contacts_B.md), [fresh](tools/meet/referee/contacts_fresh.md) (all AI).

![a real tree with three busy nodes, and its linear diagram: at the busy node on 2 an edge's length is the number minus 2](figures/contacts.png)

## 54. A reserve that absorbs the last changes exactly

The fourth piece of the repair of §51.

* **Theorem (Lemma R; Proved, 1 Jan 2027, [proof](notes/proofs/reserve_B.md) §§2 to 5, by hand, given §53).** Some parents that still wait for a leaf (or pairs of ends that wait for two nodes between them), some numbers and some lengths are set aside at random. Then any later change of up to a fixed share ρ of each can be absorbed: if the counts and the parity are right, the changed parents, numbers and lengths fit together exactly, every one used once. ρ is written out, 10⁻¹⁵⁰θ²⁴, a fixed power of the constants before it.
* **Theorem (Lemma P; Proved, same page §6).** How often two things are asked for together by one part of the tree, with a stated constant.
* The reserve is F. Folz's (§§3, 4 of the paper, building on Montgomery, Dumas and Younso), where the errors tend to 0 as the tree grows. Ours: a fixed small share of errors is enough, and every constant.
* Readers: [A](tools/meet/referee/reserve_A.md), [B](notes/proofs/reserve_B.md) (AI).

![one repair in a real tree with 11 nodes: a length is used twice, a spare edge is opened, three edges are regrouped](figures/reserve.png)

## 55. Plenty of leaves and plenty of other nodes: a recipe for "large"

**Theorem (Proved, 1 Jan 2027, by hand).** For each 0 < η < 1/2 there is a number N(η), computed from η by a [finite table](notes/proofs/middle_case_B.md#9-the-recipe-for-nη), such that **every tree with n ≥ N(η) nodes, at least ηn leaves and at least ηn nodes that are not leaves is graceful**. N(η) is at most 16 exponentials, one on top of the other, over a fixed power of 1/η.

That such a size exists is a theorem of F. Folz (§49), whose plan and methods are used. In the order of that proof the constants form a tower whose height depends on other huge constants, as [we read it](notes/cutoff_map.md); here the height is 16 for every η. The change: no wide gap between busy and ordinary nodes is needed any more (§§51 to 54), and fixed small errors stand in place of errors that tend to 0. Every step used is proved on our pages.

**What it does not do.** N(η) is far beyond any computer check. Trees with few leaves, or with few nodes that are not leaves, are not covered, nor any tree below N(η). **The conjecture stays open.**

![three small trees and their linear diagrams: long stretches, plenty of both, nearly all leaves](figures/middle_case.png)

*The three kinds of large trees in Folz's proof, one small example each ([script](src/figs/middle_case.py)). The theorem is about the one in the middle.*

* [The whole proof](notes/proofs/middle_case_B.md) (reader B), read afresh by a [reader who had seen none of it](tools/meet/referee/middle_case_fresh.md); [referee A](tools/meet/referee/middle_case_A.md); [first version](notes/proofs/middle_case.md). All readers are AI; no mathematician has read it yet. Nothing in it rests on a computation; no labelling was made with it.

*Nearest work, added 1 Jan 2027:* [C. D. Long](https://hexagonmath.org/2612.09063v4) (27 Dec 2026, v4; primarily AI-generated by its own statement, not refereed, proof checked by us [only in part](notes/long_constants.md)) claims that **every** tree with n ≥ 10^550000 is graceful. If it holds, it contains this section with a far smaller size for every η that is not tiny.


## 56. Long stretches on average: a stated number

**Theorem L (Proved, 1 Jan 2027, by hand, [proof](notes/proofs/long_stretches_number_B.md)).** A *stretch* is a bare path between two nodes that are leaves or have three or more neighbours. **Every tree with N edges and m stretches, N ≥ 10^5610·m, is graceful.** Only the average stretch has to be long; single ones may be one edge. Nothing is asked of the number of neighbours.

That some such number exists is a theorem of F. Folz (Proposition 1.4 of [the paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf)), whose plan and method are used. Ours: the number, by Lemma Q (§53) in place of limits. The theorems of §49 on long stretches ask for *every* stretch to be long, but have far smaller constants.

![a tree with three legs, 54 edges, and its linear diagram: blue grown from the two ends, orange from the middle, five grey joins](figures/long_stretches_number.png)

*The method on a small tree ([script](src/figs/long_stretches_number.py); the openings were found by a solver). Blue paths start at the two ends of the line and use the longest lengths. Orange ones start in the middle and use the shortest. Five grey joins use the lengths between.*

* Readers: [A](tools/meet/referee/long_stretches_A.md), [B](notes/proofs/long_stretches_number_B.md) (AI). Nothing rests on a computation. Programs ran the joining from end to end for three-legged spiders with up to 3752 edges, openings by a solver: each came out graceful with exactly the legs asked for.
* With §55 and §57 there is one written size from which every tree is graceful (§58).

*Nearest work, added 1 Jan 2027:* [C. D. Long](https://hexagonmath.org/2612.09063v4) (27 Dec 2026, v4; primarily AI-generated by its own statement, not refereed, proof checked by us [only in part](notes/long_constants.md)) claims the same for N ≥ 10^1900 and N ≥ 10^1320·m, a smaller number, and one size for all trees, n ≥ 10^550000.

## 57. Nearly all leaves: a stated number

**Theorem F (Proved, 1 Jan 2027, by hand, [proof](notes/proofs/few_nonleaves_number_B.md)).** **Every tree with n nodes of which q are not leaves, n ≥ 10^400·q, is graceful.** Nothing is asked of the shape, or of where the leaves hang.

That some such number exists is a theorem of F. Folz ([paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§9 to 12), whose plan, method and most constants are used. Ours: an averaging step in place of one that as written costs about 10^(10^28), and the constants Folz leaves open. [B. Liu](https://arxiv.org/abs/2612.24069) claims the same with 10^1500 (not checked by us).

![a tree of 16 nodes with a pile of eight leaves at 0, and its linear diagram](figures/few_nonleaves.png)

*One busy node ([script](src/figs/few_nonleaves.py)). It gets 0, so a leaf on the number x has an edge of length x. The blue part uses the numbers 1, 3, 4, 5, 6, 9, 12 and the same lengths. The orange leaves take all the others, and both lists are complete.*

* Readers: [A](tools/meet/referee/few_nonleaves_A.md), [B](notes/proofs/few_nonleaves_number_B.md) (AI). Nothing rests on a computation. Programs ran the steps on scaled-down cases, in two large parts; no whole tree was numbered in one run.
* *One pile alone* (Lemma 1 there): about 10^40 leaves at one node for each other node are enough, at every size. [T. Choi](https://github.com/supertaejun544-cell/GracefulTreeConjecture-positive-consistent-labelings) (28 Dec 2026, AI-written, not checked by us) claims 131,072.
* **All three cases together** give [one written size from which every tree is graceful](notes/proofs/one_size.md), below a tower of 19 tens (§58). [C. D. Long](https://hexagonmath.org/2612.09063v4) claims 10^550000, far smaller (see §55).

## 58. Every tree above one written size

**Theorem (Proved, 1 Jan 2027, [proof](notes/proofs/one_size.md); the bound 19 by two programs).** **Every tree with at least n₀ = N(1/(2·10^5610)) nodes is graceful**, N being the recipe of §55. n₀ is below a tower of 19 tens, 10^10^…^10.

![three kinds of tree by their share of leaves, each with a small graceful example](figures/three_kinds.png)

*Hardly any leaves: then the bare stretches are long on average (§56). Nearly all leaves: §57. Everything between: §55. ([Script](src/figs/three_kinds.py).)*

* **Nearest work.** That all large trees are graceful, the three cases and how they join are F. Folz's ([paper](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), 21 Dec 2026), who states no size; the numbers are ours. [C. D. Long](https://hexagonmath.org/2612.09063v4) (27 Dec 2026) claims a far smaller size, n ≥ 10^550000; not refereed. We recomputed 184 of its inequalities and found none that breaks it ([table](notes/long_constants.md)); the argument itself is mostly unchecked.
* **What it leaves.** Trees from 36 nodes up to n₀: finitely many, and far too many for any computer. The Graceful Tree Conjecture is open.
* Readers: written by one AI reader, [refereed](tools/meet/referee/one_size_A.md) by another, the joining followed by a third.

## 59. The path has the fewest

**Conjecture (1 Jan 2027).** From 7 nodes on, **no tree has fewer graceful labellings than the path with the same number of nodes** (identical copies counted separately). It implies the Graceful Tree Conjecture, because a path always has a graceful labelling (Rosa 1967).

![path, next lowest tree and star on 12 nodes, and the ratio to the path](figures/path_fewest.png)

* **Evidence.** All trees of 7 to 17 nodes (two programs to 12, one from there). Fails at 6 nodes (12 and 16 against the path's 24). The next lowest tree is 1.12 to 1.70 times the path to 15 nodes ([note](notes/shift_order.md)); three-legged trees pull away on average, 1.4 times at 10 nodes and 16.6 times at 26.
* **Stronger, Observation, 7 to 11 nodes.** For every k, the path has the fewest numberings 0, …, n−1 with at least k different lengths.
* **The average. Proved** ([proof](notes/proofs/path_mean_B.md), by hand, every n ≥ 4; [referee A](tools/meet/referee/path_mean_A.md), reader B). Put 0, …, n−1 on the nodes at random: **the average number of different edge lengths is smallest on the path and on no other tree, and largest on the star and on no other tree.** Every tree shift strictly raises it. Method: Csikvári's shift, and reversing a stretch of places. For one length d ≥ n/2 and a shift along one edge this is [Wu, Yan and Zhang's](https://arxiv.org/abs/1411.7458). It does not show that any tree is graceful. ![one step of the proof, and the chance of missing each length](figures/path_mean.png)
* **A likely reason.** In every graceful labelling the distances of the arcs' midpoints from the centre of the line obey an exact [midpoint rule](GLOSSARY.md#midpoint-rule) (**Proved**, [proof](notes/proofs/midpoint_B.md)): branch nodes make room, leaves take it away. On average the path has the least room of all trees (Observation, 7 to 11 nodes; [note](notes/path_outside_in.md)).
* **Trees with big piles of leaves. Proved** (same page). The rule caps the number of graceful labellings of the path, and leaves at one node can be exchanged freely. So the conjecture of this section holds for every graceful tree with enough of its leaves at few nodes, for instance every caterpillar on 100 nodes with 60 leaves at one node. The cap, 2·∏(1+⌊√j⌋) over j < n−1, is [stated by B. Correll](https://github.com/bcorrell/Graceful-Permutations); the proof on that page is ours ([fresh reader](tools/meet/referee/path_bound_fresh.md)).
* **Trees with few leaves: open.** The smallest case is the path with its end leaf moved one in. It leads for every fixed number on the node next to the last three (Observation, 12 to 17 nodes; fails at 9 to 11); no proof ([note](notes/closest_rival.md)).
* **Towards all lengths.** L_j = number of numberings in which all of the j longest lengths occur; j = n−1 is the conjecture above. For j = 3 the path alone has the fewest, for every n ≥ 6: **Proved** ([proof](notes/proofs/longest_lengths_B.md); 6 to 16 nodes by two programs, the rest by hand). The same for each fixed j ≥ 2 once n ≥ (2^14·j)^(2j²): **Proved** (same page; [fresh reader](tools/meet/referee/longest_lengths_fresh.md)); for every j at 7 to 12 nodes (Observation). Open: j a fixed share of n.
* **Why this way.** All trees compared have the same number of nodes, and the path, where adding leaves gets stuck (§32), is the starting point. Csikvári's [tree shift](GLOSSARY.md#tree-shift) leads from it to every tree. One shift alone does not do: some lower the count, from 8 nodes on.
* **Nearest work.** [Anick 2016](https://doi.org/10.1016/j.dam.2015.05.031) counts all trees to 17 nodes and remarks that trees with one long path have unusually few labellings; no minimum is stated there. Path counts: [A006967](https://oeis.org/A006967).

## 60. Gluing at 0, with one spare leaf

For a rooted tree T with n nodes let L(T) be the number of graceful labellings of T *with one more leaf at the root*, 0 on the root.

**Conjecture (2 Jan 2027), glue.** Two rooted trees with at least 2 nodes each, glued at their roots, have L(T∨S) ≥ L(T)·L(S).

**Fails, plant.** Hang T by its root under a new root; n·L(T↑) ≥ L(T) is true for every tree to 12 nodes and false at 18: the root joined to x, x joined to the middles of stars with 6 and 8 leaves (ratio 12/17, and smaller for larger stars). Together the two would have implied the Graceful Tree Conjecture by induction ([note](notes/spare_leaf.md)).

![the two rules on small trees](figures/spare_leaf.png)

* **Evidence.** Glue: all pairs whose glued tree has at most 14 nodes (47,097 of them at 14), and many larger ones near stars and two stars, to 39 nodes ([referee A](tools/meet/referee/spare_leaf_A.md)). None below; exactly tight, with a star on one side.
* **What is inside.** For trees in which every number of neighbours is odd, *plant* needs 0 on the root of T itself, a case of Van Bussel's conjecture. *Glue* holds when one tree is a star on its middle; *plant* holds for double stars rooted at a middle ([note](notes/spare_leaf_plant.md), unrefereed).
* **Without the spare leaf.** Let Z(T) count the labellings of T itself with 0 on the root. Conjecture (1 Jan): Z(T∨S) ≥ max(1, Z(T))·max(1, Z(S)), except for a root joined to the middles of two stars that fails Van Bussel's divisor rule (§15). This contains Van Bussel's 2004 conjecture on which nodes can carry 0; new is the product, when both counts are at least 1 ([note](notes/gluing.md)). All 203,073 pairs to 15 nodes, and about 112,000 larger ones chosen to break it ([referee A](tools/meet/referee/gluing_A.md)).
* **Known cases.** One more leaf at the root. [Two rules](notes/gluing_cases.md) (unrefereed; the first in the spirit of Huang, Kotzig and Rosa 1982) give more, among them: any two parts, once enough leaves hang at the root as well (that enough leaves always do is [Superdock](https://arxiv.org/abs/1403.1564), Corollary 5.10; the note adds a bound when both counts are at least 1). Open: everything else, already a leg of 2 nodes on every tree.
* **Where it comes from.** §59 for spiders, with 0 on the first node of the moved leg ([note](notes/one_number_fixed.md)).

## 61. Next to one big pile, 0 can go anywhere but between two stars

**Theorem (Proved, 2 Jan 2027, [proof](notes/proofs/theoremZ_B.md)).** Take a tree, a node p and a neighbour v of p, and hang b new leaves at p. **For every b from some size on, which depends only on the tree we started from, v can carry 0, unless the whole tree is two stars joined at v**, one around p and one around the other neighbour of v. Two stars fail for infinitely many b (whenever the number of edges is a prime).

![two stars, where v cannot be 0, and a tree with two leaves moved, where it can, with its linear diagram](figures/zero_anywhere.png)

* **Why two stars stand alone.** The pile takes every number that is left, so the other nodes only need numbers that are, as a set, the lengths of their edges. Two leaves on one node on h can have y and h−y. Trouble comes from a child without a partner; any second loose end in the tree repairs it, and two stars have none.
* **Nearest work.** [Superdock](https://arxiv.org/abs/1403.1564) (Corollary 5.10) has 0 on p itself, and his proof gives 0 on v for infinitely many b. The exceptions, and the conjecture that they are the only ones, are Van Bussel's (2004). Pairs, halves and the path of three are in Folz's paper.
* **Not covered:** nodes further from the pile, several piles, and a bound on b that grows only in step with the rest of the tree.

## 62. Long stretches: 0 on any node that is not a leaf

**Theorem N (Proved, 2 Jan 2027, by hand, [proof](notes/proofs/theoremN_B.md)).** A *stretch* is a bare path between two nodes that are leaves or have three or more neighbours. **In every tree with N edges and m stretches, N ≥ 10^8831·m, every node that is not a leaf can carry 0.** [§56's Theorem L](notes/proofs/long_stretches_number_B.md) says such trees are graceful; here the node on 0 is named in advance. In particular: every tree with at most 10^−8832·n leaves.

![two ways to start, a tree with three leaves and the named node on 0, and its linear diagram](figures/zero_few_leaves.png)

* **How.** Blue grows from the two ends of the line and holds every leaf and branch node; orange, bare paths only, fills the middle; grey joins them. That leaves an even number of loose ends outside, and the method needs an odd one: so one edge from the outside to the middle (red) is fixed in advance.
* **Leaves are different.** A leaf at the end of a bare path of s edges can carry 0 if N−s ≥ 10^8831·m (leaf rule, §15). Otherwise it may fail however long the path: hang it at the middle of two stars with a, b ≥ 1 leaves, a+b+2 a prime.
* **Method** of [Folz](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), who showed that such trees are graceful. Which nodes can carry 0 is Van Bussel's question (2004); paths are classical (Rosa 1977, Cattell 2007).
* Readers: [A](tools/meet/referee/theoremN_A.md), B (the proof), and a [fresh one](notes/proofs/theoremN_fresh.md) for the new parts (AI). Nothing rests on a computation.

## 63. Large trees that are not nearly all leaves: 0 on any node that is not a leaf

**Theorem M (Proved, 2 Jan 2027, by hand, [proof](notes/proofs/theoremM_B.md)).** For every η > 0 there is a size from which, in every tree with at least ηn leaves and at least ηn other nodes, every node that is not a leaf can carry 0.

Together with [§62](#62-long-stretches-0-on-any-node-that-is-not-a-leaf), which takes the trees with very few leaves:

> **For every η > 0 there is n₀ such that in every tree with n ≥ n₀ nodes, at least ηn of them not leaves, every node that is not a leaf can carry 0.**

![a tree where v cannot carry 0; a tree with a start, and its linear diagram](figures/zero_middle_case.png)

* **How.** The longest lengths are placed first, and the very first go to edges near the named node, which stands on 0. About thirty ways to start, listed by hand, cover every surrounding the node can have. After that the method of §55 takes over.
* **What is left** of Van Bussel's conjecture (2004) for the nodes that are not leaves of large trees: trees that are nearly all leaves ([§61](#61-next-to-one-big-pile-0-can-go-anywhere-but-between-two-stars), [target](notes/target.md)). His exceptions are there.
* **Leaves are different.** The far end of a bare path can carry 0 exactly when its other end can in the tree without the path (§15); so the two-star exceptions give leaves that never can. And since that other tree may be small, settling the leaves of all large trees would settle every tree ([picture](figures/leaf_is_everything.png)).
* **Method** of [Folz](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), who showed that large trees are graceful. A named node for trees with many nodes of degree 8 or more: Dumas (Theorem 8.1).
* Readers: [A](tools/meet/referee/theoremM_A.md), who found a gap that was [repaired](notes/zero_middle_repair.md); B (the proof); and a [fresh one](notes/proofs/theoremM_fresh.md) (AI). No step rests on a computation.

## 64. Many piles of leaves: 0 on any node that is not a leaf

**Theorem MP (Proved, 2 Jan 2027, by hand, [proof](notes/proofs/theoremG_B.md)).** A *pile* is the set of leaves at one node. Let a tree have q nodes that are not leaves, and set its 2·10⁵² largest piles aside. **If the other piles have together at least 10¹⁹⁰·q leaves, every node that is not a leaf can carry 0.**

![a tree with three piles, the named node on 0, and its linear diagram](figures/zero_piles_linear.png)

* **How.** In [§57](#57-nearly-all-leaves-a-stated-number) the longest lengths are paid by a pile on 0. Here the named node v is on 0 and has no pile to speak of. But only the first few lengths (blue) need touch it. One number next to the end is kept free for a node with a pile anywhere else, whose leaves go on (orange).
* **What is left** of the trees that are nearly all leaves: between 1 and 2·10⁵² piles, each as many times larger than all the rest together as we like. Van Bussel's exceptions, two stars joined at a node, are of this kind. [Target](notes/target.md).
* **Method** of [Folz](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §§9 to 12, in the form of §57. The question which nodes can carry 0 is Van Bussel's (2004).
* Readers: [A](tools/meet/referee/theoremG_A.md), B (the proof), and a [fresh one](notes/proofs/theoremMP_fresh.md) (AI). No step rests on a computation; the fresh reader's program also carried seven scaled-down trees with 98 to 256 million edges through the whole construction (**Observation**).

## 65. One giant pile: how big is enough, and nodes further away

**Theorem OP (Proved, 2 Jan 2027, by hand, [proof](notes/proofs/theoremOP_B.md)).** Let one node p of a tree have a pile of at least 2²⁶¹·s leaves, where s counts all the other nodes.

1. **Every neighbour of p that is not a leaf can carry 0, unless the tree is two stars joined at it.** ([§61](#61-next-to-one-big-pile-0-can-go-anywhere-but-between-two-stars) had this from an unknown size on.)
2. **A node v further away that is not a leaf can carry 0 if the other branches at p hold enough [helper branches](GLOSSARY.md#helper-branch)**: at most one for each node on the way from p to v and for each branch hanging at that way. A bare path of 4 nodes hung at p is the smallest.

![a tree with one pile, v at distance two, and a path of 4 nodes at p; its linear diagram](figures/zero_one_pile.png)

* **How.** Seen from p, every leaf of the pile has a number equal to its length, so the pile takes whatever is left, and the other nodes need numbers that are, as a set, the lengths of their edges. Near v a node can be left whose number has no length. A helper branch takes up one such number (green and orange in the picture).
* **Further:** helper branches elsewhere in the tree count too ([Theorem 2⁺](notes/proofs/theoremOP_B.md#9-my-own-lead-absorbers-at-the-top-nodes-count-too), one referee, not yet Proved). **Open:** v further away, with too few of them. No exception is known there.
* **Method** of Superdock ([arXiv:1403.1564](https://arxiv.org/abs/1403.1564), Corollary 5.10: 0 on p itself) and of [Folz](https://github.com/Altifina-Dev/graceful-tree-lean/blob/main/manuscript/paper.pdf), §9. The question is Van Bussel's (2004).
* Readers: [A](tools/meet/referee/theoremOP_A.md), B (the proof), and a [fresh one](notes/proofs/theoremOP_fresh.md) (AI). No step is machine-only.
