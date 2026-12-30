# Three legs of 18 or more, any lengths; so six-leg spiders with long legs (30 Dec 2026)

**Found** (first draft, computer-assisted, not refereed). **Every spider with three legs of at least 18 nodes each has an α-labelling with 0
on the centre**, whatever the three lengths are. Gluing two of them at the centres (Huang, Kotzig and Rosa 1982):
**every spider with six legs of at least 18 nodes each is graceful** (indeed has an α-labelling). Nothing is asked about how the lengths
compare. With Panpa, Imnang and Wasuanankul 2025 (every three-leg spider is graceful with 0 on the centre): **a six-leg spider is
graceful if three of its legs have at least 18 nodes**, the other three arbitrary. Six-leg spiders were not found settled in what we have
read (spiders are settled up to five legs).

This supersedes the inequalities of [`FEWLEAVES.md`](FEWLEAVES.md); that page's hand proof stays the readable special case.

![the rule on a small case](fewleaves_three_legs.png)

*(The picture is the hand-proved case of [`FEWLEAVES.md`](FEWLEAVES.md): legs of 12, 13 and 19 nodes. The general case uses other
orders of the same kind of blocks.)*

## Words

| Handle | Plain meaning |
|---|---|
| places | colour the nodes in two colours; number each colour 0, 1, 2, …; α-labelling = the sums along the edges are 0, …, n − 2, once each |
| block, boundary, cut edge | a piece of a leg (a path) labelled by itself and stacked above the others; between neighbouring blocks; a tree edge between two blocks |
| arrangement | how many pieces each leg has (1, 2 or 3), the order of the blocks, and which tree edge serves which boundary |
| polyhedron | the set of leg lengths (given by linear inequalities) for which one arrangement certainly has cut points |

## Why it can be decided for all sizes

The centre sits on top. A path block is fixed by one end place x (the other is ⌊(n − 1)/2⌋ − x), and every x from 0 to ⌊(n − 1)/2⌋ is
possible except n = 4x + 1 ([`FEWLEAVES.md`](FEWLEAVES.md) §1; Kotzig 1973, Cattell 2007). Each boundary with M nodes below needs its cut edge to have
sum M − 1. So, once the arrangement and the parities are fixed, "these cut points work" is a list of **linear** inequalities in the three
leg lengths and the cut points; the exception is n ≠ 4x + 1, one side or the other. Eliminating the cut points by the integer "dark
shadow" rule (which only keeps lengths for which whole cut points certainly exist) gives a polyhedron of leg lengths. Finitely many of
them cover everything, and that last statement is a quantifier-free question for a solver.

## The proof, part by part (legs a ≤ b ≤ c, a ≥ 18)

| Part | How | Run |
|---|---|---|
| not all three equal and even | 166 polyhedra in the eight parity classes, listed as (arrangement, sample triple, cut points) in [`cert/`](cert); z3 shows their union is everything | `python3 check.py cover` |
| all equal and even, a ≥ 28 | two arrangements with one leg in three pieces (its first piece 1 node); 3 half-lines | `python3 equal.py` |
| all equal and even, a = 18 … 26 | a labelling each, by search | `./side3 -one "<arrangement of equal.py>" a a a` |

Everything here is **machine-only**: there is no hand argument for the covering. The certificate was found by
[`cegar.py`](cegar.py) (ask the solver for an uncovered triple, find an arrangement for it, add its polyhedron), but checking it needs
only [`cover.py`](cover.py) (the inequalities and the elimination), [`check.py`](check.py) and z3.

**Independent of the polyhedra:** `python3 check.py build 1500 45 90` takes random triples at ratios from 1 to over 10, gets cut points
from a separate C++ program ([`side3.cpp`](side3.cpp)), builds the whole labelling and checks it from the definition: 1,500 spiders up
to 1,098 nodes, no failure. Build first: `g++ -O2 -o side3 side3.cpp` (needs `z3-solver`).

## Small legs

*Observation* (exhaustive over arrangements with at most three pieces per leg, `./side3 -t 3 1 20 9`): for every a ≤ b ≤ c ≤ 2a with
a ≤ 20 there is an arrangement, except (1,2,2), (2,2,2), (2,2,3), (2,2,4), (2,3,3), (2,4,4), (3,3,3), (3,4,4), (4,4,4), (4,4,5),
(4,4,6); and **those eleven spiders have no α-labelling with 0 on the centre at all** ([`brute3.py`](brute3.py), exhaustive).

## What is not reached

* Three-leg spiders with a shortest leg below 18 and the longest more than twice the shortest (so: six-leg spiders in which four or
  more legs are short).
* Seven or more legs; trees with more than one branch node.

## For a referee

The inequalities in [`cover.py`](cover.py) against the stacking rule; the elimination (dark shadow only, so sound); that `check.py cover`
reads the region 18 ≤ a ≤ b ≤ c and excludes only equal even; the equal even case; and the two cited facts at their exceptions.
