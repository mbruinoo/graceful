# skblocks.py -- block-level (reflection blocks, parameters affine in k) Skolem sequences of order J = 8k + r on [0, 2J-1].
# Block (x, g, L): pairs (x-1-j, x+g+j), j = 0..L-1, differences g+1+2j.  Parity class of (g+1) must not depend on k: g = gA + 2*gB*k.
import sys
from ortools.sat.python import cp_model


def build(ks, r, nb, extra=None, R=12, LBmax=4):
    m = cp_model.CpModel()
    B = []
    for i in range(nb):
        B.append(dict(xA=m.NewIntVar(-40, 40 + 2 * r, ""), xB=m.NewIntVar(-R, R, ""),
                      gA=m.NewIntVar(-40, 40, ""), gB=m.NewIntVar(-R, R, ""),
                      LA=m.NewIntVar(-6, 6, ""), LB=m.NewIntVar(0, LBmax, ""), c=m.NewBoolVar(""), gq=m.NewIntVar(-40, 40, "")))
        b = B[-1]
        m.Add(b["gA"] + 1 == 2 * b["gq"] + b["c"])      # parity class of g+1 fixed
    inst = {}
    for k in ks:
        J = 8 * k + r
        co, dcls = [], {0: [], 1: []}
        tot = []
        rows = []
        for b in B:
            BIG = 20 * J
            x = m.NewIntVar(-BIG, BIG, ""); m.Add(x == b["xA"] + b["xB"] * k)
            g = m.NewIntVar(-BIG, BIG, ""); m.Add(g == b["gA"] + 2 * b["gB"] * k)
            L = m.NewIntVar(0, J, ""); m.Add(L == b["LA"] + b["LB"] * k)
            m.Add(g >= 0)
            lo = m.NewIntVar(0, 2 * J, ""); m.Add(lo == x - L)
            ro = m.NewIntVar(0, 2 * J, ""); m.Add(ro == x + g); m.Add(ro + L <= 2 * J)
            co.append(m.NewIntervalVar(lo, L, m.NewIntVar(0, 2 * J, ""), ""))
            co.append(m.NewIntervalVar(ro, L, m.NewIntVar(0, 2 * J, ""), ""))
            # differences g+1 .. g+2L-1 in class c ; half index q = (g+1-c)/2
            q = m.NewIntVar(-BIG, BIG, ""); m.Add(g + 1 == 2 * q + b["c"])
            m.Add(g + 2 * L - 1 <= J)
            for cls in (0, 1):
                lit = b["c"] if cls else b["c"].Not()
                dcls[cls].append(m.NewOptionalIntervalVar(q, L, m.NewIntVar(-BIG, BIG, ""), lit, ""))
            tot.append(L)
            rows.append((x, g, L))
        m.Add(sum(tot) == J)
        m.AddNoOverlap(co)
        m.AddNoOverlap(dcls[0]); m.AddNoOverlap(dcls[1])
        inst[k] = rows
        if extra:
            extra(m, k, J, rows)
    return m, B, inst


if __name__ == "__main__":
    t = float(sys.argv[1]); r = int(sys.argv[2]); nb = int(sys.argv[3]); ks = list(map(int, sys.argv[4:]))
    m, B, inst = build(ks, r, nb)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    st = s.Solve(m)
    print(s.StatusName(st))
    if st in (2, 4):
        for b in B:
            print({key: s.Value(v) for key, v in b.items()})
