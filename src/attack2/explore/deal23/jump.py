# Jump multisets: X = {rho(x)-x : x in [1,D]} for a permutation rho of [1,D].
# Exact test by DP over positions 1..D with a sliding window of hit targets.
from functools import lru_cache
from collections import Counter
import sys
sys.setrecursionlimit(100000)

def is_jump(X, want_perm=False):
    X = list(X); D = len(X)
    if D == 0: return (True, []) if want_perm else True
    if sum(X) != 0: return (False, None) if want_perm else False
    C = Counter(X); vals = sorted(C); lo, hi = vals[0], vals[-1]
    W = hi - lo + 1
    # mask bit j <-> target x+lo+j is used/unavailable, for current position x
    def init_mask(x):
        m = 0
        for j in range(W):
            t = x + lo + j
            if t < 1 or t > D: m |= 1 << j
        return m
    @lru_cache(maxsize=None)
    def go(x, cnt, mask):
        if x > D: return True
        for vi, v in enumerate(vals):
            if cnt[vi] == 0: continue
            j = v - lo
            if mask >> j & 1: continue
            m2 = mask | (1 << j)
            if not (m2 & 1): continue  # target x+lo can never be hit later
            # move to x+1: shift window, new top target x+1+hi
            m3 = m2 >> 1
            t = x + 1 + hi
            if t > D: m3 |= 1 << (W - 1)
            c2 = list(cnt); c2[vi] -= 1
            if go(x + 1, tuple(c2), m3): return True
        return False
    cnt0 = tuple(C[v] for v in vals)
    ok = go(1, cnt0, init_mask(1))
    if not want_perm:
        go.cache_clear(); return ok
    if not ok:
        go.cache_clear(); return False, None
    # reconstruct
    perm = []; x = 1; cnt = cnt0; mask = init_mask(1)
    while x <= D:
        for vi, v in enumerate(vals):
            if cnt[vi] == 0: continue
            j = v - lo
            if mask >> j & 1: continue
            m2 = mask | (1 << j)
            if not (m2 & 1): continue
            m3 = m2 >> 1
            if x + 1 + hi > D: m3 |= 1 << (W - 1)
            c2 = list(cnt); c2[vi] -= 1; c2 = tuple(c2)
            if go(x + 1, c2, m3):
                perm.append(x + v); x += 1; cnt = c2; mask = m3; break
    go.cache_clear()
    return True, perm   # perm[x-1] = rho(x)

if __name__ == "__main__":
    tests = [[2,2,2,-2,-2,-2],[2,-2],[2,0,-2],[3,-3,2,-2],[3,-3,1,-1],[1,1,-2],[2,2,-1,-1,-1,-1]]
    for t in tests: print(t, is_jump(t, True))
