# Referee count_A: own CP-SAT model of core data (README Lemma 22.1), written from the README text.
# Options: s fixed (number of same-side leaves), P on/off, O on/off, one-sided, extra constraints.
from ortools.sat.python import cp_model


def build(J, A, q, s, P=True, O=True, fixed_sides=None):
    """fixed_sides: None (free), or 'same' (one-sided)."""
    hub_top = A % 2 == 1
    T_path = sum(1 for k in range(1, A + 1) if k % 2) * J
    B_path = A * J - T_path
    n = q * J - s  # opposite leaves
    T = T_path + (s if hub_top else n)
    B = J * (A + q) - T
    K = J * (A + q) - s
    BIG = 10 * J * (A + q) + 10
    m = cp_model.CpModel()
    stems = []
    side_items, len_items = [], []
    for i in range(J):
        c = [None]
        for k in range(1, A + 1):
            top = k % 2 == 1
            v = m.NewIntVar(0 if top else 1, T - 1 if top else B, f"c{i}_{k}")
            c.append(v)
            side_items.append(v if top else v + BIG)
        prev = [m.NewConstant(0)] + c[1:]
        for k in range(1, A + 1):
            co = m.NewIntVar(0, K - 1, "")
            m.Add(co == prev[k - 1] + prev[k])
            len_items.append(co + BIG)
            if O and k >= 3: m.Add(c[k] > c[k - 2])
        leaves = []
        for j in range(q):
            f = m.NewIntVar(0, max(T, B), f"f{i}_{j}")
            sm = m.NewBoolVar(f"same{i}_{j}")
            if fixed_sides == "same": m.Add(sm == 1)
            # side encoding: leaf is top iff (same and hub_top) or (not same and not hub_top)
            enc = m.NewIntVar(0, BIG + B, "")
            if hub_top:
                m.Add(enc == f).OnlyEnforceIf(sm); m.Add(f <= T - 1).OnlyEnforceIf(sm)
                m.Add(enc == f + BIG).OnlyEnforceIf(sm.Not()); m.Add(f >= 1).OnlyEnforceIf(sm.Not())
                m.Add(f <= B).OnlyEnforceIf(sm.Not())
            else:
                m.Add(enc == f + BIG).OnlyEnforceIf(sm); m.Add(f >= 1).OnlyEnforceIf(sm)
                m.Add(f <= B).OnlyEnforceIf(sm)
                m.Add(enc == f).OnlyEnforceIf(sm.Not()); m.Add(f <= T - 1).OnlyEnforceIf(sm.Not())
            side_items.append(enc)
            le = m.NewIntVar(-BIG, 3 * BIG, "")
            d = m.NewIntVar(-BIG, BIG, ""); m.Add(d == c[A] - f)
            ad = m.NewIntVar(0, BIG, ""); m.AddAbsEquality(ad, d)
            m.Add(le == ad).OnlyEnforceIf(sm); m.Add(ad >= 1).OnlyEnforceIf(sm); m.Add(ad <= s).OnlyEnforceIf(sm)
            m.Add(le == c[A] + f + BIG).OnlyEnforceIf(sm.Not()); m.Add(c[A] + f <= K - 1).OnlyEnforceIf(sm.Not())
            if O: m.Add(f > c[A - 1]).OnlyEnforceIf(sm.Not())
            len_items.append(le)
            leaves.append((sm, f, enc))
        for j in range(q - 1):  # symmetry: order leaves
            m.Add(leaves[j][2] < leaves[j + 1][2])
        stems.append((c, leaves))
    m.Add(sum(sm for c, L in stems for sm, f, _ in L) == s)
    # domains: union of [0,T-1] and BIG+[1,B]; all different over exact count
    m.AddAllDifferent(side_items)
    m.AddAllDifferent(len_items)
    deltas = []
    if P:
        nxt = []
        for c, L in stems:
            d = m.NewIntVar(s + 1, s + J, ""); deltas.append(d)
            e = m.NewIntVar(0, 10 * BIG, ""); m.Add(e == c[A] + d); nxt.append(e)
            if hub_top: m.Add(e >= T); m.Add(e <= T + J - 1)
            else: m.Add(e >= B + 1); m.Add(e <= B + J)
        m.AddAllDifferent(deltas); m.AddAllDifferent(nxt)
    # symmetry: order stems by c_1
    for i in range(J - 1): m.Add(stems[i][0][1] < stems[i + 1][0][1])
    return m, stems, deltas, dict(T=T, B=B, K=K, BIG=BIG)


def solve(m, stems, deltas, tl=60, workers=4, seed=0):
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    st = S.Solve(m)
    name = S.StatusName(st)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return name, None
    core = []
    for i, (c, L) in enumerate(stems):
        core.append([[S.Value(x) for x in c[1:]], [[bool(S.Value(sm)), S.Value(f)] for sm, f, _ in L],
                     S.Value(deltas[i]) if deltas else None])
    return name, core
