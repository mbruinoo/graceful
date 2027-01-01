# Expected, written before any run (1 Jan 2027)

Plan: put the unknown tree T' (m nodes, its root w on 0) on a progression c, c+k, ..., c+k(m-1), and label the rest P
explicitly on the numbers and lengths left over. No branch has to repeat.

* E1. Holes: for P with p edges, nodes v (on 0) and w, and m - 1 <= p/2: a hole exists for at least 90% of (P, v, w) at p = 8; for m - 1 = p about 40%.
* E2. Failures thin out as p grows. Worst: P near a star with v or w a leaf, and w of degree 1 far from v.
* E3. Share of trees to 14 nodes with some v, w and such a cut, T' at least a quarter of the edges: 95%. Random trees of 50 nodes: most, if the search finishes (40% guessed found).
* E4. Multiplication a x mod N, N = 2m-1: nothing but leaves on v, except for small trees with few labellings.
