#!/usr/bin/env python3
"""One pile at p (number 0, before shifting), v at distance L >= 2 with the lowest number -o.  Small trees ("kernels"):
q1..q_{L-1} and the children of v carry one of the contents '' (nothing), '1' (a leaf), 'P' (a leg), '2' (two legs), or a unit.
Every node gets a fixed number (near 0 or near N) or stays in the middle; the middle is closed up by closeup.cpp."""
import sys, os, random, itertools, subprocess
rnd = random.Random(3)
SHAPE = {'': (), '1': ((),), 'P': (((),),), '2': (((),), ((),)),
         'a': ((), ()), 'b': ((), ((),)), 'c': (((),), ((),), ((),)), 'd': ((((),),),), 'e': ((((),), ((),)),)}    # a..e: the five units
class T:
    """nodes 0..n-1, 0 = p, par[]; qs = path p..v"""
    def __init__(s, q, vs):
        s.par = [None]; s.qs = [0]; s.kids = [[]]; s.name = ('q:'+','.join(x or '-' for x in q)+' v:'+','.join(x or '-' for x in vs))
        def add(p, sh):
            i = len(s.par); s.par.append(p); s.kids.append([]); s.kids[p].append(i)
            for c in sh: add(i, c)
            return i
        for x in q: s.qs.append(add(s.qs[-1], SHAPE[x]))
        s.qs.append(add(s.qs[-1], ())); s.v = s.qs[-1]
        for x in vs: add(s.v, SHAPE[x])
        s.n = len(s.par); s.nb = [s.kids[i]+([s.par[i]] if i else []) for i in range(s.n)]
def ends(t, o, maxfix, strong, top=7, hi=4):
    """all ways to fix nodes near the ends: numbers are (0, a) for a small, (1, -a) for N-a.  Yields dict node -> (e, a)"""
    def val(x, y):                                                            # length, as (e, a)
        return (1, x[1]-y[1]) if x[0] > y[0] else (1, y[1]-x[1]) if y[0] > x[0] else (0, abs(x[1]-y[1]))
    out = []; seen = set()
    def rec(f):
        k = frozenset(f.items())
        if k in seen: return
        seen.add(k)
        pays = [(1, 1+a) if e == 0 and a < 0 else (e, a) for u, (e, a) in f.items() if u]; 
        pays = [(1, 1-abs(a)) if (e, a) == (0, a) and a < 0 else (e, a) for (e, a) in [(f[u][0], f[u][1]) for u in f if u]]
        pays += [(1, 1-i) for i in range(1, o+1) if (0, -i) not in f.values()]
        lens = [val(f[u], f[t.par[u]]) for u in f if u and t.par[u] in f]
        if len(set(lens)) < len(lens): return
        rest = [x for x in pays if x not in lens]
        if any(x not in pays and x[0] == 0 for x in lens): return                  # a small length needs a small number
        bigl = [x for x in lens if x[0] and x not in pays]
        want = [x for x in rest if x[0]]
        if bigl:                                                                    # a long length whose number is not used: someone must be there
            w = max(bigl); place = [(w, None)]
        elif want: place = [(None, max(want))]
        else:
            if all((0, -i) in f.values() for i in range(1, o+1)): out.append(dict(f))
            return
        if len(f) >= maxfix: return
        used = set(f.values())
        for num, ln in place:
            for y in f:
                if y == 0 and ln: continue
                for z in t.nb[y]:
                    if z in f or (strong and z == t.qs[1]): continue
                    if num: c = [num]
                    else: c = [(0, f[y][1]-ln[1])] if f[y][0] else [(1, ln[1]+f[y][1])]
                    for x in c:
                        if x in used: continue
                        if x[0] == 0 and not -o <= x[1] <= hi: continue
                        if x[0] == 1 and not -o-top <= x[1] <= -o: continue
                        f[z] = x; rec(f); del f[z]
    base = {0: (0, 0), t.v: (0, -o)}; rec(dict(base))
    if not strong:
        for a in range(0, top): b = dict(base); b[t.qs[1]] = (1, -o-a); rec(b)
    return out
def line(t, f, N, A=None):
    """A: give q1 the number A (small share of N); its own length pays for it"""
    fx = {u: a+(N if e else 0) for u, (e, a) in f.items()}
    if A: fx[t.qs[1]] = A
    F = list(fx); ix = {u: -i-1 for i, u in enumerate(F)}
    un = [u for u in range(t.n) if u not in fx]; ix.update({u: i for i, u in enumerate(un)})
    nums = [fx[u] for u in fx if u]; pay = [x if x > 0 else N+1+x for x in nums]
    le = [abs(fx[u]-fx[t.par[u]]) for u in fx if u and t.par[u] in fx]; debt = [x for x in pay if x not in le]
    ex = [u for u in fx if u and (t.par[u] not in fx or abs(fx[u]-fx[t.par[u]]) not in pay)]; assert len(ex) == len(debt), (f, ex, debt)
    s = f"{N} {len(F)} {' '.join(str(fx[u]) for u in F)} {len(un)} {' '.join(str(ix[t.par[u]]) for u in un)} {len(ex)} "
    return s+' '.join(f"{ix[t.par[u]]} {ix[u]} {d}" for u, d in zip(ex, debt)), un
class Solver:
    def __init__(s, exe, mind=0, bud=20000, low=80): s.p = subprocess.Popen([exe, str(mind), str(bud), str(low)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    def ask(s, l): s.p.stdin.write(l+'\n'); s.p.stdin.flush(); return s.p.stdout.readline().strip()
def verify(t, x, N, o):
    """from scratch: x = numbers of all nodes, p = 0; range -o..N-o"""
    assert x[0] == 0 and x[t.v] == -o and len(set(x)) == t.n and min(x) >= -o and max(x) <= N-o
    L = {abs(x[u]-x[t.par[u]]) for u in range(1, t.n)}; assert len(L) == t.n-1
    S = set(x); assert all(-i in S for i in range(1, o+1))
    assert L == ({a for a in S if a > 0} | set(range(N-o+1, N+1)))
def solve(t, N, S, strong=False, os_=(1, 2, 3), maxfix=8, cache={}, cap=14, A=None):
    for o in os_:
        k = (t.name, o, strong, maxfix)
        if k not in cache: cache[k] = sorted(ends(t, o, maxfix, strong), key=len)
        E = cache[k][:]; rnd.shuffle(E)
        for f in E:
            l, un = line(t, f, N, A)
            if len(un) > cap: continue
            r = S.ask(l)
            if r[0] == '1':
                x = [None]*t.n
                for u, (e, a) in f.items(): x[u] = a+(N if e else 0)
                if A: x[t.qs[1]] = A
                for u, a in zip(un, r.split(';')[1].split()): x[u] = int(a)
                verify(t, x, N, o); return o, f, r, x
    return None
