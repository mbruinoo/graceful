import sys
sys.dont_write_bytecode = True
from ladder import solve
# q_j = j + kap for all j; scan kap
m, h, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
for kap in range(0, 4 * h):
    def ex(M, p, q, a, b, c):
        for j in range(1, 2 * h + 1): M.Add(q[j - 1] == j + kap)
    st, vals, legs = solve(m, h, tl, ex, workers=4)
    print(kap, st, flush=True)
