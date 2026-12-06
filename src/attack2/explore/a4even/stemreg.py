# integer model, stem-wise: stem j has u1=j, u3=J+j, b2=J+r_j-j, b4=2J+w_j-j, leaves f1<f2 (bottom).
# maximize the number of zero second differences of (b2, b4, f1, f2) along j.
import sys, time
sys.path.insert(0, '../a4family')
from ortools.sat.python import cp_model
from check import hyp
def build(J, fix=None):
    md = cp_model.CpModel()
    r = [md.NewIntVar(0, J-1, "") for j in range(J)]; w = [md.NewIntVar(0, J-1, "") for j in range(J)]
    md.AddAllDifferent(r); md.AddAllDifferent(w)
    md.AddAllDifferent([r[j] - j for j in range(J)]); md.AddAllDifferent([w[j] - j for j in range(J)])
    b2 = [md.NewIntVar(1, 2*J-1, "") for j in range(J)]; b4 = [md.NewIntVar(J+1, 3*J-1, "") for j in range(J)]
    for j in range(J): md.Add(b2[j] == J + r[j] - j); md.Add(b4[j] == 2*J + w[j] - j)
    f1 = [md.NewIntVar(1, 4*J, "") for j in range(J)]; f2 = [md.NewIntVar(1, 4*J, "") for j in range(J)]
    md.AddAllDifferent(b2 + b4 + f1 + f2)
    L = []
    for j in range(J):
        md.Add(f1[j] < f2[j])
        for f in (f1[j], f2[j]):
            l = md.NewIntVar(1, 2*J, ""); md.AddAbsEquality(l, f - b4[j]); L.append(l)
    md.AddAllDifferent(L)
    reg = []
    for X in (b2, b4, f1, f2):
        for j in range(1, J-1):
            b = md.NewBoolVar(""); md.Add(X[j+1] - 2*X[j] + X[j-1] == 0).OnlyEnforceIf(b); reg.append(b)
    md.Maximize(sum(reg))
    if fix: fix(md, J, r, w, b2, b4, f1, f2)
    return md, (r, w, b2, b4, f1, f2), reg
def show(J, s, V):
    r, w, b2, b4, f1, f2 = V
    core = []
    for j in range(J):
        v = [s.Value(x[j]) for x in V]
        core.append(([j, v[2], J+j, v[3]], [(True, v[4]), (True, v[5])], 2*J+1+j))
        print('   j=%2d b2=%3d b4=%3d leaves %3d %3d  len %4d %4d' % (j, v[2], v[3], v[4], v[5], v[4]-v[3], v[5]-v[3]))
    print('  hyp', hyp(J, core))
    return core
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for J in map(int, sys.argv[2:]):
        t = time.time(); md, V, reg = build(J)
        s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
        st = s.Solve(md)
        print(J, s.StatusName(st), s.ObjectiveValue(), s.BestObjectiveBound(), 'of', len(reg), round(time.time()-t, 1), flush=True)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): show(J, s, V)
