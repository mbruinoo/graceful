#!/usr/bin/env python3
"""Second check of the rows, written without rows.py, table.py or closeup.cpp; reads only the files of rows.
For every kernel and every row: (1) identity, as linear expressions; (2) no two equal numbers, nothing forced near p that is not allowed;
(3) for every remainder of N modulo the kernel's modulus: a row whose numbers can be made whole, tried with real whole numbers
(N about 10^11, the small share A about N/2000), and the labelling compared from scratch.   python3 check.py FILE..."""
import sys, json, itertools, random
from fractions import Fraction as Q
from math import gcd
rnd = random.Random(11); lcm = lambda a, b: a*b//gcd(a, b)
def parts(n):
    p = 2; out = []
    while n > 1:
        m = 1
        while n % p == 0: n //= p; m *= p
        if m > 1: out.append(m)
        p += 1
    return out
def crt(rs):
    x, M = 0, 1
    for r, m in rs:
        while x % m != r: x += M
        M *= m
    return x, M
def row_ok(d, r):
    par, v, s, n = d['par'], d['v'], d['s'], len(d['par']); F = [[Q(a) for a in c] for c in r['num']]; sh = [Q(a) for a in r['share']]
    low = {u for u in range(1, n) if not any(F[u][:3]) and not any(F[u][4:])}; strong = len(d['qs']) > 3
    assert all(c[2] == 0 for c in F) and not any(F[0]) and v in low
    o = -F[v][3]; assert o == int(o) > 0 and {F[u][3] for u in low if F[u][3] < 0} == {-j for j in range(1, int(o)+1)} and min(F[u][3] for u in low) == -o
    allowed = {v, s} | set(d.get('Z', [])); assert low <= allowed, (low, allowed)
    assert all(not any(par[w] == u for w in range(1, n)) for u in low if u != v)
    norm = lambda c: tuple(c) if next(a for a in c if a) > 0 else tuple(-a for a in c)
    pay = [norm(F[u]) if F[u][3] > 0 or u not in low else norm([Q(1), 0, 0, 1+F[u][3]]+[0]*len(sh)) for u in range(1, n)]
    L = [norm([a-b for a, b in zip(F[u], F[par[u]])]) for u in range(1, n)]
    assert len(set(pay)) == n-1 and set(pay) == set(L) and len({tuple(c) for c in F}) == n
    if strong:
        assert F[d['qs'][1]][:4] == [0, 1, 0, 0] and not any(F[d['qs'][1]][4:])
        assert not any(c[1] and not c[0] and not c[3] and not any(c[4:]) for u, c in enumerate(F) if u != d['qs'][1])
    return F, sh, low, int(o)
def concrete(d, F, sh, low, o, N, A0):
    """whole numbers for this N, or None if the remainder is wrong"""
    D = 1
    for c in F:
        for a in c: D = lcm(D, a.denominator)
    res = []; strong = len(d['qs']) > 3
    for m in parts(D):
        rs = [0] if (A0 or not strong) else list(range(m)); hit = None
        cs = [tuple(int(a*D) for a in c) for c in F]; cand = list(itertools.product(rs, *[range(m)]*len(sh))); rnd.shuffle(cand)
        for xs in cand:
            if all((c[0]*N+c[1]*xs[0]+c[3]+sum(a*b for a, b in zip(c[4:], xs[1:]))) % m == 0 for c in cs): hit = xs; break
        if hit is None: return None
        res.append((hit, m))
    def near(x, i):
        r, M = crt([(h[i], m) for h, m in res]); M0 = 1
        for _, m in res: M0 *= m
        return x-(x-r) % M0
    for _ in range(20):
        A = near(N//2000+rnd.randrange(N//10000), 0) if not A0 else N//2000//720720*720720
        xs = [near(int(N*q)+rnd.randrange(-N//10**5, N//10**5), i+1) for i, q in enumerate(sh)]
        f = [c[0]*N+c[1]*A+c[3]+sum(a*b for a, b in zip(c[4:], xs)) for c in F]; assert all(a.denominator == 1 for a in f); f = [int(a) for a in f]
        if len(set(f)) == len(f): break
    n = len(f); par = d['par']; L = {abs(f[u]-f[par[u]]) for u in range(1, n)}
    assert len(set(f)) == n and len(L) == n-1 and min(f) == -o == f[d['v']] and max(f) <= N-o
    assert L == {a for a in f if a > 0} | {N+1-j for j in range(1, o+1)}
    assert all(f[u] > N//10**5 for u in range(1, n) if u not in low), (d['name'], f)
    return f, A, xs
if __name__ == '__main__':
    for fn in sys.argv[1:]:
        nk = nr = ncl = full = 0; part = []
        for line in open(fn):
            d = json.loads(line); nk += 1; A0 = d['mode'] in ('V', 'P'); M = 1; R = []
            for r in d['rows']:
                R.append(row_ok(d, r)); nr += 1
                for c in R[-1][0]:
                    for a in c: M = lcm(M, a.denominator)
            if M > 50000: print('modulus', M, d['name'])
            miss = []
            for a in range(M):
                N = 10**11//M*M+a; ok = False
                for F, sh, low, o in R:
                    if concrete(d, F, sh, low, o, N, A0): ok = True; break
                ncl += ok
                if not ok: miss.append(a)
            if miss: part.append((d['name'], M, len(miss)))
            else: full += 1
            assert bool(d['left']) == bool(miss), d['name']
        print(fn.split('/')[-1], ': kernels', nk, 'rows', nr, 'classes built', ncl, 'complete', full, 'not complete', len(part), flush=True)
        for p in part: print('    not complete:', *p)
