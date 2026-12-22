# Expected results, written before the runs

(E = expected; what came is under "Got".)

1. (strong tower: every leaf class comes off into a line that is again a strong tower) E: fails for some v of largest degree by 9 or 10 nodes.
2. (height: how many rounds of "every class comes off" a line survives) E: height 2 holds a bit longer than the strong tower, fails by 11.
3. (strip: some leaf or true pair comes off, again and again, down to the star, v any node, no PD asked) E: every v of largest degree to 13; for other v it misses little more than the pairs that have no graceful line at all.
4. (PD line and some peel into a line that is PD again, v no longer of largest degree on the way) E: repairs some but not all of the 6, 9, 23 base cases of pdstep.
5. (every class comes off into a strip line) E: holds for v of largest degree as long as PD does, to 13.
6. (after seeing 3: strip misses only v of degree 1 and 2 and paths) S: every node v of degree 3 or more can be stripped to the star. E: also true if the degree of v must stay 3 or more on the way; false with single leaves only (fails by 10 nodes); true with sorted pairs only.
7. (W: for S, every leaf class can be the FIRST to go, each on its own line) E: a handful of exceptions at 10 to 13 nodes, all small stars around v.
8. (rule-strip: the leaf class that must go next is fixed by a rule that looks only at (T, v): deepest, shallowest, heaviest branch, lightest branch, crowded or lonely neighbour; the partner of a pair is free) E: every rule misses a few pairs with deg v >= 3 from 9 or 10 nodes on; "heaviest" and "deepest" miss least; counts grow slowly.
9. (record of src/bigpar: v with two spares and bare legs 5, 15 has NO line strippable by leaves and pairs. So S fails at 23 nodes, and every leaf-only tower with it. Next: exact upward closure on paths and spiders with more moves.) E: clean sets of 3 or more do not repair paths; the inverse loop move with loops of length at most 2 plus leaf and pair repairs all paths and the 23-node spider, to 30 nodes.
10. (E, "every leaf alone": for v of largest degree and every leaf y, SOME graceful line with v on slot 0 has y coming off alone, rest only graceful; exceptions at 7, 9, 11 nodes, none at 12 to 15) E: no further exception to 18 nodes; thin trees at 30 to 60 nodes all found; the slow ones are bushy.
11. (E with v of degree 3 or more, not largest) E: exceptions only on trees whose branches are nearly stars, one or two per size, going on for ever.
12. (E_2: any leaf alone, then any leaf of the rest alone, v fixed; E_j: j of them) E: exceptions of E_2 stop by 15 nodes; E_3 cannot hold for three nodes in a row at the tip of one leg, because the path law asks for a throat (an alpha-labeling) of the rest; for other triples exceptions stop near 20.
13. (tower with steps of at most 3 nodes, any 3 that leave a tree and a graceful line; v fixed) E: the number of lines on paths grows for every position of v, so no path fails; no spider with 3 or 4 legs fails to 30 nodes.
14. (two nodes given: v on slot 0 and z on slot 1, any z; or z on slot s) E: with v of largest degree nearly every z works for every small s; exceptions are neighbours of v that are leaves of small trees.
15. (after seeing that on paths the leaf-or-pair tower only reaches leg ratios near 1:1, 1:2 and 0) E: with three nodes at a time more ratios appear, still finitely many, so failures start later (near 40 to 60 nodes) and never stop.
16. (mixed tower: take off a leaf or a pair, or fold a loop of length 1 or 2 onto v) E: every line found for thin trees on 22 to 40 nodes that is not reducible has a long loop; some line reduces for every tree tried to 40 nodes.
17. (E on v with D branches, each a star of at most D - 1 leaves or a bare leaf; all of them for D = 4 to 7) E: no exception besides the two known (D = 3).
18. (Tower-3 at scale: beam upward from the single edge at v, 1 to 3 nodes a step) E: bushy trees to 40 nodes found with steps of 1 and 2 only; thin trees need 3; 60 nodes mostly open for lack of search, no pattern of failure.
19. (S and long bare paths) S needs v of degree 3 or more AND no very long bare leg. E: all three-legged spiders with legs of at most 13 edges have a leaf-or-pair tower (all smaller failures have a leg of 14 or more).
20. (tower with the leaf named by the rule "always into the largest branch", ties free, partner free) E: also found on most bushy trees at 30 and 40 nodes, slower than the free tower.
21. (the bound after leaving the zigzag, r unknown) E: bounded by 6 for every r from 11 on, for three legs by about 16.
22. (spiders with short legs 5, 1 or 6, 1 and one long leg a) E: no tower for any large a.

# Got

1. As expected, a little earlier: fails at 9 nodes (3 pairs).
2. Wrong: two rounds also fail at 9 nodes (1 pair), not later.
3. Nearly: one path misses at 12, one at 13. For other v the misses all have degree 1 or 2.
4. As expected in kind: 1, 0, 4, 11, 19 at 9 to 13 instead of the plain step's 1, 1, 3, 4, 4.
5. Wrong: one miss at 11 nodes and one at 12.
6. S as expected to 17 nodes (then fails at 22). Keeping degree 3 or more on the way: wrong, misses from 10 nodes. Single leaves only: fails at 8. Sorted pairs only: enough to 15.
7. Better than expected: no exception at 12 and 13, two at 14.
8. "Largest branch" misses nothing to 15; "deepest" misses 5 at 14. Every other rule tried misses some.
9. Half right: three nodes at a time do help, but only to about 40 nodes on paths. Folding loops of length at most 2 repairs 10 of 12 thin failures, not all.
10. As expected to 18 and to 100 nodes. One bushy tree with tied branches stayed open.
11. As expected.
12. E_2: samples only, share falling to .08 % at 15. The path-law reason for E_3 stands.
13. Wrong: paths fail at 42 nodes.
14. Not as clean: still 10 % missed on slot 1 at 13 nodes, falling.
15. As expected (42 nodes).
16. Wrong: 36 and 37 nodes stayed without a line that comes down.
17. One case open (36 nodes).
18. Steps of 1 and 2 are found on bushy trees to 60. Steps of 3 were not run at that size.
19. As expected.
20. As expected: 23 of 33 finished trees at 30 nodes in 6 s each.
21. Right for two legs, and the symbolic run then covered every r (computer-assisted, not refereed). Wrong for three: families with 15 nodes added appear far out (r = 21,358), and no bound is known.
22. Nearly: a thin set of a remains for 5, 1 (one in 60) and 6, 1 (one in 430); none for 7, 1 and 8, 1.
