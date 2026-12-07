import sys
sys.dont_write_bytecode = True
from reg import run
m, h, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
def ex(M, p, q, a, b, c):
    for i in range(h):
        I = h - i  # a sorted decreasing
        M.Add(a[i] == I); M.Add(b[i] == m + h + 2 * I)
        M.Add(c[i] == (h + I if I < h else 2 * m + 4 * h))
ob, vals = run(m, h, tl, ex)
print("m", m, "h", h, "obj", ob)
if vals:
    p, q, a, b, c = vals
    print(" p :", p); print(" q :", q)
    print(" f :", [p[j] + m + j + 1 for j in range(2 * h)])
    print(" g :", [q[j] + m + j + 1 for j in range(2 * h)])
