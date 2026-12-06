# fix u1 = [0,J-1]\{x} u {y} (stem i has u1 = U[i]); minimise #stems violating a rule var == f(i, J)
import sys
sys.path.insert(0, '../stems3')
from verify_core import verify
from model import build, to_core
from ortools.sat.python import cp_model
J, x, y, secs = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
rules = sys.argv[5:]   # each "var:expr" with expr in i, J, u1
U = sorted(set(range(J)) - {x} | {y})
md, V = build(J)
for i, v in enumerate(V): md.Add(v["u1"] == U[i])
viol = []
for rr in rules:
    var, ex = rr.split(':')
    for i, v in enumerate(V):
        val = eval(ex, dict(i=i, J=J, u1=U[i]))
        b = md.NewBoolVar(""); md.Add(eval(var.replace('u1','v["u1"]').replace('u3','v["u3"]').replace('b2','v["b2"]').replace('b4','v["b4"]').replace('bf','v["bf"]').replace('d','v["d"]') if False else 'v["%s"]' % var if var in v else var, dict(v=v)) == val).OnlyEnforceIf(b); viol.append(b.Not())
md.Minimize(sum(viol))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
r = s.Solve(md)
print(J, x, y, s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound())
if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    sol = [{k: s.Value(v[k]) for k in ("u1", "b2", "u3", "b4", "bf", "d")} for v in V]
    print(verify(to_core(J, sol)))
    for v in sol: print('   u1=%(u1)2d b2=%(b2)2d u3=%(u3)2d b4=%(b4)2d bf=%(bf)2d d=%(d)2d' % v, ' L2=%d L3=%d L4=%d' % (v['u1']+v['b2'], v['b2']+v['u3'], v['u3']+v['b4']))
