# The tree-counting series and graceful labellings: what the link is, and what can be done with it

*Independent reader, 26 Dec 2026. Brief: [`briefs/2026-12-26_tree_function_link.md`](briefs/2026-12-26_tree_function_link.md).
One writer, not refereed. Programs in `/tmp/claude-0/s/803099074469/scratchpad/treefn/` (`mt.py`, `rec.py`, `rate.py`, `alpha.py`); they are
short and are described below well enough to rewrite. Nothing committed.*

## What was found

**The link is not a coincidence, but it is a link to counting all trees together, and every route I tried stops at the
same place: the count cannot tell which tree it is counting.** The Graceful Tree Conjecture is a statement about each
tree shape separately, including the worst one. So the helm's verdict survives for a proof. It does not survive as
"nothing to run": one exact identity and one experiment came out, both with a first small case done.

1. **The nearest relative of our picture is the *other* tree family with the same recipe** (§1). The (n−1)! placements
   of [README §1](../README.md) are, as lists of numbers, exactly the codes of *recursive trees* (trees whose nodes are
   numbered in the order they were added). The n^(n−1)/n! series counts rooted labelled trees. Both come from the one
   rule "a node carries any set of children", read once without an order of arrival and once with one. **Classical**
   (Bergeron, Flajolet, Salvy 1992, varieties of increasing trees); the remark that placements carry the second code is
   mine and elementary.
2. **Conjecture B says something about recursive trees** (§1). A growth placement is a recursive tree (arrival order =
   longest arc first). So Conjecture B (Horton's edge search conjecture, [README §3](../README.md)) reads: *every tree
   shape has an order of arrival that some growth placement realises.* **Experiment run, 8 to 10 nodes:** the share of a
   shape's recursive trees that are realised never falls below about half the overall share (§1, table). That is an
   **Observation (n ≤ 10)**, and it is the experiment I would push further.
3. **An exact determinant identity for the number of gracefully labelled trees** (§2): it is one coefficient of the
   matrix-tree determinant, and an alternating sum of spanning-tree counts of "distance graphs". Checked against
   [OEIS A033472](https://oeis.org/A033472) for 2 to 11 nodes. It also gives, by determinants alone, how many edges the
   node on each number has on average. It cannot see the shape. I did not find it in print (two searches; thin).
4. **The count of all graceful trees is already known to the accuracy this machinery gives**: S. Li,
   [arXiv:2610.34877](https://arxiv.org/abs/2610.34877) (abstract read, not the paper), log τ(N) = N log N − N log(πe/2)
   up to 152(1+log(N+1))⁴, by "rainbow maps", which are the maps-and-trees objects of the tree function. In
   [`rainbow_26dec.md`](rainbow_26dec.md) this paper is already filed as "exact, but the tree is not chosen". That
   sentence is the whole obstruction.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| recursive tree | a tree on nodes 1..n in which every node except 1 is joined to exactly one earlier node; code (q_1..q_{n−1}) with q_j ≤ j = "node j+1 is joined to node q_j". There are (n−1)! | n = 3: codes (1,1) star at 1, (1,2) path 1–2–3 |
| arrival order | in a growth placement, number the nodes in the order the arcs bring them in: the node on 1 first, the node on n second, then one new node per arc, longest arc first | 4 nodes, arcs {1,4}, {2,4}, {2,3}: the nodes arrive in the order 1, 4, 2, 3, so the recursive tree is the path 1–2–3–4 |
| rate of a shape | (recursive trees of that shape that some growth placement realises) ÷ (all recursive trees of that shape) | path, 10 nodes: 8 of 256 |
| distance graph D_n(S) | nodes 1..n, two nodes joined when their distance on the number line is in the set S | S = {1}: the path; S = {1..n−1}: every pair joined |
| nested | an α-labelling in which a block of consecutive numbers around the gap with every arc above it is itself a tree, the rest is a tree, and one edge joins them: "one α-labelled tree tucked inside another" | §3 |

## 1. Placements are recursive-tree codes; growth placements are recursive trees

A placement gives the arc of length n−j one of j positions (j = 1..n−1). A recursive tree gives node j+1 one of j
parents. Same product set, (n−1)! elements, exponential generating function −log(1−z). Rooted labelled trees have
T(z) = z·exp(T(z)), coefficients n^(n−1)/n!. In the language of Bergeron, Flajolet and Salvy both are the family with
degree function exp: T = z·exp(T) for "simple" trees and Y′ = exp(Y) for increasing ones. So the Adomian/Lagrange
coefficients and our (n−1)! are two readings of one recipe. (I did not open Abbaoui and Cherruault 1994; that their
coefficients are n^(n−1)/n! is taken from the brief. The series itself is Classical: Cayley, Lagrange inversion.)

The two readings of one code do not give the same tree: position q of the arc of length n−j joins numbers q and q+n−j,
which need not touch the tree built so far. They agree in spirit exactly on **growth placements**: each arc, longest
first, has one end in the tree and brings one new node. Numbering nodes by arrival turns the graceful tree into a
recursive tree. `rec.py` enumerates growth placements and this map:

| nodes | placements (= recursive trees) | growth placements | distinct recursive trees realised | shapes realised / all shapes |
|---|---|---|---|---|
| 6 | 120 | 32 | 32 | 6 / 6 |
| 7 | 720 | 116 | 116 | 11 / 11 |
| 8 | 5040 | 412 | 412 | 23 / 23 |
| 9 | 40320 | 1764 | 1764 | 47 / 47 |
| 10 | 362880 | 7888 | 7876 | 106 / 106 |
| 11 | 3628800 | 40220 | 40122 | 235 / 235 |

The map is one-to-one up to 9 nodes and nearly so after. The sequence 4, 12, 32, 116, 412, 1764, 7888, 40220 is not in
the OEIS (one search of the terms). The realised share roughly halves with each node (0.082, 0.044, 0.022, 0.011).

**Why this is a handle at all.** The number of recursive trees of a given shape is known in closed form for every
tree of every size: root it at v, and the number of arrival orders is n!/∏(sizes of the branches below each node)
(the hook formula for trees, Knuth), summed over v and divided by the symmetries. So the denominator of the rate of a
shape needs no search. Conjecture B is "no shape has rate 0".

**First case (`rate.py`, all shapes, 8 to 10 nodes).** Before running I expected thin shapes (paths, long spiders) to
have rate far below the overall share, since they have few arrival orders. That was wrong:

| nodes | overall share | lowest rate, and the shape | path | fewest realised, star aside |
|---|---|---|---|---|
| 8 | 0.082 | 0.038 (10 of 266): a centre with a node carrying 2 leaves and two legs of 2 nodes | 6 of 64 = 0.094 | 4 (a path of 4 nodes with 2 leaves on each end) |
| 9 | 0.044 | 0.025 (6 of 240): a path of 6 nodes with 3 leaves on one end | 6 of 128 = 0.047 | 6 |
| 10 | 0.022 | 0.0106 (12 of 1134): a centre with a node carrying 4 leaves and two legs of 2 nodes | 8 of 256 = 0.031 | 8 (the path, and the spider with three legs of 3 nodes) |

(Shapes are printed by the program as nested brackets from the centre; I have not drawn them.) **Observation (n ≤ 10):
every shape's rate is at least 0.46 of the overall share.** The star has rate 1 (2 of 2).

**The experiment worth running.** Push `rate.py` to 14–16 nodes (it is a 60-line Python script; in C++ with the hook
formula for the denominators it needs only the growth placements, which `growsolve` already walks), and record
min over shapes of rate ÷ overall share. If that stays bounded below, the statement "growth placements hit every
shape at a rate comparable to the average" is a clean quantitative strengthening of Conjecture B that has the
tree-function numbers in it. **What would end it:** the ratio falling steadily with n, or the absolute numbers staying
tiny. The second already shows: 4, 6, 8 realised arrival orders for the worst shape at 8, 9, 10 nodes. So there is no
margin in the count itself, and I do not see how a counting argument could prove the ratio bound. It is a
measurement to steer by, not a route to a proof.

## 2. The matrix-tree identity

Give the edge between numbers i and j the weight x_{|i−j|}, form the Laplacian matrix, delete one row and column.
Kirchhoff's theorem (Classical): the determinant is the sum, over all spanning trees of the complete graph on 1..n, of
the product of the weights. A tree is gracefully labelled exactly when its monomial is x_1 x_2 ⋯ x_{n−1}. So

> τ(n) = number of gracefully labelled trees on n nodes = coefficient of x_1⋯x_{n−1} in det L(x)
> = Σ over sets S of lengths of (−1)^(n−1−|S|) · (number of spanning trees of D_n(S)).

The top term (S = everything) is Cayley's n^(n−2); the rest of the sum removes the trees that repeat a length.
`mt.py` evaluates the sum with exact integer determinants: 1, 2, 4, 12, 40, 164, 752, 4020, 23576, 155632 for 2 to 11
nodes, equal to the terms on the [A033472](https://oeis.org/A033472) page (read 26 Dec 2026).
**Status: the identity is a complete two-line argument from a Classical theorem, one writer.**

*Refinement by number.* Multiply the weight of edge ij also by y_i·y_j. The same coefficient is then
Σ over gracefully labelled trees of ∏ y_i^(edges at the node on i). This is where Lagrange inversion lives for ordinary
trees (it counts them by the number of edges at each node). First case, 9 nodes, y_i = 2 at one number: the average of
2^(edges at the node on i) over all 4020 trees is 7.85 at the two end numbers, 4.49, 3.48, 3.06, 2.99 towards the
middle. So the nodes with many edges sit at the ends, as the random-play notes already saw
([`src/attack2/explore/game/REPORT.md`](../src/attack2/explore/game/REPORT.md)), now as an exact statement.

*Same for α-labellings.* With the gap after number k fixed, use only pairs i ≤ k < j: the bipartite Laplacian, whose
plain count is the Classical p^(q−1)·q^(p−1). The α grid of the brief (one cell on each diagonal) is this.

**Why it dies for the conjecture.** A determinant adds up all spanning trees. It can be refined by anything that is a
product over edges or over nodes (lengths, which number has how many edges), and by nothing that depends on how the
tree hangs together. Two trees with the same number of edges at each node are indistinguishable to it, and every list
of edge-counts that a tree can have is already the list of a caterpillar, which is graceful (Rosa 1967). So the
strongest existence statement this route can reach is one we have. The alternating signs also block any "at least"
bound for a sub-family.

## 3. Lagrange inversion as the calculus of "tuck one into another"

Lagrange inversion is what one uses when objects are built by substitution: a tree is a root with trees hung on it.
Graceful labellings do not come apart like that (remove a node and the rest is not graceful on its own numbers).
α-labellings partly do: a block of consecutive numbers around the gap with every arc above it can hold a whole
α-labelled tree, joined to the outside by one edge, and the outside closes up to an α-labelling. If *every*
α-labelling were built this way from a small stock, the counting series would satisfy an equation of the type
A = z·φ(A), and the stock could be read off.

`alpha.py` counts α-labelled trees and the nested ones (handle in the Words table; a leaf on k or k+1 counts):

| nodes | α-labelled trees | nested | not nested | share not nested |
|---|---|---|---|---|
| 6 | 18 | 18 | 0 | 0 |
| 7 | 46 | 44 | 2 | 0.043 |
| 8 | 132 | 120 | 12 | 0.091 |
| 9 | 418 | 366 | 52 | 0.124 |
| 10 | 1456 | 1218 | 238 | 0.163 |
| 11 | 5510 | 4424 | 1086 | 0.197 |
| 12 | 22584 | 17272 | 5312 | 0.235 |

The totals are OEIS A392797 as the OEIS search page reports it ("number of alpha-labelings of trees on n vertices",
known to 29 nodes); I did not open the entry itself. **Observation (n ≤ 12):** the share that is not nested rises by
about 0.035 per node. The totals grow like a factorial (successive ratios 2.9, 3.2, 3.5, 3.8, 4.1), and for
factorially growing counts the general expectation (Bender 1975 for clean sequence constructions; not checked to apply
here, since a nested labelling can be nested in several ways) is that the indivisible ones take over. So no closed
equation, and tucking reaches a shrinking share of α-labellings. This agrees with what the notebook found tree by tree
(labellings from which "no edge can be removed to leave two pieces that are each α-labelled").

## The three most serious attempts, and where each stops

| Attempt | What it gives | Where it stops |
|---|---|---|
| Matrix-tree determinant with one variable per length (§2) | exact count of all gracefully labelled trees; average edge-counts by number | blind to shape; edge-counts alone are already covered by caterpillars; alternating signs |
| Maps and the tree function (Li's rainbow maps; first-moment reasoning) | the count to within e^O(log⁴ N); so the *average* shape has enormously many labellings | the conjecture needs the minimum over shapes; no second-moment or per-shape statement comes out of a series that sums over shapes |
| Substitution / Lagrange for α-labellings (§3) | a census of nested against not nested | not nested share grows; decomposition not unique; no functional equation |

What is left standing is §1: the recursive-tree reading of Conjecture B and the rate experiment.

## Not checked

* Abbaoui and Cherruault 1994 and Li's paper were not opened (abstract or search summaries only). Bergeron, Flajolet
  and Salvy 1992, Bender 1975 and the hook formula are cited from memory, not re-read.
* Literature search was four web searches and two OEIS term searches. "Not found in print" for the determinant
  identity and for growth placements as recursive trees is therefore weak. Whitty's work on graceful trees and
  determinants (named in Li's abstract as "Whitty numbers") was not looked at and is the first place to check.
  `tools/meet/referee/younso_read.md` lists a paper "counting by determinants; parity rules for the degrees at 0 and
  m"; I did not read it, and it may already contain §2.
* The rate table is for 8 to 10 nodes only; each program is a single implementation with no second check, except that
  `rec.py` and `rate.py` agree on the totals and every shape is realised (as Horton's check to 29 nodes requires).
* The arrival-order convention roots every growth placement at the node on 1. Rooting at the node on n gives the
  mirror image and the same counts; I did not try other conventions.
* No figure was drawn.
