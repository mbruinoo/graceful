#!/usr/bin/env python3
"""Rows for a list of kernels, until every remainder of N (and of k, if there is a site) is covered."""
from kernels import *
from rows import *
import time
def nice(f, t): return all(e or u == 0 or u == t.v or u == t.s for u, (e, a) in f.items())
def kernel(path, H, V=(), P=(), R='', root=None):
    """path: contents of q1..q_{L-2}, H of q_{L-1}; c = child of v with the child s and contents R; V, P: other branches at v, at p.
    Contents are letters (SHAPE) or nested tuples."""
    sh = lambda x: SHAPE[x] if isinstance(x, str) else x
    t = T(['']*(len(path)+1), [])
    def add(p, c):
        i = len(t.par); t.par.append(p); t.kids.append([]); t.kids[p].append(i)
        for y in c: add(i, y)
        return i
    for i, x in enumerate(list(path)+[H]):
        for c in sh(x): add(t.qs[i+1], c)
    c = add(t.v, ()); t.c = c; t.s = add(c, ())
    for y in sh(R): add(c, y)
    for x in V: add(t.v, sh(x))
    for x in P: add(0, sh(x))
    t.n = len(t.par); t.nb = [t.kids[i]+([t.par[i]] if i else []) for i in range(t.n)]
    nm = lambda x: (x or '-') if isinstance(x, str) else str(x).replace(' ', '').replace(',', '')
    t.name = f"path {','.join(map(nm, path)) or '-'} H {nm(H)} R {nm(R)} V {'+'.join(map(nm, V)) or '-'} P {'+'.join(map(nm, P)) or '-'}"
    return t
class Table:
    def __init__(s, exe, bud=2500, strong=True): s.S = Solver(exe, 0, bud, 100000 if strong else 80); s.strong = strong; s.stat = [0, 0]
    def find(s, t, N, k, rho, A, E, cap=16):
        for f in rnd.sample(E, len(E)):
            if rho is not None and f.get(t.s) != (0, 1): continue
            l, un = line(t, f, N, A)
            if len(un) > cap: continue
            if rho is not None: l += f" S {k} {rho} 8"
            a = s.S.ask(l)
            if a[0] != '1': continue
            x = [None]*t.n
            for u, (e, b) in f.items(): x[u] = b+(N if e else 0)
            if A: x[t.qs[1]] = A
            for u, b in zip(un, a.split(';')[1].split()): x[u] = int(b)
            site = un[int(a.split('site')[1].split()[0])] if rho is not None else None
            yield f, x, site
    def cover(s, t, rho, A0, ends_, tmax=20, maxrows=60):
        """list of rows, or (rows, an uncovered class)"""
        rows = []; t0 = time.time(); M = 8; tried = set()
        todo = None
        while True:
            left = [(a, b) for a in range(M) for b in (range(M) if rho is not None else (0,)) if not any(covers(r[4], a, b) for r in rows)]
            if not left: return rows, None
            if time.time()-t0 > tmax or len(rows) >= maxrows: return rows, (M, len(left), left[:4])
            a, b = rnd.choice(left); N = M*rnd.randrange(16*10**6//M, 18*10**6//M)+a; k = b+M*rnd.randrange(0, 300//M) if rho is not None else 0
            if rho is not None and k == 0: k = M
            A = None
            if s.strong: A = 5040*rnd.randrange(1, 5)+(0 if A0 else rnd.randrange(1, 240))
            for f, x, site in s.find(t, N, k, rho, A, ends_):
                p = solve_pattern(t, f, N, A, k, x, site)
                if not p: continue
                num, sh = p
                key = (tuple(num), site)
                if key in tried: continue
                tried.add(key); w = expr_ok(t, f, num, sh, site, s.strong)
                if w: s.stat[1] += 1; continue
                r = residues(num, site, rho, A0, rho is not None)
                if r is None: continue
                if not any(covers(r, *z) for z in left): continue
                mm = 1
                for m, _ in r.values(): mm *= m
                if M*mm//gcd(M, mm) > (840 if rho is None else 240): continue
                M = M*mm//gcd(M, mm); rows.append((num, sh, site, f, r)); s.stat[0] += 1; break
