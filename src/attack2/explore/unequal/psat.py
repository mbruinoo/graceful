"""CP-SAT: a centre-0 growth placement of B(b_1..b_J) (b_i >= 0 allowed) in which EVERY hub
(or the hubs listed in PUMP) has a pumpable cut p_i (multi-pump lemma conditions A,B,C).
Usage: python3 psat.py SECS b1 b2 ... bJ"""
import sys
from ortools.sat.python import cp_model

def solve(bs, secs=60, workers=4, pump=None, extra=None):
    J = len(bs); m = 2 * J + sum(bs)
    if pump is None: pump = list(range(J))
    md = cp_model.CpModel()
    x = [md.NewIntVar(1, m, "") for i in range(J)]
    h = [md.NewIntVar(1, m, "") for i in range(J)]
    lf = [[md.NewIntVar(1, m, "") for k in range(bs[i])] for i in range(J)]
    # edges: (lo, hi, length)
    edges = []
    def edge(u, v):  # u, v IntVars or const
        lo = md.NewIntVar(0, m, ""); hi = md.NewIntVar(0, m, ""); L = md.NewIntVar(1, m, "")
        md.AddMinEquality(lo, [u, v]); md.AddMaxEquality(hi, [u, v]); md.Add(L == hi - lo)
        edges.append((lo, hi, L)); return L
    zero = md.NewConstant(0)
    a = []; b = []
    for i in range(J):
        cx = edge(zero, x[i]); a.append(edge(x[i], h[i])); md.Add(cx > a[i])
        bi = []
        for k in range(bs[i]):
            bi.append(edge(h[i], lf[i][k])); md.Add(a[i] > bi[k])
        b.append(bi)
        for k in range(bs[i] - 1): md.Add(lf[i][k] < lf[i][k + 1])
    md.AddAllDifferent(x + h + [v for r in lf for v in r])
    md.AddAllDifferent([e[2] for e in edges])
    p = {}; tau = {}
    for i in pump:
        p[i] = md.NewIntVar(1, m - 1, ""); tau[i] = md.NewIntVar(1, m - 1, "")
        md.Add(tau[i] == p[i] - h[i])
        for (lo, hi, L) in edges:
            c = md.NewBoolVar("")
            c1 = md.NewBoolVar(""); c2 = md.NewBoolVar("")
            md.Add(lo <= p[i]).OnlyEnforceIf(c1); md.Add(lo > p[i]).OnlyEnforceIf(c1.Not())
            md.Add(hi > p[i]).OnlyEnforceIf(c2); md.Add(hi <= p[i]).OnlyEnforceIf(c2.Not())
            md.AddBoolAnd([c1, c2]).OnlyEnforceIf(c); md.AddBoolOr([c1.Not(), c2.Not()]).OnlyEnforceIf(c.Not())
            md.Add(L > tau[i]).OnlyEnforceIf(c); md.Add(L <= tau[i]).OnlyEnforceIf(c.Not())
        md.Add(a[i] > tau[i])
    for i in pump:
        for j in pump:
            if i == j: continue
            md.Add(p[i] != p[j]); md.Add(tau[i] != tau[j])
            lt = md.NewBoolVar(""); bw = md.NewBoolVar(""); g1 = md.NewBoolVar(""); g2 = md.NewBoolVar("")
            md.Add(tau[j] < tau[i]).OnlyEnforceIf(lt); md.Add(tau[j] > tau[i]).OnlyEnforceIf(lt.Not())
            md.Add(h[i] <= p[j]).OnlyEnforceIf(g1); md.Add(h[i] > p[j]).OnlyEnforceIf(g1.Not())
            md.Add(p[j] < p[i]).OnlyEnforceIf(g2); md.Add(p[j] >= p[i]).OnlyEnforceIf(g2.Not())
            md.AddBoolAnd([g1, g2]).OnlyEnforceIf(bw); md.AddBoolOr([g1.Not(), g2.Not()]).OnlyEnforceIf(bw.Not())
            md.Add(lt == bw)
    if extra: extra(md, x, h, lf, p, m)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return None
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "UNKNOWN"
    st = [(s.Value(x[i]), s.Value(h[i]), [s.Value(v) for v in lf[i]]) for i in range(J)]
    cuts = {i: s.Value(p[i]) for i in pump}
    return st, cuts

if __name__ == "__main__":
    secs = float(sys.argv[1]); bs = list(map(int, sys.argv[2:]))
    print(bs, solve(bs, secs))
