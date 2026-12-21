#!/usr/bin/env python3
"""classify.py I [BMAX]: ALL lines of the core C_I(1, b) = F(I; 1, b) with c on the far end, for ALL b at once.
Line turned round: c on 0, v on N, A, B, leaf x of A, spares s1 < .. < sI.  Balance equation (WRITEUP 2), one linear system per matching; N is an unknown.
Prints the solution families (affine in N, or isolated), then compares with brute force (out/fam SHOW) for b <= BMAX."""
import sys, itertools, subprocess, re
from fractions import Fraction as F
I = int(sys.argv[1]); BM = int(sys.argv[2]) if len(sys.argv) > 2 else 16
names = ["N", "A", "x"] + ["s%d" % k for k in range(1, I+1)]; NV = len(names)
def vec(**k):
    v = [F(0)]*(NV+1)
    for n, c in k.items(): v[NV if n == "one" else names.index(n)] = F(c)
    return v
sub = lambda a, b: [p-q for p, q in zip(a, b)]
add = lambda a, b: [p+q for p, q in zip(a, b)]
def reduce(rows, r):  # rows: list of (pivot, row) reduced; returns new rows or None if inconsistent
    r = r[:]
    for p, q in rows:
        if r[p]: f = r[p]; r = [a-f*b for a, b in zip(r, q)]
    # prefer eliminating s, x, A before N
    for p in range(NV-1, -1, -1):
        if r[p]:
            f = r[p]; r = [a/f for a in r]; out = []
            for p2, q in rows: out.append((p2, [a-q[p]*b for a, b in zip(q, r)] if q[p] else q))
            return out + [(p, r)]
    return None if r[NV] else rows
sols = {}
def match(rows, R, Lh, tag):
    if not R:
        key = tuple(sorted((p, tuple(q)) for p, q in rows)); sols.setdefault(key, set()).add(tag); return
    # most constrained RHS item first
    best = None
    for i, r in enumerate(R):
        opt = []; seen = set()
        for k, l in enumerate(Lh):
            t = tuple(l)
            if t in seen: continue
            seen.add(t); q = reduce(rows, sub(r, l))
            if q is not None: opt.append((k, q))
        if best is None or len(opt) < len(best[1]): best = (i, opt)
        if not opt: return
        if len(opt) == 1: break
    i, opt = best
    for k, q in opt: match(q, R[:i]+R[i+1:], Lh[:k]+Lh[k+1:], tag)
sp = ["x"] + names[3:]
def near(side, be):  # side 'v': B = N - be;  'c': B = be. The be-1 slots between B and that end are assigned.
    B = vec(N=1, one=-be) if side == "v" else vec(one=be)
    slots = [add(B, vec(one=k)) for k in range(1, be)] if side == "v" else [vec(one=k) for k in range(1, be)]
    who = ["B", "A", "x"] + names[3:]
    for asg in itertools.product(who, repeat=be-1):
        if any(asg.count(w) > 1 for w in who[1:]): continue
        ss = [int(w[1:]) for w in asg if w[0] == "s"]
        if ss != sorted(ss): continue
        rows = []; ok = True
        for w, t in zip(asg, slots):
            if w != "B": rows = reduce(rows, sub(vec(**{w: 1}), t))
        far = [w for w in ["A"]+sp if w not in asg]
        for sg in (1, -1):
            Lh = [[sg*q for q in sub(vec(x=1), vec(A=1))]] + [sub(vec(N=1), vec(**{s: 1})) for s in names[3:]]
            for w, t in zip(asg, slots):
                if w == "B": Lh.append(sub(t, B) if side == "v" else sub(B, t))
            R = []
            if side == "v":
                if "A" in far: Lh.append(vec(A=1)); R.append(sub(B, vec(A=1)))
                R += [sub(B, vec(**{w: 1})) for w in far if w != "A"] + [t for w, t in zip(asg, slots) if w != "A"]
            else:
                Lh += [vec(A=1), B]; R += [sub(vec(**{w: 1}), B) for w in far] + [vec(N=1, one=-k) for k in range(1, be+1)]
            assert len(R) == len(Lh); match(rows, R, Lh, (side, be))
for be in range(1, I+4): near("v", be); near("c", be)
# ---- concrete points and check
def points(key, N):
    piv = dict(key); free = [k for k in range(1, NV) if k not in piv]
    if 0 in piv and -piv[0][NV] != N: return
    for val in itertools.product(range(1, N), repeat=len(free)):
        y = [None]*NV; y[0] = F(N)
        for k, v in zip(free, val): y[k] = F(v)
        for p, q in piv.items():
            if p: y[p] = -(q[NV] + sum(q[k]*y[k] for k in range(NV) if k != p and k not in piv and q[k]) + (q[0]*N if 0 in piv and p != 0 else 0))
        if all(v.denominator == 1 and 0 < v < N for v in y[1:]): yield tuple(int(v) for v in y)
def valid(y, side, be):
    N, A, x, *s = y; B = N-be if side == "v" else be
    if not 0 < B < N or len({A, x, B, *s}) < 3+len(s) or s != sorted(s): return None
    ln = [abs(x-A), A, B, N] + [N-t for t in s]; lv = [t for t in range(1, N) if t not in (A, x, B, *s)]; ln += [abs(B-t) for t in lv]
    return (A, x, B, tuple(s)) if sorted(ln) == list(range(1, N+1)) else None
fams = []
def fmt(key):
    piv = dict(key); o = []
    if 0 in piv: o.append("N=%s" % -piv[0][NV])
    for p in range(1, NV):
        if p in piv: q = piv[p]; e = " ".join("%+g%s" % (-float(q[k]), "" if k == NV else names[k]) for k in [0]+list(range(1, NV))+[NV] if k != p and q[k]); o.append(names[p]+"="+(e or "0"))
        else: o.append(names[p]+" free")
    return ", ".join(o)
NMAX = 60; live = {}
for key, tags in sols.items():
    for t in tags:
        got = {}
        nf = len([k for k in range(1, NV) if k not in dict(key)])
        for N in range(I+5, (NMAX if nf < 2 else 26)):
            v = {valid(y, *t) for y in points(key, N)} - {None}
            if v: got[N] = v
        if got: live[(key, t)] = got
# drop solutions whose points are inside another one
order = sorted(live, key=lambda k: -sum(len(v) for v in live[k].values())); kept = []; cov = {}
for k in order:
    new = {N: v - cov.get(N, set()) for N, v in live[k].items()}
    if any(new.values()):
        kept.append(k)
        for N, v in live[k].items(): cov.setdefault(N, set()).update(v)
print("core I=%d: %d matchings solved, %d with lines, %d after removing repeats" % (I, len(sols), len(live), len(kept)))
for key, t in kept:
    g = live[(key, t)]; Ns = sorted(g); bs = [N-I-3-1 for N in Ns]
    iso = 0 in dict(key); print("  B=%s  %s   b = %s" % (("N-%d" % t[1]) if t[0] == "v" else t[1], fmt(key), bs if len(bs) < 6 else str(bs[:5])[:-1]+", ..] step %s" % sorted({b-a for a, b in zip(bs, bs[1:])})))
bad = 0; tot = 0
for b in range(2, BM+1):
    N = I+4+b; name = subprocess.run([sys.executable, "names.py", "star", str(I), "1", str(b), str(b)], capture_output=True, text=True).stdout
    out = subprocess.run(["out/fam"], input=name, env={"SHOW": "1"}, capture_output=True, text=True).stdout; S = set()
    for l in out.split("\n")[1:]:
        m = {int(p): [int(z) for z in q.split(",")] for p, q in re.findall(r"(\d+):\{([\d,]*)\}", l)}
        if not m or N not in m: continue   # far end a spare: not a core line
        c = N; ab = [d for d in m[c] if d]
        if 0 not in m[c]: continue
        A = [d for d in ab if len(m[d]) == 2]; Bq = [d for d in ab if len(m[d]) > 2]
        if len(A) != 1 or len(Bq) != 1: continue
        A = A[0]; x = [z for z in m[A] if z != c][0]; S.add((N-A, N-x, N-Bq[0], tuple(sorted(N-z for z in m[0] if z != c))))
    C = cov.get(N, set()); tot += len(S); bad += len(S ^ C)
print("  check against all lines, b = 2..%d: %d lines, %d differences" % (BM, tot, bad))
print("  lines for b = 2..: " + " ".join(str(len(cov.get(I+4+b, ()))) for b in range(2, 21 if I > 2 else NMAX-I-5)))
