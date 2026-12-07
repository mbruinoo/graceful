"""Sum permutations maximising regularity with general runs: i -> s continues to i+d -> s+e,
(d,e) in STEPS.  Greedy decomposition into runs for display."""
import sys
from ortools.sat.python import cp_model
from corecp import target
STEPS = [(1, 1), (2, 2), (2, 1), (1, 2), (2, -1), (1, -2)]
def solve(n, sums, time=30, steps=STEPS):
    M = cp_model.CpModel()
    x = {(i, j): M.NewBoolVar("") for i in range(1, n+1) for j in range(1, n+1) if i + j in sums}
    for i in range(1, n+1): M.AddExactlyOne([x[i, j] for j in range(1, n+1) if (i, j) in x])
    for j in range(1, n+1): M.AddExactlyOne([x[i, j] for i in range(1, n+1) if (i, j) in x])
    for s in sums: M.AddExactlyOne([v for (i, j), v in x.items() if i + j == s])
    cont = []
    for (i, j), v in x.items():
        cs = []
        for d, e in steps:
            if (i+d, j+e) in x:
                z = M.NewBoolVar(""); M.AddImplication(z, v); M.AddImplication(z, x[i+d, j+e]); cs.append(z)
        if cs: M.AddAtMostOne(cs); cont += cs
    M.Maximize(sum(cont))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 8
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return {i: j for (i, j), v in x.items() if S.Value(v)}
def runs(sig, steps=STEPS):
    used = set(); out = []
    for i in sorted(sig):
        if i in used: continue
        best = [i]; bd = None
        for d, e in steps:
            seq = [i]
            while seq[-1] + d in sig and seq[-1] + d not in used and sig[seq[-1]+d] == sig[seq[-1]] + e: seq.append(seq[-1]+d)
            if len(seq) > len(best): best, bd = seq, (d, e)
        used.update(best)
        out.append(f"{best[0]}->{sig[best[0]]}" if bd is None else f"[{best[0]}..{best[-1]}:{bd[0]}]->[{sig[best[0]]}..{sig[best[-1]]}:{bd[1]}]")
    return out
if __name__ == "__main__":
    for h in range(int(sys.argv[2]), int(sys.argv[3])+1):
        t = eval(sys.argv[1], {"h": h})
        if not 1 <= t <= h+1: continue
        n, T = target(h, t); sig = solve(n, T, int(sys.argv[4]) if len(sys.argv) > 4 else 20)
        r = runs(sig)
        print(f"h={h} t={t} n={n} nruns={len(r)}:", "  ".join(r), flush=True)
