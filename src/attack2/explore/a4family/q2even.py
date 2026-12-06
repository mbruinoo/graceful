import sys, time
from model2 import solve, to_core
from check import hyp
def lay_w(md, V, J):
    for i, v in enumerate(V):
        md.Add(v["u1"] == i); md.Add(v["u3"] == J + i)
        for k in range(1, 4):
            md.Add(v["co"][k] >= k*J); md.Add(v["co"][k] <= k*J + J - 1)
for J in map(int, sys.argv[2:]):
    t = time.time(); r = solve(J, lay_w, secs=float(sys.argv[1]))
    print(J, r if isinstance(r, str) else hyp(J, to_core(r)), round(time.time()-t,1), flush=True)
    if not isinstance(r, str):
        print('  B2', sorted(v['b2'] for v in r)); print('  H ', sorted(v['b4'] for v in r))
        print('  sigma', [v['u1']+v['b2']-J for v in r], ' tau', [v['u3']+v['b4']-3*J for v in r])
