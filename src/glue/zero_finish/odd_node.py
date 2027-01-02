#!/usr/bin/env python3
"""The families left (every node but p and v has an even number of children), at least one leaf at v, with one node of odd degree downwards put in:
a unit b..e at any node, or one more path node that is not of content 1.   python3 odd_node.py EXE OUT [tmax]"""
from leaves_small import *
from leaf_at_q import kernelq
FAM = sys.argv[4] if len(sys.argv) > 4 else 'CDQWE'
def odd_kernels():
    """(name, kernel): families C, D, E (s at a child of v; a head with two leaves at p, at v, none) and Q, S (s at the neighbour of v on the path;
a head with two leaves at p, none) and W (the same with a head with two leaves at v)"""
    def base(f, path, m):
        V, P = {'C': ((), ('a',)), 'Q': ((), ('a',)), 'D': (('a',), ()), 'E': ((), ()), 'S': ((), ()), 'W': (('a',), ())}[f]
        return kernelq(path, '', list(V), m, P) if f in 'QSW' else kernel(path, '1', V+('',)*m, P, '1')
    for f in FAM:
        t = base(f, ('1',), 1)
        for u in range(1, t.n):
            if u in (t.v, t.s): continue
            for x in 'bcde':
                yield f, f'+{x}@{u}', [lambda m, f=f, u=u, x=x: plus(base(f, ('1',), m), u, x)]
        for C in ['', 'P', '2', '1']: yield f, f'path {C or "-"},1', [lambda m, f=f, C=C: base(f, (C, '1'), m)]
        for C in ['', 'P', '2', '1']: yield f, f'path {C or "-"}', [lambda m, f=f, C=C: base(f, (C,), m)]
if __name__ == '__main__':
    exe, out = sys.argv[1:3]; tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5; o = open(out, 'w'); t0 = time.time(); Tb = Table(exe, 2500, True); left = []; n = nr = 0
    for f, nm, (mk,) in odd_kernels():
        res = []
        for m in (1, 2, 3):
            t = mk(m); E = [e for e in ends(t, 1, 9, True, top=6, hi=4) if nice(e, t)]; rows, bad = Tb.cover(t, None, False, E, tmax) if E else ([], 'no ends'); n += 1; nr += len(rows)
            o.write(dump(t, 'odd', rows, bad, dict(Z=[], m=m, fam=f, job=nm))+'\n'); o.flush(); res.append((m, bad[:2] if bad else 'all'))
            if not bad: break
        if bad or m > 1: print(f, nm, res, round(time.time()-t0), flush=True)
        if bad: left.append((f, nm))
    print('odd node:', n, 'kernels', nr, 'rows; left', left, round(time.time()-t0), 's')
