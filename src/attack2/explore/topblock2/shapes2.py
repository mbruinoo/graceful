"""Shapes O = [m+1, m+p] u [m+p+g+1, m+p+g+q] (labels) with p+q = k: print (p,g,q,t)
for which a top block exists (t = top inner interval length)."""
import sys
from solve import solve
def shapes(m, k, time=5):
    n = 2*k; out = []
    for p in range(1, k+1):
        q = k - p
        for g in ([0] if q == 0 else range(1, n-k+1)):
            O = set(range(1, p+1)) | set(range(p+g+1, p+g+q+1))
            if max(O) > n: continue
            if max(O) + m > n-1: continue
            if (sum(O) + k*m - k*(2*k+1)) % 2: continue
            def ex(M, e, outer, O=O):
                for x in outer: M.Add(outer[x] == (1 if x in O else 0))
            r = solve(m, k, extra=ex, time=time)
            if r and r != "unknown":
                out.append(((p, g, q, n - (p+g+q)), r))
    return out
if __name__ == "__main__":
    m = int(sys.argv[1])
    for k in range(int(sys.argv[2]), int(sys.argv[3])+1):
        print(m, k, [s for s, r in shapes(m, k)]); sys.stdout.flush()
