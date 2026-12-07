"""Fewest translation pieces: a leg (v,d,s) continues a piece if (v-dv, d-dd, s)
is a leg with dv in {1,2}, dd in DD (inner step dv+s*dd != 0).  Minimise starts."""
import sys
from core import *

def pieces(m, k, t=60, DV=(1,), DD=(1, -1), extra=None, workers=2):
    M, e, o = model(m, k)
    starts = []
    for (v, d, s), var in e.items():
        pred = [e[v-a, d-b, s] for a in DV for b in DD if (v-a, d-b, s) in e and a + s*b != 0]
        st = M.NewBoolVar('')
        M.Add(st >= var - sum(pred)) if pred else M.Add(st >= var)
        starts.append(st)
    if extra: extra(M, e, o)
    M.Minimize(sum(starts))
    return solve(M, e, t, workers)

def show(m, k, legs):
    from collections import defaultdict
    L = {v: (u, abs(u-v), 1 if u > v else -1) for u, v in legs}
    O = sorted(L)
    # group into pieces greedily along v
    used = set(); out = []
    for v in O:
        if v in used: continue
        u, d, s = L[v]; run = [(v, d, s)]; used.add(v)
        while True:
            nv = run[-1][0] + 1
            nxt = None
            for a in (1, 2):
                nv = run[-1][0] + a
                if nv in L and nv not in used and L[nv][2] == s:
                    dd = L[nv][1] - run[-1][1]
                    if len(run) == 1 or (nv - run[-1][0], dd) == (run[1][0]-run[0][0], run[1][1]-run[0][1]):
                        nxt = nv; break
            if nxt is None: break
            run.append((nxt, L[nxt][1], s)); used.add(nxt)
        out.append(run)
    for r in out:
        v0, d0, s = r[0]; v1, d1, _ = r[-1]
        print(f"   v {v0}..{v1} (n={len(r)}, dv={(r[1][0]-v0) if len(r)>1 else '-'}) -> d {d0}..{d1} {'+' if s>0 else '-'}  inner {v0+s*d0}..{v1+s*d1}")

if __name__ == '__main__':
    m, k = int(sys.argv[1]), int(sys.argv[2]); t = float(sys.argv[3])
    legs, opt = pieces(m, k, t)
    print(m, k, 'j', k-4*m-2, 'ok' if legs and check(m, k, legs) else 'none', 'opt' if opt else '')
    if legs:
        print(' O runs', runs([v for u, v in legs]))
        show(m, k, legs)
