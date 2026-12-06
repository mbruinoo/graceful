# Own CP-SAT model of the "u-block" layered skeleton for even A = 2a (a6/REPORT.md section 1):
#   u_{2k-1} = (k-1)J + c,  b_{2k} = kJ + p_k(c) - c  (p_k permutations of [0, J-1]),  delta = s + 1 + c.
# qb bottom (same-side) leaves and nt top (opposite) leaves per hub.  Top leaves: coordinates must be
# [aJ, aJ+n-1] and co-lengths [2aJ, 2aJ+n-1]  (this is the condition the written reduction omits).
# toponly=False drops that condition (keeps only "partition + pairing" as written).
from ortools.sat.python import cp_model


def build(J, a, q, nt=0, toponly=True, fix=None):
    qb = q - nt; n = nt * J; s = qb * J; B = (a + q) * J - n
    m = cp_model.CpModel()
    P = []
    for k in range(a):
        if fix and k in fix: p = [m.NewConstant(v) for v in fix[k]]
        else:
            p = [m.NewIntVar(0, J - 1, "") for _ in range(J)]; m.AddAllDifferent(p)
        P.append(p)
    bs = [[(k + 1) * J + P[k][c] - c for c in range(J)] for k in range(a)]
    allb = []
    for k in range(a):
        for c in range(J):
            v = m.NewIntVar(1, B, ""); m.Add(v == bs[k][c]); allb.append(v)
    hubs = allb[(a - 1) * J:]
    leaves = []
    for c in range(J):
        L = [m.NewIntVar(1, B, "") for _ in range(qb)]
        for i in range(qb - 1): m.Add(L[i] < L[i + 1])
        leaves.append(L); allb += L
    m.AddAllDifferent(allb)
    lens = []
    for c in range(J):
        for x in leaves[c]:
            l = m.NewIntVar(1, max(s, 1), ""); m.AddAbsEquality(l, hubs[c] - x); lens.append(l)
    if lens: m.AddAllDifferent(lens)
    tops = []
    if nt and toponly:
        uf = []; co = []
        for c in range(J):
            for i in range(nt):
                u = m.NewIntVar(a * J, a * J + n - 1, ""); uf.append(u)
                v = m.NewIntVar(2 * a * J, 2 * a * J + n - 1, ""); m.Add(v == u + hubs[c]); co.append(v)
                tops.append((c, u))
        m.AddAllDifferent(uf); m.AddAllDifferent(co)
    return m, dict(P=P, hubs=hubs, leaves=leaves, tops=tops, s=s, B=B, n=n)


def solve(m, V, tl=60, seed=0, workers=4):
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    st = S.Solve(m); name = S.StatusName(st)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return name, None
    P = [[S.Value(x) for x in p] for p in V["P"]]
    leaves = [[S.Value(x) for x in L] for L in V["leaves"]]
    tops = [(c, S.Value(u)) for c, u in V["tops"]]
    return name, dict(P=P, leaves=leaves, tops=tops)


def to_core(J, a, q, nt, sol):
    s = (q - nt) * J; core = []
    for c in range(J):
        path = []
        for k in range(a):
            path.append(k * J + c)
            path.append((k + 1) * J + sol["P"][k][c] - c)
        leaves = [[True, x] for x in sol["leaves"][c]] + [[False, u] for cc, u in sol["tops"] if cc == c]
        core.append([path, leaves, s + 1 + c])
    return core
