"""Fix the XY core (X=[m+1,m+n] -> Y_i=2m+2n+i by sum; Y_j -> X_{n+1-j} by difference)
and ask the solver for the rest (closed structure Z on the remaining cells), k = m + 2n.
Maximise arithmetic regularity of Z (smooth2 objective)."""
import sys
sys.path.insert(0, "../topblock2")
from smooth2 import solve, runs
from check import check

def xy_legs(m, n):
    c = 2*m + 2*n; L = []
    for i in range(1, n+1): L.append((m+i, c+i, '+'))
    for j in range(1, n+1): L.append((c+j, m+n+1-j, '-'))
    return L

if __name__ == "__main__":
    m = int(sys.argv[1]); tm = int(sys.argv[4]) if len(sys.argv) > 4 else 60
    for n in range(int(sys.argv[2]), int(sys.argv[3])+1):
        k = m + 2*n
        fixed = xy_legs(m, n)
        def extra(M, E, outer):
            for v, x, sg in fixed: M.Add(E[v, x, sg] == 1)
        r = solve(m, k, tm, extra=extra)
        if r is None: print(m, n, k, "none", flush=True); continue
        legs, val = r
        Z = [l for l in legs if l not in fixed]
        L = [(v + x if sg == '+' else v - x, v) for v, x, sg in legs]
        assert check(m, k, L) is True
        print(f"m={m} n={n} k={k} reg={val} Z:", "  ".join(runs(Z)), flush=True)
