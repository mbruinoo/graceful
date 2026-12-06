# layA.py -- the u-block layered skeleton for any even A = 2a (u_{2i+1} = iJ + c, b_{2i} = iJ + p_i(c) - c),
# one-sided q leaves at the bottom.  Used to validate the encoding on A = 4 (known feasible, Theorem 22.13)
# and to compare A = 6, 8.
import sys, os, json, time
from ortools.sat.python import cp_model
def solve(J, A, q, T=60, W=4):
    a = A // 2; B = (a + q) * J; s = q * J
    M = cp_model.CpModel()
    P = [[M.NewIntVar(0, J - 1, "") for c in range(J)] for i in range(a)]
    for p in P: M.AddAllDifferent(p)
    bot = []; hub = []
    for i in range(a):
        for c in range(J):
            v = M.NewIntVar(1, B, ""); M.Add(v == (i + 1) * J + P[i][c] - c); bot.append(v)
            if i == a - 1: hub.append(v)
    lv = [[M.NewIntVar(1, B, "") for _ in range(q)] for c in range(J)]; lens = []
    for c in range(J):
        for i in range(q - 1): M.Add(lv[c][i] < lv[c][i + 1])
        for x in lv[c]:
            d = M.NewIntVar(-B, B, ""); M.Add(d == hub[c] - x); L = M.NewIntVar(1, s, ""); M.AddAbsEquality(L, d); lens.append(L)
        bot += lv[c]
    M.AddAllDifferent(bot); M.AddAllDifferent(lens)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = W
    st = S.Solve(M)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(st), None
    core = []
    for c in range(J):
        path = []
        for i in range(a):
            path += [i * J + c, (i + 1) * J + S.Value(P[i][c]) - c]
        core.append([path, [[True, S.Value(x)] for x in lv[c]], s + 1 + c])
    return S.StatusName(st), {"J": J, "A": A, "q": q, "tau": a, "beta": a + q, "core": core}
if __name__ == "__main__":
    A, q, J0, J1, T = map(int, sys.argv[1:6]); W = int(os.environ.get("W", "4"))
    for J in range(J0, J1 + 1):
        t = time.time(); st, C = solve(J, A, q, T, W)
        print(A, q, J, st, round(time.time() - t, 1), flush=True)
        if C: print(json.dumps(C), flush=True)
