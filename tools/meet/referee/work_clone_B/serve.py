"""Referee clone_B, section 4: from the formula list, which lines of F(j;1,b) let x (the small star's leaf) or a leaf of B out, alone or with one other leaf, rest graceful / buildable. usage: serve.py BMAX BBUILD"""
import sys
sys.setrecursionlimit(10000)
from functools import lru_cache
BM, BB = int(sys.argv[1]), int(sys.argv[2])
def core(i, N):  # (name, A, x, spares, B); c on 0, v on N
    b = N-i-4; o = []; t = lambda n, d: n//d if n % d == 0 else None
    def put(name, A, x, s, B):
        if None not in (A, x, B, *s): o.append((name, A, x, s, B))
    if i == 0: put("0 thirds", t(2*N-2, 3), t(N-1, 3), (), N-1); put("0 quarters", t(N-1, 2), t(3*N-3, 4), (), N-1)
    if i == 1:
        put("1 all", 1, N-2, (2,), N-1); put("1 BOLD", N-1, t(N, 2), (2,), 1); put("1 thirds a", t(2*N-3, 3), t(N, 3), (t(2*N, 3),), N-1); put("1 thirds b", t(2*N-3, 3), t(N-3, 3), (t(N, 3),), N-1)
        put("1 quarters a", t(N-1, 2), t(3*N-5, 4), (t(3*N-1, 4),), N-1); put("1 quarters b", t(N-2, 2), t(3*N-4, 4), (t(N, 2),), N-1)
    if i == 2:
        put("2 all", 2, N-3, (3, 4), N-1); put("2 BOLD", N-2, t(N, 2), (1, 4), 2)
        for k, (x, p, q) in enumerate([(N-2, N+1, 2*N-1), (N-5, N-2, N+1), (N+1, 2*N-1, 2*N+2)]): put("2 thirds "+"abc"[k], t(2*N-4, 3), t(x, 3), (t(p, 3), t(q, 3)), N-1)
        put("2 quarters a", t(N-2, 2), t(3*N-6, 4), (t(N, 2), t(3*N-2, 4)), N-1); put("2 quarters b", t(N-1, 2), t(3*N-7, 4), (t(3*N-3, 4), t(3*N+1, 4)), N-1); put("2 quarters c", t(N-3, 2), t(3*N-5, 4), (t(N-1, 2), t(N+1, 2)), N-1)
    return b, o
gr = lambda E: sorted(q-p for p, q in E) == list(range(1, len(E)+1))
def cut(E, D): u = lambda s: s-sum(d < s for d in D); return tuple(sorted((u(p), u(q)) for p, q in E if p not in D and q not in D))
def leaves(E):
    c = {}
    for e in E:
        for z in e: c[z] = c.get(z, 0)+1
    return [z for z in c if c[z] == 1 and z]
@lru_cache(None)
def build(E):
    if len(E) == 1: return True
    lv = leaves(E)[::-1]
    return any(gr(R) and build(R) for R in (cut(E, (y,)) for y in lv)) or any(gr(R) and build(R) for R in (cut(E, (y, z)) for y in lv for z in lv if y < z and len(E) > 2))
def lines(j, b):
    for i in range(j+1):
        N = b+i+4; _, L = core(i, N)
        for name, A, x, s, B in L:
            m = lambda z: N-z
            E = [(0, N), (m(A), N) if A else 0, (m(B), N), tuple(sorted((m(A), m(x))))]+[(0, m(z)) for z in s]+[tuple(sorted((m(B), m(z)))) for z in range(1, N) if z not in (A, B, x, *s)]+[(0, N+k) for k in range(1, j-i+1)]
            assert gr(E) and len(E) == b+j+4; yield name, tuple(sorted(E)), m(x), m(B), m(A)
for j in (1, 2):
    sv = {}; cnt = {}
    for b in range(6, BM+1):
        nb = nu = 0
        for name, E, x, B, A in lines(j, b):
            lv = leaves(E); par = {z: (e[0] if e[1] == z else e[1]) for z in lv for e in E if z in e}
            def out(y, need): 
                for D in [(y,)]+[(y, z) for z in lv if z != y]:
                    R = cut(E, D)
                    if gr(R) and (not need or build(R)): return True
                return False
            if out(x, False): sv.setdefault((b % 2, name), []).append(b)
            if b <= BB and build(E): nb += 1; nu += out(x, True) and any(out(y, True) for y in lv if par[y] == B)
        cnt[b] = (nb, nu)
    print("j=%d, b = 6..%d: lines in which x gets out (rest graceful), by parity of b and family:" % (j, BM))
    for k in sorted(sv): print("   b %s, %s: b = %s .. (%d values)" % (("even", "odd")[k[0]], k[1], sv[k][:4], len(sv[k])))
    if not any(k[0] == 0 for k in sv): print("   b even: none")
    print("   (buildable, universal) lines:", " ".join("%d:%d,%d" % (b, *cnt[b]) for b in cnt if b <= BB))
