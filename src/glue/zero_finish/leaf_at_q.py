#!/usr/bin/env python3
"""The small leaf s hangs at q_{L-1}, the neighbour of v on the path to p.  m leaves at v, V = other branches at v, P = branch at p.
  python3 leaf_at_q.py EXE OUT L [tmax] [P | G]   (G: V is a group or a head that carries only a unit)"""
from settle import *
def kernelq(path, X, V=(), m=0, P=()):
    sh = SHAPE; t = T(['']*(len(path)+1), [])
    def add(p, c):
        i = len(t.par); t.par.append(p); t.kids.append([]); t.kids[p].append(i)
        for y in c: add(i, y)
        return i
    for i, x in enumerate(path):
        for c in sh[x]: add(t.qs[i+1], c)
    t.c = t.qs[-2]; t.s = add(t.c, ())
    for y in sh[X]: add(t.c, y)
    for x in V: add(t.v, sh[x])
    for _ in range(m): add(t.v, ())
    for x in P: add(0, sh[x])
    t.n = len(t.par); t.nb = [t.kids[i]+([t.par[i]] if i else []) for i in range(t.n)]; nm = lambda x: x or '-'
    t.name = f"q: path {','.join(map(nm, path)) or '-'} X {nm(X)} V {'+'.join(V) or '-'} leaves {m} P {'+'.join(P) or '-'}"; return t
VQ = ['', '1', '11', '111', 'P', '1P', '11P', 'PP', '2', '12', '112']
if __name__ == '__main__':
    exe, out, L = sys.argv[1], sys.argv[2], int(sys.argv[3]); tmax = float(sys.argv[4]) if len(sys.argv) > 4 else 1.5; PP = ['1', 'P', '2', 'a', 'b', 'c', 'd', 'e'] if 'P' in sys.argv[5:] else ['']
    if 'G' in sys.argv[5:]: VQ = ['a', 'b', 'c', 'd', 'e', '1111', 'PPP', '22', '1PP', 'P2', '111P', '1112']
    Tb = Table(exe, 2500, L > 2); t0 = time.time(); o = open(out, 'w'); n = nr = nl = 0
    for Pb in PP:
     for V in (VQ if not Pb else ['']):
      for X in ['', '1', 'P', '2']:
        ok = None
        for m in (0, 1, 2, 3):                                   # a leaf at v moves N by one: rows for m serve m+1 at N+1
            t = kernelq(('',)*(L-2), X, list(V), m, (Pb,) if Pb else ())
            E = [f for q in ((1,) if L > 2 else (1, 2, 3)) for f in ends(t, q, 9, L > 2, top=6, hi=4) if nice(f, t)]
            if not E: continue
            rows, bad = Tb.cover(t, None, L > 2, E, tmax); n += 1; nr += len(rows)
            o.write(dump(t, 'V' if L > 2 else 'L2q', rows, bad, dict(m=m))+'\n'); o.flush()
            if not bad: ok = m; break
            print('  part', t.name, len(rows), bad, round(time.time()-t0), flush=True)
        if ok is None: nl += 1; print('LEFT', Pb, V, X, flush=True)
        elif ok: print('  from', ok, 'leaves at v on', flush=True)
    print('leaf at q, distance', L, n, 'kernels', nr, 'rows', nl, 'left', round(time.time()-t0), 's')
