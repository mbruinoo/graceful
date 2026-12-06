# qsolve.py -- reduced lower problem Q(m) for k = 4m (halved, two parity classes), block-maximising CP-SAT.
# O: hubs [n+1,2n-1]-{3m+2} + {2n+1 twice}, leaves [1,n];  E: hubs [n+1,2n-1], leaves [1,n-1];  lengths [1,2n]-{3m}; n=2m.
import sys
from ortools.sat.python import cp_model
def data(m):
    n = 2*m
    Oh = [a for a in range(n+1, 2*n) if a != 3*m+2] + [2*n+1]
    need = {('O', a): 1 for a in Oh}; need[('O', 2*n+1)] = 2
    for a in range(n+1, 2*n): need[('E', a)] = 1
    leaves = [('O', b) for b in range(1, n+1)] + [('E', b) for b in range(1, n)]
    Ls = [l for l in range(1, 2*n+1) if l != 3*m]
    return need, leaves, Ls
def run(m, secs, seed=0):
    need, leaves, Ls = data(m)
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in need for f in leaves if h[0] == f[0] and h[1]-f[1] in Ls}
    for h in need: md.Add(sum(v for (hh, f), v in x.items() if hh == h) == need[h])
    for f in leaves: md.AddExactlyOne(v for (h, ff), v in x.items() if ff == f)
    for l in Ls: md.AddExactlyOne(v for (h, f), v in x.items() if h[1]-f[1] == l)
    reg = []
    for (h, f) in x:
        e = ((h[0], h[1]+1), (f[0], f[1]-1))
        if e in x:
            b = md.NewBoolVar(""); md.AddImplication(b, x[h, f]); md.AddImplication(b, x[e]); reg.append(b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4; s.parameters.random_seed = seed
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return s.StatusName(st), sorted((h, f) for (h, f) in x if s.Value(x[h, f]))
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for m in map(int, sys.argv[2:]):
        r = run(m, secs)
        if r is None: print('m=%d none' % m, flush=True); continue
        P = r[1]; n = 2*m
        print('m=%d n=%d %s' % (m, n, r[0]))
        for cl in 'OE':
            Q = [(h[1], f[1]) for h, f in P if h[0] == cl]; i = 0
            while i < len(Q):
                j = i
                while j+1 < len(Q) and Q[j+1] == (Q[j][0]+1, Q[j][1]-1): j += 1
                (h0, f0), (h1, f1) = Q[i], Q[j]
                print('  %s hubs [%d,%d] c=%d leaves [%d,%d] len %d..%d' % (cl, h0, h1, h0+f0, f1, f0, h0-f0, h1-f1))
                i = j+1
        sys.stdout.flush()
