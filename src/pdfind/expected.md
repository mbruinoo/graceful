# Expected results, written before each run

**E1. Exact procedure (SAT) against the exhaustive counts, 6 to 14 nodes.** P fails for 1, 1, 5, 6, 14, 16, 34, 44, 83 rooted trees at 6 to 14 nodes, never at a node of largest degree.
Expected: the same numbers. A disagreement would most likely be a wrong reading of "true pair" (rest not a sorted removal) or of the symmetries.

**E2. A longest-bracket-first beam that keeps track of which leaves can still come off.** Expected: finds nearly every tree at 20 to 30 nodes, about half at 50, few at 100.
A growth line (each new bracket touches what is already there) should lose a few trees at 10 to 16 nodes that do have a line.

**E3. The five trees of glue_A and the 814 of glue_B.** Expected: all have a line, the 24-node combs within a second, S(3,4,5,6,10) harder. No refutation.

**E4. Attack at 30 to 100 nodes.** Expected: no NO. Found: all at 30 and 40, most at 50, under half at 100. Hardness grows with the number of leaf classes, falls with the degree of v (many leaves on v are free) and with long bare paths.

**E2 to E4, results so far.** E2 wrong in the good direction once two things were added: backing up from dead ends instead of starting over, and the general pair rule (block 02).
E3 right: all found; the hard ones were not S(3,4,5,6,10) but a comb and the 45-node binary trees. E4: hardness does not follow the number of leaf classes; it follows branches of v with 3 or more nodes.

**E5. Sorted pairs only (the brackets left keep their order).** Expected: enough, since the finder without the other pairs missed so few. Result: wrong, it fails at 10 nodes, checked proof.

**E6. All trees on 19 to 21 nodes whose v has only branches with 3 or more nodes.** Expected: all found, a few after a minute.

**E7. Some leaf on slot 0.** Expected: found for every tree the finder can do for PD, faster, since a leaf may be chosen.

**E8. v with 4 or 5 similar branches, no leaf on v, 24 to 40 nodes, 480 random trees.** The hardest shape by the measurements. Expected: all found to 32 nodes, a tenth open at 40.

**E6 to E8, results.** E6 right, and easier than expected: all 27,697 pairs found, none needed a minute (8 needed more than 1 s). E7 right at 30 and 50 nodes (59 of 59 each); at 100 nodes 15 of 59 when I stopped, so "faster" is not shown there.
E8 wrong at 32 nodes: 3 of 60 trees with five branches stay open there; at 40 nodes 26 of 120 are open, twice the tenth expected. All 240 trees at 24 and 28 nodes found, two only after 25 s and 30 s of a 300 s round.

**E9. All trees on 19 and 20 nodes, every node of largest degree.** Expected: all found, the last few needing the long round. Result: right. 19 nodes: 508,427 pairs, 2 needed the 20 s round. 20 nodes: 1,319,530 pairs, 18 needed it. No line failed the check.

**E10. Least group size g (helm's added measurement).** gB: any clean set of at most g leaves containing the leaf; gA: only leaves on the leaf's own node. Expected, all rooted trees to 13 nodes:
gB = 1 for most pairs, gB = 2 for a share of a few percent that rises slowly with size; at a node of largest degree never 3 (that is PD). At other nodes, the pairs where the exact procedure says NO mostly have gB = 3.
gA is worse: a few pairs at a node of largest degree have no line at all with sets on one node, because a leaf alone on its node has no partner there. Smallest tree needing 2: 6 or 7 nodes.

**E10, result.** Wrong on the size of the share: a pair is needed by 25% of the pairs at 5 nodes and 56% at 13, about 70% at 18, not a few percent. Right that three is never needed at a node of largest degree.
At other nodes right in kind: g = 3 from 8 nodes, g = 4 from 10. gA: wrong on "a few": about half the pairs at 13 nodes have no line with sets on one node. Smallest tree needing a pair: 5 nodes, not 6 or 7.
