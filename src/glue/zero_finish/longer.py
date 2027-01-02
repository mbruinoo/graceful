#!/usr/bin/env python3
"""The four families left by settle.py at distance 3, with one more node on the path.   python3 longer.py EXE OUT [tmax]"""
from settle import *
def leafof(t, u, skip=()): return [w for w in t.kids[u] if not t.kids[w] and w not in (t.s, t.v) and w not in skip][0]
def family(path, name):
    """A, B, C: a branch 'a' at p; D: a branch 'a' at v.  The marked leaves carry two leaves each."""
    V, P = ((), ('a',)) if name != 'D' else (('a',), ())
    t = kernel(path, '' if name == 'A' else '1', V, P, '1' if name in 'CD' else ''); m = []
    if name != 'A': m.append(leafof(t, t.qs[-2]))
    if name in 'CD': m.append(leafof(t, t.c))
    if name == 'D': y = [w for w in t.kids[t.v] if w != t.c][0]; m += t.kids[y]
    for u in m: t = plus(t, u, 'a')
    t.name = name+' '+t.name; return t
if __name__ == '__main__':
    exe, out = sys.argv[1:3]; tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 3
    o = open(out, 'w'); Tb = Table(exe, 2500, True); t0 = time.time()
    for nm in 'ABCD':
        for C in ['', 'P', '2', '1']:
            t = family((C, '1'), nm); E = [f for f in ends(t, 1, 9, True, top=4, hi=2) if nice(f, t)]
            rows, bad = Tb.cover(t, None, False, E, tmax*(1 if C == '1' else 3)); o.write(dump(t, 'long', rows, bad, dict(Z=[], fam=nm, C=C))+'\n'); o.flush()
            print(nm, C or '-', len(rows), 'rows', bad, round(time.time()-t0), flush=True)
