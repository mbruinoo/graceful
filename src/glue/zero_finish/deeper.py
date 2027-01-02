#!/usr/bin/env python3
"""The four families left, with two more leaves at a node x and a unit b..e on one of those two leaves.   python3 deeper.py EXE OUT [tmax]"""
import sys; sys.argv = sys.argv[:4]
from odd_node import *
F = {'C': lambda: kernel(('1',), '1', ('',), ('a',), '1'), 'D': lambda: kernel(('1',), '1', ('a', ''), (), '1'), 'Q': lambda: kernelq(('1',), '', [], 1, ('a',)), 'W': lambda: kernelq(('1',), '', ['a'], 1, ())}
if __name__ == '__main__':
    exe, out = sys.argv[1:3]; tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5; o = open(out, 'w'); t0 = time.time(); Tb = Table(exe, 2500, True); n = nr = nl = 0
    for f in F:
        t = F[f]()
        for u in range(1, t.n):
            if u in (t.v, t.s): continue
            w = plus(t, u, 'a')
            for x in 'bcde':
                y = plus(w, w.n-1, x); E = [e for e in ends(y, 1, 9, True, top=6, hi=4) if nice(e, y)]; rows, bad = Tb.cover(y, None, False, E, tmax); n += 1; nr += len(rows); nl += bool(bad)
                o.write(dump(y, 'deep', rows, bad, dict(Z=[], fam=f))+'\n'); o.flush()
                if bad: print('LEFT', f, y.name, bad[:2], flush=True)
    print('one level deeper:', n, 'kernels', nr, 'rows', nl, 'left', round(time.time()-t0), 's')
