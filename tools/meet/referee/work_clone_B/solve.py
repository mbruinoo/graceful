"""Referee clone_B, section 4: turn the output of bal.cpp into the complete list of core lines for EVERY N. usage: solve.py I balI.txt famB BMAX
Each solution is an affine space in (N, A, x, spares). Its valid points are cut out by strict linear inequalities (who is left of B, sign of x - A, order of spares, range)
and by 'different slots'. One free unknown: solved exactly for all N. Two or more: shown empty by Fourier-Motzkin, else reported."""
import sys, re, subprocess
from fractions import Fraction as Q
from math import lcm, floor, ceil
from concurrent.futures import ThreadPoolExecutor
I = int(sys.argv[1]); V = 3+I; nm = ["N", "A", "x", "s1", "s2", "s3"][:V]; NMIN = I+6   # b >= 2
def fm_empty(ineq, k):   # ineq: rows c with c.(free,1) >= 0 ; k free unknowns
    for p in range(k):
        P = [r for r in ineq if r[p] > 0]; M = [r for r in ineq if r[p] < 0]; ineq = [r for r in ineq if r[p] == 0]
        ineq = list({tuple(v/max(map(abs, t)) for v in t) if any(t) else tuple(t) for t in ([a*(-m[p])+b*q[p] for a, b in zip(q, m)] for q in P for m in M)} | set(map(tuple, ineq)))
    return any(r[-1] < 0 for r in ineq)
fam = {}; iso = set(); two = []; ncase = 0
for l in open(sys.argv[2]):
    ncase += 1; h, as_, rows = l.split("|"); side, be, sg = map(int, h.split()); as_ = list(map(int, as_.split())); rows = [list(map(int, r.split())) for r in rows.split(";") if r.strip()]
    pv = {max(p for p in range(V) if r[p]): r for r in rows}; fr = [p for p in range(V) if p not in pv]
    E = []   # each unknown as a form in the free ones
    for p in range(V):
        if p in pv: r = pv[p]; E.append([Q(-r[f], r[p]) for f in fr]+[Q(-r[V], r[p])])
        else: E.append([Q(int(f == p)) for f in fr]+[Q(0)])
    d = lambda a, b, c=0: [x-y for x, y in zip(a[:-1], b[:-1])]+[a[-1]-b[-1]+c]
    con = lambda z: [Q(0)]*len(fr)+[Q(z)]
    N = E[0]; B = con(be) if side else d(N, con(be)); ge = [d(N, con(NMIN))]
    for w in range(1, V):
        if w in as_: continue
        ge += [d(E[w], B, -1), d(N, E[w], -1)] if side else [d(B, E[w], -1), d(E[w], con(1))]
    t = d(E[2], E[1]); ge.append(d(t if sg > 0 else [-z for z in t], con(1)))
    for a in range(3, V-1): ge.append(d(E[a+1], E[a], -1))
    ge.append(d(B, con(1))); ne = [d(E[a], E[b]) for a in range(1, V) for b in range(a)]+[d(B, E[a]) for a in range(1, V)]
    if any(not any(r) for r in ne): continue
    if any(not any(r[:-1]) and r[-1] < 0 for r in ge): continue
    def point(vals):
        y = [sum(c*v for c, v in zip(r, vals))+r[-1] for r in E]
        if any(z.denominator > 1 for z in y): return None
        ev = lambda r: sum(c*v for c, v in zip(r, vals))+r[-1]
        return tuple(int(z) for z in y)+(int(ev(B)),) if all(ev(r) >= 0 for r in ge) and all(ev(r) != 0 for r in ne) else None
    if not fr: p = point([]); iso |= {p} if p else set(); continue
    if len(fr) == 1:
        lo, hi = Q(-10**9), Q(10**9)
        for r in ge:
            if r[0] > 0: lo = max(lo, -r[1]/r[0])
            elif r[0] < 0: hi = min(hi, -r[1]/r[0])
        if lo > hi: continue
        if fr == [0] and hi == 10**9:   # infinite family
            per = lcm(*[c.denominator for r in E for c in r]); ex = {-r[1]/r[0] for r in ne if r[0]}; top = max([lo]+[e for e in ex])
            good = [n for n in range(ceil(lo), floor(top)+per+1) if point([n])]; tail = [n for n in range(floor(top)+1, floor(top)+per+1) if point([n])]
            if tail: fam[tuple(map(tuple, E))+(tuple(B),)] = (per, sorted({n % per for n in tail}), good[0])
            else: iso |= {point([n]) for n in good}
        else:
            assert lo > -10**9 and hi < 10**9; iso |= {point([n]) for n in range(ceil(lo), floor(hi)+1)}-{None}
    else:
        if not fm_empty([r[:] for r in ge], len(fr)): two.append((l.strip()))
def real(p):  # bare definition: is it a graceful line of the core?
    N, A, x, *s, B = p; ln = [N, A, B, abs(x-A)]+[N-t for t in s]+[abs(B-t) for t in range(1, N) if t not in (A, x, B, *s)]
    return sorted(ln) == list(range(1, N+1)) and len({A, x, B, *s}) == 3+I
def at(N): return {tuple(int(c[0]*N+c[1]) for c in k) for k, (per, res, st) in fam.items() if N % per in res and N >= st}
def ff(c):
    q = lcm(c[0].denominator, c[1].denominator); u, w = int(c[0]*q), int(c[1]*q)
    t = "%d" % w if not u else ("" if u == 1 else str(u))+"N"+("%+d" % w if w else "")
    return t if q == 1 else "(%s)/%d" % (t, q)
print("I=%d: %d solution spaces, %d with >= 2 free unknowns not shown empty, %d infinite families, %d isolated lines" % (I, ncase, len(two), len(fam), len(iso)))
inf = lambda N: at(N); iso = {p for p in iso if p and p not in at(p[0])}
for k, (per, res, st) in sorted(fam.items(), key=lambda z: str(z)): print("   B=%-6s A=%-12s x=%-14s %s  b = %s mod %d, first b %d" % (ff(k[-1]), ff(k[1]), ff(k[2]), " ".join(ff(z) for z in k[3:-1]), [(n-I-4) % per for n in res], per, st-I-4))
print("   isolated (N,A,x,s..,B) by b:", {b: sorted(p for p in iso if p[0]-I-4 == b) for b in sorted({p[0]-I-4 for p in iso})})
for t in two[:20]: print("   2-dim:", t)
assert all(real(p) for p in iso) and all(real(p) for N in range(NMIN, 400) for p in at(N)); print("   every listed line re-checked from the definition to N = 399")
def brute(b):
    o = subprocess.run([sys.argv[3], "enum", "star", str(I), "1", "1", str(b)], capture_output=True, text=True, env={"SHOW": "1"}).stdout; S = set(); N = I+4+b
    for l in o.splitlines():
        w = l.split(); e = [tuple(map(int, z.split("-"))) for z in w[2:] if re.fullmatch(r"\d+-\d+", z)]
        if len(e) != N: continue
        a = {}
        for p, q in e: a.setdefault(p, []).append(q); a.setdefault(q, []).append(p)
        if len(a[N]) == 1: continue
        A, B = sorted((z for z in a[N] if z), key=lambda z: len(a[z])); x = [z for z in a[A] if z != N][0]
        S.add((N, N-A, N-x, *sorted(N-z for z in a[0] if z != N), N-B))
    return b, S
tot = bad = 0
with ThreadPoolExecutor(4) as P:
    for b, S in P.map(brute, range(2, int(sys.argv[4])+1)):
        L = at(I+4+b) | {p for p in iso if p[0] == I+4+b}; bad += len(L ^ S)
        if b <= 18: tot += len(S)
print("   brute force b = 2..%s: %d lines for b <= 18, %d differences" % (sys.argv[4], tot, bad))
