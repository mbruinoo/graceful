# Is F(p,q) realisable with 2P_p placed on the even positions of [1,4p] (shuffle), rest an odd-jump permutation?
import sys
from ortools.sat.python import cp_model
from collections import Counter
def shuffle(b): return [2*x if x <= b else 2*x - 2*b - 1 for x in range(1, 2*b + 1)]
def solve(p, q, time=30, invol=False):
    D = 2*(p+q)
    fixed = {}
    sh = shuffle(p)
    for y in range(1, 2*p+1): fixed[2*y] = 2*sh[y-1]
    S = [x for x in range(1, D+1) if x not in fixed]
    vals = [s*(2*i-1) for i in range(1, q+1) for s in (1, -1)]
    M = cp_model.CpModel(); x = {}
    for a in S:
        for v in vals:
            b = a+v
            if 1 <= b <= D and b not in fixed: x[a, v] = M.NewBoolVar("")
    for a in S: M.AddExactlyOne([x[k] for k in x if k[0] == a])
    for b in S: M.AddExactlyOne([x[k] for k in x if k[0]+k[1] == b])
    for v in vals: M.AddExactlyOne([x[k] for k in x if k[1] == v])
    if invol:
        for (a, v), bv in x.items():
            if (a+v, -v) in x: M.Add(bv == x[a+v, -v])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 4
    st = s.Solve(M)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        rho = [0]*(D+1)
        for k, v in fixed.items(): rho[k] = v
        for (a, v), bv in x.items():
            if s.Value(bv): rho[a] = a+v
        J = Counter(rho[i]-i for i in range(1, D+1))
        assert J == Counter([s*2*i for i in range(1, p+1) for s in (1, -1)] + vals)
        return rho[1:]
    return s.StatusName(st)
if __name__ == "__main__":
    for tok in sys.argv[1:]:
        p, q = map(int, tok.split(","))
        print(p, q, solve(p, q), flush=True)
