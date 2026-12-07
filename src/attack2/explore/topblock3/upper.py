"""Upper regime t = m+1+a (0<=a<=m): P = [1,a] U {a+1, a+3, ..., 2m+1-a} U [2m+2-a, 2m+1].
Find regular solutions of G1 and G2 (max number of i with partner(i+1) = partner(i) +- 1 or +-2)."""
import sys
from ortools.sat.python import cp_model
STEPS = [(1, 1), (1, -1), (1, 2), (1, -2), (2, 1), (2, -1), (2, 2), (2, -2)]
def P_up(m, a):
    return sorted(set(range(1, a+1)) | set(range(a+1, 2*m+2-a, 2)) | set(range(2*m+2-a, 2*m+2)))
def regmatch(A, Bs, op, target, allow=lambda a, b: True, time=20, steps=STEPS):
    M = cp_model.CpModel(); x = {}
    for a in A:
        for b in Bs:
            if op(a, b) in target and allow(a, b): x[a, b] = M.NewBoolVar("")
    for a in A: M.AddExactlyOne([v for (p, q), v in x.items() if p == a])
    for b in Bs: M.AddExactlyOne([v for (p, q), v in x.items() if q == b])
    for s in target: M.AddExactlyOne([v for (p, q), v in x.items() if op(p, q) == s])
    cont = []
    for (p, q), v in x.items():
        cs = []
        for d, e in steps:
            w = x.get((p+d, q+e))
            if w is not None:
                z = M.NewBoolVar(""); M.AddImplication(z, v); M.AddImplication(z, w); cs.append(z)
        if cs: M.AddAtMostOne(cs); cont += cs
    M.Maximize(sum(cont))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 4
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return {p: q for (p, q), v in x.items() if S.Value(v)}
def runs(f, steps=STEPS):
    used = set(); out = []
    for i in sorted(f):
        if i in used: continue
        best = [i]; bd = None
        for d, e in steps:
            seq = [i]
            while seq[-1] + d in f and seq[-1] + d not in used and f[seq[-1]+d] == f[seq[-1]] + e: seq.append(seq[-1]+d)
            if len(seq) > len(best): best, bd = seq, (d, e)
        used.update(best)
        out.append(f"{best[0]}->{f[best[0]]}" if bd is None else f"[{best[0]}..{best[-1]}:{bd[0]}]->[{f[best[0]]}..{f[best[-1]]}:{bd[1]}]")
    return out
if __name__ == "__main__":
    m = int(sys.argv[1])
    for a in range(int(sys.argv[2]), int(sys.argv[3])+1):
        t = m + 1 + a; P = P_up(m, a)
        f = regmatch(list(range(1, t+1)), P, lambda i, e: i + e, set(range(m+2, m+2+t)))
        g = regmatch(P, list(range(1, t+1)), lambda e, j: e - j, set(range(m+1-t, m+1)), allow=lambda e, j: 2*j < m+1+t+e)
        print(f"m={m} a={a} t={t} G1:", "  ".join(runs(f)) if f else None)
        print(f"            G2:", "  ".join(runs(g)) if g else None, flush=True)
