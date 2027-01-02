#!/usr/bin/env python3
"""The kernels for which large numbers alone do not do: some leaves Z of the kernel get numbers near the ends.
Such a row serves the trees in which the nodes of Z really are leaves.  If a node of Z carries something, it carries a unit (a..e):
then kernel + unit is a kernel of its own, and is settled in the same way.
  python3 settle.py EXE OUT [tmax] [maxdepth]"""
from two_branches import *
import copy
U = ['a', 'b', 'c', 'd', 'e']
def plus(t, u, x):
    w = copy.copy(t); w.par = t.par[:]; w.kids = [k[:] for k in t.kids]; w.qs = t.qs[:]
    def add(p, c):
        i = len(w.par); w.par.append(p); w.kids.append([]); w.kids[p].append(i)
        for y in c: add(i, y)
    for c in SHAPE[x]: add(u, c)
    w.n = len(w.par); w.nb = [w.kids[i]+([w.par[i]] if i else []) for i in range(w.n)]; w.name = t.name+f" +{x}@{u}"; return w
def endsZ(t, strong, Z, pool): return [f for f in pool if all(e or u in Z or u in (0, t.v, t.s) for u, (e, _) in f.items())]
def settle(Tb, t, o, tmax, depth, st):
    mf = 9 if t.n > 14 else 10
    strong = len(t.qs) > 3
    leaves = [u for u in range(1, t.n) if not t.kids[u] and u not in (t.s, t.v)]
    pool = [f for q in (1, 2, 3) for f in ends(t, q, mf, strong, top=7, hi=4) if all(e or u in leaves or u in (0, t.v, t.s) for u, (e, _) in f.items())]
    Zs = [()]+[z for k in (1, 2, 3) for z in itertools.combinations(leaves, k)]; best = None; seen = set()
    for Z in Zs:
        E = endsZ(t, strong, Z, pool); key = len(E)
        if not E or any(set(Y) <= set(Z) and len(endsZ(t, strong, Y, pool)) == len(E) for Y in seen): continue
        seen.add(Z); rows, bad = Tb.cover(t, None, False, E, tmax)
        if best is None or (bad and bad[1]/bad[0] < best[0]): best = (bad[1]/bad[0] if bad else 0, Z, bad)
        if bad: continue
        o.write(dump(t, 'Z', rows, None, dict(Z=list(Z)))+'\n'); o.flush(); st[0] += 1; st[1] += len(rows)
        print('  '*depth+t.name, 'Z', Z, len(rows), 'rows', round(time.time()-st[3]), flush=True)
        if Z and depth >= st[4]: print('  '*depth+'  DEPTH', t.name); st[2].append((t.name, 'depth')); return
        for z in Z:
            for x in U: settle(Tb, plus(t, z, x), o, tmax, depth+1, st)
        return
    st[2].append((t.name, best)); print('  '*depth+'LEFT', t.name, 'best', best, round(time.time()-st[3]), flush=True)
LEFT3 = [(('1',), '', ('a',), (), ''), (('',), '1', ('a',), (), ''), (('1',), '1', ('a',), (), '1'), (('',), '1', (), ('1',), ''),
         (('1',), '', (), ('a',), ''), (('1',), '1', (), ('a',), ''), (('1',), '1', (), ('a',), '1')]
LEFT2 = [((), '1', (), (), ''), ((), '1', (), (), '1'), ((), 'P', (), (), ''), ((), 'P', (), (), '1'), ((), '', ('1',), (), '')]
if __name__ == '__main__':
    exe, out = sys.argv[1:3]; tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 2; md = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    which = sys.argv[5] if len(sys.argv) > 5 else '32'
    o = open(out, 'w'); st = [0, 0, [], time.time(), md]
    for strong, L in ((True, LEFT3 if '3' in which else []), (False, LEFT2 if '2' in which else [])):
        Tb = Table(exe, 2500, strong)
        for a in L: settle(Tb, kernel(*a), o, tmax, 0, st)
    print('settled', st[0], 'kernels', st[1], 'rows; left', len(st[2]), st[2], round(time.time()-st[3]), 's')
