# Cross-check is_jm against brute force over all permutations, D <= 8.
import itertools
from common import *
for D in range(1, 9):
    S = set()
    for p in itertools.permutations(range(1, D + 1)):
        S.add(tuple(jumps(list(p))))
    # all zero-sum multisets with values in [-(D-1), D-1]
    n = 0; bad = 0
    for X in itertools.combinations_with_replacement(range(-(D - 1), D), D):
        if sum(X) != 0: continue
        n += 1
        if is_jm(list(X)) != (tuple(X) in S): bad += 1
    print(D, "candidates", n, "jump multisets", len(S), "mismatches", bad)
