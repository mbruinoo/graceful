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
