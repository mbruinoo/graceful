# Designs (sigma, S) maximising piecewise linearity of sigma.
import sys
from ortools.sat.python import cp_model
from design import design
def smooth_extra(m, x, n):
    sig = [None] + [m.NewIntVar(1, n, "") for _ in range(n)]
    for c in range(1, n+1):
        m.Add(sig[c] == sum(t * b for (cc, t, k), b in x.items() if cc == c))
    g = []
    for c in range(2, n):
        b = m.NewBoolVar(""); m.Add(sig[c+1] - sig[c] == sig[c] - sig[c-1]).OnlyEnforceIf(b); g.append(b)
    m.Maximize(sum(g))
def show(p, q, time=10):
    sig, S = design(p, q, time=time, extra=smooth_extra)
    n = p + q
    return sig, "".join("s" if c in S else "d" for c in range(1, n+1))
if __name__ == '__main__':
    q = int(sys.argv[1]); P = int(sys.argv[2])
    for p in range(0, P+1):
        sig, mark = show(p, q, float(sys.argv[3]) if len(sys.argv) > 3 else 10)
        print(p, q, sig, mark, flush=True)
