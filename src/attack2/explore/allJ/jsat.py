# CP-SAT joint model of a B=1 layered placement ("hub set" form):
#  H subset of [1,2J], |H| = J;
#  (i)  leaf pairing: [1,2J] split into J pairs, one end in H (hub) and one not (leaf), differences 1..J once;
#  (ii) slot pairing: H matched to T = [J+1,2J] with t - h in 1..J, differences 1..J once.
# Objective: regularity of (i) (pairs having a nested/parallel neighbour pair) plus of (ii).
import sys
from ortools.sat.python import cp_model
def solve(J, secs=60, fixH=None, extra=None):
    md = cp_model.CpModel(); N = 2*J; C = range(1, N+1)
    inH = {c: md.NewBoolVar(f"H{c}") for c in C}
    md.Add(sum(inH.values()) == J)
    if fixH is not None:
        for c in C: md.Add(inH[c] == (c in fixH))
    x = {(h, c): md.NewBoolVar("") for h in C for c in C if 1 <= abs(h-c) <= J}   # hub h, leaf c
    for c in C:
        md.Add(sum(x[h, c] for h in C if (h, c) in x) == 1 - inH[c])      # c is a leaf of exactly one hub
        md.Add(sum(x[c, l] for l in C if (c, l) in x) == inH[c])          # c as hub has exactly one leaf
    for d in range(1, J+1): md.AddExactlyOne([v for (h, c), v in x.items() if abs(h-c) == d])
    y = {(h, t): md.NewBoolVar("") for h in C for t in range(J+1, N+1) if 1 <= t-h <= J}
    for h in C: md.Add(sum(y[h, t] for t in range(J+1, N+1) if (h, t) in y) == inH[h])
    for t in range(J+1, N+1): md.AddExactlyOne([y[h, t] for h in C if (h, t) in y])
    for d in range(1, J+1): md.AddExactlyOne([v for (h, t), v in y.items() if t-h == d])
    reg = []
    for X in (x, y):
        for (h, c), v in X.items():
            nb = [X[k] for k in [(h+1, c+1), (h-1, c-1), (h+1, c-1), (h-1, c+1)] if k in X]
            if nb:
                r = md.NewBoolVar(""); md.AddImplication(r, v); md.AddBoolOr(nb).OnlyEnforceIf(r); reg.append(r)
    if extra: extra(md, inH, x, y)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    H = [c for c in C if s.Value(inH[c])]
    P = sorted(k for k, v in x.items() if s.Value(v)); Q = sorted(k for k, v in y.items() if s.Value(v))
    return H, P, Q, s.ObjectiveValue(), r == cp_model.OPTIMAL
if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    res = solve(J, secs)
    if not res: print(J, "none"); sys.exit()
    H, P, Q, obj, opt = res
    print(f"J={J} reg={obj} opt={opt} H={H}")
    print("  leaves:", " ".join(f"{h}-{c}({abs(h-c)})" for h, c in P))
    print("  slots: ", " ".join(f"{h}>{t}({t-h})" for h, t in Q))
