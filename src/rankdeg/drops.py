"""Check the drop identities (ROBINHOOD.md section 2) on every shift-closed graph with M <= 8 (python3 drops.py 8):
   deg(v) - deg(v+1) = r(v)   - [edge (0, v+1) present]
   deg(v) - deg(v+1) = a(v+1) - [edge (v, M-1) absent]
r(v): diagonals whose top (removable) edge contains v.  a(v): diagonals whose next (addable) edge contains v."""
import sys, itertools
from explore import deg
for M in range(2, int(sys.argv[1]) + 1):
    n = 0
    for t in itertools.product(*[range(M - d + 1) for d in range(1, M)]):
        T = (None,) + t; b = deg(t, M)
        r = [0] * M; a = [0] * M
        for d in range(1, M):
            if T[d] >= 1: r[T[d] - 1] += 1; r[T[d] - 1 + d] += 1
            if T[d] + d <= M - 1: a[T[d]] += 1; a[T[d] + d] += 1
        for v in range(M - 1):
            e0 = 1 if (v + 1 <= M - 1 and T[v + 1] >= 1) else 0
            D = M - 1 - v; eabs = 1 if T[D] <= v else 0
            assert b[v] - b[v + 1] == r[v] - e0, (t, v)
            assert b[v] - b[v + 1] == a[v + 1] - eabs, (t, v)
        n += 1
    print(M, 'graphs checked', n)
