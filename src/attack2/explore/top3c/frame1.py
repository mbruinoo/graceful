import sys
sys.dont_write_bytecode = True
from ladder import solve
# frame: h=m+2 (m odd); q_j = j+h; A = [1,h]; piece R1: j=4..m+7: p_j = 6m+18-2j
def ex_for(m, h, r1=True):
    def ex(M, p, q, a, b, c):
        for j in range(1, 2 * h + 1): M.Add(q[j - 1] == j + h)
        for i in range(h): M.Add(a[i] == h - i)
        if r1:
            for j in range(4, m + 8): M.Add(p[j - 1] == 6 * m + 18 - 2 * j)
    return ex
R1 = False
for m in map(int, sys.argv[2:]):
    h = m + 2
    st, vals, legs = solve(m, h, float(sys.argv[1]), ex_for(m, h, R1), workers=4)
    print(m, st, flush=True)
    if vals:
        p, q, a, b, c = vals
        print(" p", p); print(" f", [p[j] + m + j + 1 for j in range(2 * h)]); print(" up", list(zip(a, b, c)))
