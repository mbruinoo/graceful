# Expected results, written before each run

## E1. The finder (peel anything, re-insert, keep the best line), first try on random trees
At 20 dots 30/30 par-universal with buildable rests, each in under 1 s. At 30 dots 28 to 30 of 30 in 60 s. At 50 dots 10 to 20 of 30, the
rest with 1 to 3 dots unserved. At 100 dots 0 to 2 of 30, best fraction about 0.8. Guess behind it: from 10 to 15 dots the share of
universal lines falls by about 0.75 per dot while the number of lines per tree about doubles, so lines should be there and only the search is weak.

(E1 first try, 30 s a tree: 20 dots 30/30 as expected; 30 dots 23/30, less than expected; the seven misses are each one dot short.)

## E2. Clearing all rooted trees with at least two spares by the finder, then exhaustively on what is left
12 dots: everything found except the one known tree `(()()((())(())(())(())))`. 13 to 15: a handful without a par-universal line (0 to 5 per size),
each with v's only non-spare branch a dot carrying several legs of length 2. 16: 1 to 10 exceptions; 17: about the same. If the number of exceptions grows
fast with size, par-universal is the wrong invariant.

(E2 result to 15: 1, 2, 3, 7 trees without a par-universal line at 12 to 15 dots, confirmed by `fam`. As expected in number and shape: three to five equal legs of length 2.
All of them have a universal line, i.e. up to symmetry.)

## E3. Break the symmetry: hubs with different numbers of leaves
v with two spares and hubs of 1, 2, .., k leaves, on v or on a neighbour c of v. No symmetry, so universal = par-universal. If equal legs fail because k
tips cannot all be served by one line, unequal hubs should fail too. Expected: k = 4 has a line, k = 5 (23 or 24 dots) has none, which would kill U as well.
Expected for U (served up to symmetry) at 16 and 17 dots: no exception.

(E3 result: wrong. Unequal hubs 1,2,3,4,5 on v or on c have a par-universal line at 23 and 24 dots. Only bare legs of length 2, four or more alike, break par-universality.)
(E2 result at 16: par-universal fails for 18 trees, and, NOT expected, U fails for exactly one tree, `(()()((((((()((())(()()))))))))) `: a stem of bare dots with a head
of 8 dots at the far end. `fam` and `indep.py`, no shared code: 41 lines, 0 universal. Each leaf class is served by some line, so LAST(2) holds on it.)

## E4. Long stems
v with two spares, a bare stem of s dots, a small head H. These trees have few lines (41 at 16 dots), so U should fail again and again: expected for a few percent of
heads at 17 to 20 dots, with stem lengths in a pattern modulo something small, and LAST(2) to hold for all of them.

(E4 result: fewer failures than expected, 0 at 17 to 20, two at 21, one at 22, and the 16-dot head comes back with a stem 6 longer. LAST(2) holds on all.)

## E5. The three heads at every stem length up to 31 dots
Expected: U fails with period 6 in the stem (16, 22, 28 for the first; 21, 27 for the other two). LAST(2) holds throughout.

(E5 result: U fails for head (1,2) at 21 and 26 dots, for leaf+(1,2) at 16, 22, 26; no failure for (1,3) to 26. Not a clean period. New and not expected: the number of
lines does NOT grow with the stem, it stays between 5 and 60. So every added leaf class makes failure likelier, at every length.)

## E6. LAST(2) on long stems
Same 285 heads, 23 to 30 dots. If the lines stay few while heads have up to 5 leaf classes, LAST(2) should fail somewhere: expected 0 to 5 failures. A tree with no line at all: none.

(E6 result: LAST(2) never fails for the 285 heads to 30 dots. U fails for 0 to 3 of the 285 at each size from 16 on.)

## E7. Two bare legs on a stem, Y(s; a, b): v with two spares, stem of s edges to c, c with legs of a <= b edges
Two leaf classes only and 5 to 20 lines a tree. Expected: U fails for a few percent of (s, a, b) from about 18 dots on, at every size to 30, and LAST(2) fails for
at least one: with 6 lines and 2 classes, one class missing altogether should happen now and then.

(E7 result to 22 dots: LAST(2) FAILS at 22: v with two spares and bare legs of 4 and 15 edges has ONE buildable line, serving one of two tips; legs 5 and 14: two lines, one
tip served. U fails for 1, 1, 0, 1, 6 of the trees at 18 to 22.)

## E8. The same family at 23 to 30 dots, and more spares
Expected: a tree with NO line at all (v on an end, two spares, class A) by 26 dots; with three spares the same thing a few dots later.

(E8 result: a tree with no line at all already at 23 dots, legs 5 and 15; 1, 0, 1, 3, 8, 10 such trees at 23 to 28 dots. With three spares LAST(3) fails at 24 (legs 5
and 15) and the first tree without a line has 27 dots among the sizes run. With four spares LAST(4) fails at 26.)

## E9. What survives: no one-child dots
No tree to 17 dots without a par-universal line has every dot other than v and the leaves carrying at least two children. Claim R2: v with two spares, every other
non-leaf with at least two children, then a par-universal line exists. Expected: holds for every such tree to 21 dots, and for 30 of 30 random ones at 30 dots.

## E10. The benchmark (bench/, 10 / 30 / 60 / 60 s a tree at 20 / 30 / 50 / 100 dots)
Random: 30, 28, 12, 0 of 30 found. Trees without one-child dots: 30, 30, 20, 2 of 30. Caterpillars and F(2; a, b): all to 50. Spiders: about half are truly without a line
at 30 dots, undecided at 50 and 100. Median best share of dots served at 100: 0.4 for random trees.

## E11. Any end dot at all, three bare legs S(a, b, c)
All trees to 14 dots can be built when no end dot is prescribed. For three-legged spiders the number of lines, summed over all end dots, should stay flat or fall with size.
Expected: still at least one line for each to 27 dots, the smallest number falling from about 40 to about 5.

## E12. Form G (asked for by the helm, from src/bareleaf section 9 (c)): v with two spares; ONE graceful line, v on slot 0, from which every leaf class peels, the rest only graceful
Every class-A universal line is one, so all trees to 17 dots are settled but the two exceptions. Expected: both exceptions have such lines; so has every two-leg tree without
a buildable line, to 30 dots, since graceful lines grow in number with the bare legs while buildable ones do not. Killer trees: found for nearly all to 40 dots.

(E10 result: random 30, 29, 5, 0 of 30 at 20, 30, 50, 100 dots, so 50 went worse than expected and 30 better; trees without one-child dots 30, 29, 14 at 20, 30, 50. The 100-dot numbers are in WRITEUP.md.)
(E11 result: at least one line for every three-legged spider at 14, 17, 20, 22, 24 dots; fewest 48, 52, 46, 42, 26. 26 to 30 were stopped for time, undecided.)
(E12 result: both exceptions have form G lines, and so have both new ones at 18 dots, as expected. Killer trees 89 of 92 to 37 dots, as expected. Trees failing LAST(2): all 12 to 25 dots, then 8 of 10, 6 of 17, 8 of 20
at 26, 27, 28; "to 30 dots" was too hopeful for this search. No absence is known. The dedicated search is useless at 50 dots.)
