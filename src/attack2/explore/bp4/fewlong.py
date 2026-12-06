# fewlong.py: free model with at most R non-domino pairs (other than (6,.)), optional objective.
import sys, json
from free import build, show
from ortools.sat.python import cp_model
from view import show as vshow
J = int(sys.argv[1]); R = int(sys.argv[2]); secs = float(sys.argv[3])
def extra(md, y, q, Tv, Gv, J):
    md.Add(sum(v for (b, l, t), v in y.items() if l - b > 1 and b != 6) <= R)
md, y, q = build(J, G=2 * J, extra=extra)
sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 4
st = sv.Solve(md); print(J, R, sv.StatusName(st), round(sv.WallTime(), 1))
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    prs = sorted(s for s, v in y.items() if sv.Value(v)); Q = [b for b, v in q.items() if sv.Value(v)][0]
    json.dump(dict(J=J, prs=prs, Q=Q), open(f"few_{J}_{R}.json", "w"))
    print("Q", Q)
    for b, l, t in prs: print((b, l, t), "->", (b + t, l + t), "g", l - b)
