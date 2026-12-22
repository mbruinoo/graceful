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
