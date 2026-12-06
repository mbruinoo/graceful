# Brute-force cross-check of jump.is_jump for D <= 7: all multisets with sum 0 in [-(D-1), D-1].
import itertools
from jump import is_jump
for D in range(1, 8):
    real = set()
    for p in itertools.permutations(range(1, D+1)):
        real.add(tuple(sorted(p[i]-(i+1) for i in range(D))))
    n = 0; bad = 0
    for ms in itertools.combinations_with_replacement(range(-(D-1), D), D):
        if sum(ms): continue
        n += 1
        ok, perm = is_jump(ms, True)
        if ok != (ms in real): bad += 1
        if ok:
            assert sorted(perm) == list(range(1, D+1))
            assert sorted(perm[i]-(i+1) for i in range(D)) == list(ms)
    print(D, "multisets", n, "jump", len(real), "mismatch", bad)
