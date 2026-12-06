# frame5.py: test a frame template (long pairs and Q as expressions in k, J = 2k or 2k+1) at several J,
# all other pairs dominoes (bp4 frame.py, generalised).  usage:
#   python3 frame5.py "J1,J2,.." "[(6,8,-6),(7,k+5,k-3),(k+4,4*k-4,-(k-2))]" "4*k-5" secs
import sys, json
from free import build
from ortools.sat.python import cp_model


def solve_frame(J, frame, Q, secs, workers=4):
    fs = {(b, l) for b, l, t in frame}
    def extra(md, y, q, Tv, Gv, J):
        for (b, l, t), v in y.items():
            if l - b > 1 and (b, l) not in fs: md.Add(v == 0)
    try:
        md, y, q = build(J, G=2 * J, Q=Q, fix=frame, extra=extra)
    except KeyError as e:
        return "BADFRAME", None
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), None
    return sv.StatusName(st), sorted(s for s, v in y.items() if sv.Value(v))


if __name__ == "__main__":
    Js = [int(a) for a in sys.argv[1].split(",")]
    for J in Js:
        k = J // 2 if J % 2 == 0 else (J - 1) // 2
        frame = eval(sys.argv[2], {"k": k}); Q = eval(sys.argv[3], {"k": k})
        st, prs = solve_frame(J, frame, Q, float(sys.argv[4]))
        print(J, k, frame, Q, st, flush=True)
        if prs and len(sys.argv) > 5: json.dump(dict(J=J, prs=prs, Q=Q), open(f"{sys.argv[5]}_{J}.json", "w"))
