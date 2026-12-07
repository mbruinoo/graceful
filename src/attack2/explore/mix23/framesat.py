"""CP-SAT search for blocks in frame Phi: first labels = top k ranks, odd tips = [k+1,R], valleys <= k-m, E = m+v0."""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from lift import to_legs, in_frame
from family import check
def solve(m, E, O, T=20, w=4):
    k = E+O; R = E+2*O
    md = cp_model.CpModel()
    s = [md.NewIntVar(R+1, R+k, f"s{x}") for x in range(k+1)]  # s[0] unused
    isv = [md.NewBoolVar("") for _ in range(k+1)]
    tip = [md.NewIntVar(k+1, R, "") for _ in range(k+1)]
    md.AddAllDifferent(s[1:])
    md.Add(sum(isv[1:]) == O)
    for x in range(1, k+1):
        if x > k - m: md.Add(isv[x] == 0)
    # tips: each tip rank assigned to exactly one valley
    lit = {}
    for x in range(1, max(1, k-m)+1):
        for t in range(k+1, R+1):
            lit[x, t] = md.NewBoolVar("")
        md.Add(sum(lit[x, t] for t in range(k+1, R+1)) == 1).OnlyEnforceIf(isv[x])
        md.Add(sum(lit[x, t] for t in range(k+1, R+1)) == 0).OnlyEnforceIf(isv[x].Not())
        md.Add(tip[x] == sum(t*lit[x, t] for t in range(k+1, R+1))).OnlyEnforceIf(isv[x])
    for t in range(k+1, R+1):
        md.Add(sum(lit[x, t] for x in range(1, max(1, k-m)+1)) == 1)
    # differences: for each difference value d in [m+1, m+R] exactly one source
    for d in range(m+1, m+R+1):
        terms = []
        for x in range(1, k+1):
            b = md.NewBoolVar(""); md.Add(s[x] - x == d).OnlyEnforceIf(b); md.Add(s[x] - x != d).OnlyEnforceIf(b.Not())
            terms.append(b)
        for (x, t), l in lit.items():
            if t - x == d: terms.append(l)
        md.Add(sum(terms) == 1)
    for x in range(1, k+1):
        md.Add(s[x] - x >= m+1); md.Add(s[x] - x <= m+R)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = T; sv.parameters.num_workers = w
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), None
    sig = {x: sv.Value(s[x]) for x in range(1, k+1)}
    tp = {x: t for (x, t), l in lit.items() if sv.Value(isv[x]) and sv.Value(l)}
    assert in_frame(m, sig, tp) and check(m, to_legs(m, sig, tp)) is None
    return "SAT", (sig, tp)
if __name__ == "__main__":
    m, E, O = map(int, sys.argv[1:4])
    print(solve(m, E, O))
