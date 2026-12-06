# Flexible CP-SAT model for A = 4, q = 1 cores at M = 1 (no (P)), to test m1a4 identities (b)-(f).
# Stem i: u1, b2, u3, b4 (= hub), one leaf f.  Leaf is bottom (same side) unless i is among the
# n stems given a top (opposite) leaf.
# topset / botset: exact sets of top / bottom coordinates (labels: top u -> 5J - u, bottom b -> b).
# Same-side lengths |b4 - f| must be exactly [1, J - n]; co-lengths u1, u1+b2, b2+u3, u3+b4 and
# (opposite leaves) b4 + f exactly [0, 4J + n - 1].
from ortools.sat.python import cp_model


def solve(J, topset, botset, n=0, layers=(), O=True, oppcells=None, oppco=None, below=False,
          extra=None, tl=60, seed=0, workers=4):
    m = cp_model.CpModel()
    tmax, bmax = max(topset), max(botset)
    BIG = 100 * J
    u1 = [m.NewIntVarFromDomain(cp_model.Domain.FromValues(topset), "") for _ in range(J)]
    u3 = [m.NewIntVarFromDomain(cp_model.Domain.FromValues(topset), "") for _ in range(J)]
    b2 = [m.NewIntVarFromDomain(cp_model.Domain.FromValues(botset), "") for _ in range(J)]
    b4 = [m.NewIntVarFromDomain(cp_model.Domain.FromValues(botset), "") for _ in range(J)]
    f = [m.NewIntVar(0, max(tmax, bmax), "") for _ in range(J)]
    # stems J-n..J-1 have the top leaf
    tops = u1 + u3 + f[J - n:]
    bots = b2 + b4 + f[:J - n]
    for x in f[J - n:]:
        m.AddLinearExpressionInDomain(x, cp_model.Domain.FromValues(oppcells or topset))
    for x in f[:J - n]:
        m.AddLinearExpressionInDomain(x, cp_model.Domain.FromValues(botset))
    assert len(tops) == len(topset) and len(bots) == len(botset)
    m.AddAllDifferent(tops); m.AddAllDifferent(bots)
    co = [[], [], [], []]
    for i in range(J):
        for k, e in enumerate((u1[i], u1[i] + b2[i], b2[i] + u3[i], u3[i] + b4[i])):
            v = m.NewIntVar(0, 4 * J + n - 1, ""); m.Add(v == e); co[k].append(v)
        if O:
            m.Add(u3[i] > u1[i]); m.Add(b4[i] > b2[i])
    for k in layers:
        for v in co[k]: m.Add(v >= k * J); m.Add(v <= (k + 1) * J - 1)
    lens = []
    for i in range(J - n):
        L = m.NewIntVar(1, J - n, ""); m.AddAbsEquality(L, b4[i] - f[i]); lens.append(L)
        if below: m.Add(f[i] < b4[i])
    oc = []
    for i in range(J - n, J):
        v = m.NewIntVar(0, 4 * J + n - 1, ""); m.Add(v == b4[i] + f[i]); oc.append(v)
        if O: m.Add(f[i] > u3[i])
        if oppco: m.AddLinearExpressionInDomain(v, cp_model.Domain.FromValues(oppco))
    m.AddAllDifferent(lens)
    m.AddAllDifferent(co[0] + co[1] + co[2] + co[3] + oc)
    for i in range(J - n - 1): m.Add(u1[i] < u1[i + 1])
    for i in range(J - n, J - 1): m.Add(u1[i] < u1[i + 1])
    if extra: extra(m, dict(u1=u1, b2=b2, u3=u3, b4=b4, f=f))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    st = S.Solve(m); name = S.StatusName(st)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return name, None
    return name, [tuple(S.Value(x[i]) for x in (u1, b2, u3, b4, f)) for i in range(J)]


def check_tree(J, stems, n):
    """M = 1 placement from stems; last n stems have top leaves. Tree-definition check."""
    m = 5 * J; labs = [0]; ok = True
    edges = []
    for i, (u1, b2, u3, b4, f) in enumerate(stems):
        top_leaf = i >= J - n
        path = [0, m - u1, b2, m - u3, b4, (m - f) if top_leaf else f]
        labs += path[1:]
        Ls = [abs(path[k] - path[k + 1]) for k in range(5)]
        edges += Ls
        if any(Ls[k + 1] >= Ls[k] for k in range(4)): ok = False
    return ok and sorted(labs) == list(range(m + 1)) and sorted(edges) == list(range(1, m + 1))


def updown(J, stems, n):
    U = Dn = 0
    for i, (u1, b2, u3, b4, f) in enumerate(stems[:J - n]):
        if f > b4: U += f - b4
        else: Dn += b4 - f
    return U, Dn
