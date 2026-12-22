# Expected results, written before each run

**E1. Exact procedure (SAT) against the exhaustive counts, 6 to 14 nodes.** P fails for 1, 1, 5, 6, 14, 16, 34, 44, 83 rooted trees at 6 to 14 nodes, never at a node of largest degree.
Expected: the same numbers. A disagreement would most likely be a wrong reading of "true pair" (rest not a sorted removal) or of the symmetries.

**E2. A longest-bracket-first beam that keeps track of which leaves can still come off.** Expected: finds nearly every tree at 20 to 30 nodes, about half at 50, few at 100.
A growth line (each new bracket touches what is already there) should lose a few trees at 10 to 16 nodes that do have a line.

**E3. The five trees of glue_A and the 814 of glue_B.** Expected: all have a line, the 24-node combs within a second, S(3,4,5,6,10) harder. No refutation.

**E4. Attack at 30 to 100 nodes.** Expected: no NO. Found: all at 30 and 40, most at 50, under half at 100. Hardness grows with the number of leaf classes, falls with the degree of v (many leaves on v are free) and with long bare paths.
