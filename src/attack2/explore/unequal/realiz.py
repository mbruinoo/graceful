"""Which sets T of n distinct integers with sum 0 and max|t| <= n-1 are displacement sets of
a permutation of [1..n] (i.e. T = {p(i) - i})? Brute force over permutations."""
import itertools, sys
for n in range(1, int(sys.argv[1]) + 1):
    got = set()
    for p in itertools.permutations(range(n)):
        d = [p[i] - i for i in range(n)]
        if len(set(d)) == n: got.add(tuple(sorted(d)))
    cand = [T for T in itertools.combinations(range(-(n - 1), n), n) if sum(T) == 0]
    bad = [T for T in cand if T not in got]
    print(n, "balanced sets", len(cand), "realizable", len(got), "not realizable", bad[:10], len(bad))
