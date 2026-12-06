import sys, time
from model2 import solve, to_core
from check import hyp
def lay(md, V, J):
    for i, v in enumerate(V):
        md.Add(v["u1"] == i)
        for k in range(1, 4):
            md.Add(v["co"][k] >= k*J); md.Add(v["co"][k] <= k*J + J - 1)
def u1only(md, V, J):
    for i, v in enumerate(V): md.Add(v["u1"] == i)
ans = globals()[sys.argv[1]]
for J in range(int(sys.argv[2]), int(sys.argv[3])+1):
    t = time.time(); r = solve(J, ans, secs=float(sys.argv[4]))
    print(J, r if isinstance(r, str) else hyp(J, to_core(r)), round(time.time()-t,1), flush=True)
    if not isinstance(r, str) and len(sys.argv) > 5:
        for v in r: print('   ', v)
