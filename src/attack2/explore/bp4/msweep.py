# msweep.py: place the 4 mirror blocks consecutively (in every order, starting at s, optional gaps)
# and maximise the number of block slots kept (free model, B = B0).
import sys, itertools, json
from mirrors import block, length
from free import build
from ortools.sat.python import cp_model

def run(J, layout, secs, workers=4):
    k = (J - 1) // 2
    slots = [s for kd, a in layout for s in block(kd, a, k)]
    def extra(md, y, q, Tv, Gv, J):
        md.Maximize(sum(y[s] for s in slots if s in y))
    md, y, q = build(J, G=2 * J, extra=extra)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    prs = sorted(s for s, v in y.items() if sv.Value(v))
    Q = [b for b, v in q.items() if sv.Value(v)][0]
    return prs, Q, sv.ObjectiveValue(), sv.StatusName(st), set(slots)

def layouts(k, starts, gaps):
    for order in itertools.permutations(["EB", "ES", "OP", "OM"]):
        for s in starts:
            for g in gaps:
                a = s; lay = []
                for i, kd in enumerate(order):
                    lay.append((kd, a)); a += length(kd, k) + (g[i] if i < 3 else 0)
                yield lay

if __name__ == "__main__":
    J = int(sys.argv[1]); k = (J - 1) // 2; secs = float(sys.argv[2])
    starts = [int(x) for x in sys.argv[3].split(",")]
    gaps = [(0, 0, 0)]
    res = []
    for lay in layouts(k, starts, gaps):
        prs, Q, ob, st, S = run(J, lay, secs)
        res.append((ob, lay, st, Q)); print(ob, lay, st, Q, flush=True)
    res.sort(key=lambda r: -r[0]); print("best", res[:5])
