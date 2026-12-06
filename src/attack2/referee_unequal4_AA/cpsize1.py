# Referee AA: CP-SAT search for a centre-0 growth placement of S(J,4,(M_i)) (heap form, Theorem 7),
# used only to see what is true for vectors that U.7 claims but whose proof does not reach (a size 1).
import sys
from ortools.sat.python import cp_model
from gen import check_generic, shape

def solve(J, sizes, secs=120):
    A = 4; m = J * A + sum(sizes)
    md = cp_model.CpModel()
    lab = {0: 0}; edges = []; parent_edge = {}
    nid = [0]
    x = {0: md.NewConstant(0)}
    def new():
        nid[0] += 1; v = nid[0]; x[v] = md.NewIntVar(1, m, ''); return v
    for i in range(J):
        prev = 0
        for k in range(A):
            v = new(); edges.append((prev, v)); prev = v
        for _ in range(sizes[i]):
            v = new(); edges.append((prev, v))
    md.AddAllDifferent(list(x.values()))
    L = []
    for a, b in edges:
        l = md.NewIntVar(1, m, ''); md.AddAbsEquality(l, x[a] - x[b]); L.append(l)
    md.AddAllDifferent(L)
    pe = {}
    for e, (a, b) in enumerate(edges): pe[b] = e
    for e, (a, b) in enumerate(edges):
        if a != 0: md.Add(L[e] < L[pe[a]])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 8
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st), None
    labv = {v: s.Value(x[v]) for v in x}
    return 'found', (labv, edges, m)

if __name__ == '__main__':
    J = int(sys.argv[1]); sizes = list(map(int, sys.argv[2].split(',')))
    st, sol = solve(J, sizes, float(sys.argv[3]) if len(sys.argv) > 3 else 120)
    if sol:
        lab, edges, m = sol
        print(J, sizes, st, check_generic(lab, edges, m), shape(lab, edges, 4, J))
        print({v: lab[v] for v in sorted(lab)})
    else:
        print(J, sizes, st)
