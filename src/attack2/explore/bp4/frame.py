# frame.py: fix a frame (few long pairs + Q), all other pairs dominoes; solve the domino assignment.
import sys, json
from free import build
from ortools.sat.python import cp_model
def solve_frame(J, frame, Q, secs, workers=4, obj=None):
    def extra(md, y, q, Tv, Gv, J):
        fs = {(b, l) for b, l, t in frame}
        for (b, l, t), v in y.items():
            if l - b > 1 and (b, l) not in fs: md.Add(v == 0)
        if obj: obj(md, y, J)
    md, y, q = build(J, G=2 * J, Q=Q, fix=frame, extra=extra)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), None
    return sv.StatusName(st), sorted(s for s, v in y.items() if sv.Value(v))
if __name__ == "__main__":
    for J in [int(a) for a in sys.argv[1].split(",")]:
        k = (J - 1) // 2; Q = 3 * k + 4
        frame = [(6, 8, -6), (7, k + 7, k - 5), (k + 6, Q + 1, -(k - 4))]
        st, prs = solve_frame(J, frame, Q, float(sys.argv[2]))
        print(J, st, flush=True)
        if prs: json.dump(dict(J=J, prs=prs, Q=Q), open(f"frame_{J}.json", "w"))
