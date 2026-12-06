# mixed.py -- u-block layered A=6 skeleton (as lay6.py) with n top (opposite) core leaves in total, any hubs.
import sys, time
from ortools.sat.python import cp_model
def solve(J, q, n, T=60, extra=None):
    B = (3 + q) * J - n; s = q * J - n
    M = cp_model.CpModel()
    P = {k: [M.NewIntVar(0, J - 1, k + str(c)) for c in range(J)] for k in "rwz"}
    for k in P: M.AddAllDifferent(P[k])
    bot = []; hub = []
    for k, nm in enumerate("rwz", 1):
        for c in range(J):
            v = M.NewIntVar(1, B, ""); M.Add(v == k * J + P[nm][c] - c); bot.append(v)
            if nm == "z": hub.append(v)
    lens = []; tops = []; cos = []; slots = []
    for c in range(J):
        for i in range(q):
            idx = c * q + i
            top = M.NewBoolVar(""); x = M.NewIntVar(1, B + q * J, ""); u = M.NewIntVar(-q * J, 3 * J + n - 1, "")
            M.Add(x == B + 1 + idx).OnlyEnforceIf(top); M.Add(x <= B).OnlyEnforceIf(top.Not())
            M.Add(u == -1 - idx).OnlyEnforceIf(top.Not()); M.Add(u >= 3 * J).OnlyEnforceIf(top)
            d = M.NewIntVar(-B, B, ""); M.Add(d == hub[c] - x)
            a = M.NewIntVar(0, B + q * J, ""); M.AddAbsEquality(a, d)
            L = M.NewIntVar(1, s + q * J, ""); M.Add(L == a).OnlyEnforceIf(top.Not()); M.Add(L <= s).OnlyEnforceIf(top.Not())
            M.Add(L == s + 1 + idx).OnlyEnforceIf(top)
            co = M.NewIntVar(-10 * J * q, 6 * J + n - 1, "")
            M.Add(co == u + hub[c]).OnlyEnforceIf(top); M.Add(co >= 6 * J).OnlyEnforceIf(top)
            M.Add(co == -1 - idx).OnlyEnforceIf(top.Not())
            bot.append(x); lens.append(L); tops.append(u); cos.append(co); slots.append((top, x, u))
        for i in range(q - 1):  # symmetry: bottoms first, increasing
            M.Add(slots[c * q + i][1] < slots[c * q + i + 1][1])
    M.Add(sum(t for t, _, _ in slots) == n)
    M.AddAllDifferent(bot); M.AddAllDifferent(lens); M.AddAllDifferent(tops); M.AddAllDifferent(cos)
    if extra: extra(M, P, J)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = int(__import__("os").environ.get("W", "4"))
    st = S.Solve(M)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(st), None
    sol = {k: [S.Value(v) for v in P[k]] for k in P}
    sol["leaves"] = [[(bool(S.Value(slots[c*q+i][0])), S.Value(slots[c*q+i][2]) if S.Value(slots[c*q+i][0]) else S.Value(slots[c*q+i][1])) for i in range(q)] for c in range(J)]
    return S.StatusName(st), sol
def to_core(J, q, n, sol):
    s = q * J - n; core = []
    for c in range(J):
        path = [c, J + sol["r"][c] - c, J + c, 2 * J + sol["w"][c] - c, 2 * J + c, 3 * J + sol["z"][c] - c]
        core.append([path, [[not top, v] for top, v in sol["leaves"][c]], s + 1 + c])
    T = 3 * J + n
    return {"J": J, "A": 6, "q": q, "tau": T / J, "beta": (6 + q) - T / J, "core": core}
if __name__ == "__main__":
    q = int(sys.argv[1]); J0, J1 = int(sys.argv[2]), int(sys.argv[3]); T = float(sys.argv[4])
    for J in range(J0, J1 + 1):
        for n in range(0, J * q + 1):
            t = time.time(); st, sol = solve(J, q, n, T)
            print(J, q, n, st, round(time.time() - t, 1), flush=True)
