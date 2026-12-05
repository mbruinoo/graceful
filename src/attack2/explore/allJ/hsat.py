# CP-SAT for the HOOKED hub-set condition (J = 2,3 mod 4):
#  H subset [1,2J], |H| = J, containing J and J+1;
#  slot pairing: H matched to T=[J+1,2J], t-h in 1..J all distinct, with J->J+1 and J+1->2J;
#  leaf pairing: cells [1,2J]\H matched to hubs, hub J gets none, hub J+1 gets two, others one,
#  differences |f-h| = 1..J once.  Objective: regularity (nested/parallel neighbour pairs).
import sys
from ortools.sat.python import cp_model
def solve(J, secs=60, fixH=None):
    md = cp_model.CpModel(); N = 2*J; C = range(1, N+1)
    inH = {c: md.NewBoolVar("") for c in C}
    md.Add(sum(inH.values()) == J); md.Add(inH[J] == 1); md.Add(inH[J+1] == 1)
    if fixH is not None:
        for c in C: md.Add(inH[c] == (c in fixH))
    x = {(h, c): md.NewBoolVar("") for h in C for c in C if 1 <= abs(h-c) <= J and h != J}
    for c in C:
        md.Add(sum(x[h, c] for h in C if (h, c) in x) == 1 - inH[c])
        if c == J: continue
        md.Add(sum(x[c, l] for l in C if (c, l) in x) == (2 if c == J+1 else 1) * inH[c])
    for d in range(1, J+1): md.AddExactlyOne([v for (h, c), v in x.items() if abs(h-c) == d])
    y = {(h, t): md.NewBoolVar("") for h in C for t in range(J+1, N+1) if 1 <= t-h <= J}
    for h in C: md.Add(sum(y[h, t] for t in range(J+1, N+1) if (h, t) in y) == inH[h])
    for t in range(J+1, N+1): md.AddExactlyOne([y[h, t] for h in C if (h, t) in y])
    for d in range(1, J+1): md.AddExactlyOne([v for (h, t), v in y.items() if t-h == d])
    md.Add(y[J, J+1] == 1); md.Add(y[J+1, 2*J] == 1)
    reg = []
    for X in (x, y):
        for (h, c), v in X.items():
            nb = [X[k] for k in [(h+1, c+1), (h-1, c-1), (h+1, c-1), (h-1, c+1)] if k in X]
            if nb:
                r = md.NewBoolVar(""); md.AddImplication(r, v); md.AddBoolOr(nb).OnlyEnforceIf(r); reg.append(r)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    H = [c for c in C if s.Value(inH[c])]
    return H, sorted(k for k, v in x.items() if s.Value(v)), sorted(k for k, v in y.items() if s.Value(v)), s.ObjectiveValue(), r == cp_model.OPTIMAL
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for J in map(int, sys.argv[2:]):
        res = solve(J, secs)
        if not res: print(J, "none", flush=True); continue
        H, P, Q, obj, opt = res
        print(f"J={J} reg={obj} opt={opt} H={H}")
        print("  leaves:", " ".join(f"{h}-{c}({abs(h-c)})" for h, c in P))
        print("  slots: ", " ".join(f"{h}>{t}({t-h})" for h, t in Q), flush=True)
