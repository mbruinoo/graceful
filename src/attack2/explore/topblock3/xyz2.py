"""XY core X=[m+1,m+n], Y=[c+1,c+n] (X_i -> Y_i sum, Y_j -> X_{n+1-j} difference) with free c;
rest by solver.  Loop over c for given (m, k, n)."""
import sys
sys.path.insert(0, "../topblock2")
from smooth2 import solve, runs
from check import check
def xy_legs(m, n, c):
    return [(m+i, c+i, '+') for i in range(1, n+1)] + [(c+j, m+n+1-j, '-') for j in range(1, n+1)]
if __name__ == "__main__":
    m, k, n0, n1 = map(int, sys.argv[1:5]); tm = int(sys.argv[5]) if len(sys.argv) > 5 else 30
    for n in range(n0, n1+1):
        for c in range(2*m+2*n, m+2*k-2*n+1):
            if m + c + 2*n > m + 2*k: break
            fixed = xy_legs(m, n, c)
            def extra(M, E, outer):
                for key in fixed:
                    if key not in E: M.Add(0 == 1); return
                    M.Add(E[key] == 1)
            r = solve(m, k, tm, extra=extra)
            if r is None: continue
            legs, val = r
            Z = [l for l in legs if l not in fixed]
            print(f"m={m} k={k} n={n} c={c} reg={val} Z:", "  ".join(runs(Z)), flush=True)
