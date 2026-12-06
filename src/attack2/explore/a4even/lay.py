# lay.py -- the layered q = 2 framework for A = 4, any J, as a CP-SAT model.
# Stem j = 0..J-1:  u1 = j, u3 = J + j, b2 = J + r(j) - j, b4 = 2J + w(j) - j, delta = J+1+u3,
# r, w permutations of [0, J-1] with distinct displacements. Co-lengths j, J+r(j), 2J+r(j), 3J+w(j).
# Leaves: both on the bottom with the hub; leaf cells = [1,4J] minus B2 minus H; lengths [1,2J].
from ortools.sat.python import cp_model

def model(J):
    md = cp_model.CpModel()
    R = {(j, v): md.NewBoolVar("") for j in range(J) for v in range(J)}
    W = {(j, v): md.NewBoolVar("") for j in range(J) for v in range(J)}
    for P in (R, W):
        for j in range(J): md.AddExactlyOne(P[j, v] for v in range(J))
        for v in range(J): md.AddExactlyOne(P[j, v] for j in range(J))
        for d in range(-(J - 1), J):
            md.AddAtMostOne(P[j, j + d] for j in range(J) if 0 <= j + d < J)
    N = 4 * J
    Bs, Hs, Lf = {}, {}, {}
    for x in range(1, N + 1):
        bl = [R[j, x - J + j] for j in range(J) if 0 <= x - J + j < J]
        hl = [W[j, x - 2 * J + j] for j in range(J) if 0 <= x - 2 * J + j < J]
        Bs[x] = md.NewBoolVar(""); md.Add(Bs[x] == sum(bl))
        Hs[x] = md.NewBoolVar(""); md.Add(Hs[x] == sum(hl))
        Lf[x] = md.NewBoolVar(""); md.Add(Bs[x] + Hs[x] + Lf[x] == 1)
    Y = {}
    for h in range(J + 1, 3 * J):
        for f in range(1, N + 1):
            if 1 <= abs(h - f) <= 2 * J:
                Y[h, f] = md.NewBoolVar(""); md.AddImplication(Y[h, f], Hs[h])
    for h in range(J + 1, 3 * J): md.Add(sum(Y[h, f] for f in range(1, N + 1) if (h, f) in Y) == 2 * Hs[h])
    for f in range(1, N + 1): md.Add(sum(Y[h, f] for h in range(J + 1, 3 * J) if (h, f) in Y) == Lf[f])
    for l in range(1, 2 * J + 1): md.AddExactlyOne(Y[k] for k in Y if abs(k[0] - k[1]) == l)
    return md, R, W, Bs, Hs, Lf, Y

def solve(md, secs=60, workers=4):
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    st = s.Solve(md)
    return s, st

def extract(s, J, R, W, Y):
    r = [next(v for v in range(J) if s.Value(R[j, v])) for j in range(J)]
    w = [next(v for v in range(J) if s.Value(W[j, v])) for j in range(J)]
    lv = {}
    for (h, f), b in Y.items():
        if s.Value(b): lv.setdefault(h, []).append(f)
    return r, w, lv

def core_from(J, r, w, lv):
    out = []
    for j in range(J):
        b2 = J + r[j] - j; b4 = 2 * J + w[j] - j
        out.append(([j, b2, J + j, b4], [(True, f) for f in sorted(lv[b4])], 2 * J + 1 + j))
    return out
