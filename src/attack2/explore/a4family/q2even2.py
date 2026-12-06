import sys, time
from model2 import solve, to_core
from check import hyp
def lay_w(md, V, J):
    for i, v in enumerate(V):
        md.Add(v["u1"] == i); md.Add(v["u3"] == J + i); md.Add(v["b2"] == 2*J-1-2*i)
        for k in range(1, 4):
            md.Add(v["co"][k] >= k*J); md.Add(v["co"][k] <= k*J + J - 1)
for J in map(int, sys.argv[2:]):
    t = time.time(); r = solve(J, lay_w, secs=float(sys.argv[1]))
    print(J, r if isinstance(r, str) else hyp(J, to_core(r)), round(time.time()-t,1), flush=True)
    if not isinstance(r, str):
        print('  H ', sorted(v['b4'] for v in r), ' D2', sorted(v['b4']-2*J for v in r))
        for v in sorted(r, key=lambda v: v['b4']): print('    hub', v['b4'], 'leaves', v['f1'], v['f2'], 'len', v['f1']-v['b4'], v['f2']-v['b4'])
