# Expected results, written before each run (1 Jan 2027)

**E1, counting, all trees.** D(T) = number of graceful drawings of T (edge sets on 0..n-1, one per length).
"Every leaf": D(T) >= D(T - y) for every leaf y. "Some leaf": for at least one leaf. Expect: "every leaf" fails
before 10 nodes (some leaf turns a symmetric, richly labelled tree into a rigid one); "some leaf" holds to 13 or
further, because counts grow several-fold per node. Growth placements (Conjecture B's count): same expectation,
with "some leaf" more likely to fail, since non-anchor leaves exist.

**E2, counting, families beyond the exhaustive range** (equal legs, combs, binary, few busy nodes, to about 20
nodes). Expect: no failure of "some leaf"; the smallest ratio D(T)/D(T - y) for the best leaf near stars and
double stars.

**E3, ready at p with v on 0 (R), big awkward trees.** Expect: a line is found for nearly every (v, p) up to 40
nodes by local search; a miss is a search limit, not a counterexample.
