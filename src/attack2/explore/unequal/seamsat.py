"""CP-SAT: centre-0 growth placement of B(b_1..b_J) (b_i >= 0) with given hub labels (optional)
and, for each requested offset c, a SEAM (p, p-c): every hub <= p, and an edge has its upper
end > p iff its length > p - c.
Usage: python3 seamsat.py SECS "b1,b2,.." "h1,h2,.."|- "c1,c2,.." """
import sys
from ortools.sat.python import cp_model

def solve(bs, hubs, offsets, secs=60, workers=4, extra=None):
    J = len(bs); m = 2 * J + sum(bs)
    md = cp_model.CpModel()
    x = [md.NewIntVar(1, m, "") for i in range(J)]
    h = [md.NewIntVar(1, m, "") for i in range(J)]
    if hubs:
        for i in range(J): md.Add(h[i] == hubs[i])
    lf = [[md.NewIntVar(1, m, "") for k in range(bs[i])] for i in range(J)]
    edges = []
    def edge(u, v):
        hi = md.NewIntVar(0, m, ""); L = md.NewIntVar(1, m, "")
        lo = md.NewIntVar(0, m, "")
        md.AddMinEquality(lo, [u, v]); md.AddMaxEquality(hi, [u, v]); md.Add(L == hi - lo)
        edges.append((hi, L)); return L
    zero = md.NewConstant(0)
    for i in range(J):
        cx = edge(zero, x[i]); a = edge(x[i], h[i]); md.Add(cx > a)
        for k in range(bs[i]):
            md.Add(a > edge(h[i], lf[i][k]))
        for k in range(bs[i] - 1): md.Add(lf[i][k] < lf[i][k + 1])
    md.AddAllDifferent(x + h + [v for r in lf for v in r])
    md.AddAllDifferent([e[1] for e in edges])
    ps = []
    for c in offsets:
        p = md.NewIntVar(1, m - 1, ""); ps.append(p)
        for i in range(J): md.Add(h[i] <= p)
        for (hi, L) in edges:
            b = md.NewBoolVar("")
            md.Add(hi > p).OnlyEnforceIf(b); md.Add(hi <= p).OnlyEnforceIf(b.Not())
            md.Add(L > p - c).OnlyEnforceIf(b); md.Add(L <= p - c).OnlyEnforceIf(b.Not())
    if extra: extra(md, x, h, lf, ps, m)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return None
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "UNKNOWN"
    st = [(s.Value(x[i]), s.Value(h[i]), [s.Value(v) for v in lf[i]]) for i in range(J)]
    return st, [s.Value(p) for p in ps]

def seams(st):
    """All seams (p, c) of a placement: every hub <= p, upper end > p iff length > p - c."""
    E = []
    for x, h, L in st:
        E.append((x, x)); E.append((max(x, h), abs(x - h)))
        E += [(max(h, l), abs(h - l)) for l in L]
    m = len(E); H = max(h for _, h, _ in st); out = []
    for p in range(H, m):
        cross = [L for hi, L in E if hi > p]; non = [L for hi, L in E if hi <= p]
        if not non or not cross or max(non) < min(cross):
            tau = len(non); out.append((p, p - tau))
    return out

if __name__ == "__main__":
    secs = float(sys.argv[1]); bs = list(map(int, sys.argv[2].split(',')))
    hubs = None if sys.argv[3] == '-' else list(map(int, sys.argv[3].split(',')))
    offs = list(map(int, sys.argv[4].split(',')))
    r = solve(bs, hubs, offs, secs)
    print(bs, hubs, offs, r)
    if r and r != "UNKNOWN": print("all seams", seams(r[0]))
