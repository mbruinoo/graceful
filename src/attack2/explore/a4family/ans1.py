import sys, time
sys.path.insert(0, '../stems3')
from verify_core import verify
from model import solve, to_core
def A1(md, V, J):
    for i, v in enumerate(V): md.Add(v["u1"] == i)
def A3(md, V, J):
    for i, v in enumerate(V): md.Add(v["u1"] == i); md.Add(v["u3"] == i + J)
def A2(md, V, J):  # L1,L2 in [0,2J-1]
    for i, v in enumerate(V): md.Add(v["u1"] == i); md.Add(v["u1"] + v["b2"] <= 2*J-1)
ans = dict(A0=None, A1=A1, A2=A2, A3=A3)[sys.argv[1]]
for J in range(int(sys.argv[2]), int(sys.argv[3])+1):
    t = time.time(); r = solve(J, ans, secs=float(sys.argv[4]))
    print(J, r if isinstance(r, str) else verify(to_core(J, r)), round(time.time()-t, 1), flush=True)
