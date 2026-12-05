# CP-SAT: Skolem sequences of order J with every pair having exactly one end in the hub set H
# (default H = middle interval [k+1, k+J] for J = 2k+1). Objective: number of pairs that are nested with
# or parallel to another pair (regularity).
import sys
from ortools.sat.python import cp_model
def solve(J, H, secs=60, objective=True):
    md = cp_model.CpModel(); N = 2*J
    Hs = sorted(H); O = [c for c in range(1, N+1) if c not in H]
    # x[h,c] : hub h paired with outer cell c, allowed if 1 <= |h-c| <= J
    x = {}
    for h in Hs:
        for c in O:
            if 1 <= abs(h-c) <= J: x[h, c] = md.NewBoolVar("")
    for h in Hs: md.AddExactlyOne([x[h, c] for c in O if (h, c) in x])
    for c in O: md.AddExactlyOne([x[h, c] for h in Hs if (h, c) in x])
    for d in range(1, J+1): md.AddExactlyOne([v for (h, c), v in x.items() if abs(h-c) == d])
    reg = []
    if objective:
        for (h, c), v in x.items():
            nb = []
            s = 1 if c > h else -1
            for dh, dc in [(1, -s*0 + 1), (-1, -1), (1, -1), (-1, 1)]:
                k = (h+dh, c+dc)
                if k in x: nb.append(x[k])
            if nb:
                r = md.NewBoolVar(""); md.AddImplication(r, v); md.AddBoolOr(nb).OnlyEnforceIf(r); reg.append(r)
        md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None, r
    return sorted((h, c) for (h, c), v in x.items() if s.Value(v)), s.ObjectiveValue() if objective else 0
if __name__ == "__main__":
    J = int(sys.argv[1]); k = (J-1)//2; secs = float(sys.argv[2]) if len(sys.argv) > 2 else 30
    H = set(range(k+1, k+J+1))
    P, obj = solve(J, H, secs)
    print(J, obj, P if P is None else " ".join(f"{h}-{c}({abs(h-c)})" for h, c in P))
