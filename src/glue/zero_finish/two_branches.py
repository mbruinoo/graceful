#!/usr/bin/env python3
"""Distance L >= 3; v has a child c with a leaf child s, and there is a second branch that is not a leaf, at v or at p.
For every kernel: rows with q1 = A (A small, A = 0 mod 5040: then the branches of q1 are free), covering every remainder of N.
  python3 two_branches.py EXE OUT V|P [tmax]       (appends rows to OUT, one JSON object per kernel)"""
import json, sys
from table import *
SING = ['1', 'P', '2', 'a', 'b', 'c', 'd', 'e']
MULT = ['11', '111', '1P', '11P', 'PP', '12', '112', '1111', 'PPP', '22', '1PP', 'P2', '111P', '1112']
def dump(t, mode, rows, bad, extra={}):
    return json.dumps(dict(name=t.name, mode=mode, par=t.par, qs=t.qs, v=t.v, s=t.s, left=bad, **extra,
        rows=[dict(num=[[str(a) for a in c] for c in r[0]], share=[str(a) for a in r[1]], res={p: [m, sorted(a for a, _ in g)] for p, (m, g) in r[4].items()}) for r in rows]))
def go(Tb, t, A0, tmax):
    E = [f for f in ends(t, 1, 9, True, top=4, hi=2) if nice(f, t)]
    rows, bad = Tb.cover(t, None, A0, E, tmax)
    if bad: 
        E = [f for f in ends(t, 1, 10, True, top=7, hi=4) if nice(f, t)]; r2, bad = Tb.cover(t, None, A0, E, tmax*2); rows = r2
    return rows, bad
if __name__ == '__main__':
    exe, out, which = sys.argv[1:4]; tmax = float(sys.argv[4]) if len(sys.argv) > 4 else 3
    Tb = Table(exe); t0 = time.time(); done = set()
    try: done = {json.loads(l)['name'] for l in open(out)}
    except OSError: pass
    o = open(out, 'a'); n = nr = 0; left = []
    for V in SING + (MULT if which == 'V' else []):
        for H in ['', '1', 'P', '2']:
            for R in ['', '1', 'P', '2']:
                v = list(V)
                t = kernel(('',), H, v if which == 'V' else (), v if which == 'P' else (), R)
                if t.name in done: continue
                rows, bad = go(Tb, t, True, tmax); ext = {}
                if bad:
                    for C in ['', '1', 'P', '2']:
                        u = kernel((C,), H, v if which == 'V' else (), v if which == 'P' else (), R); rows2, b2 = go(Tb, u, False, tmax)
                        o.write(dump(u, which+'C', rows2, b2)+'\n'); nr += len(rows2)
                        if b2: left.append(u.name); print('  LEFT', u.name, b2, flush=True)
                else: o.write(dump(t, which, rows, None)+'\n'); nr += len(rows)
                n += 1; o.flush()
                if bad: print(t.name, 'expanded by the branches of q1', round(time.time()-t0), flush=True)
    print(which, n, 'kernels', nr, 'rows', len(left), 'left', round(time.time()-t0), 's', flush=True)
