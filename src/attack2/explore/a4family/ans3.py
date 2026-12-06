import sys, time
sys.path.insert(0, '../stems3')
from verify_core import verify
from model import solve, to_core
def setis(md, vars_, vals, J):
    # vars take exactly the given set of values
    for x in vars_: md.AddAllowedAssignments([x], [[a] for a in vals])
def H1(md, V, J):  # hubs J+1, J+3, ..., 3J-1 assigned to stems in order
    for i, v in enumerate(V): md.Add(v["b4"] == J+1+2*i)
def H2(md, V, J):  # hub set only
    setis(md, [v["b4"] for v in V], [J+1+2*i for i in range(J)], J)
def H3(md, V, J):  # hub set = [3J/2.., ] interval? hubs centred at 2J: [2J-(J-1)/2...]
    lo = 2*J - J//2
    vals = [x for x in range(lo, lo+J+1) if not (J % 2 == 0 and x == 2*J)][:J] if J % 2 == 0 else list(range(lo, lo+J))
    setis(md, [v["b4"] for v in V], vals, J)
def B2odd(md, V, J):
    setis(md, [v["b2"] for v in V], [2*i+1 for i in range(J)], J)
def U1even(md, V, J):
    setis(md, [v["u1"] for v in V], [2*i for i in range(J)], J)
def L4top(md, V, J):
    for v in V: md.Add(v["u3"] + v["b4"] >= 3*J)
def L3mid(md, V, J):
    for v in V: md.Add(v["u3"] + v["b2"] >= 2*J)
def sym(md, V, J):
    for a, b in zip(V, V[1:]): md.Add(a["u1"] < b["u1"])
ans = [globals()[a] for a in sys.argv[1].split('+')]
def comb(md, V, J):
    sym(md, V, J)
    for a in ans: a(md, V, J)
if H1 in ans: comb = lambda md, V, J: [a(md, V, J) for a in ans]
for J in range(int(sys.argv[2]), int(sys.argv[3])+1):
    t = time.time(); r = solve(J, comb, secs=float(sys.argv[4]))
    print(J, r if isinstance(r, str) else verify(to_core(J, r)), round(time.time()-t, 1), flush=True)
    if not isinstance(r, str) and len(sys.argv) > 5:
        for v in sorted(r, key=lambda v: v['u1']): print('   ', v)
