# lay6.py -- CP-SAT model of the layered A = 6 skeleton (all tops in blocks u1=c, u3=J+c, u5=2J+c).
# Stem c = 0..J-1:  u1 = c, u3 = J + c, u5 = 2J + c,
#   b2 = J + r(c) - c, b4 = 2J + w(c) - c, b6 = 3J + z(c) - c   (r, w, z permutations of [0, J-1]),
#   delta = s + 1 + c  (s = number of same-side leaves), so b6 + delta = B + 1 + z(c): (P) automatic.
# Co-lengths are c, J+r, 2J+r, 3J+w, 4J+w, 5J+z: six full layers.  (T),(K),(P),(O) automatic.
# Leaves: qb bottom (same-side) leaves per hub, nt top (opposite) leaves per hub with co-length 6J + y(c).
import sys, time
from ortools.sat.python import cp_model

def model(J, q, nt=0, fix=None, extra=None):
    qb = q - nt; B = (3 + q) * J - nt * J; s = qb * J
    M = cp_model.CpModel(); V = {}
    perms = {}
    for name in "rwz":
        if fix and name in fix:
            perms[name] = [M.NewConstant(v) for v in fix[name]]
        else:
            perms[name] = [M.NewIntVar(0, J - 1, f"{name}{c}") for c in range(J)]
            M.AddAllDifferent(perms[name])
    r, w, z = perms["r"], perms["w"], perms["z"]
    b2 = [J + r[c] - c for c in range(J)]; b4 = [2 * J + w[c] - c for c in range(J)]
    b6 = [3 * J + z[c] - c for c in range(J)]
    lb = [[M.NewIntVar(1, B, f"l{c}_{i}") for i in range(qb)] for c in range(J)]
    for c in range(J):
        for i in range(qb - 1): M.Add(lb[c][i] < lb[c][i + 1])
    allb = []
    for c in range(J):
        for e in (b2[c], b4[c], b6[c]):
            v = M.NewIntVar(1, B, ""); M.Add(v == e); allb.append(v)
    allb += [x for c in range(J) for x in lb[c]]
    M.AddAllDifferent(allb)
    lens = []
    for c in range(J):
        h = M.NewIntVar(1, B, ""); M.Add(h == b6[c])
        for x in lb[c]:
            d = M.NewIntVar(-s, s, ""); M.Add(d == h - x)
            a = M.NewIntVar(1, s, ""); M.AddAbsEquality(a, d); lens.append(a)
    if lens: M.AddAllDifferent(lens)
    y = None
    if nt:
        y = [M.NewIntVar(0, J - 1, f"y{c}") for c in range(J)]; M.AddAllDifferent(y)
        uf = []
        for c in range(J):
            v = M.NewIntVar(3 * J, 4 * J - 1, ""); M.Add(v == 6 * J + y[c] - b6[c]); uf.append(v)
        M.AddAllDifferent(uf)
    V.update(r=r, w=w, z=z, lb=lb, y=y, b6=b6)
    if extra: extra(M, V, J)
    return M, V

def solve(J, q, nt=0, fix=None, extra=None, T=60, seed=0, obj=None):
    M, V = model(J, q, nt, fix, extra)
    if obj: obj(M, V, J)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = 4
    S.parameters.random_seed = seed
    st = S.Solve(M)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return S.StatusName(st), None
    val = lambda e: S.Value(e)
    r = [val(x) for x in V["r"]]; w = [val(x) for x in V["w"]]; z = [val(x) for x in V["z"]]
    lb = [[val(x) for x in L] for L in V["lb"]]
    y = [val(x) for x in V["y"]] if V["y"] else None
    return S.StatusName(st), dict(J=J, q=q, nt=nt, r=r, w=w, z=z, lb=lb, y=y)

def to_core(sol):
    """stems3 core format."""
    J, q, nt = sol["J"], sol["q"], sol["nt"]; s = (q - nt) * J
    core = []
    for c in range(J):
        b2 = J + sol["r"][c] - c; b4 = 2 * J + sol["w"][c] - c; b6 = 3 * J + sol["z"][c] - c
        leaves = [[True, x] for x in sol["lb"][c]]
        if nt: leaves.append([False, 6 * J + sol["y"][c] - b6])
        core.append([[c, b2, J + c, b4, 2 * J + c, b6], leaves, s + 1 + c])
    T = 3 * J + nt * J
    return {"J": J, "A": 6, "q": q, "tau": T // J, "beta": (6 + q) - T // J, "core": core}

if __name__ == "__main__":
    q = int(sys.argv[1]); nt = int(sys.argv[2]); Js = range(int(sys.argv[3]), int(sys.argv[4]) + 1)
    T = float(sys.argv[5]) if len(sys.argv) > 5 else 60
    for J in Js:
        t = time.time(); st, sol = solve(J, q, nt, T=T)
        print(J, q, nt, st, round(time.time() - t, 1), sol and (sol["r"], sol["w"], sol["z"]), flush=True)
