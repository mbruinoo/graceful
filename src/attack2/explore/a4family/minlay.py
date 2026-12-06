# minimise number of co-lengths outside their layer [(k-1)J, kJ-1]
import sys
from model import build, to_core
from check import hyp
from ortools.sat.python import cp_model
J = int(sys.argv[1]); secs = float(sys.argv[2])
md, V = build(J)
for a, b in zip(V, V[1:]): md.Add(a["u1"] < b["u1"])
viol = []
for v in V:
    for k in range(4):
        b = md.NewBoolVar(""); md.Add(v["co"][k] >= k*J).OnlyEnforceIf(b); md.Add(v["co"][k] <= k*J+J-1).OnlyEnforceIf(b)
        viol.append(b.Not())
md.Minimize(sum(viol))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
r = s.Solve(md)
print(J, s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound(), flush=True)
sol = [{k: s.Value(v[k]) for k in ("u1", "b2", "u3", "b4", "bf", "d")} for v in V]
print(hyp(J, to_core(J, sol)["core"]))
for v in sol:
    L = [v['u1'], v['u1']+v['b2'], v['b2']+v['u3'], v['u3']+v['b4']]
    print('   u1=%(u1)2d b2=%(b2)2d u3=%(u3)2d b4=%(b4)2d bf=%(bf)2d d=%(d)2d' % v, ' L=', L, ''.join('*' if not k*J <= L[k] < k*J+J else '.' for k in range(4)), 'leaf %+d' % (v['bf']-v['b4']))
