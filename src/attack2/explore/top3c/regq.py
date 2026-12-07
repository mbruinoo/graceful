import sys
sys.dont_write_bytecode = True
from reg import run
tl = float(sys.argv[1]); kd = int(sys.argv[2])
for m in map(int, sys.argv[3:]):
    h = m + 2; kap = kd
    def ex(M, p, q, a, b, c):
        for j in range(1, 2 * h + 1): M.Add(q[j - 1] == j + kap)
    ob, vals = run(m, h, tl, ex)
    print("m", m, "obj", ob, flush=True)
    if vals:
        p, q, a, b, c = vals
        print(" p:", p); print(" f:", [p[j] + m + j + 1 for j in range(2 * h)])
        print(" up:", sorted(zip(a, b, c)))
