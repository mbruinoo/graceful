# coresat.py -- CP-SAT search for core data (Lemma 22.1) for S(J,A,M), any A.
# Options: layered (co-length of path edge k in [(k-1)J, kJ-1]), n_o opposite leaves in total,
# fixed sigma (list of A permutations, or None per layer).
import sys
from ortools.sat.python import cp_model


def build(J, A, q, n_o=0, layered=True, sigma=None, c1_rev=True, hubs=None, extra=None, noS=False):
    m = cp_model.CpModel()
    hub_top = A % 2 == 1
    s = q * J - n_o
    ntop_path = sum(1 for k in range(1, A + 1) if k % 2) * J
    nbot_path = A * J - ntop_path
    if hub_top:
        T, B = ntop_path + s, nbot_path + n_o
    else:
        T, B = ntop_path + n_o, nbot_path + s
    K = A * J + n_o
    c = [[None] * (A + 1) for _ in range(J)]
    codes, colen, small, leafv, dl, slot, leafco = [], [[] for _ in range(A + 1)], [], [], [], [], []
    for j in range(J):
        c[j][0] = 0
        for k in range(1, A + 1):
            if k % 2:
                c[j][k] = m.NewIntVar(0, T - 1, "")
                codes.append(-1 - c[j][k])
            else:
                c[j][k] = m.NewIntVar(1, B, "")
                codes.append(c[j][k])
            co = m.NewIntVar(0, K - 1, "")
            m.Add(co == c[j][k - 1] + c[j][k])
            colen[k].append(co)
            if (layered is True) or (layered and k in layered):
                m.Add(co >= (k - 1) * J)
                m.Add(co <= k * J - 1)
            if sigma and sigma[k - 1] is not None:
                m.Add(co == (k - 1) * J + sigma[k - 1][j])
            if k >= 3:
                m.Add(c[j][k] > c[j][k - 2])
        if c1_rev and not sigma and (layered is True or (layered and 1 in layered)):
            m.Add(c[j][1] == J - 1 - j)
        h = c[j][A]
        if hubs is not None:
            m.Add(h == hubs[j])
        for l in range(q):
            code = m.NewIntVar(-T, B, "")
            m.Add(code != 0)
            codes.append(code)
            top = m.NewBoolVar("")
            m.Add(code < 0).OnlyEnforceIf(top)
            m.Add(code > 0).OnlyEnforceIf(top.Not())
            opp = top.Not() if hub_top else top
            x = m.NewIntVar(0, max(T, B), "")
            m.Add(x == -1 - code).OnlyEnforceIf(top)
            m.Add(x == code).OnlyEnforceIf(top.Not())
            idx = j * q + l
            v = m.NewIntVar(1, q * J + J * q + 1, "")
            lco = m.NewIntVar(0, K + J * q + 1, "")
            leafco.append(lco)
            # same side: v = |h - x| in [1,s]; opposite: v = s+1 + (h + x - A J), and x > c_{A-1}
            d = m.NewIntVar(-max(T, B), max(T, B), "")
            m.Add(d == h - x)
            ad = m.NewIntVar(0, max(T, B), "")
            m.AddAbsEquality(ad, d)
            m.Add(v == ad).OnlyEnforceIf(opp.Not())
            m.Add(v <= s).OnlyEnforceIf(opp.Not())
            m.Add(v == q * J + 1 + idx).OnlyEnforceIf(opp)
            m.Add(lco == h + x).OnlyEnforceIf(opp)
            m.Add(lco <= K - 1).OnlyEnforceIf(opp)
            m.Add(lco == K + idx).OnlyEnforceIf(opp.Not())
            m.Add(x > c[j][A - 1]).OnlyEnforceIf(opp)
            leafv.append((j, l, code, v, opp))
        dd = m.NewIntVar(s + 1, s + J, "")
        dl.append(dd)
        sl = m.NewIntVar(0, T + B + J, "")
        m.Add(sl == h + dd)
        slot.append(sl)
        if hub_top:
            m.Add(sl >= T)
            m.Add(sl <= T + J - 1)
        else:
            m.Add(sl >= B + 1)
            m.Add(sl <= B + J)
    m.AddAllDifferent(codes)
    if not noS:
        m.AddAllDifferent([v for _, _, _, v, _ in leafv])
    m.Add(sum(o for *_, o in leafv) == n_o)
    m.AddAllDifferent(dl)
    m.AddAllDifferent(slot)
    allco = [x for k in range(1, A + 1) for x in colen[k]] + leafco
    m.AddAllDifferent(allco)
    if extra:
        extra(m, c, leafv)
    return m, c, leafv, dl, (T, B, s, K)


def solve(J, A, q, tmax=60.0, workers=4, **kw):
    m, c, leafv, dl, info = build(J, A, q, **kw)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tmax
    sv.parameters.num_workers = workers
    r = sv.Solve(m)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None if r == cp_model.INFEASIBLE else "?"
    hub_top = A % 2 == 1
    core = []
    for j in range(J):
        path = [sv.Value(c[j][k]) for k in range(1, A + 1)]
        leaves = []
        for jj, l, code, v, opp in leafv:
            if jj == j:
                cv = sv.Value(code)
                x = -1 - cv if cv < 0 else cv
                leaves.append((not sv.Value(opp), x))
        core.append((path, leaves, sv.Value(dl[j])))
    return core


if __name__ == "__main__":
    import core as C
    A, q, n_o = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    lay = sys.argv[4] == "1"
    for J in map(int, sys.argv[5:]):
        r = solve(J, A, q, n_o=n_o, layered=lay, tmax=120)
        if isinstance(r, list):
            print(A, q, n_o, J, C.hyp(J, A, q, r), r, flush=True)
        else:
            print(A, q, n_o, J, "INFEASIBLE" if r is None else "timeout", flush=True)
