#!/usr/bin/env python3
"""list.py I [NMAX]: my own derivation of ALL core lines C_I(1,b), b >= 2, for every b at once.
Core: c on slot 0, v on slot N, A (leaf x), B (b leaves), I spares on v; N = b+I+4. End bound: B = beta or N-beta, 1 <= beta <= I+3.
Unknowns N, A, x, s1..sI. For each beta, side, choice of which odd dots sit on the short side of B, and sign of x-A, the balance equation
is an equality of two multisets of linear forms; every matching is a linear system. Every solution set is kept as an affine space and its
integer points are then tested literally. Compares with brute force that uses only the definition."""
import sys, itertools
from fractions import Fraction as Q
from collections import defaultdict
I = int(sys.argv[1]); NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 24
V = 3+I                      # N, A, x, s1..  ; constant last
def f(c=0, **k):
    r = [Q(0)]*(V+1); r[V] = Q(c)
    for n, q in k.items(): r[{'N': 0, 'A': 1, 'x': 2}.get(n) if n in 'NAx' else 2+int(n[1:])] = Q(q)
    return tuple(r)
def m(p, q): return tuple(a-b for a, b in zip(p, q))
def add(sys_, r):            # sys_: dict pivot -> row in reduced form (row sums to 0)
    r = list(r)
    for p, q in sys_.items():
        if r[p]: k = r[p]; r = [a-k*b for a, b in zip(r, q)]
    piv = next((p for p in range(V-1, -1, -1) if r[p]), None)   # N eliminated last
    if piv is None: return None if r[V] else sys_
    k = r[piv]; r = [a/k for a in r]; out = {}
    for p, q in sys_.items(): out[p] = [a-q[piv]*b for a, b in zip(q, r)] if q[piv] else q
    out[piv] = r; return out
spaces = set(); memo = set()
def match(sy, L, R):
    key = (tuple(sorted((p, tuple(q)) for p, q in sy.items())), tuple(sorted(L)), tuple(sorted(R)))
    if key in memo: return
    memo.add(key)
    if not L: spaces.add(key[0]); return
    best = None
    for i, l in enumerate(L):
        o = []
        for r in set(R):
            t = add(sy, m(l, r))
            if t is not None: o.append((r, t))
        if best is None or len(o) < len(best[1]): best = (i, o)
        if len(o) <= 1: break
    i, o = best
    for r, t in o: R2 = list(R); R2.remove(r); match(t, L[:i]+L[i+1:], R2)
N = f(N=1); A = f(A=1); X = f(x=1); SP = [f(**{'s%d' % k: 1}) for k in range(1, I+1)]
for beta in range(1, I+4):
  for side in 'vc':
    B = m(N, f(beta)) if side == 'v' else f(beta)
    short = [m(N, f(k)) for k in range(1, beta)] if side == 'v' else [f(k) for k in range(1, beta)]
    odd = {'A': A, 'x': X, **{'s%d' % (k+1): s for k, s in enumerate(SP)}}
    for who in itertools.product(['leaf']+list(odd), repeat=beta-1):
        u = [w for w in who if w != 'leaf']
        if len(set(u)) < len(u) or [w for w in u if w[0] == 's'] != sorted((w for w in u if w[0] == 's'), reverse=(side == 'v')): continue
        sy = {}
        for w, t in zip(who, short):
            if w != 'leaf': sy = add(sy, m(odd[w], t))
        longside = [odd[w] for w in odd if w not in u]
        for sg in (1, -1):
            d = m(X, A) if sg == 1 else m(A, X)
            # lengths needed 1..N; c-v gives N, c-B gives B.
            have = [A, d]+[m(N, s) for s in SP]+[(m(t, B) if side == 'v' else m(B, t)) for w, t in zip(who, short) if w == 'leaf']
            if side == 'v': need = [m(B, t) for t in longside]+[m(N, f(k)) for k in range(1, beta)]             # B-1..1 come from full long side; B+1..N-1 missing
            else: need = [m(t, B) for t in longside]+[m(N, f(k)) for k in range(1, beta+1)]; have.append(B)   # 1..N-1-beta from full long side
            assert len(have) == len(need); match(sy, need, have)
def lineok(N_, B_, A_, x_, s_):
    odd = {A_, x_, B_, *s_}
    if len(odd) != 3+I or not all(0 < t < N_ for t in odd): return False
    l = [N_, A_, B_, abs(x_-A_)]+[N_-t for t in s_]+[abs(B_-t) for t in range(1, N_) if t not in odd]
    return len(set(l)) == N_ and max(l) == N_ and min(l) > 0
def points(sp, n, prune=True):
    d = dict(sp); free = [k for k in range(1, V) if k not in d]
    if 0 in d and -d[0][V] != n: return
    for val in itertools.product(range(1, n), repeat=len(free)):
        y = [None]*V; y[0] = Q(n)
        for k, z in zip(free, val): y[k] = Q(z)
        for p, r in d.items():
            if p: y[p] = -(r[V]+r[0]*n*(0 not in d)+sum(r[k]*y[k] for k in free))
        if all(z.denominator == 1 and 0 < z < n for z in y): yield [int(z) for z in y] if False else [int(z) for z in y]
        elif all(z.denominator == 1 for z in y) and all(0 < z < n for z in y[1:]): yield [int(z) for z in y]
def bvals(n): return {b for k in range(1, I+4) for b in (k, n-k) if 0 < b < n}
if __name__ == "__main__":
    dim = defaultdict(int); G = {}; got = defaultdict(set)
    for sp in spaces:
        d = dict(sp); dim[(0 in d, V-1-len([p for p in d if p]))] += 1
    print("I=%d: %d solution spaces; (N fixed?, free unknowns besides N): %s" % (I, len(spaces), dict(dim)))
    # free unknowns besides N: does any such space contain lines not on a formula with none free?
    big = max(NMAX, 45); src = defaultdict(lambda: defaultdict(set))
    for sp in spaces:
        d = dict(sp); nf = len([k for k in range(1, V) if k not in d])
        for n in range(I+6, (big if nf <= 1 else 26 if nf == 2 else 18)+1):
            for y in points(sp, n):
                s = tuple(sorted(y[3:]))
                for b in bvals(n):
                    if lineok(n, b, y[1], y[2], s): got[n].add((b, y[1], y[2], s)); src[(0 in d, nf)][n].add((b, y[1], y[2], s))
    for k, v in sorted(src.items()): print("  lines from spaces (N fixed %s, %d free):" % k, {n: len(z) for n, z in sorted(v.items())})
    base = src[(False, 0)]; iso = defaultdict(set)
    for k, v in src.items():
        if k != (False, 0):
            for n, z in v.items(): iso[n] |= z-base[n]
    print("  lines NOT on a one-parameter (N only) formula, by b:", {n-I-4: sorted(z) for n, z in sorted(iso.items()) if z})
    # formulas: B side, coefficients
    fam = defaultdict(set)
    for sp in spaces:
        d = dict(sp)
        if 0 in d or any(k not in d for k in range(1, V)): continue
        for n in range(I+6, 121):
            for y in points(sp, n):
                s = tuple(sorted(y[3:]))
                for b in bvals(n):
                    if lineok(n, b, y[1], y[2], s): fam[("N-%d" % (n-b) if b > n/2 else str(b),)+tuple("%sN%+g" % (-d[k][0], -float(d[k][V])) for k in range(1, V))].add(n-I-4)
    for k, v in sorted(fam.items(), key=lambda z: (-len(z[1]), z[0])):
        v = sorted(v); 
        if len(v) > 1: st = {q-p for p, q in zip(v, v[1:])}; print("   B=%-4s A=%-9s x=%-9s spares %-22s b = %s.. step %s (to b=%d)" % (k[0], k[1], k[2], " ".join(k[3:]), v[:3], sorted(st), v[-1]))
        else: print("   single:", k, v)
    # brute force from the definition
    tot = diff = 0; cnt = []
    for n in range(I+6, NMAX+1):
        S = set()
        for A_ in range(1, n):
            for x_ in range(1, n):
                if x_ == A_: continue
                for s_ in itertools.combinations([t for t in range(1, n) if t not in (A_, x_)], I):
                    pre = [n, A_, abs(x_-A_)]+[n-t for t in s_]
                    if len(set(pre)) < len(pre): continue
                    for b in range(1, n):          # all slots for B, not only near an end
                        if b not in (A_, x_, *s_) and lineok(n, b, A_, x_, s_): S.add((b, A_, x_, s_))
        tot += len(S); diff += len(S ^ got[n]); cnt.append(len(S))
        for b, A_, x_, s_ in S: assert min(b, n-b) <= I+3
    print("  brute force b=2..%d: %d lines %s, differences from the list: %d" % (NMAX-I-4, tot, cnt, diff))
