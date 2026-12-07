import sys
sys.dont_write_bytecode = True
from ladder import solve
# ansatz: q_j = 2j + g0 for j >= j0 (j 1-based), g0 free in a small range
m, h, j0, tl = map(int, sys.argv[1:5])
for g0 in range(-12, 8):
    def ex(M, p, q, a, b, c):
        for j in range(j0, 2 * h + 1): M.Add(q[j - 1] == 2 * j + g0)
    st, vals, legs = solve(m, h, tl, ex, workers=2)
    if st != "UNSAT": print(m, h, j0, g0, st, vals, flush=True)
