"""Permutations sigma of [1,n] with prescribed set of sums i+sigma(i), minimising the
number of translation pieces (breaks where sigma(i+1) != sigma(i)+1)."""
import sys
from ortools.sat.python import cp_model
def solve(n, sums, time=30):
    M = cp_model.CpModel()
    x = {(i, j): M.NewBoolVar("") for i in range(1, n+1) for j in range(1, n+1) if i + j in sums}
    for i in range(1, n+1): M.AddExactlyOne([x[i, j] for j in range(1, n+1) if (i, j) in x])
    for j in range(1, n+1): M.AddExactlyOne([x[i, j] for i in range(1, n+1) if (i, j) in x])
    for s in sums: M.AddExactlyOne([v for (i, j), v in x.items() if i + j == s])
    cont = []
    for (i, j), v in x.items():
        if (i+1, j+1) in x:
            z = M.NewBoolVar(""); M.AddImplication(z, v); M.AddImplication(z, x[i+1, j+1]); cont.append(z)
    M.Maximize(sum(cont))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 8
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    sig = {i: j for (i, j), v in x.items() if S.Value(v)}
    return sig
def pieces(sig):
    n = len(sig); out = []; a = 1
    for i in range(1, n+1):
        if i == n or sig[i+1] != sig[i] + 1:
            out.append((a, i, sig[a] - a)); a = i+1
    return out
if __name__ == "__main__":
    for m in range(int(sys.argv[1]), int(sys.argv[2])+1):
        n = 2*m - 1
        sums = set(range(m, 3*m+1)) - {2*m-1, 2*m+1}
        sig = solve(n, sums)
        print(m, None if sig is None else " ".join(f"[{a},{b}]{c:+d}" for a, b, c in pieces(sig)), flush=True)
