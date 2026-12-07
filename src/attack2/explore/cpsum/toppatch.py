"""Fix the S1 slide on [1, n-K]; let CP-SAT finish the top with fewest translation pieces."""
import sys
from ortools.sat.python import cp_model
from mind import target
from s1 import slide_low
from minpieces import pieces

def solve(n, q, K, tl=60):
    T = target(n, q); base = slide_low(n, q)
    M = cp_model.CpModel(); x = {}
    for i in range(1, n+1):
        for j in range(1, n+1):
            if i + j in T and (i > n-K or base[i] == j): x[i, j] = M.NewBoolVar("")
    for i in range(1, n+1): M.AddExactlyOne([x[i, j] for j in range(1, n+1) if (i, j) in x])
    for j in range(1, n+1): M.AddExactlyOne([x[i, j] for i in range(1, n+1) if (i, j) in x])
    for v in T: M.AddExactlyOne([b for (i, j), b in x.items() if i + j == v])
    same = []
    for i in range(n-K, n):
        s = M.NewBoolVar(""); prs = []
        for j in range(1, n):
            if (i, j) in x and (i+1, j+1) in x:
                p = M.NewBoolVar(""); M.AddImplication(p, x[i, j]); M.AddImplication(p, x[i+1, j+1]); prs.append(p)
        M.Add(sum(prs) >= s); same.append(s)
    M.Maximize(sum(same))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 2
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return {i: j for (i, j), b in x.items() if S.Value(b)}

if __name__ == "__main__":
    q = int(sys.argv[1]); m = int(sys.argv[2]); Kf = float(sys.argv[3])
    Q, e = q//2, q % 2; r = 2*Q-1+2*e; p = Q+r; K = int(Kf*p)
    for j in range(p):
        n = m*p + j
        sig = solve(n, q, K)
        if sig is None: print(n, q, j, "NONE", flush=True); continue
        P = [t for t in pieces(sig) if t[1] > n - K - p]
        print(n, q, j, ' '.join(f"[{a},{b}]{d:+d}" for a, b, d in P), flush=True)
