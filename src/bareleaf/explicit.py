# explicit.py AMAX BMAX: explicit lines with two spares for the strands of one-spare exceptions with v next to c.  Checks: graceful; every kind of leaf peels (which partner); can be peeled down to one edge.
#  H(2; 1; a, b), b even >= 4:  start a = 1, n = 2h + 1, h = (b + 8) / 2:  v 0, c 2h, A 2, x h-1, d 4, e 2h-2, B 2h-4, spares 2h-3, 2h-1, leaves of B on the rest.
#  F(2; a, b), the lines of src/laststep section 3 at a = 1.   Then a - 1 more leaves of A go in beside x, on the side away from A.
import sys
from functools import lru_cache
def base(kind, b):
    if kind == 'H': h = (b + 8) // 2; n = 2 * h + 1; D = dict(v=0, c=2 * h, A=2, x=h - 1, d=4, e=2 * h - 2, B=2 * h - 4, s1=2 * h - 3, s2=2 * h - 1)
    elif b % 2 == 0: h = (b + 6) // 2; n = 2 * h + 1; D = dict(v=0, c=2 * h, B=2 * h - 2, A=2, x=h, s1=2 * h - 1, s2=2 * h - 4)
    else: h = (b + 7) // 2; n = 2 * h; D = dict(v=0, c=2 * h - 2, B=2 * h - 3, A=1, x=h - 1, s1=2 * h - 1, s2=2 * h - 4)
    o = [None] * n
    for k, s in D.items(): assert o[s] is None; o[s] = k
    i = 0
    for s in range(n):
        if o[s] is None: i += 1; o[s] = 'b%d' % i
    assert i == b; return o
par = lambda q, k: {'c': 'v', 's1': 'v', 's2': 'v', 'A': 'c', 'x': 'A', 'd': 'c', 'e': 'd', 'B': 'd' if k == 'H' else 'c'}.get(q, 'A' if q[0] == 'x' else 'B')
def gr(o, k): p = {q: i for i, q in enumerate(o)}; return sorted(abs(p[q] - p[par(q, k)]) for q in o if q != 'v') == list(range(1, len(o)))
def lv(o, k): P = {par(q, k) for q in o if q != 'v'}; return [q for q in o if q != 'v' and q not in P]
def peels(o, k):
    L = lv(o, k); cut = lambda *S: gr([q for q in o if q not in S], k); one = [y for y in L if cut(y)]; R = {y: (y,) for y in one}; Z = [y for y in L if y not in R]
    for i, y in enumerate(Z):
        for z in Z[i + 1:]:
            if cut(y, z): R.setdefault(y, (y, z)); R.setdefault(z, (y, z))
    return R
def down(o, k):    # peel to one edge, depth first
    seen = set()
    def f(o):
        if len(o) == 2: return True
        if o in seen: return False
        seen.add(o); R = sorted(set(peels(list(o), k).values()), key=lambda S: ('b' not in S[0], len(S)))
        return any(f(tuple(q for q in o if q not in S)) for S in R)
    return f(tuple(o))
if __name__ == '__main__':
    sys.setrecursionlimit(10000); AM, BM = map(int, sys.argv[1:3])
    for k, bs in [('H', range(4, BM + 1, 2)), ('F even b', range(6, BM + 1, 2)), ('F odd b', [3] + list(range(5, BM + 1, 2)))]:
        good = bad = 0; ex = []; pa = set(); K = k[0]
        for b in bs:
            for a in range(1, AM + 1):
                o = base(K, b); i = o.index('x'); o[i + 1:i + 1] = ['x%d' % t for t in range(2, a + 1)]; R = peels(o, K); need = {par(y, K) for y in lv(o, K)} - {'v'}; have = {par(y, K) for y in R} - {'v'}
                ok = gr(o, K) and need == have and down(o, K); good += ok; bad += not ok
                if not ok: ex.append((a, b, gr(o, K), sorted(need - have)))
                if a == 1 and b in (10, 11): print(k, 'b', b, 'slots', {q: o.index(q) for q in o if q[0] != 'b'}, 'peels', {q: [(z, o.index(z)) for z in S] for q, S in R.items()})
        print(k, 'pairs (a, b) fine', good, 'not', bad, ex[:12], flush=True)
