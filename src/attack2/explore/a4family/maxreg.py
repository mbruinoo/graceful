# q=1: maximise number of stems i following a fixed regular rule (u1,b2,u3,b4) = R(i,J); others free
import sys
from model import build, to_core
from check import hyp
from ortools.sat.python import cp_model
RULES = {
 'rev': lambda i, J: (i, 2*J-1-2*i, J+i, 3*J-1-2*i),
 'revb4': lambda i, J: (i, None, J+i, 3*J-1-2*i),
 'revb2': lambda i, J: (i, 2*J-1-2*i, J+i, None),
 'lay': lambda i, J: (i, None, J+i, None),
}
def run(J, rule, secs):
    md, V = build(J)
    R = RULES[rule]
    # candidate assignment: stem slot i in [0,J-1] may be "regular index" i
    reg = []
    for i, v in enumerate(V):
        b = md.NewBoolVar(""); reg.append(b)
        for key, val in zip(("u1", "b2", "u3", "b4"), R(i, J)):
            if val is not None: md.Add(v[key] == val).OnlyEnforceIf(b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    print(J, rule, s.StatusName(r), s.ObjectiveValue(), s.BestObjectiveBound(), flush=True)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [{k: s.Value(v[k]) for k in ("u1", "b2", "u3", "b4", "bf", "d")} for v in V]
        print(hyp(J, to_core(J, sol)["core"]))
        for i, v in enumerate(sol):
            print('  %s u1=%(u1)2d b2=%(b2)2d u3=%(u3)2d b4=%(b4)2d bf=%(bf)2d d=%(d)2d' % v % () if False else ('  ' + ('R' if s.Value(reg[i]) else 'h') + ' u1=%(u1)2d b2=%(b2)2d u3=%(u3)2d b4=%(b4)2d bf=%(bf)2d d=%(d)2d' % v + ' leaf %+d' % (v['bf']-v['b4'])))
J = int(sys.argv[1]); run(J, sys.argv[2], float(sys.argv[3]))
