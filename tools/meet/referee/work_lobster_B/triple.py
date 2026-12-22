"""Three spine nodes, one arm each (or no arm in the middle): the leaf numbers in the write-up's table, by exhaustive
search over the centres.  Then each hit is laid out and checked on the bare tree.  python3 triple.py"""
import itertools
from ref import *
def cover(a, b, d, f, h, c, p, q):
    """loops through positions -p..q, using up f a times, down h b times, down c d times; None or the re-hangings"""
    bad = {0, f} | ({-h} if b else set())
    def go(start, x, left, used):
        if x == start and used and used.get(start) is not None:
            if left == (0, 0, 0): return used
            for s in range(-p, 0):                   # next loop, by its own start below 0
                if s not in bad and s not in used and s > start:
                    r = go(s, s, left, {**used, s: None})
                    if r: return r
                    # fall through
            return None
        if x in bad or not -p <= x <= q or used.get(x) is not None: return None
        opts = [(0, f), (2, -c)] if x < 0 else [(1, -h)]
        for k, dx in opts:
            if left[k]:
                r = go(start, x+dx, tuple(l-(i == k) for i, l in enumerate(left)), {**used, x: (k, 0)})
                if r: return r
        return None
    for s in range(-p, 0):
        if s not in bad:
            r = go(s, s, (a, b, d), {s: None})
            if r: return r
def fits(K, a, b, d):
    p, q, r = K+(b > 0)+a+d, K+1+b, K+1
    for f, h, c in itertools.product(range(1, q+1), range(1, p+1) if b else [0], range(1, r+1)):
        if a*f != b*h+d*c: continue
        u = cover(a, b, d, f, h, c, p, q)
        if u:
            sp = [(K, [a]), (K, [b] if b else []), (K, [d])]
            n, e, last = line(sp, [[f], [h] if b else [], [c]], u); check(sp, (n, e)); return True
    return False
for top, mid in ((2, 0), (3, 0), (2, 1), (3, 1)):
    w = {}
    for a in range(1, top+1):
        for d in range(1, top+1):
            for b in (range(1, top+1) if mid else [0]): w[a, b, d] = next(K for K in range(20) if fits(K, a, b, d))
    print(f"arms up to {top}, middle {'armed' if mid else 'bare'}: least common leaf number for this construction {max(w.values())}, worst {[k for k in w if w[k] == max(w.values())]}", flush=True)
