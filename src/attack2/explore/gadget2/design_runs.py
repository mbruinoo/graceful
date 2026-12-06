# Designs maximising the number of c with sigma(c+1) = sigma(c) - 1 (pi = n+1-sigma has slope-1 runs).
import sys
from ortools.sat.python import cp_model
from design import design
def runs_extra(m, x, n):
    sig = [None] + [m.NewIntVar(1, n, "") for _ in range(n)]
    for c in range(1, n+1):
        m.Add(sig[c] == sum(t * b for (cc, t, k), b in x.items() if cc == c))
    g = []
    for c in range(1, n):
        b = m.NewBoolVar(""); m.Add(sig[c+1] == sig[c] - 1).OnlyEnforceIf(b); g.append(b)
    m.Maximize(sum(g))
def pi_runs(sig, S):
    n = len(sig); pi = [n + 1 - s for s in sig]
    out = []; c = 0
    while c < n:
        d = c
        while d + 1 < n and pi[d+1] == pi[d] + 1: d += 1
        seg = "[%d..%d]->%d" % (c+1, d+1, pi[c]) if d > c else "%d->%d" % (c+1, pi[c])
        sc = [x for x in range(c+1, d+2) if x in S]
        if sc: seg += "{S:%s}" % ",".join(map(str, sc))
        out.append(seg); c = d + 1
    return " ".join(out)
if __name__ == '__main__':
    q = int(sys.argv[1]); P0 = int(sys.argv[2]); P = int(sys.argv[3]); T = float(sys.argv[4])
    for p in range(P0, P+1):
        sig, S = design(p, q, time=T, extra=runs_extra)
        print(p, q, pi_runs(sig, S), flush=True)
