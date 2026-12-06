# coverage.py -- for a core C and a multiset of hub sizes (all >= q), is there an assignment of the
# increments d = size - q to the hubs such that {t_i ^ d_i} is a displacement multiset (Deal Lemma U.3)?
# Also: is it covered by nested windows alone (Theorem U.5 / U.6 rule)?
import sys, json
from itertools import permutations, combinations_with_replacement as cwr
from functools import lru_cache
from lib import *

@lru_cache(maxsize=None)
def is_dm(vals):
    r = dm_solve(list(vals), 2_000_000)
    if r == "timeout": r = dm_cpsat(list(vals), 30)
    if r == "timeout": return None
    return r is not None

def distinct_perms(ms):
    ms = sorted(ms); used = [False] * len(ms); cur = []
    def rec():
        if len(cur) == len(ms): yield tuple(cur); return
        prev = None
        for i, x in enumerate(ms):
            if used[i] or x == prev: continue
            prev = x; used[i] = True; cur.append(x)
            yield from rec()
            cur.pop(); used[i] = False
    yield from rec()

def deal_cover(C, sizes):
    q = C["q"]; t = shifts(C)
    if min(sizes) < q: return False, None
    inc = [x - q for x in sizes]
    unknown = False
    for d in distinct_perms(inc):
        if sum(a * b for a, b in zip(d, t)) != 0: continue
        vals = tuple(sorted(t[i] for i in range(len(t)) for _ in range(d[i])))
        r = is_dm(vals)
        if r: return True, d
        if r is None: unknown = True
    return (None if unknown else False), None

if __name__ == "__main__":
    pass
