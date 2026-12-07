import sys
sys.dont_write_bytecode = True
from ladder import solve
tl = float(sys.argv[1])
for m in (5, 9, 11):
    h = m + 2
    for dk in (0, -1, -2, -3):
        kap = m + dk
        def ex(M, p, q, a, b, c):
            for j in range(1, 2 * h + 1): M.Add(q[j - 1] == j + kap)
        st, vals, legs = solve(m, h, tl, ex, workers=4)
        print(m, "kap=m%+d" % dk, st, flush=True)
