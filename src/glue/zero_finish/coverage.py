#!/usr/bin/env python3
"""Is every kernel that the statement needs in the files of rows, with all remainders of N?   python3 coverage.py FILE...
ok(t): a complete entry for t (or for t with fewer leaves at v: a leaf at v moves N by one); if the entry makes leaves Z small,
then also ok(t + unit at z) for every z in Z and every unit."""
import sys, json
from settle import kernel, plus, U
from two_branches import SING, MULT
from leaf_at_q import kernelq
VL = ['', '1', '11', '111', 'P', '1P', '11P', 'PP', '2', '12', '112']; X4 = ['', '1', 'P', '2']
def canon(par, v, s, qs, drop=()):
    n = len(par); kids = [[] for _ in range(n)]; on = set(qs)
    for i in range(1, n):
        if i not in drop: kids[par[i]].append(i)
    def f(u): return '('+''.join(sorted(f(w) for w in kids[u]))+('v' if u == v else 's' if u == s else 'q' if u in on else '')+')'
    return f(0)
DB = {}
def load(files):
    for fn in files:
        for l in open(fn):
            d = json.loads(l)
            if d['left']: continue
            DB.setdefault(canon(d['par'], d['v'], d['s'], d['qs']), []).append((d.get('Z') or [], d['mode'] in ('V', 'P') and len(d['qs']) > 3, d['par'], d['v'], d['s'], d['qs']))
class K:
    def __init__(s, par, v, s_, qs): s.par = par; s.v = v; s.s = s_; s.qs = qs; s.n = len(par); s.kids = [[w for w in range(1, s.n) if par[w] == u] for u in range(s.n)]; s.name = ''; s.nb = None
memo = {}
def ok(t, depth=0, allC=False):
    lv = [u for u in range(1, t.n) if t.par[u] == t.v and not t.kids[u] and u not in t.qs]
    for k in range(len(lv)+1):
        c = canon(t.par, t.v, t.s, t.qs, lv[:k])
        if (c, allC) in memo and memo[c, allC]: return True
        for Z, A0, par, v, s, qs in DB.get(c, []):
            if allC and not A0: continue
            if not Z: memo[c, allC] = True; return True
            if depth > 4: continue
            b = K(par+[v]*k, v, s, qs)
            # leaves at v that are small must be true leaves: with one of them loaded there is one leaf fewer, which ok() sees by itself
            if all(ok(plus(b, z, x), depth+1) for z in Z for x in U): memo[c, allC] = True; return True
    return False
def need3(mk):
    """distance 3 and more: all contents C of q1"""
    if ok(mk(('',)), allC=True): return []
    return [C for C in X4 if not ok(mk((C,)))]
def all3(m):
    """(text, kernel) not complete at distance 3 with m leaves at v: two branches / no second branch"""
    A = []; B = []
    for V in SING+MULT:
        for H in X4:
            for R in X4: f = lambda p, H=H, R=R, V=V: kernel(p, H, tuple(V)+('',)*m, (), R); A += [(f'c: C{C or "-"} H{H or "-"} R{R or "-"} V{V}', f((C,))) for C in need3(f)]
            f = lambda p, H=H, V=V: kernelq(p, H, list(V), m); A += [(f'q: C{C or "-"} X{H or "-"} V{V}', f((C,))) for C in need3(f)]
    for P in SING:
        for H in X4:
            for R in X4: f = lambda p, H=H, R=R, P=P: kernel(p, H, ('',)*m, (P,), R); A += [(f'c: C{C or "-"} H{H or "-"} R{R or "-"} P{P}', f((C,))) for C in need3(f)]
            if m: f = lambda p, H=H, P=P: kernelq(p, H, [], m, (P,)); A += [(f'q: C{C or "-"} X{H or "-"} P{P}', f((C,))) for C in need3(f)]
    if m:
        for H in X4:
            for R in X4: f = lambda p, H=H, R=R: kernel(p, H, ('',)*m, (), R); B += [(f'c: C{C or "-"} H{H or "-"} R{R or "-"}', f((C,))) for C in need3(f)]
            f = lambda p, H=H: kernelq(p, H, [], m); B += [(f'q: C{C or "-"} X{H or "-"}', f((C,))) for C in need3(f)]
    return A, B
if __name__ == '__main__':
    load(sys.argv[1:])
    for m in (0, 1, 3):
        b = [f'c: H{H or "-"} R{R or "-"} V{V or "-"}' for V in VL for H in X4 for R in X4 if not ok(kernel((), H, tuple(V)+('',)*m, (), R))]
        b += [f'q: X{X or "-"} V{V or "-"}' for V in VL for X in X4 if (V or m) and not ok(kernelq((), X, list(V), m))]
        print('distance 2,', m, 'leaves at v: not complete', b)
    for m in (0, 1, 2, 3):
        A, B = all3(m); print('distance 3,', m, 'leaves at v, two branches: not complete', len(A), [x for x, _ in A])
        if m: print('distance 3,', m, 'leaves at v, no second branch: not complete', len(B), [x for x, _ in B])
