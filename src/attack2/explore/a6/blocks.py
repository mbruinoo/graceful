# blocks.py -- layered A=6 skeleton with tops in three blocks: u1 = c, u3 = J + sig(c), u5 = 2J + tau(c);
# co-lengths in six full layers kJ + p_k(c).  Then b2 = J + p1 - c, b4 = 2J + p3 - sig, b6 = 3J + p5 - tau,
# with p2 = p1 - c + sig and p4 = p3 - sig + tau permutations; delta = s + 1 + tau.  One-sided leaves (n = 0).
# (O) needs b4 > b2 and b6 > b4 (imposed).
import sys, os, json, time
from ortools.sat.python import cp_model
def solve(J, q, T=60, fix=None, W=4):
    B = (3 + q) * J; s = q * J
    M = cp_model.CpModel()
    P = {k: [M.NewIntVar(0, J - 1, k + str(c)) for c in range(J)] for k in ["p1", "p2", "p3", "p4", "p5", "sig", "tau"]}
    for k in P: M.AddAllDifferent(P[k])
    p1, p2, p3, p4, p5, sig, tau = (P[k] for k in ["p1", "p2", "p3", "p4", "p5", "sig", "tau"])
    bot = []; hub = []
    for c in range(J):
        M.Add(p2[c] == p1[c] - c + sig[c]); M.Add(p4[c] == p3[c] - sig[c] + tau[c])
        b2 = M.NewIntVar(1, B, ""); M.Add(b2 == J + p1[c] - c)
        b4 = M.NewIntVar(1, B, ""); M.Add(b4 == 2 * J + p3[c] - sig[c])
        b6 = M.NewIntVar(1, B, ""); M.Add(b6 == 3 * J + p5[c] - tau[c])
        M.Add(b4 > b2); M.Add(b6 > b4); bot += [b2, b4, b6]; hub.append(b6)
    lv = [[M.NewIntVar(1, B, "") for i in range(q)] for c in range(J)]
    lens = []
    for c in range(J):
        for i in range(q - 1): M.Add(lv[c][i] < lv[c][i + 1])
        for x in lv[c]:
            d = M.NewIntVar(-B, B, ""); M.Add(d == hub[c] - x); a = M.NewIntVar(1, s, ""); M.AddAbsEquality(a, d); lens.append(a)
        bot += lv[c]
    M.AddAllDifferent(bot); M.AddAllDifferent(lens)
    if fix: fix(M, P, J)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = W
    st = S.Solve(M)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(st), None
    v = lambda e: S.Value(e)
    core = []
    for c in range(J):
        path = [c, J + v(p1[c]) - c, J + v(sig[c]), 2 * J + v(p3[c]) - v(sig[c]), 2 * J + v(tau[c]), 3 * J + v(p5[c]) - v(tau[c])]
        core.append([path, [[True, v(x)] for x in lv[c]], s + 1 + v(tau[c])])
    return S.StatusName(st), {"J": J, "A": 6, "q": q, "tau": 3, "beta": 3 + q, "core": core}
if __name__ == "__main__":
    q = int(sys.argv[1]); T = float(sys.argv[4]); W = int(os.environ.get("W", "4"))
    for J in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        t = time.time(); st, C = solve(J, q, T, W=W)
        print(J, q, st, round(time.time() - t, 1), flush=True)
        if C:
            print(json.dumps(C), flush=True)
            with open("certs_A6.jsonl", "a") as f: f.write(json.dumps(C) + "\n")
