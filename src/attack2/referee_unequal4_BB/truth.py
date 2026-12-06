import sys, time
from ortools.sat.python import cp_model
from mylib import check_placement
def solve(J, sizes, tl=120, workers=8):
    sizes = sorted(sizes, reverse=True)
    m = 4 * J + sum(sizes)
    mdl = cp_model.CpModel()
    L = []; edges = []  # (u,v,parent_edge_index or None)
    def nv():
        L.append(mdl.NewIntVar(0, m, "")); return len(L) - 1
    c0 = nv(); mdl.Add(L[c0] == 0)
    elen = []
    def add_edge(u, v, parent):
        e = mdl.NewIntVar(1, m, ""); d = mdl.NewIntVar(-m, m, "")
        mdl.Add(d == L[u] - L[v]); mdl.AddAbsEquality(e, d)
        elen.append(e); idx = len(elen) - 1
        if parent is not None: mdl.Add(elen[parent] > e)
        edges.append((u, v)); return idx
    firsts = []
    for i in range(J):
        prev, pe = c0, None
        for d in range(4):
            v = nv(); pe = add_edge(prev, v, pe); prev = v
            if d == 0: firsts.append(v)
        hub = prev; hp = pe; ls = []
        for _ in range(sizes[i]):
            l = nv(); add_edge(hub, l, hp); ls.append(l)
        for a, b in zip(ls, ls[1:]): mdl.Add(L[a] < L[b])
    mdl.AddAllDifferent(L); mdl.AddAllDifferent(elen)
    for i in range(J - 1):
        if sizes[i] == sizes[i + 1]: mdl.Add(L[firsts[i]] < L[firsts[i + 1]])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = workers
    r = s.Solve(mdl)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        ed = [(s.Value(L[u]), s.Value(L[v])) for u, v in edges]
        return "SAT", check_placement(J, sizes, ed, m)
    return ("UNSAT" if r == cp_model.INFEASIBLE else "UNKNOWN"), None
if __name__ == "__main__":
    J = int(sys.argv[1]); sizes = list(map(int, sys.argv[2].split(",")))
    t = time.time(); print(J, sizes, solve(J, sizes), "%.1fs" % (time.time() - t))
