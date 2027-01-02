#!/usr/bin/env python3
"""v has a child c with a leaf child s; no other branch but m leaves at v, m = 0, 1, 2, 3.  Distance 2 or 3.   python3 leaves_at_v.py EXE OUT [tmax]"""
from leaf_at_q import *
def best(Tb, mk, L, tmax, o, tot, ms=(1, 2, 3)):
    for m in ms:
        t = mk(m); E = [f for q in ((1,) if L > 2 else (1, 2, 3)) for f in ends(t, q, 9, L > 2, top=6, hi=4) if nice(f, t)]
        if not E: continue
        rows, bad = Tb.cover(t, None, L > 2, E, tmax); tot[0] += 1; tot[1] += len(rows)
        o.write(dump(t, 'V' if L > 2 else 'L2m', rows, bad, dict(m=m))+'\n'); o.flush()
        if not bad: print(t.name, 'from', m, 'leaves at v on', flush=True); return m
        print('  part', t.name, 'm', m, len(rows), bad[:2], flush=True)
    print('LEFT', t.name, flush=True); tot[2] += 1
if __name__ == '__main__':
    exe, out = sys.argv[1:3]; tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5; o = open(out, 'w'); t0 = time.time(); tot = [0, 0, 0]
    for L in (2, 3):
        Tb = Table(exe, 2500, L > 2)
        cases = [(H, V, R) for V in ([] if L == 3 else [()])+([('1',)] if L == 2 else [()]) for H in ['', '1', 'P', '2'] for R in ['', '1', 'P', '2']]
        if L == 3: cases += [('', ('a',), ''), ('1', ('a',), ''), ('1', ('a',), '1')]
        for H, V, R in cases: best(Tb, lambda m: kernel(('',)*(L-2), H, V+('',)*m, (), R), L, tmax, o, tot)
    print('leaves at v:', tot[0], 'kernels', tot[1], 'rows', tot[2], 'left', round(time.time()-t0), 's')
