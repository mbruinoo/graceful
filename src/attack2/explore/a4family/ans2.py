import sys, time
sys.path.insert(0, '../stems3')
from verify_core import verify
from model import solve, to_core
def T1(md, V, J):
    for i, v in enumerate(V): md.Add(v["u1"] == 2*i); md.Add(v["u3"] == 2*i+1)
def T3(md, V, J):
    for i, v in enumerate(V):
        md.Add(v["u3"] == v["u1"] + 2)
def T4(md, V, J):  # u3 - u1 = J? no: u1 in evens
    for i, v in enumerate(V): md.Add(v["u1"] == 2*i)
ans = dict(T1=T1, T3=T3, T4=T4)[sys.argv[1]]
for J in range(int(sys.argv[2]), int(sys.argv[3])+1):
    t = time.time(); r = solve(J, ans, secs=float(sys.argv[4]))
    print(J, r if isinstance(r, str) else verify(to_core(J, r)), round(time.time()-t, 1), flush=True)
    if not isinstance(r, str) and len(sys.argv) > 5:
        for v in sorted(r, key=lambda v: v['u1']): print('   ', v)
