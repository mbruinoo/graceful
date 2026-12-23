# Huang, Kotzig, Rosa (1982), Theorem 4.2: the theorem holds, its printed proof misses one sub-case

**Result.** For all q1, q2, q3 ≥ 1 the tree with a root and three neighbours carrying q1, q2, q3 leaves has a graceful
labelling with 0 on the root, as Theorem 4.2 (p. 42) says. The printed proof (pp. 42–43) does not cover (1, m, 1) with
m even: Case 1b gives a set of three labels to the single leaf of the first neighbour, and swapping the first and third
neighbour does not help when both have one leaf. One line closes it, for every m ≥ 1:

![the filling for m = 4](../figures/hkr42.png)

**The missing line.** Let n = m + 5 be the number of edges. Put 0 on the root.

| neighbour | its label | its leaves | lengths of its edges |
|---|---|---|---|
| with 1 leaf | 1 | n − 2 | 1, n − 3 |
| with m leaves | n − 1 | 3, 4, …, n − 3 | n − 1, and 2, 3, …, n − 4 |
| with 1 leaf | n | 2 | n, n − 2 |

The labels are 0, 1, …, n and the lengths are 1, 2, …, n, each once. (m ≥ 1 gives n ≥ 6, so the middle row is not empty:
it has n − 5 = m leaves.)

**What was checked by program** ([`src/hkr42/hkr42.py`](../src/hkr42/hkr42.py), `python3 hkr42.py 40 14`), read from the
page images of pp. 42–43:

* Case 1a and Case 2 as printed give a graceful labelling for all q_i ≤ 40 that satisfy their hypotheses.
* Case 1b as printed works exactly when q1 ≥ 3 (all q_i ≤ 40). When q1 = 1 and q3 ≥ 3, exchange the names of the first and
  third neighbour. What is left is exactly (1, m, 1) with m even.
* A search that uses neither construction finds a labelling with 0 on the root for all 83 trees with q1 + q2 + q3 ≤ 14.

**Status.** The theorem is Classical (theirs). The table above is a complete argument for the missing sub-case; two
independent readers have not yet passed it, and nobody has checked whether a later paper already noted the gap.

Misprint on p. 43: in Case 2, the last set f(A3), a slash is missing in "(q3−1)2"; it must be (q3−1)/2.
