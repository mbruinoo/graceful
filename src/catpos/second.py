"""second.py a b beta j n0 N OUT : second program for the base of the step, independent of closure3.cpp (numpy, sets written from the statement).
Exact sets to 14 nodes by its own listing (solve.py), then joining along one spine edge to N nodes.  Every request (w,v,t,P,Q) with n0 <= nodes <= N not met is written to OUT for request.cpp, whose answers verify.py checks."""
import sys, numpy as np
from solve import solve, tree
from cuts import grow
a, b, be, j, n0, N = map(int, sys.argv[1:7]); out = open(sys.argv[7], "w")
import cuts; cuts.a, cuts.b, cuts.be = a, b, be
by = grow(N); T = {}
def data(w): ad, cls = tree(w); return len(w), cls, (cls.count(0), cls.count(1))
def rel(w):
    """list over v of boolean arrays [t, p, q]"""
    L, cls, f = data(w); n = len(cls); D = [np.zeros((f[cls[v]], f[0], f[(L - 1) % 2]), bool) for v in range(n)]
    if n <= 14:
        for p in ([[0]] if n == 1 else solve(w, None, 0)[0]):
            # equal leaves do not occur (at most one leaf per spine node), so every labelling is listed
            for v in range(n): D[v][p[v], p[0], p[L - 1]] = True
        # at the two ends an end node and its only leaf may be exchanged only if the spine is one node; nothing to add
        return D
    for c in range(1, L):
        x, y = w[:c], w[c:]; Lx, cx, fx = data(x); Ly, cy, fy = data(y); P = (c - 1) % 2; last = (L - 1) % 2
        Tx, Ty = T[x], T[y]; m = min(fx[P], fy[0]); ex = np.zeros((fx[0], m), bool); ey = np.zeros((m, fy[(Ly - 1) % 2]), bool)
        for d in range(m): ex[:, d] = Tx[Lx - 1][fx[P] - 1 - d, :, fx[P] - 1 - d]; ey[d] = Ty[0][d, d]
        sq = fx[last]; lx = x.count("1")
        for v in range(len(cy)):
            u = v + c if v < Ly else L + lx + v - Ly; cw = cls[u]; R = np.einsum("pd,tdq->tpq", ex.astype(np.int32), Ty[v][:, :m, :].astype(np.int32)) > 0
            D[u][fx[cw]:, :fx[0], sq:] |= R; 
        for v in range(len(cx)):
            u = v if v < Lx else L + v - Lx; S = Tx[v][:, :, ::-1][:, :, :m]  # third index = depth of last(x)
            R = np.einsum("tpd,dq->tpq", S.astype(np.int32), ey.astype(np.int32)) > 0; D[u][:fx[cls[u]], :fx[0], sq:] |= R
    return [d | d[::-1, ::-1, ::-1] for d in D]
for n in range(1, N + 1):
    miss = req = 0; W = [t[0] for t in by.get(n, [])]
    for w in W: T[w] = rel(w)
    if n >= n0:
        for w in W:
            L, cls, f = data(w); idx = list(range(L)) + [i for i in range(L) if w[i] == "1"]; lf = (L - 1) % 2
            for v in range(n):
                PP = (1, 2) if idx[v] >= 1 else (0,); QQ = (1, 2) if idx[v] <= L - 2 else (0,)
                pw = {0: slice(None), 1: slice(j, None), 2: slice(0, max(0, f[0] - j))}; qw = {0: slice(None), 1: slice(j, None), 2: slice(0, max(0, f[lf] - j))}
                for P in PP:
                    for Q in QQ:
                        g = T[w][v][:, pw[P], qw[Q]].any(axis=(1, 2)); req += len(g)
                        for t in np.flatnonzero(~g): miss += 1; print(w, v, t, P, Q, j, file=out)
    print("n=%d words %d requests %d not met by joining %d" % (n, len(W), req, miss)); sys.stdout.flush()
