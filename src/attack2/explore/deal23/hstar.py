# Test H*: for IS multisets X (sum 0, supp+{0} an interval), every value j and every source s
# with 1<=s, s+j<=D admit a realisation with rho(s)=s+j.  Brute force over permutations, D<=8.
import itertools
from collections import defaultdict
for D in range(2, 9):
    arcs = defaultdict(set)   # multiset -> set of (s, j) realised
    for p in itertools.permutations(range(1, D+1)):
        X = tuple(sorted(p[i]-(i+1) for i in range(D)))
        S = set(X) | {0}
        if S != set(range(min(S), max(S)+1)): continue
        for i in range(D): arcs[X].add((i+1, p[i]-(i+1)))
    bad = 0; tot = 0; ex = None
    for X, A in arcs.items():
        for j in set(X):
            for s in range(max(1, 1-j), min(D, D-j)+1):
                tot += 1
                if (s, j) not in A:
                    bad += 1; ex = ex or (X, s, j)
    print(D, "IS multisets", len(arcs), "(s,j) pairs", tot, "missing", bad, ex)
