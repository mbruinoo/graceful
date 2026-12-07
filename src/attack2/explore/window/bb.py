"""BB(m,t): O = X1 u P with X1=[m+1,m+t]; X1 -> P sums, P -> X1 differences. k = 2t."""
import sys
from core import *

def bb(m, t, T=60, extra=None):
    k = 2*t
    M, e, o = model(m, k)
    for x in range(m+1, m+t+1): M.Add(o[x] == 1)
    for (v, d, s), var in list(e.items()):
        inX = lambda z: z <= m+t
        ok = (inX(v) and not inX(d) and s == 1) or (not inX(v) and inX(d) and s == -1)
        if not ok: M.Add(var == 0)
    if extra: extra(M, e, o)
    return solve(M, e, T)

if __name__ == '__main__':
    m = int(sys.argv[1])
    for t in range(2*m+1, 3*m+3):
        legs, opt = bb(m, t, float(sys.argv[2]))
        if legs:
            P = sorted(v for u, v in legs if v > m+t)
            print(m, t, 'k', 2*t, check(m, 2*t, legs), 'P-(m+t)', [p-m-t for p in P], flush=True)
        else: print(m, t, 'none', 'infeasible' if opt else 'unknown', flush=True)
