# Brief: referee A on "on average the path gives the fewest different lengths"

1 Jan 2027 UTC, acting helm. Serves README §59. Model: Sonnet, first referee pass. About two hours. The page: [`path_mean.md`](../path_mean.md), statements **A**, **B** (d = 1 and d ≥ n/3) and **C** (j = 2).

**Attack it.** Write your own program before reading the author's: for every pair of trees joined by a shift, n to 11 or more, and every d, the exact numbers; and the signed count f, its pluses, minuses, blocked pairs and the reversal, by brute force to 8 nodes. Then line by line:
1. The four-tree identity; that shared edges behave the same in all four; that x, y joined directly, Q of one inner node (x′ = y′), and Q longer are all right.
2. The reversal: really one new side-by-side pair; what if X or Y is a single place, if x is next to an end, if the strand of y has one place; that the step undoes itself; the un-named weights with Q.
3. The counts: each plus reached at most twice (y inside) or once; "three of four" and "both"; the case u or v at a strand end.
4. The estimates (1), (2), (3): number of full places, the factor ½, the bound on paths of 4 nodes in forests, N small, the exact tables at 7, 8, 9, 11, n = 10 and n ≥ 12, and that B's Δ_d ≥ 0 for d ≥ n/3 is used for all gains it needs (d between n/3 and n/2 dropped, d ≥ n/2 kept).
5. From shifts to all trees; strictness at n = 4, 5, 6.
6. C: the two cases for length n−2, p < (n−3)(1+S).

**Literature, 30 minutes:** Reid 1976 and the 1988 paper on cycles in the complement of a tree (who, what exactly is proved; d = 1); average number of different lengths, "expected number of distinct edge labels", random labellings of trees.

**Report** `tools/meet/referee/path_mean_A.md`: verdict first, every gap with the smallest repair, hand or machine for each step.
