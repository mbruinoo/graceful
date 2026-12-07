import sys
sys.dont_write_bytecode = True
from ladder import solve
m, h = int(sys.argv[1]), int(sys.argv[2]); tl=float(sys.argv[3])
def ex(M, p, q, a, b, c):
    for v in p + q + b + c: M.Add(v <= 4 * h)
    for v in a: M.Add(v > 4 * h)
st, vals, legs = solve(m, h, tl, ex)
print(m, h, st)
if vals:
    p, q, a, b, c = vals
    print("rungs s:p,q,f,g", [(m + j + 1, p[j], q[j], p[j]+m+j+1, q[j]+m+j+1) for j in range(2 * h)])
    print("uppers a,b,c", sorted(zip(a, b, c)))
