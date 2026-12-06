# fast exchange search: template(x) + E extra removed template pairs (types D,M,P), exact linear algebra over Q.
# Unknowns: positions a_0..a_{E-1}, x. Parameter m. Each solution: unknowns affine in m and at most one free unknown.
import itertools, sys
from fractions import Fraction as Fr
from ex1 import data, tmpl
from collections import Counter
E = int(sys.argv[1]); MS = [int(v) for v in sys.argv[2].split(',')]
NU = E + 1                     # unknown indices 0..E-1 positions, E = x ; then index NU = m, NU+1 = const
W = NU + 2
def vec(**kw):
    v = [Fr(0)] * W
    for key, c in kw.items():
        if key == 'm': v[NU] += c
        elif key == 'c': v[NU+1] += c
        elif key == 'x': v[E] += c
        else: v[int(key[1:])] += c
    return v
def add(u, v): return [p + q for p, q in zip(u, v)]
def sub(u, v): return [p - q for p, q in zip(u, v)]
TY = {'D': -1, 'M': -2, 'P': 2}
def solve(eqs):
    """rows: sum coef*unknown + coef_m*m + c = 0. returns dict pivot->expr (vector over free unknowns, m, c) or None."""
    rows = [r[:] for r in eqs]; piv = {}
    r0 = 0; prow = []
    for col in range(NU):
        p = next((r for r in range(r0, len(rows)) if rows[r][col] != 0), None)
        if p is None: continue
        rows[r0], rows[p] = rows[p], rows[r0]
        f = rows[r0][col]; rows[r0] = [q / f for q in rows[r0]]
        for r in range(len(rows)):
            if r != r0 and rows[r][col] != 0:
                g = rows[r][col]; rows[r] = [a - g * b for a, b in zip(rows[r], rows[r0])]
        prow.append((col, r0)); r0 += 1
    for r in range(r0, len(rows)):
        if any(q != 0 for q in rows[r]): return None    # inconsistent for generic m (we want identities in m)
    free = [c for c in range(NU) if c not in [p for p, _ in prow]]
    sol = {}
    for col, r in prow:
        sol[col] = [-q for q in rows[r]]; sol[col][col] = Fr(0)
    return sol, free
def full(k, xx, rem, new):
    I, need, J, S = data(k)
    cnt = Counter(need)
    for i in rem: cnt[i] -= 1
    if any(v < 0 for v in cnt.values()): return False
    P = [(i, i + tmpl(k, xx, i)) for i in I for _ in range(cnt[i])] + new
    if Counter(i for i, j in P) != Counter(need): return False
    if sorted(j for i, j in P) != sorted(J): return False
    if sorted(i+j for i, j in P) != sorted(S): return False
    return True
def typ(k, xx, i):
    if i < 1 or i > k or i == k//2 + 2 or i == k-1: return None
    return {-1: 'D', -2: 'M', 2: 'P'}[tmpl(k, xx, i)]
def ev(v, vals, mm):
    t = v[NU] * mm + v[NU+1]
    for c in range(NU): t += v[c] * vals.get(c, 0)
    return t
def fmt(v):
    names = ['a%d' % e for e in range(E)] + ['x', 'm', '']
    s = ' + '.join('%s%s' % (c, ('*' + names[i]) if names[i] else '') for i, c in enumerate(v) if c != 0)
    return s or '0'
seen = set()
for types in itertools.combinations_with_replacement('DMP', E):
    H = [vec(c=2), vec(m=2)] + [vec(**{'a%d' % e: 1}) for e in range(E)]
    L = [vec(m=1, x=2), vec(m=1, x=2, c=2)] + [vec(**{'a%d' % e: 1, 'c': TY[t]}) for e, t in enumerate(types)]
    S = [vec(m=2, c=2), vec(m=2, x=4, c=2)] + [vec(**{'a%d' % e: 2, 'c': TY[t]}) for e, t in enumerate(types)]
    n = len(H)
    for pi in itertools.permutations(range(n)):
        if any(pi[r] == r and r >= 2 for r in range(n)): continue     # an extra hub keeping its own leaf is no change
        sums = [add(H[r], L[pi[r]]) for r in range(n)]
        for rho in itertools.permutations(range(n)):
            r = solve([sub(sums[q], S[rho[q]]) for q in range(n)])
            if r is None: continue
            sol, free = r
            if len(free) > 1: continue
            ok_all = True
            for mm in MS:
                k = 2*mm; ok = False
                for fv in (range(1, 2*mm+1) if free else [None]):
                    vals = {}
                    if free: vals[free[0]] = Fr(fv)
                    for c in range(NU):
                        if c not in vals: vals[c] = ev(sol[c], vals, mm)
                    if any(v.denominator != 1 for v in vals.values()): continue
                    vals = {c: int(v) for c, v in vals.items()}
                    xx = vals[E]
                    if xx < 1 or m if False else xx < 1: continue
                    ps = [vals[e] for e in range(E)]
                    if len(set(ps)) < E: continue
                    if any(typ(k, xx, p) != t for p, t in zip(ps, types)): continue
                    Hn = [2, 2*mm] + ps
                    Ln = [mm+2*xx, mm+2*xx+2] + [p + TY[t] for p, t in zip(ps, types)]
                    new = [(Hn[q], Ln[pi[q]]) for q in range(n)]
                    if full(k, xx, [2, 2*mm] + ps, new): ok = True; break
                if not ok: ok_all = False; break
            if ok_all:
                desc = (types, pi, tuple(fmt(sol[c]) if c in sol else 'free' for c in range(NU)))
                if desc not in seen:
                    seen.add(desc); print(desc, flush=True)
