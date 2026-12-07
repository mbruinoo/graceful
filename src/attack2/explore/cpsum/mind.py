"""CP-SAT: solution of CP in (n,q) form with the fewest distinct displacements d = sigma(i)-i."""
import sys
from ortools.sat.python import cp_model

def target(n, q):
    T = {v for v in range(q+1, 2*n+2-q) if v % 2 == 0}
    T |= {v for v in range(q+1, 2*q+1) if v % 2}
    T |= {v for v in range(2*n+2-2*q, 2*n+2-q) if v % 2}
    return T

def solve(n, q, tl=60, mind=True, forbid=(), extra=None):
    T = target(n, q); assert len(T) == n
    M = cp_model.CpModel(); x = {}
    for i in range(1, n+1):
        for j in range(1, n+1):
            if i + j in T: x[i, j] = M.NewBoolVar("")
    for i in range(1, n+1): M.AddExactlyOne([x[i, j] for j in range(1, n+1) if (i, j) in x])
    for j in range(1, n+1): M.AddExactlyOne([x[i, j] for i in range(1, n+1) if (i, j) in x])
    for v in T: M.AddExactlyOne([b for (i, j), b in x.items() if i + j == v])
    if mind:
        y = {d: M.NewBoolVar("") for d in range(-n, n+1)}
        for (i, j), b in x.items(): M.AddImplication(b, y[j-i])
        M.Minimize(sum(y.values()))
    if extra: extra(M, x, n)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 2
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None, None
    sig = {i: j for (i, j), b in x.items() if S.Value(b)}
    return sig, (r == cp_model.OPTIMAL)

if __name__ == "__main__":
    n0, n1 = int(sys.argv[1]), int(sys.argv[2])
    for n in range(n0, n1+1):
        for q in range(0, (n+1)//2 + 1):
            sig, opt = solve(n, q, 30)
            ds = sorted(set(sig[i]-i for i in sig))
            print(n, q, len(ds), opt, ds, ''.join(f"{sig[i]-i:+d}," for i in range(1, n+1)), flush=True)
