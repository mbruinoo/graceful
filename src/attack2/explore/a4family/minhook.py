# minimise the number of stems with u1 >= J (how far from u1 = [0,J-1])
import sys, time
sys.path.insert(0, '../stems3')
from verify_core import verify
from model import build, to_core
from ortools.sat.python import cp_model
J = int(sys.argv[1]); secs = float(sys.argv[2])
md, V = build(J)
for a, b in zip(V, V[1:]): md.Add(a["u1"] < b["u1"])
bs = []
for v in V:
    x = md.NewBoolVar(""); md.Add(v["u1"] >= J).OnlyEnforceIf(x); md.Add(v["u1"] < J).OnlyEnforceIf(x.Not()); bs.append(x)
md.Minimize(sum(bs))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
r = s.Solve(md)
print(J, s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound())
sol = [{k: s.Value(v[k]) for k in ("u1", "b2", "u3", "b4", "bf", "d")} for v in V]
print(verify(to_core(J, sol)))
for v in sol: print('   u1=%(u1)2d b2=%(b2)2d u3=%(u3)2d b4=%(b4)2d bf=%(bf)2d d=%(d)2d' % v)
