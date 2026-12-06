# py_pair.py -- is P_y (py_plan.Py) compatible with the hubs and fixed leaves?  Free hubs get the remaining
# labels as leaves with the remaining differences (CP-SAT, Boolean).  Then full core + check_tree.
import sys, json
from ortools.sat.python import cp_model
from explore7 import hubs
from plan4 import fixed
from py_plan import Py, skolem
from check_tree import full_check


def pair(k, t):
    J = 8 * k; H = hubs(J, 2 * k); FL = fixed(k, with18=True)
    hubset = set(H.values()); P = set(Py(k))
    L = set(range(3 * J)) - hubset - P - set(FL.values())
    free = sorted(hubset - set(FL)); diffs = set(range(1, J + 1)) - {abs(FL[h] - h) for h in FL}
    if len(L) != len(free) or len(diffs) != len(free):
        return "count", None
    m = cp_model.CpModel(); X = {}
    for h in free:
        for f in L:
            if abs(f - h) in diffs:
                X[h, f] = m.NewBoolVar("")
    for h in free:
        m.AddExactlyOne([v for (a, b), v in X.items() if a == h])
    for f in L:
        m.AddExactlyOne([v for (a, b), v in X.items() if b == f])
    for d in diffs:
        m.AddExactlyOne([v for (a, b), v in X.items() if abs(a - b) == d])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    st = s.Solve(m)
    if st not in (2, 4):
        return s.StatusName(st), None
    F = dict(FL); F.update({a: b for (a, b), v in X.items() if s.Value(v)})
    return s.StatusName(st), F


if __name__ == "__main__":
    t = float(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        st, F = pair(k, t)
        print(k, "pair", st, flush=True)
        if not F:
            continue
        st2, sk = skolem(k, t, 1)
        if not sk:
            print(k, "skolem", st2); continue
        J = 8 * k; H = hubs(J, 2 * k)
        q1 = [((sk[d], d, H[d]), [(True, F[H[d]])], J + d) for d in range(1, J + 1)]
        q2 = [((sk[d], d, H[d]), [(True, F[H[d]]), (False, J + d)], J + d) for d in range(1, J + 1)]
        print(k, J, "q1:", full_check(q1, range(1, 21)), "q2:", full_check(q2, range(2, 21)), flush=True)
        open("certs_Py.jsonl", "a").write(json.dumps({"J": J, "k": k, "core_q2": q2}) + "\n")
        free = sorted((h, F[h], h - F[h]) for h in F if h not in fixed(k))
        print("  free pairs:", free)
