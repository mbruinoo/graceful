#!/usr/bin/env python3
"""A lead, no part of the theorems of notes/zero_one_pile.md: can a deep branch on one top number also serve another top number?
The nodes above w are asked to be divisible by 4.  Rows by hand-size linear algebra: fixed nodes carry symbols (h, g, ...) whose values are near 1 (share of N); find all ways to give numbers
to the nodes hung at them so that the set of lengths is the set of numbers, as identities in the symbols and free numbers.
solve(fixed, par, zero): fixed = list of symbol shares; par[i] = ('f',j) or ('n',i'); yields forms (coefficients on symbols, free numbers)."""
from fractions import Fraction as Q
from math import gcd
from itertools import product
import random, itertools, time
rnd = random.Random(3)
def rows(shares, par, small=(), limit=10**9, minpar=0, top=None, avoid_small=True):
    """shares: real values of the symbols. par: list of ('f',j)/('n',i). small: nodes allowed to have a number that vanishes when the symbols are put at their shares.
    yields (d, forms) ; form = list of len(syms)+n coefficients; free nodes = those with unit vectors"""
    k = len(shares); n = len(par)
    def vec(p): v = [Q(0)]*(n+k); v[(p[1] if p[0] == 'n' else n+p[1])] = Q(1); return v
    L = [[a-b for a, b in zip(vec(par[i]), vec(('n', i)))] for i in range(n)]
    seen = set(); cnt = [0]
    def red(r, S):
        for p, R in S:
            if r[p]: c = r[p]; r = [a-c*b for a, b in zip(r, R)]
        return r
    def go(i, used, S):
        if cnt[0] >= limit: return
        if i == n: yield S; return
        for t in range(n):
            if used >> t & 1: continue
            for s in (1, -1):
                r = [s*a for a in L[i]]; r[t] -= 1; r = red(r, S)
                pv = next((j for j in range(n) if r[j]), None)
                if pv is None:
                    if any(r): continue
                    yield from go(i+1, used | 1 << t, S)
                else:
                    c = r[pv]; r = [a/c for a in r]; S2 = []; bad = False
                    for p, R in S:
                        if R[pv]: c = R[pv]; R = [a-c*b for a, b in zip(R, r)]
                        S2.append((p, R))
                    S2.append((pv, r))
                    for p, R in S2:   # forced number: must be > 0, < big
                        if not any(R[j] for j in range(n) if j != p):
                            v = -sum(float(R[n+j])*shares[j] for j in range(k))
                            if v < -1e-9 or (abs(v) < 1e-9 and (p not in small or not any(R[n:]))): bad = True; break
                    if not bad: yield from go(i+1, used | 1 << t, S2)
    for S in go(0, 0, []):
        piv = {p: R for p, R in S}; F = []
        for i in range(n):
            if i in piv: F.append(tuple(-a if j != i else Q(0) for j, a in enumerate(piv[i])))
            else: F.append(tuple(Q(j == i) for j in range(n+k)))
        key = tuple(F)
        if key in seen: continue
        seen.add(key); free = [i for i in range(n) if i not in piv]
        if len(free) < minpar or len(set(F)) < n: continue
        if any(not any(f[:n]) and f[n:] == tuple(Q(j == q) for j in range(k)) for f in F for q in range(k)): continue
        w = witness(F, free, shares, n, k, small, L)
        if w: cnt[0] += 1; yield free, F, w
def witness(F, free, sh, n, k, small, L):
    """shares for the free numbers with every number in (0.01, 1) (small nodes: may vanish)"""
    for _ in range(400 if free else 1):
        x = {f: rnd.random() for f in free}
        val = [sum(float(f[j])*x[j] for j in free)+sum(float(f[n+j])*sh[j] for j in range(k)) for f in F]
        if all((.01 < v < 1.0) or (i in small and abs(v) < 1e-9) for i, v in enumerate(val)): return [round(v, 3) for v in val]
def show(F, n, names, syms):
    def s(f):
        o = ''
        for c, nm in zip(f, list(names)+list(syms)):
            if c: o += ('+' if c > 0 and o else '-' if c < 0 else '')+('' if abs(c) == 1 else str(abs(c)))+nm
        return o or '0'
    return ', '.join(f'{nm}={s(f)}' for nm, f in zip(names, F))

SH = {'D2o': [('f', 0), 0, 1, 2], 'D2e': [('f', 0), 0, 1, 1, 2], 'D3oo': [('f', 0), 0, 1, 2, 3], 'D3pe': [('f', 0), 0, 0, 1, 3, 4], 'D3eo': [('f', 0), 0, 1, 1, 2, 4]}
Z = {'D2o': [0, 1], 'D2e': [0, 1, 3], 'D3oo': [0, 1, 2], 'D3pe': [0, 1, 2, 3], 'D3eo': [0, 1, 2, 3]}
def clz(F,n,k,free,zs):
    """residues mod 4 of the heads for which the numbers can be whole with the nodes zs divisible by 4 (denominators 1,2,4), and mod 3"""
    den=max(c.denominator for f in F for c in f)
    D=1
    for f in F:
        for c in f: D=D*c.denominator//gcd(D,c.denominator)
    if 12%D: return set()
    o=[]
    for p,e in ((2,4),(3,1)):
        d=1
        while D%(d*p)==0: d*=p
        m=d*e if p==2 else d
        q=D//d
        ok=set()
        G=[[int(c*D)for c in f] for f in F]; M=(4 if p==2 else 3)
        mm=max(m*1,M) if p==2 else max(m,1)
        # number = G.x/D ; need (G.x) ≡0 mod d, and for zs ≡0 mod d*e ; free and heads mod d*e
        for hs in itertools.product(range(mm),repeat=k):
            key=tuple(h%M for h in hs)
            if key in ok: continue
            for xs in itertools.product(range(m),repeat=len(free)):
                good=True
                for i,g in enumerate(G):
                    v=sum(g[j]*x for j,x in zip(free,xs))+sum(g[n+j]*h for j,h in enumerate(hs))
                    if v%(m if i in zs else d): good=False;break
                if good: ok.add(key);break
        if p==3 and mm==1: ok=set(itertools.product(range(3),repeat=k))
        o.append(ok)
    return {h for h in itertools.product(range(12),repeat=k) if tuple(x%4 for x in h) in o[0] and tuple(x%3 for x in h) in o[1]}
def goz(sh,others,T0=60):
    par=[x if isinstance(x,tuple) else ('n',x) for x in SH[sh]]; k=1
    for c in others:
        for t in range({'1':0,'P':1,'2':2}[c]): a=len(par); par+=[('f',k),('n',a)]
        if c=='1': par.append(('f',k))
        k+=1
    n=len(par); al=set(); t0=time.time(); cnt=0
    for free,F,w in rows([1.0]*k, par):
        cnt+=1
        if len(free)<=2: al|=clz(F,n,k,free,Z[sh])
        if len(al)==12**k or time.time()-t0>T0: break
    return [h for h in itertools.product(range(12),repeat=k) if h not in al],cnt,round(time.time()-t0,1)
if __name__ == '__main__':
    print('a deep branch on a top number g, one open leaf-like branch (1) or leg (P) on another top number h: residues (g, h) mod 12 not reached')
    for o, shapes in (('1', ('D2o', 'D2e', 'D3pe', 'D3eo')), ('P', ('D2o', 'D2e', 'D3oo'))):
        for sh in shapes:
            l, c, t = goz(sh, o); print(sh, o, len(l), l[:6], 'rows read', c, flush=True)
