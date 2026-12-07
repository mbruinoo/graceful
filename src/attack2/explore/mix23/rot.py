import sys
sys.dont_write_bytecode = True
from ladrank import solve
m, n = int(sys.argv[1]), int(sys.argv[2]); T=float(sys.argv[3])
def extra(md, t, f, g):
    for i in t:
        md.Add(t[i] == 2*n + ((2*i - 1) % n) + 1 if False else t[i] == 2*n + (2*i if 2*i <= n else 2*i - n))
st, t, f, g = solve(m, n, n, T, True, extra=extra)
print(st)
if t:
    print("f:", [(i, f[i], f[i]-i) for i in f])
    print("g:", [(j, g[j], g[j]-j) for j in g])
