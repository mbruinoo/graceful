# bsoft.py: free model, objective = number of pairs equal to a slot of the shuffle blocks placed at
# (a_odd, a_even).  Shows how close the blocks can be kept.
import sys, json
from blocks import even_block, odd_block
from free import build
from ortools.sat.python import cp_model
from view import show as vshow

def run(J, ao, ae, secs, workers=4):
    k = (J - 1) // 2
    slots = odd_block(ao, k) + even_block(ae, k)
    def extra(md, y, q, Tv, Gv, J):
        md.Maximize(sum(y[s] for s in slots if s in y))
    md, y, q = build(J, G=2 * J, extra=extra)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    prs = sorted(s for s, v in y.items() if sv.Value(v))
    Q = [b for b, v in q.items() if sv.Value(v)][0]
    return prs, Q, sv.ObjectiveValue(), sv.StatusName(st), set(slots)

if __name__ == "__main__":
    J = int(sys.argv[1]); ao = int(sys.argv[2]); ae = int(sys.argv[3]); secs = float(sys.argv[4])
    prs, Q, ob, st, S = run(J, ao, ae, secs)
    print(J, ao, ae, "kept", ob, "of", len(S), st, "Q", Q)
    for p in prs:
        if p not in S: print("   other", p, "->", (p[0] + p[2], p[1] + p[2]))
    json.dump(dict(J=J, prs=prs, Q=Q), open(f"bsoft_{J}_{ao}_{ae}.json", "w"))
