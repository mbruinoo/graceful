#!/usr/bin/env python3
"""Distance 2, v has a child c with a leaf child s.  Nodes other than p, v, s get large numbers.
  python3 dist2.py EXE OUT [tmax]"""
from two_branches import *
VL = ['', '1', '11', '111', 'P', '1P', '11P', 'PP', '2', '12', '112']
def go2(Tb, t, tmax):
    bad = None
    for o, mf, top, hi in ((1, 9, 4, 2), (1, 10, 7, 4), (2, 9, 7, 4), (3, 10, 7, 4)):
        E = [f for oo in range(1, o+1) for f in ends(t, oo, mf, False, top=top, hi=hi) if nice(f, t)]
        rows, bad = Tb.cover(t, None, True, E, tmax) if E else ([], 'no ends')
        if not bad: break
    return rows, bad
if __name__ == '__main__':
    exe, out = sys.argv[1:3]; tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 2
    Tb = Table(exe, 2500, False); t0 = time.time(); o = open(out, 'w'); n = nr = nl = 0
    for V in VL:
        for X in ['', '1', 'P', '2']:
            for R in ['', '1', 'P', '2']:
                t = kernel((), X, list(V), (), R); rows, bad = go2(Tb, t, tmax); n += 1; nr += len(rows); nl += bool(bad)
                o.write(dump(t, 'L2', rows, bad)+'\n'); o.flush()
                if bad: print('  LEFT', t.name, len(rows), bad, round(time.time()-t0), flush=True)
    print('distance 2:', n, 'kernels', nr, 'rows', nl, 'left', round(time.time()-t0), 's', flush=True)
