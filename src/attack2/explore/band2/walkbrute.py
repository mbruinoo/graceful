# Abstract pointer walk ("seam walk") on a band star: rows 1..p (bottom labels), columns 1..q (top labels).
# Start (b,t) = (0,p+1).  H: feed column t (needs 1<=t<=q, count left), then b -> b+-1.
# V: feed row b (needs 1<=b<=p), then t -> t+-1.  Goal: every label fed exactly its target.
# Exhaustive over label assignments for small vectors.  Usage: python3 walkbrute.py beta "s1 s2 ..."
import sys, itertools
from functools import lru_cache
def feasible(rows, cols):
    p, q = len(rows), len(cols)
    @lru_cache(None)
    def go(b, t, rem):
        if not any(rem): return ()
        R = list(rem)
        if 1 <= t <= q and R[p + t - 1] > 0:
            R[p + t - 1] -= 1
            for db in (1, -1):
                if -3 <= b + db <= p + 3:
                    r = go(b + db, t, tuple(R))
                    if r is not None: return (('H', db),) + r
            R[p + t - 1] += 1
        if 1 <= b <= p and R[b - 1] > 0:
            R[b - 1] -= 1
            for dt in (-1, 1):
                if -3 <= t + dt <= q + 3:
                    r = go(b, t + dt, tuple(R))
                    if r is not None: return (('V', dt),) + r
            R[b - 1] += 1
        return None
    return go(0, p + 1, tuple(rows) + tuple(cols))
def search(beta, sizes):
    labs = list(sizes) + [0] * beta; n = len(labs)
    seen = set()
    for p in range(0, n + 1):
        for perm in set(itertools.permutations(labs)):
            rows, cols = perm[:p], perm[p:]
            if (rows, cols) in seen: continue
            seen.add((rows, cols))
            if len(cols) < p + 1: continue
            w = feasible(rows, cols)
            if w is not None: return rows, cols, w
    return None
if __name__ == '__main__':
    beta = int(sys.argv[1]); sizes = list(map(int, sys.argv[2].split()))
    r = search(beta, sizes)
    print('beta=%d sizes=%s:' % (beta, sizes), 'NONE' if r is None else 'rows=%s cols=%s walk=%s' % (r[0], r[1], ''.join(a + ('+' if d > 0 else '-') for a, d in r[2])))
