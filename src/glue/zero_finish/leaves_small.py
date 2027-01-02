#!/usr/bin/env python3
"""Distance 3, what leaves_at_v.py leaves open: m leaves at v, and leaves of the kernel (those at v included) may be small.  python3 leaves_small.py EXE OUT [tmax]"""
from settle import *
from longer import leafof
def fam(name, C, m):
    V, P = ((), ('a',)) if name != 'D' else (('a',), ())
    t = kernel((C,), '' if name == 'A' else '1', V+('',)*m, P, '1' if name in 'CD' else ''); k = []
    if name != 'A': k.append(leafof(t, t.qs[-2]))
    if name in 'CD': k.append(leafof(t, t.c))
    if name == 'D': k += t.kids[[w for w in t.kids[t.v] if w != t.c and t.kids[w]][0]]
    for u in k: t = plus(t, u, 'a')
    t.name = f'{name} m{m} '+t.name; return t
def small(Tb, t, tmax, kmax=2):
    """like settle, but only leaves at v may be small, so nothing is left to load but those leaves (and then there are fewer leaves at v)"""
    lv = [u for u in t.kids[t.v] if not t.kids[u]]; b = None
    for Z in [()]+[tuple(lv[:k]) for k in range(1, kmax+1) if k <= len(lv)]:
        E = [f for q in (1, 2, 3) for f in ends(t, q, 10, True, top=7, hi=5) if all(e or u in Z or u in (0, t.v, t.s) for u, (e, _) in f.items())]
        if not E: continue
        rows, b = Tb.cover(t, None, False, E, tmax)
        if not b: return rows, None, Z
    return [], b or 'no ends', ()
if __name__ == '__main__':
    exe, out = sys.argv[1:3]; tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5; o = open(out, 'w'); t0 = time.time(); Tb = Table(exe, 2500, True); left = []; n = nr = 0
    jobs = [(f'{f}', lambda C, m, f=f: fam(f, C, m)) for f in 'ABCD']
    jobs += [(f'H{H} R{R}', lambda C, m, H=H, R=R: kernel((C,), H, ('',)*m, (), R)) for H, R in [('', ''), ('', '1'), ('', 'P'), ('1', ''), ('1', '1'), ('P', '')]]
    for nm, mk in jobs:
        for C in ['', '1', 'P', '2']:
            res = []
            for m in (1, 2, 3):
                t = mk(C, m); rows, bad, Z = small(Tb, t, tmax); n += 1; nr += len(rows)
                o.write(dump(t, 'Zv', rows, bad, dict(Z=list(Z), m=m, job=nm, C=C))+'\n'); o.flush(); res.append((m, len(Z)) if not bad else (m, bad[:2] if isinstance(bad, tuple) else bad))
                if not bad: break
            print(nm, 'C', C or '-', res, round(time.time()-t0), flush=True)
            if bad: left.append((nm, C))
    print(n, 'kernels', nr, 'rows; left', left)
