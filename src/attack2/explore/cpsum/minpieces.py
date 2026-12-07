"""CP-SAT: solution of CP (n,q form) with fewest translation pieces (maximal runs of constant sigma(i)-i)."""
import sys
from ortools.sat.python import cp_model
from mind import target

def solve(n, q, tl=60, workers=2):
    T = target(n, q)
    M = cp_model.CpModel(); x = {}
    for i in range(1, n+1):
        for j in range(1, n+1):
            if i + j in T: x[i, j] = M.NewBoolVar("")
    for i in range(1, n+1): M.AddExactlyOne([x[i, j] for j in range(1, n+1) if (i, j) in x])
    for j in range(1, n+1): M.AddExactlyOne([x[i, j] for i in range(1, n+1) if (i, j) in x])
    for v in T: M.AddExactlyOne([b for (i, j), b in x.items() if i + j == v])
    # same[i] = 1 iff d(i) == d(i+1)
    same = []
    for i in range(1, n):
        s = M.NewBoolVar("")
        # s -> exists j: x[i,j] and x[i+1,j+1]
        prs = []
        for j in range(1, n):
            if (i, j) in x and (i+1, j+1) in x:
                p = M.NewBoolVar(""); M.AddImplication(p, x[i, j]); M.AddImplication(p, x[i+1, j+1]); prs.append(p)
        M.Add(sum(prs) >= s)
        same.append(s)
    M.Maximize(sum(same))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None, None
    sig = {i: j for (i, j), b in x.items() if S.Value(b)}
    return sig, (r == cp_model.OPTIMAL)

def pieces(sig):
    n = len(sig); out = []; i = 1
    while i <= n:
        d = sig[i]-i; j = i
        while j+1 <= n and sig[j+1]-(j+1) == d: j += 1
        out.append((i, j, d)); i = j+1
    return out

if __name__ == "__main__":
    n0, n1 = int(sys.argv[1]), int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 60
    for n in range(n0, n1+1):
        for q in range(2, (n+1)//2 + 1):
            sig, opt = solve(n, q, tl)
            P = pieces(sig)
            print(n, q, len(P), opt, ' '.join(f"[{a},{b}]{d:+d}" for a, b, d in P), flush=True)
