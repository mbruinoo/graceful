# skolem3.py -- the "Skolem ansatz" for A = 3 core data (q = 2, tau = 3, beta = 2), stems indexed p = 1..J:
#   v2 label b2 = p,  bottom leaf bf = p + J,  hub co-label uh = 3J - 2p,  progression offset d = J + p,
#   v1 co-label u1 = a_p where (a_p, a_p + p) is a Skolem sequence on [0, 2J-1],
#   top leaf co-label uf_p with |uh_p - uf_p| = 1..J once, and {a_p} u {uh_p} u {uf_p} = [0, 3J-1].
# Search for (a, uf) with CP-SAT.    python3 skolem3.py J [secs]
import sys
from ortools.sat.python import cp_model

def solve(J, secs=60, extra=None, objective=None):
    md = cp_model.CpModel()
    a = {p: md.NewIntVar(0, 2 * J - 1 - p, "") for p in range(1, J + 1)}
    uf = {p: md.NewIntVar(0, 3 * J - 1, "") for p in range(1, J + 1)}
    md.AddAllDifferent([a[p] for p in a] + [a[p] + p for p in a])
    hubs = {p: 3 * J - 2 * p for p in a}
    for p in a:
        for h in hubs.values(): md.Add(a[p] != h)
        for h in hubs.values(): md.Add(uf[p] != h)
    md.AddAllDifferent(list(a.values()) + list(uf.values()))
    L = []
    for p in a:
        l = md.NewIntVar(1, J, ""); md.AddAbsEquality(l, hubs[p] - uf[p]); L.append(l)
    md.AddAllDifferent(L)
    if extra: extra(md, a, uf)
    if objective: objective(md, a, uf)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return "infeasible"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return {p: (s.Value(a[p]), s.Value(uf[p])) for p in a}

def core(J, sol):
    return dict(J=J, A=3, q=2, tau=3, beta=2, sig=1, kap=4,
                core=[([sol[p][0], p, 3 * J - 2 * p], [(True, sol[p][1]), (False, p + J)], J + p) for p in range(1, J + 1)])

if __name__ == "__main__":
    from coresat import realise
    from check3 import check
    J = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    r = solve(J, secs)
    print(J, r if not isinstance(r, dict) else "found")
    if isinstance(r, dict):
        for p in r: print("  p=%d a=%d uf=%d (uh=%d)" % (p, r[p][0], r[p][1], 3 * J - 2 * p))
        print("  check:", set(check(J, 3, M, realise(core(J, r), M)) for M in range(2, 9)))
