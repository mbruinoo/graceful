#!/usr/bin/env python3
"""From one concrete solution of closeup.cpp to a ROW: the same pattern for every large N.
Symbols: N, A (number of q1; small share of N), k (how many more nodes the site takes), 1, and the free numbers x.
A row is accepted only after an exact check (fractions, no rounding):
  identity   lengths and payments agree as sets, as expressions;
  order      with shares x/N fixed, A/N -> 0 and N -> infinity: every number is positive and of the order of N or A, all
             numbers are different expressions, every difference has the sign used, nothing else is an affine function of the site,
             and no number but q1 is a pure multiple of A;
  residues   the set of (N mod m, k mod m) for which whole numbers exist (A, x free, or A = 0 mod m if asked; site = rho mod 8)."""
import itertools
from fractions import Fraction as Q
from math import gcd
SYM = 4                                                        # N, A, k, 1
def solve_pattern(t, f, N, A, k, x, site):
    """x: numbers of all nodes (numeric); returns names -> coefficient lists [N, A, k, 1, free...] and list of free nodes"""
    un = [u for u in range(t.n) if u not in f and u != 0 and not (A is not None and u == t.qs[1])]
    ix = {u: i for i, u in enumerate(un)}; m = len(un)
    def form(u):                                               # as unknown part + symbol part
        r = [Q(0)]*(m+SYM)
        if u in ix: r[ix[u]] = Q(1)
        elif u == 0: pass
        elif A is not None and u == t.qs[1]: r[m+1] = Q(1)
        else: e, a = f[u]; r[m] = Q(e); r[m+3] = Q(a)
        return r
    pay = {}
    for u in range(1, t.n):
        r = form(u); v = x[u]
        if v < 0: r = [Q(0)]*(m+SYM); r[m] = Q(1); r[m+3] = Q(1+x[u]); v = N+1+v
        if u == site: r[m+2] += 1; v += k
        assert v not in pay; pay[v] = (u, r)
    piv = {}; rows = []; edges = []
    for u in range(1, t.n):
        a, b = form(t.par[u]), form(u); d = x[t.par[u]]-x[u]; s = 1 if d > 0 else -1
        tgt, pr = pay[abs(d)]; L = [s*(p-q) for p, q in zip(a, b)]; edges.append((u, tgt, L))
        r = [p-q for p, q in zip(L, pr)]
        for p, R in rows:
            if r[p]: c = r[p]; r = [y-c*z for y, z in zip(r, R)]
        p = next((i for i in range(m-1, -1, -1) if r[i]), None)
        if p is None:
            if any(r[m:]): return None                         # an accident of the numbers, not a pattern
            continue
        c = r[p]; r = [y/c for y in r]; rows = [(p2, [y-R[p]*z for y, z in zip(R, r)]) for p2, R in rows]+[(p, r)]
    got = dict(rows); free = [i for i in range(m) if i not in got]
    def sub(r):
        out = [Q(0)]*(SYM+len(free))
        for j in range(SYM): out[j] = r[m+j]
        for i in range(m):
            if not r[i]: continue
            if i in got:
                R = got[i]
                for j in range(SYM): out[j] -= r[i]*R[m+j]
                for a, j in enumerate(free): out[SYM+a] -= r[i]*R[j]
            else: out[SYM+free.index(i)] += r[i]
        return out
    num = [None]*t.n
    for u in range(t.n): num[u] = tuple(sub(form(u)))
    shares = [Q(x[un[i]], N).limit_denominator(5000) for i in free]
    return num, shares
def lead(c, shares):
    """order of size of an expression: (share of N, coefficient of A, constant part); k counts as a bounded constant"""
    return (c[0]+sum(a*b for a, b in zip(c[SYM:], shares)), c[1])
def expr_ok(t, f, num, shares, site, opn):
    n = t.n; low = {u for u in f if f[u][0] == 0}
    paid = {}
    for u in range(1, n):
        c = list(num[u])
        if u in f and f[u][0] == 0 and f[u][1] < 0: c = [Q(1), Q(0), Q(0), Q(1+f[u][1])]+[Q(0)]*len(shares)
        if u == site: c[2] += 1
        if tuple(c) in paid: return 'same payment'
        paid[tuple(c)] = u
    seen = set()
    for u in range(1, n):
        d = [a-b for a, b in zip(num[t.par[u]], num[u])]; l = lead(d, shares)
        if l < (0, 0): d = [-a for a in d]
        elif l == (0, 0):
            if any(d[:3]) or any(d[SYM:]): return 'sign unclear'
            if d[3] < 0: d = [-a for a in d]
        d = tuple(d)
        if d not in paid or d in seen: return 'lengths are not the payments'
        seen.add(d)
    if len(set(num)) < n: return 'two equal numbers'
    for u in range(n):
        if u == 0 or u in low: continue
        l = lead(num[u], shares)
        if l <= (0, 0): return 'number not large'
        if l[0] > 1 or (l[0] == 1 and u not in f and l[1] >= 0): return 'number too large'
    for u, w in itertools.combinations(range(n), 2):          # different for all large N: shares, then A, then constants without k
        d = [a-b for a, b in zip(num[u], num[w])]
        if not any(d[:2]) and not any(d[SYM:]) and d[2] and u != site and w != site: return 'differ by a multiple of k only'
    if opn:
        for u in range(1, n):
            c = num[u]
            if u != t.qs[1] and not any((c[0], c[2], c[3])) and not any(c[SYM:]): return 'pure multiple of A'
    if site is not None:                                       # the k new numbers site+1..site+k and what hangs there
        s = num[site]
        for u in range(1, n):
            if u == site or u in low: continue
            c = num[u]; j = next(i for i in range(len(s)) if s[i] and i != 2 and i != 3)
            q = c[j]/s[j]; d = [a-q*b for a, b in zip(c, s)]
            if not any(d[:2]) and not any(d[SYM:]) and q != 0: return 'number tied to the site'
    return None
def primepart(n, p):
    r = 1
    while n % p == 0: n //= p; r *= p
    return r
def residues(num, site, rho, A0, nk):
    """for each prime p: (p^a, set of (N, k) mod p^a that work)"""
    den = 1
    for c in num:
        for a in c: den = den*a.denominator//gcd(den, a.denominator)
    if den % 2 and rho is not None: den *= 8
    elif rho is not None: den = den*8//gcd(den, 8) if den % 8 else den
    out = {}; fr = len(num[0])-SYM
    for p in (2, 3, 5, 7, 11, 13):
        m = primepart(den, p)
        if m == 1: continue
        den //= m; big = m
        cs = []
        for c in num:
            if any(a.denominator % p == 0 for a in c):
                # multiply by m: integer coefficients mod m (other primes are units)
                cs.append(tuple((a*m).numerator*pow((a*m).denominator, -1, m) % m for a in c))
        st = None
        if p == 2 and rho is not None: st = tuple(a.numerator*pow(a.denominator, -1, 8) % 8 if a.denominator % 2 else None for a in num[site])
        cs = list(set(cs)); ok = set()
        Ar = [0] if A0 else range(m); vals = [Ar]+[range(m)]*fr
        if m**(fr+(not A0)) > 300000: return None
        for xs in itertools.product(*vals):
            # needed: for each c: c0*N + c2*k = -(rest) mod m
            need = [(c[0], c[2], -(c[1]*xs[0]+c[3]+sum(a*b for a, b in zip(c[SYM:], xs[1:]))) % m) for c in cs]
            ok.add(tuple(need)) if st is None else ok.add((tuple(need), xs))
        good = set()
        for N in range(m):
            for k in range(m if nk else 1):
                for o in ok:
                    nd, xs = (o, None) if st is None else o
                    if all((a*N+b*k-r) % m == 0 for a, b, r in nd):
                        if st is not None:
                            if None in st:                      # site has an even denominator: work mod 8m
                                continue
                            if (st[0]*N+st[1]*xs[0]+st[2]*k+st[3]+sum(a*b for a, b in zip(st[SYM:], xs[1:]))-rho) % 8: continue
                        good.add((N, k)); break
        if not good: return None
        out[p] = (m, good)
    return None if den != 1 else out
def covers(res, N, k): return all((N % m, k % m) in g for m, g in res.values())
def show(c, free='xyzuvw'):
    s = ''
    for a, n in zip(c, ['N', 'A', 'k', '']+list(free)):
        if a: s += ('+' if a > 0 else '-')+('' if abs(a) == 1 and n else str(abs(a)))+n
    return s.lstrip('+') or '0'
