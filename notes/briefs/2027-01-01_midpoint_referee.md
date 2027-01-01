# Brief: referee A on the midpoint rule

1 Jan 2027 UTC, acting helm. Serves README §59. Model: Sonnet. About an hour and a quarter. Page: [`path_outside_in.md`](../path_outside_in.md), statements **A** (the rule), **B** (N(path) ≤ U(n)), **C** (§59 for graceful trees with large leaf piles), and the sentence on any even convex f. D to F are evidence and forecast: say only whether the page's wording is fair.

1. Own programs first: A on all trees to 9 nodes; U(n) against A006967; C's numbers (81 of 100, 697 of 1,000, 592,878 of a million).
2. By hand: the identity; the inner sum's bound for both parities and λ = 1/n, n small included; "2 ways" for the direction; that symmetric labellings are all counted; C's "all different"; "the share needed tends to one half"; (λ/(eq))^λ.
3. The general tree form: N(T)/(symmetries) ≤ (√e(1+½√(π(L−1)n)))^(n−1), and why the excess is at most (L−1)·n(n−1)/8.
4. *Literature, half an hour:* the identity Σ deg(v)·f(v)² in graceful labellings; "upper bound number of graceful labelings of a path", "graceful permutations upper bound", zigzag or "harmonious" analogues; Rosa 1967 and Kotzig on sums of squares; perfect systems of difference sets (their mean and square conditions).

**Report** `tools/meet/referee/midpoint_A.md`: verdict first, smallest repair for each gap, hand or machine for each step.
