"""All labellings reachable by the standard transfer sequence 0 -> n -> 1 -> ...
with keep-counts (m at 0, 1 at each mid, sizes at hubs) that give the banana
tree: how many are decreasing from 0?"""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hm_banana import build, shape, violations
tot = good = 0
for m in (3, 5):
    for sz in itertools.product(range(1, 4), repeat=m):
        if list(sz) != sorted(sz, key=lambda s: ((s + 1) % 2, s == 0)) and False:
            continue
        n = 2 * m + sum(sz)
        for E in build(n, [m] + [1] * m + list(sz)):
            if shape(E, n) == sorted(sz):
                tot += 1
                good += not violations(E)
print("transfer-built banana labellings:", tot, "decreasing from 0:", good)
