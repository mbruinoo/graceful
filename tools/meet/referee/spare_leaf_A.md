# Referee A: the two spare-leaf rules (2 January 2027 UTC)

Brief: [spare_leaf_test](../../../notes/briefs/2027-01-02_spare_leaf_test.md). Target: [spare_leaf](../../../notes/spare_leaf.md).
Programs: [`spare_leaf_check/`](spare_leaf_check) (`sh run.sh DIR`). `src/glue/` was not read or run.

## Verdict

**Rule 2 (plant), n·L(T↑) ≥ L(T), Fails.** Smallest found: **18 nodes**. T is a root joined to a node x that is joined
to the middles of a star with 6 leaves and a star with 8 leaves.

| | L(T) | L(T↑) | n·L(T↑)/L(T) |
|---|---|---|---|
| a = 6, b = 8, n = 18 | 51·6!·8! = 1,480,550,400 | 2·6!·8! = 58,060,800 | 12/17 = 0.706 |

Two programs sharing no code give these numbers: `solve.h` (places the lengths from the top down) and `confirm.py`
(numbers the inner nodes, then deals the leaves). They also agree at (a,b) = (2,4), (3,3), (4,4), (8,8), (10,10).
Every node of this T has odd degree.

**No constant or polynomial factor in place of n repairs it, on the evidence.** For a = b = 8, 10, …, 18 (n = 20 to 40),
L(T↑)/(a!·b!) is 4 every time, while L(T)/(a!·b!) is 94, 280, 956, 3468, 12910, 48664 (nearly 4 times more at each step).
The ratio is 0.0033 at a = b = 18. **Observation**, n ≤ 40 on this family.

**Rule 1 (glue), L(T∨S) ≥ L(T)·L(S), survives.** No pair below in anything tried. It stays a **Conjecture**.

**What still gives the induction.** Rule 1 as it is (or only "> 0 when both are > 0") and rule 2 only as
**"L(T) > 0 gives L(T↑) > 0"**. That form is not contradicted: L(T↑) > 0 on the whole family to 40 nodes. It is not
easier than known open questions: for T with all degrees odd it says at least Van Bussel's conjecture for T (parity
argument of [spare_leaf_plant](../../../notes/spare_leaf_plant.md) §2; I followed it, my counts do not use it).

**Where 18 sits.** No counterexample to rule 2 among all rooted trees with at most 13 nodes, or among all trees with
every degree odd with at most 16 nodes. Trees with 14 to 17 nodes with some even degree, and 15 or 17 nodes, were not
all tried, so a smaller one may exist.

## The implication

Checked, right. One node: L = 1. A root with one neighbour is T′↑ and needs only "L(T′) > 0 gives L(T′↑) > 0". A root
with more neighbours is A∨B with both parts of 2 nodes or more and needs only "both > 0 gives > 0". A leaf of any tree,
the rest rooted at its neighbour, then gives a graceful labelling. So the logic stands; only the stated rule 2 is false.

**Part of rule 1 has a two-line argument (unrefereed).** If S is a star on its middle with k leaves (a single edge is
k = 1), then L(T∨S) ≥ (k+1)!·L(T) = L(S)·L(T). Take a labelling counted by L(T), with the spare leaf on a. Put k new
leaves at the root on the next k numbers, and hand the k+1 numbers out among the k+1 root leaves in every order. All
results are different. (The other worker's page has the same argument.) So "one side a single edge" cannot fail.

## What was run

| what | result |
|---|---|
| `enum.cpp`: all graceful trees to 14 edges. Rule 1: all pairs, glued tree of at most 14 nodes (47,097 pairs at 14) | none below; least 1 |
| the same, rule 2: all rooted trees to 13 nodes | none below; least 1 (n even) or 2 (n odd), at the star on its middle |
| `cross.cpp` (second method), the same to 12 nodes | same least values and counts of failures |
| rule 1, named sides (single edge, paths of 3 and 4 nodes, small planted stars) with planted stars, D(a,b), planted D(a,b), near stars; pairs of planted stars; glued tree to 26 nodes | none below |
| rule 1, every side of 3 or 4 nodes that is not a middle star, with a pile of k = 3, 6, 9, 12 leaves and at most 5 other nodes | none below; least 2 |
| rule 1, planted star with planted star (glued: D(a,b) at its middle), to 39 nodes | none below; least 3 |
| rule 2, pile of k leaves and at most 5 other nodes, k = 5 to 18 (some values skipped); at most 7 others, k = 6 to 14 | none below |
| rule 2, two piles 1, 2, 3 steps apart, a+b ≤ 26, root anywhere | none below (the run ended before 4 steps apart) |
| rule 2, all trees with all degrees odd: n ≤ 16 all; n = 18, the 560 most symmetric of 1649 | **one below at 18** |
| rule 2, the family above, every a ≤ b, to 40 nodes | many below, first at (6,8) |

The page's limit "1.03 goes to 1": **Observation**, for the root with k leaves (k even, k ≤ 40) and a child with two
leaves, n = k+4, L(T) = 2·k!·(k+1)(k+2)(k+4)/4 and L(T↑) = 2·k!·(k+2)²/4, so the ratio is exactly (k+2)/(k+1).
It tends to 1 from above for even k; for odd k it stayed above 2.

Not done: random trees to 20 nodes and the growth of the ratio far from stars (items 4 and 5 of the brief), and the
own lead. The brief's stopping rule applied first.

## Literature (about half an hour; nothing here is a full search)

No inequality between the number of graceful labellings of a tree and of its parts, with a leaf on the root, was found.

| source | how far read | what is in it |
|---|---|---|
| [Adamaszek, math/0608513](https://arxiv.org/abs/math/0608513) | passages (§1, §4) | Lemma 1, credited to Aldred–Širáň–Širáň and an earlier paper: for paths, G(r+2m; j) ≥ G(2m; j, j+m)·G(r; j), G counting labellings with given end numbers. The nearest product inequality seen; one factor is restricted |
| Aldred, Širáň, Širáň, Discrete Math. 261 (2003) | not read (host not allowed in this session); search summary only | growth of the number of labellings of paths |
| Anick, Discrete Appl. Math. 198 (2016) 65–81 | not read (host not reachable); search summary only | counting labellings of trees |
| [Li, arXiv:2610.34877](https://arxiv.org/abs/2610.34877) | passages (word search) | total number over all trees; nothing on rooted counts |
| [Niu, arXiv:2605.02303](https://arxiv.org/abs/2605.02303) | passages | Lemma 3: leaves added at the node on 0 keep gracefulness (classical idea) |
| [Okechukwu, arXiv:2611.01340](https://arxiv.org/abs/2611.01340) | abstract | supertrees; not about counts |
| Van Bussel 2004 | not re-opened | as recorded in this repository |
