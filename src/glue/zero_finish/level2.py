#!/usr/bin/env python3
"""Distance 2: the five kernels left by dist2.py with one unit a..e at each node other than p, v, s.   python3 level2.py EXE OUT [tmax]"""
from dist2 import *
from settle import LEFT2, plus, U
def names(t):
    r = {t.c: 'c', t.qs[1]: 'q1'}
    for u in range(1, t.n):
        if u not in r: r[u] = 'child of '+{0: 'p', t.v: 'v'}.get(t.par[u], r.get(t.par[u], '?'))
    return r
if __name__ == '__main__':
    exe, out = sys.argv[1:3]; tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 2
    Tb = Table(exe, 2500, False); t0 = time.time(); o = open(out, 'w'); n = nl = nr = 0
    for a in LEFT2:
        t = kernel(*a); nm = names(t)
        for u in range(1, t.n):
            if u in (t.v, t.s): continue
            for x in U:
                w = plus(t, u, x); rows, bad = go2(Tb, w, tmax); n += 1; nl += bool(bad); nr += len(rows)
                o.write(dump(w, 'L2+', rows, bad)+'\n'); o.flush()
                if bad: print('  LEFT', t.name, '+', x, 'at', nm[u], bad[:2], round(time.time()-t0), flush=True)
    print('level 2:', n, 'kernels', nr, 'rows', nl, 'left', round(time.time()-t0), 's')
