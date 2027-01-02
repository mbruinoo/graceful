#!/usr/bin/env python3
"""End to end: a row, then one more path node at a time (distance > 3), contents at q1, leaves and groups at v, branches at p, units anywhere;
the whole labelling is compared from scratch, pile included, in the original numbers 0..N with v on 0.
  python3 build.py ROUNDS FILE..."""
import sys, json, random
from check import row_ok, concrete
rnd = random.Random(5)
class B:
    def __init__(s, d, f, N, o, low, A):
        s.par = d['par'][:]; s.f = f[:]; s.N = N; s.o = o; s.low = set(low); s.v = d['v']; s.A = A; s.qs = d['qs'][:]; s.used = set(f)
    def add(s, *new):
        """new = list of (parent, number); parent may be ('n', i) = i-th new node.  False if a number is taken"""
        xs = [x for _, x in new]
        if len(set(xs)) < len(xs) or any(x in s.used or not 0 < x <= s.N-s.o for x in xs): return None
        b = len(s.par)
        for p, x in new: s.par.append(b+p[1] if isinstance(p, tuple) else p); s.f.append(x); s.used.add(x)
        return b
    def unit(s, u, k):
        h = s.f[u]; n = lambda i: ('n', i); r = lambda a, b, m=1: rnd.randrange(int(a*h), int(b*h))//m*m
        if k == 'a': y = r(.2, .4); return s.add((u, y), (u, h-y))
        if k == 'b': y = r(.2, .4, 2); return s.add((u, h-y), (u, y), (n(1), y//2))
        if k == 'c': a, b = r(.15, .2), r(.25, .3); c = h-a-b; return s.add((u, a), (n(0), h-c), (u, b), (n(2), h-a), (u, c), (n(4), h-b))
        if k == 'd': x = r(.125, .25); return s.add((u, x), (n(0), h-x), (n(1), h-2*x))
        if k == 'e': x = r(.125, .2, 4); return s.add((u, x), (n(0), h-x), (n(1), h-2*x), (n(0), x//2), (n(3), x//4))
    def atp(s, k):
        h = s.N; n = lambda i: ('n', i); r = lambda a, b, m=1: rnd.randrange(int(a*h), int(b*h))//m*m
        if k == 'leg': x = r(.2, .4, 2); return s.add((0, x), (n(0), x//2))
        if k == 'path3': x = r(.2, .4, 4); return s.add((0, x), (n(0), x//2), (n(1), x//4))
        if k == 'two legs': x = r(.4, .45, 2); y = r(.1, .12, 2); return s.add((0, x), (n(0), y), (n(1), y//2), (n(0), x-y), (n(3), (x-y)//2))
    def vleaf(s): s.N += 1; return s.add((s.v, s.N-s.o))
    def group(s, g):
        k = {'1111': 4, 'PPP': 3, '22': 2, '1PP': 3, '2P': 2, '111P': 4, '1112': 4}[g]; h = [s.vleaf() for _ in range(k)][::-1]; N = s.f[h[0]]; n = lambda i: ('n', i)
        for _ in range(50):
            x = rnd.randrange(N//5, N*3//10)
            if g == '22': x = x//4*4+(N+1) % 4                                  # N+1-x = 0 mod 4; then N-1+x, N-1-x, 3N-1+x, 3N-1-3x
            if g == '111P': x |= 1
            new = {'1111': lambda: [(h[0], x), (h[1], N-x), (h[2], N-2-x), (h[3], x-1)],
                   'PPP': lambda: [(h[0], x), (n(0), x//2), (h[1], N-x), (n(2), N-2*x), (h[2], x-1), (n(4), N-1-x)],
                   '1PP': lambda: [(h[0], x), (h[1], N-x), (n(1), N-2*x), (h[2], x-1), (n(3), N-1-x)],
                   '2P': lambda: [(h[0], x), (n(0), N+1-2*x), (h[0], 2*x-1), (n(2), x-1), (h[1], N-x), (n(4), N+1-3*x)],
                   '22': lambda: [(h[0], x), (n(0), (N-1+x)//2), (h[0], (N+1-x)//4), (n(2), N-x), (h[1], (N-1-x)//2), (n(4), (N-3-x)//4), (h[1], (3*N-1+x)//4), (n(6), (3*N-1-3*x)//4)],
                   '111P': lambda: [(h[0], x), (h[1], N-x), (h[2], N-2-x), (h[3], x-1), (n(3), (x-1)//2)],
                   '1112': lambda: [(h[0], x), (h[1], N-1-x), (h[2], x-1), (h[3], 2*x-4), (n(3), x-2), (h[3], N+1-2*x), (n(5), N-x)]}
            if g == 'PPP': x &= ~1
            if s.add(*new[g]()) is not None: return h
    def content(s, C):
        u = s.qs[1]; A = s.f[u]; n = lambda i: ('n', i)
        if C == '': return 0
        if C == '1': return s.add((u, A//2))
        if C == 'P': return s.add((u, A//2), (n(0), A//4))
        a = rnd.randrange(A//8, A//5)*2; return s.add((u, a), (n(0), a//2), (u, A-a), (n(2), (A-a)//2))
    def longer(s, C):
        """a new node t between p and q1"""
        A = s.f[s.qs[1]]; q = s.qs[1]; n = lambda i: ('n', i)
        for _ in range(50):
            if C == '': new = [(0, 2*A)]
            elif C == '1': t = A+rnd.randrange(A//2, A); new = [(0, t), (n(0), t-A)]
            elif C == 'P': b = rnd.randrange(A//4, A//2); new = [(0, A+2*b), (n(0), 2*b), (n(1), b)]
            else: a = rnd.randrange(A//5, A//3)*2; new = [(0, 2*A), (n(0), a), (n(1), a//2), (n(0), 2*A-a), (n(3), (2*A-a)//2)]
            b = s.add(*new)
            if b is not None: s.par[q] = b; s.qs.insert(1, b); return b
    def verify(s):
        N, o = s.N, s.o; g = [x+o for x in s.f]; assert g[s.v] == 0 and len(set(g)) == len(g) and min(g) == 0 and max(g) <= N
        L = bytearray(N+1); U = bytearray(N+1)
        for u, x in enumerate(g):
            U[x] = 1
            if u: d = abs(x-g[s.par[u]]); assert d and not L[d]; L[d] = 1
        for x in range(N+1):
            if not U[x]: d = abs(x-g[0]); assert not L[d]; L[d] = 1                # the pile: every number not used by the tree
        assert sum(L) == N
if __name__ == '__main__':
    R = []
    for fn in sys.argv[2:]:
        for l in open(fn):
            d = json.loads(l)
            if d['rows']: R.append((fn.split('/')[-1], d, [row_ok(d, r) for r in d['rows']]))
    st = {}; big = 0; skip = 0
    for it in range(int(sys.argv[1])):
        src, d, rows = rnd.choice(R); A0 = d['mode'] in ('V', 'P'); strong = len(d['qs']) > 3
        N = rnd.randrange(3*10**6, 4*10**6) if not strong else rnd.randrange(4*10**7, 5*10**7)
        r = None
        for F, sh, low, o in rnd.sample(rows, len(rows)):
            if not A0:
                try: r = concrete(d, F, sh, low, o, N, False)
                except AssertionError: r = None                                 # N too small for this row
            if A0:
                D = 5040; N2 = N; A = N2//2000//D*D
                r = None
                for _ in range(400):
                    xs = [int(N2*q)+rnd.randrange(-N2//10**5, N2//10**5) for q in sh]; f = [c[0]*N2+c[1]*A+c[3]+sum(a*b for a, b in zip(c[4:], xs)) for c in F]
                    if all(x.denominator == 1 for x in f) and len(set(f)) == len(f): r = ([int(x) for x in f], A, xs); break
                    if not sh: break
            if r: break
        if not r: skip += 1; continue
        b = B(d, r[0], N, o, low, r[1]); done = []
        if A0: C = rnd.choice(['', '1', 'P', '2']); assert b.content(C) is not None; done.append('C'+C)
        for _ in range(rnd.randrange(4) if strong else 0): C = rnd.choice(['', '1', 'P', '2']); assert b.longer(C) is not None; done.append('path'+C)
        free = [u for u in range(1, len(b.par)) if u not in low]
        for _ in range(rnd.randrange(12)):
            k = rnd.randrange(8)
            if k == 0: free.append(b.vleaf())
            elif k == 1: n0 = len(b.par); g = rnd.choice(['1111', 'PPP', '22', '1PP', '2P', '111P', '1112']); assert b.group(g) is not None, g; free += range(n0, len(b.par)); st[g] = st.get(g, 0)+1
            elif k == 2: n0 = len(b.par); assert any(b.atp(rnd.choice(['leg', 'path3', 'two legs'])) is not None for _ in range(50)); free += range(n0, len(b.par))
            else:
                u = rnd.choice(free)
                if b.f[u] < 2000: continue
                n0 = len(b.par); q = rnd.choice('abcde'); assert any(b.unit(u, q) is not None for _ in range(200)), q; free += range(n0, len(b.par)); st[q] = st.get(q, 0)+1
        b.verify(); st[src] = st.get(src, 0)+1; big = max(big, len(b.par)); dist = len(b.qs)-1; st[f'distance {dist}'] = st.get(f'distance {dist}', 0)+1
    print('whole labellings built and compared:', sum(v for k, v in st.items() if k.startswith('distance')), 'largest tree without the pile', big, 'nodes; remainder not served by the row tried', skip); print(dict(sorted(st.items())))
