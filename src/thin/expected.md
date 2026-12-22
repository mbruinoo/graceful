# Expected results, written before each run

## E1. Which dot stands on the end: v with two spares and legs of 4+15 and 5+15 edges, every root
These trees are caterpillars, so a tip of either leg on slot 0 must give lines (T6a), many of them. Expected: tips of long legs hundreds of lines, dots inside the
legs fewer and fewer towards v, spares about as poor as v (a line with a spare on slot 0 and v on the far end is a line for v).
(E1 result: only v itself and its spares are poor (1 and 0 lines). Every other dot has lines. Tips of the two legs: few lines (3 and 7), not hundreds as expected,
but every one of the other leaves is last on some line and nearly every line is universal.)

## E2. All trees to 13 dots, every root; leaf roots to 15
Expected: every leaf on slot 0 has a buildable line, all sizes. Universal line (up to symmetry) at a tip of a longest path: fails for a few trees at 10 to 13 (pathwidth 2
spiders such as S(2,2,2,..)). LAST at such a tip: no failure to 13.
(E2 result to 12 dots: wrong on leaves, some leaves have no line from 7 dots on. New: the number of leaf roots without a line on n dots equals the number of all roots
without a line on n-1 dots. Reason: a leaf t on slot 0 has its only neighbour p on the far end, so t strips off: lines(T, t) = lines(T - t, p). A bare leg at c strips whole.)

## E3. Move P: two consecutive dots of a path at once (second new dot hangs on the first), added to class A
v on slot 0, two spares, two bare legs. Expected: lines at every size to 28 dots, their number growing with the length; LAST(2) holds. If the number stays flat, P is not the missing move.
(E3 result: wrong. With P the number of lines still falls with the length: means 55, 37, 32, 24, 22, 20 at 16, 20, 22, 24, 26, 28 dots; first tree without a line at 26 dots.
P shifts the wall by 3 dots, it does not remove it.)

## E4. A path with an inner dot on the end: legs a <= b at v and nothing else (this is what S(a,b,c) becomes when a tip is put on the end)
Expected: lines die out as with the two spares: the share of (a,b) without a class A line goes up with a + b, from 12 dots on (misread at first as legs 2 and 9; it is 3 and 8).
(E4 result: yes, lines die out, but not everywhere: they survive for very short a and for a close to b. In between the zero zone widens with n.)

## E5. Three long legs, S(a,b,c), every outer bracket, 40 to 60 dots (ends.cpp, exact)
Two places feed a path for ever, the end dots and the throat. Three long legs: the third must be braided with another at nearly equal pace. Expected: lines exist when two legs are
nearly equal or one is short; for legs such as 10, 20, 30 no class A line at all, for any outer bracket.
(E5 result: wrong. S(10,14,20), 45 dots, has 36,451 lines with one outer bracket and thousands with many others. The rich brackets are those that cut the tree into two parts of
comparable size; brackets near a tip are poor. S(4,12,12): 28 lines at the best bracket.)

## E6. Rule C: a centroid dot (no branch has more than n/2 dots) on slot 0
Expected: a class A line for every tree to 14 dots, on both or at least one centroid when there are two; LAST too; universal line fails for a few at 12 to 14.
Rule C2, "the outer bracket is an edge that cuts T most evenly", should fail on the 6-dot tree whose middle dot cannot carry 0.
(E6 result to 13 dots: no tree without a line, LAST never fails, universal fails for 1, 0, 2, 1 trees at 10 to 13. C2 fails at 6 dots as expected. All 41 killer trees to 31 dots that
were decided pass C with LAST; the poorest is S(4,12,12) with a single line.)

## E7. Three-legged spiders at 29 to 36 dots, rule C, exact
S(4,12,12) has one line, so expected: rule C fails for a few spiders S(a,b,b) or S(a,b,b+1) with a = 3 to 6 between 30 and 40 dots.
(E7 result: as expected, first failures of C seen at 32 dots, five spiders. But over ALL outer brackets no spider at 32 or 36 dots is without a line; the poorest have 13 to 19.)

## E8. Candidate U*: every tree has a class A line, with SOME dots on the ends, from which every leaf (up to symmetry) can be last
All trees to 12 dots: at least 60 percent of the root classes have such a line. Expected: no failure to 16 dots; the killers of the rooted form (16, 17, 22, 23 dots) all pass;
first trouble with many different leaf classes on a thin tree, 25 to 31 dots.
(E8 result so far: no failure. The rooted killers at 16, 17, 22, 23 dots have universal lines at 11 of 14, 11 of 13, 13 of 21, 17 of 22 roots. Random thin trees with 3 and 4 leaves
at 22 and 26 dots: 96 of 96.)

## E9. U* on every three-legged spider, 24 to 31 dots, exact
About 15 to 20 lines a tree over all roots, three leaf classes. Expected: first failure of U* between 28 and 31 dots.
(E9 result: as expected, S(4,7,19), 31 dots, no universal line at any root. Class A gives a flat number of lines on thin trees, so every "one line serves all" claim dies there.)

## E10. "The rest is graceful" in place of "the rest is buildable"
Ug: v on slot 0 with at least two spares; one graceful line from which every leaf, up to symmetry, spares included, comes off (alone, or as half of a true pair) and leaves a graceful line.
Graceful lines of a path with a given dot on the end grow exponentially with the length and the chance that a given tip comes off should be roughly constant. Expected: the number of Ug
lines of v + two spares + legs a, b GROWS with a + b, by a steady factor per dot, and never is 0 (4+15 and 5+15 included). The 16- and 17-dot killers have a few to a hundred.
(E10 result: as expected. v + two spares + two legs: least number of Ug lines 7, 11, 23, 53 at 10, 12, 14, 16 dots, mean 14, 25, 75, 234. The 16- and 17-dot killers have 85 and 37.)

## E11. Ug over all rooted trees, spares on the root J = 2, 1, 0
J = 2: no failure to 15 dots. J = 1: failures from 8 dots, a few per size. J = 0: failures from 6 dots (roots that cannot carry 0).
(E11 result: J = 2 with the spares asked for too fails at 13 dots, not expected. From here on Ug asks only for the leaves that do not hang on v, as in README section 28.)

## E12. Ug (v's own leaves not asked for), J = 2, 14 to 17 dots, all rooted trees
Follows from the class A results to 15 dots; the exceptions there at 16 and 17 have Ug lines (E10). Expected: 0 failures to 17. J = 1: a handful of exceptions per size.
(E12 result: J = 2: 0 failures at 14, 15, 16, 17 dots (4,766, 12,486, 32,973, 87,811 rooted trees). J = 1: 1, 0, 0, 0, 1, 0, 3, 0, 5 exceptions at 8 to 16 dots, all bushy: two stars at a dot below v.)

## E13. Bushy attack on Ug: v + J spares + a dot u carrying i leaves and stars of a, b (, c) leaves; also with a stem of s dots to u, to 26 dots
Few graceful lines when one star is large. Expected: with J = 2 one or two failures somewhere (a = 1, b large, even); with J = 3 none.
(E13 result: J = 2: 0 failures on 1,204 star shapes to 22 dots and 320 with two big stars at 25 to 36 dots; J = 3: 0 of 1,031. The one-spare trouble does not come back.)

## E14. Gluing lemma (argued first, then checked)
L: graceful line, v on slot 0, a throat, w one of the two dots beside it. H: graceful line with w on slot 0, w the only dot shared. Put the dots of H other than w into the throat, H's
far end next to w (turned over if w is on the other side). Claim: the result is graceful (Classical: Huang, Kotzig, Rosa), and a leaf other than w (a pair of leaves of the same part) comes off the result
exactly when it comes off its own part. Expected: 0 violations.

## E15. Throat lines for a bare leg
(T, v), two spares on v, a bare leg of l edges with tip w: is there a graceful line, v on slot 0, throat beside w, all leaf classes other than the spares and w served without using w? Then by E14
every longer leg is settled at once. Expected: the share of such trees goes up with l and reaches 100 percent by l = 5 or 6 for all trees to 16 dots.
(E14 result: 0 violations in 45,000 gluings; also not expected: no true pair with one leaf in each part, ever. Both have a short argument.)
(E15 result: wrong. 32 percent at every size, and the counts for leg l on n dots equal those for leg l-1 on n-1 dots. A leg is as good as its base dot.)

## E16. Which trees split? (T, v), two spares: T = L with H hung at w, L (contains v) has a throat line beside w serving all but w, H a tree of 2 dots or more with a graceful line, w on slot 0,
serving every leaf (those on w too); or w = v: all spares removed, the rest serves every leaf. Expected: 85 percent of all trees split at 13 dots, the rest are bushy near the root.
(E16 result: more than expected: 99 percent split. 37 of 4,766 do not at 14 dots. The property that closes up is P(T, v): one graceful line, v on slot 0, from which EVERY leaf comes off
(those on v too), no spares required. It fails for 0, 1, 1, 5, 6, 14, 16, 34, 44, 83 rooted trees at 5 to 14 dots, of 9 to 32,973.)

## E17. Candidate Cg: every tree has a centroid dot v with P(T, v)
Implies the tree is graceful. Expected: no failure to 14; if one appears it is at an even size (two centroids or a branch of exactly half), at 16 or 18.
(E17 result: wrong. Fails first at 10 dots on three stars at a dot, then on 1, 1, 2, 0, 1 trees at 12 to 16.)

## E18. Which roots fail P? Rule D: v = a dot of largest degree. Fallback P-some: some dot v has P
Expected: D holds for at least one dot of largest degree in every tree to 14 dots, maybe not for every one of them (ties, as in the 10-dot tree); P-some never fails.
(E18 result: better than expected. To 14 dots EVERY dot of largest degree has P, in every tree. With degree one less than the largest P fails from 6 dots on. Name: PD.)

## E19. PD at 15 to 18 dots (all trees, every dot of largest degree), and on shapes made to hurt it
Shapes: v with D branches, all other dots of degree <= D: several stars of D-1 leaves (all hubs tie), spiders, two hubs of degree D far apart, thin trees with D = 3 to 24 dots.
Expected: no failure to 18; on the tied stars perhaps one near 13 to 25 dots (v with stars D-1, D-1, ..., few lines).
(E19 result so far: no failure for all trees at 15 and 16 dots (30,405 pairs at 16); tied stars D = 3, 4, 5: all 171; random trees with largest degree 3 and 4 at 20 dots: 32 of 32 by search; at 30 dots,
largest degree 3: 10 of 16 in 8 s each, misses have up to 12 leaf classes.)

## E20. Many different leaf classes in one line: spiders with legs 2, 3, .., k+1, root = centre
If there is a ceiling on how many different tips one line can serve, PD dies here. Expected: k = 5 (21 dots) and 6 (28 dots) found, k = 8 (45 dots) not found in a minute; exact counts for k = 3, 4
should show the share of good lines.
(E20 result: found for k = 5 and 6 different legs (21, 28 dots) and 5 and 7 different hubs (21, 36 dots); 8 of 9 hubs and 5 of 7 legs in 30 s. No sign of a ceiling, no proof there is none.)

## E21. PD on the thin trees with no class A line: three-legged spiders, root = centre, 32 dots and more
Random longest-first search over graceful lines, no buildability. The share of good lines halves every two dots (7 percent at 12, 0.5 at 18), so about 1 in 20,000 at 32 dots.
Expected: S(3,5,23), S(3,6,22), S(3,7,21), S(4,6,21), S(4,11,16), S(4,7,19), S(4,12,12) all found within a minute; 50 dots out of reach of this method.
(E21 result: all seven found, each in under 0.6 s; far easier than expected.)

## E22. PD on thin trees at 40 to 100 dots, rug.cpp: three-legged spiders and random trees with 3 to 6 leaves, roots = dots of largest degree
Expected: 40 dots nearly all in 20 s, 50 dots about half, 100 dots none with this method.
(E22 result: far better than expected. Three-legged spiders at the centre: 40, 50 dots 12 of 12, 60: 10, 80: 7, 100: 8 of 12, 8 s each. 57 of 58 (killer tree, largest-degree dot) pairs. Random thin trees:
30 dots 4 leaves 12 of 12, 6 leaves 8 of 12; 50 dots 4 leaves 9 of 12, 6 leaves 0 of 12, 6 s each: the number of leaf classes is what costs.)

## E23. The misses again: 20 s with rug.cpp, and parg.cpp
Expected: all 30-dot misses found; at 50 dots with 6 leaves a few.
(E23 result: rug.cpp with a local step found 7 of the 9 misses at 30 and 50 dots; random trees with largest degree 3, 4, 5 at 30 dots: 17 of 36 by rug.cpp, 13 of the other 19 by parg.cpp, up to 12 leaf classes in one line.
6 undecided, none refuted.)

## E24. Structured attack on PD: v of degree 4 with every multiset of 4 branches from: leaf, legs of 2 and 3, stars of 2 and 3 leaves, and the two dangerous branches u[1, 2], u[1, 3]
Largest degree is 4 and v always reaches it. 210 trees to 29 dots. Expected: all found, a few only after a minute.
(E24 result: 210 of 210 found.)

## E25. The induction step for PD. If y is a leaf not on v, then v still has the largest degree in T - y (or T - y - z)
Step: some P line of (T, v) minus a leaf y not on v (alone, or a true pair, neither on v) is a P line of (T - y, v). Expected: true for nearly all pairs to 14 dots, with a handful of exceptions from 11 to 13 dots on,
as for the two-spare form (exceptions at 13 there).
(E25 result: as expected. Without a step: 0, 0, 1, 1, 3, 4, 4, 3 pairs at 6, 8, 9, 10, 11, 12, 13, 14 dots (145 pairs at 10, 4,857 at 14). Where v has degree above all others the spare step, a leaf on the far end,
replaces it (T minus a spare has P, so T has). What is left: 1, 0, 2, 2, 3, 0 pairs at 9 to 14 dots, five of the eight are paths.)

## E26. Asked by the helm: UL with a leaf on the end, rest graceful; and the two-end version
A leaf l on the end strips off, so UL-leaf for T is: some leaf l, with neighbour p, has P(T - l, p). Expected: no failure to 15 dots; the leaf hangs on a dot of large degree.
Two ends: v of largest degree on slot 0 and a given neighbour u on the last slot, one P line. Expected: fails for some u in many trees; some u always works (that is PD); a rule for u (the neighbour with the largest branch) fails by 12 dots.
(E26 result: some leaf: no failure, all trees on 5 to 15 dots, and at scale every tree tried has one. Wrong about the reason: a leaf on the dot of largest degree among those with leaves fails once, at 9 dots; the tip of a longest bare leg fails from 8 dots on.
Two ends: as expected for a given u (10 of 63 at 8 dots) and for the largest branch, which fails already at 6 dots, not 12. The smallest branch, not expected, misses only 3, 1, 1, 1, 1 pairs at 9 to 13 dots.)

## E27. PD on all trees with 18 dots
Expected: no failure. (Result: none; 197,291 pairs, 4,639 of them needed the full listing after two passes of random search.)
