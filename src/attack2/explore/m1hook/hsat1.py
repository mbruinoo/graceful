# CP-SAT for the M = 1 hooked hub-set condition (J = 2,3 mod 4).
#  Mids J+e, e in E = {J} u [J+2,2J]  (i.e. mids {2J} u [2J+2,3J]).
#  Slot pairing: hub h -> slot e in E, d = e-h takes each value of D = [1,J-1] u {J+1} once (mid-hub length J+d).
#  Leaf pairing: hub h -> leaf f in L \ H, L = [1,2J-1] u {2J+1}, |f-h| takes each value 1..J once.
#  Objective: regularity (number of pairs having a parallel/antiparallel neighbour pair).
import sys
from ortools.sat.python import cp_model
def solve(J, secs=60, extra=None):
    md = cp_model.CpModel()
    L = list(range(1, 2*J)) + [2*J+1]
    E = [J] + list(range(J+2, 2*J+1)); D = list(range(1, J)) + [J+1]
    inH = {c: md.NewBoolVar("") for c in L}
    md.Add(sum(inH.values()) == J)
    y = {(h, e): md.NewBoolVar("") for h in L for e in E if (e-h) in D}
    for h in L: md.Add(sum(v for (a, e), v in y.items() if a == h) == inH[h])
    for e in E: md.AddExactlyOne([v for (a, b), v in y.items() if b == e])
    for d in D: md.AddExactlyOne([v for (a, b), v in y.items() if b-a == d])
    x = {(h, f): md.NewBoolVar("") for h in L for f in L if 1 <= abs(h-f) <= J}
    for c in L:
        md.Add(sum(v for (a, b), v in x.items() if b == c) == 1 - inH[c])
        md.Add(sum(v for (a, b), v in x.items() if a == c) == inH[c])
    for d in range(1, J+1): md.AddExactlyOne([v for (a, b), v in x.items() if abs(a-b) == d])
    if extra: extra(md, J, inH, x, y)
    reg = []
    for X in (x, y):
        for (h, c), v in X.items():
            nb = [X[k] for k in [(h+1, c+1), (h-1, c-1), (h+1, c-1), (h-1, c+1)] if k in X]
            if nb:
                r = md.NewBoolVar(""); md.AddImplication(r, v); md.AddBoolOr(nb).OnlyEnforceIf(r); reg.append(r)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 8
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return ("none" if r == cp_model.INFEASIBLE else "unknown")
    H = [c for c in L if s.Value(inH[c])]
    return H, sorted(k for k, v in x.items() if s.Value(v)), sorted(k for k, v in y.items() if s.Value(v)), s.ObjectiveValue(), r == cp_model.OPTIMAL
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for J in map(int, sys.argv[2:]):
        res = solve(J, secs)
        if isinstance(res, str): print(J, res, flush=True); continue
        H, P, Q, obj, opt = res
        print(f"J={J} reg={obj} opt={opt} H={H}")
        print("  leaves:", " ".join(f"{h}-{c}({abs(h-c)})" for h, c in P))
        print("  slots: ", " ".join(f"{h}>{t}({t-h})" for h, t in Q), flush=True)
