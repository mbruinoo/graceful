# Every three-leg spider but twelve has an α-labelling with 0 on the centre; so every six-leg spider is graceful (30 Dec 2026)

**Found** (first draft, computer-assisted, not refereed).

1. **Every spider with three legs has an α-labelling with 0 on the centre, except exactly twelve**, which have none: legs (1,2,2),
   (2,2,2), (2,2,3), (2,2,4), (2,2,6), (2,3,3), (2,4,4), (3,3,3), (3,4,4), (4,4,4), (4,4,5), (4,4,6).
2. **Every spider with six legs is graceful**, whatever the six lengths are. Split the legs into two threes with one three not among
   the twelve, and glue the two spiders at their centres (Huang, Kotzig and Rosa 1982). The other three only need a graceful labelling
   with 0 on the centre, which every three-leg spider has (Panpa, Imnang and Wasuanankul 2025). Only 18 six-leg spiders, all with
   legs of at most 6 nodes, have no such split; each has a graceful labelling found by search.

   **Panpa and others are not needed** (helm, 30 Dec): an α-labelling with 0 on the centre is also graceful, and each of the twelve exceptions has a graceful labelling with 0 on the centre ([`twelve.py`](twelve.py), seconds). So part 1 gives again that every three-leg spider has one.

**Prior work: both claims were public before.** [Sato](https://zenodo.org/records/24315259), 18 Nov 2026 (six and seven legs; [repository](https://github.com/stksk310/graceful-spider), Lean 4, six to eleven legs): the same three-leg statement with the same twelve triples left out, and six legs with the same 18 leftovers. The method there is different (seed families and path extensions). Our survey of 26 Dec had listed the record; the unit was started without looking there. Kept as an independent second proof; [referee A](../../tools/meet/referee/threelegs_A.md) checked it with separate programs. No reader B: the line is closed.

This supersedes the inequalities of [`FEWLEAVES.md`](FEWLEAVES.md); that page's hand proof stays the readable special case.

![the rule on a small case](fewleaves_three_legs.png)

*(The picture is the hand-proved case of [`FEWLEAVES.md`](FEWLEAVES.md): legs of 12, 13 and 19 nodes. The general case uses other
orders of the same kind of blocks.)*

## Words

| Handle | Plain meaning |
|---|---|
| places | colour the nodes in two colours; number each colour 0, 1, 2, …; α-labelling = the sums along the edges are 0, …, n − 2, once each |
| block, boundary, cut edge | a piece of a leg (a path) labelled by itself and stacked above the others; between neighbouring blocks; a tree edge joining two different blocks, not necessarily neighbouring ones |
| arrangement | how many pieces each leg has (1, 2 or 3), the order of the blocks, and which tree edge serves which boundary |
| polyhedron | the set of leg lengths (given by linear inequalities) for which one arrangement certainly has cut points |

## Why it can be decided for all sizes

The centre sits on top. A path block is fixed by one end place x (the other is ⌊(n − 1)/2⌋ − x), and every x from 0 to ⌊(n − 1)/2⌋ is
possible except n = 4x + 1 ([`FEWLEAVES.md`](FEWLEAVES.md) §1; Kotzig 1973, Cattell 2007). Each boundary with M nodes below needs its cut edge to have
sum M − 1. So, once the arrangement and the parities are fixed, "these cut points work" is a list of **linear** inequalities in the three
leg lengths and the cut points; the exception is n ≠ 4x + 1, one side or the other. Eliminating the cut points by the integer "dark
shadow" rule (which only keeps lengths for which whole cut points certainly exist) gives a polyhedron of leg lengths. Finitely many of
them cover everything, and that last statement is a quantifier-free question for a solver.

## The proof, part by part (legs a ≤ b ≤ c)

| Legs | How | Run |
|---|---|---|
| a ≥ 18, not all equal and even | 166 polyhedra in eight parity classes, listed as (arrangement, sample triple, cut points) in [`cert/`](cert); z3 shows their union is everything | `python3 check.py cover` |
| all equal and even, a ≥ 28 | two arrangements with one leg in three pieces; 3 half-lines | `python3 equal.py` |
| a ≤ 17 | 1111 polyhedra in [`cert/short/`](cert/short), 68 cases (a, parities), at most two pieces per leg; 22 single triples are left out and go to the last row | `python3 check.py short` |
| a = b = 2, c ≥ 14, c ≠ 18 | one arrangement with the long leg in three pieces | `python3 family22.py` |
| the single triples left over (47 checked, with (2,2,c) for c ≤ 13 and 18, and equal even legs up to 26) | a labelling by search, or the exhaustive [`brute3.py`](brute3.py) shows there is none: the twelve | `python3 points.py` |
| six legs | the 18 spiders with no good split, by search | `python3 sixlegs.py rest` |

Build first: `g++ -O2 -o side3 side3.cpp`; needs `z3-solver`; run with `PYTHONHASHSEED=0`. The certificates were produced by
[`cegar.py`](cegar.py) (`sh short.sh` for the short legs); checking them uses [`cover.py`](cover.py) (the inequalities and the
elimination), [`check.py`](check.py) and z3. Everything here is **machine-only**: there is no hand argument for the covering.

**Independent of the polyhedra** (labellings built whole and checked from the definition):
`python3 check.py build 1500 45 90`: 1,500 three-leg spiders up to 1,098 nodes, legs of 18 or more.
`python3 sixlegs.py random 3000 1 90`: 1,063 random six-leg spiders up to 244 nodes, short legs included. No failure in either.

## For a referee

To check: (i) the glued labelling of claim 2 (the three-leg α-labelling puts the centre at the end of its half; `sixlegs.py:six`
does the gluing and tests the result); (ii) that the polyhedra are sound, that is, a point in one really has whole cut points
(`cover.py:eliminate`, dark shadow); (iii) a second program for the covering, not sharing `cover.py`; (iv) the Huang–Kotzig–Rosa and
Panpa statements as used (the Panpa paper is noted in `notes/papers_read_3.md`; for the 18 spiders and the random runs neither is
needed beyond the gluing).

## What is not reached

Seven or more legs: the gluing uses the α-labelling once per side and does not leave the centre at the end, so it does not repeat.
