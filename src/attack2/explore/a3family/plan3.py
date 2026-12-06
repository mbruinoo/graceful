# plan3.py -- J = 8k, hub family a = 2k, leaves of H1 and H3 fixed by reflections (plan2 L13);
# maximise nested structure: p_{d+2} = p_d - 1 (Skolem reflection) and f(h+1) = f(h) -/+ 1, f(h+2) = f(h) -/+ 2 on H2.
import sys
from ortools.sat.python import cp_model
from explore7 import hubs
import plan2
plan2.MODE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].isdigit() else "L13"


def run(k, t):
    J = 8 * k
    H = hubs(J, 2 * k)
    hub_of = {H[d]: d for d in H}
    FL = plan2.fixed_leaves(k)
    m = cp_model.CpModel()
    D = range(1, J + 1)
    p = {d: m.NewIntVar(0, 2 * J - 1 - d, "") for d in D}
    f = {d: (m.NewConstant(FL[H[d]]) if H[d] in FL else m.NewIntVar(0, 3 * J - 1, "")) for d in D}
    m.AddAllDifferent([p[d] for d in D] + [m.NewConstant(H[d]) for d in D] + [f[d] for d in D])
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    lam = []
    for d in D:
        m.Add(p[d] < H[d])
        x = m.NewIntVar(1, J, ""); m.AddAbsEquality(x, f[d] - H[d]); lam.append(x)
    m.AddAllDifferent(lam)
    reg = []
    for d in range(1, J - 1):
        b = m.NewBoolVar(""); m.Add(p[d + 2] == p[d] - 1).OnlyEnforceIf(b); reg.append(b)
    H2 = [h for h in sorted(hub_of) if h not in FL]
    for h in H2:
        for step in (1, 2):
            if h + step in hub_of and h + step not in FL:
                for c in (-step, step):
                    b = m.NewBoolVar(""); m.Add(f[hub_of[h + step]] == f[hub_of[h]] + c).OnlyEnforceIf(b); reg.append(b)
    m.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    r = s.Solve(m)
    print(k, s.StatusName(r), s.ObjectiveValue() if r in (2, 4) else None, s.BestObjectiveBound() if r in (2,4) else None)
    if r in (2, 4):
        print("  p by d:", " ".join(f"{d}:{s.Value(p[d])}" for d in D))
        print("  H2 leaves:", " ".join(f"{h}:{s.Value(f[hub_of[h]])}" for h in H2))


for k in [int(a) for a in sys.argv[2:] if a.isdigit()]:
    run(k, float(sys.argv[1]))
