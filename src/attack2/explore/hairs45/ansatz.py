#!/usr/bin/env python3
"""Multi-instance affine ansatz for top blocks of k equal legs of length L.
A family: pieces p with size a_p*m + b_p*t + c_p; in piece p, leg i (1..size) has level-j label
   A_pj(m,t) + s_pj * i,   A_pj = al*m + be*t + ga  (shared integer coefficients), s_pj in {-2,-1,1,2};
plus G gadget legs with labels al*m+be*t+ga per level.  Directions (up/down) per piece and level are shared.
The same coefficients must give a valid top block at every instance (m,t), k = 2m+1+K*t+K0.
Usage: ansatz.py L K K0 'a,b,c;a,b,c;...' G 'm,t;m,t;...' [time] """
import sys, itertools
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model

def build(L, K, K0, pieces, G, insts, CR=8, SL=(-1, 1), GR=12):
    M = cp_model.CpModel()
    def coef(name):
        return (M.NewIntVar(0, CR, name + "a"), M.NewIntVar(0, CR, name + "b"), M.NewIntVar(-GR, GR, name + "g"))
    P = []
    for p, (a, b, c) in enumerate(pieces):
        lev = []
        for j in range(L):
            co = coef(f"P{p}_{j}")
            s = M.NewIntVar(-2, 2, f"s{p}_{j}"); M.Add(s != 0)
            if SL == (-1, 1): M.Add(s != 2); M.Add(s != -2)
            up = M.NewBoolVar(f"u{p}_{j}")
            if j == 0: M.Add(up == 1)
            lev.append((co, s, up))
        P.append(((a, b, c), lev))
    Gd = []
    for g in range(G):
        lev = []
        for j in range(L):
            co = coef(f"G{g}_{j}"); up = M.NewBoolVar(f"gu{g}_{j}")
            if j == 0: M.Add(up == 1)
            lev.append((co, up))
        Gd.append(lev)
    for (m, t) in insts:
        k = 2 * m + 1 + K * t + K0; N = L * k; lo, hi = m + 1, m + N
        sizes = [a * m + b * t + c for (a, b, c), _ in P]
        assert min(sizes) >= 0 and sum(sizes) + G == k, (m, t, sizes, k)
        labs, lens = [], []
        legs = []
        for ((a, b, c), lev), n in zip(P, sizes):
            for i in range(1, n + 1):
                legs.append([(co[0] * m + co[1] * t + co[2] + s * i, up) for (co, s, up) in lev])
        for lev in Gd:
            legs.append([(co[0] * m + co[1] * t + co[2], up) for (co, up) in lev])
        for leg in legs:
            prev = 0; pl = None
            for j, (e, up) in enumerate(leg):
                x = M.NewIntVar(lo, hi, ""); M.Add(x == e)
                l = M.NewIntVar(lo, hi, "")
                M.Add(l == x - prev).OnlyEnforceIf(up); M.Add(l == prev - x).OnlyEnforceIf(up.Not())
                if pl is not None: M.Add(pl > l)
                labs.append(x); lens.append(l); prev = x; pl = l
        M.AddAllDifferent(labs); M.AddAllDifferent(lens)
    return M, P, Gd

def run(L, K, K0, pieces, G, insts, tl=60, workers=4):
    M, P, Gd = build(L, K, K0, pieces, G, insts)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return ("INFEASIBLE" if r == cp_model.INFEASIBLE else "UNKNOWN"), None
    fam = {"L": L, "K": K, "K0": K0, "pieces": [], "gadgets": []}
    for (abc, lev) in P:
        fam["pieces"].append({"size": abc, "levels": [([S.Value(v) for v in co], S.Value(s), S.Value(up)) for (co, s, up) in lev]})
    for lev in Gd:
        fam["gadgets"].append([([S.Value(v) for v in co], S.Value(up)) for (co, up) in lev])
    return "SAT", fam

def realize(fam, m, t):
    legs = []
    for pc in fam["pieces"]:
        a, b, c = pc["size"]
        for i in range(1, a * m + b * t + c + 1):
            legs.append([co[0] * m + co[1] * t + co[2] + s * i for (co, s, up) in pc["levels"]])
    for g in fam["gadgets"]:
        legs.append([co[0] * m + co[1] * t + co[2] for (co, up) in g])
    return legs

def fmt(fam):
    def aff(co, s=None):
        a, b, g = co; out = ""
        for c, v in ((a, "m"), (b, "t")):
            if c: out += ("+" if c > 0 and out else ("-" if c < 0 else "")) + (str(abs(c)) if abs(c) != 1 else "") + v
        if g or not out: out += ("+" if g > 0 and out else ("-" if g < 0 else "")) + str(abs(g))
        if s: out += ("+" if s > 0 else "-") + (str(abs(s)) if abs(s) != 1 else "") + "i"
        return out
    lines = []
    for pc in fam["pieces"]:
        a, b, c = pc["size"]
        lines.append(f"  piece i=1..{aff((a,b,c))}: (" + ", ".join(aff(co, s) for co, s, up in pc["levels"]) + ")  dirs " + "".join("u" if up else "d" for _, _, up in pc["levels"]))
    for g in fam["gadgets"]:
        lines.append("  leg: (" + ", ".join(aff(co) for co, up in g) + ")")
    return "\n".join(lines)

if __name__ == "__main__":
    L, K, K0 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    pieces = [tuple(map(int, s.split(","))) for s in sys.argv[4].split(";") if s]
    G = int(sys.argv[5]); insts = [tuple(map(int, s.split(","))) for s in sys.argv[6].split(";")]
    tl = float(sys.argv[7]) if len(sys.argv) > 7 else 60
    st, fam = run(L, K, K0, pieces, G, insts, tl)
    print(st)
    if fam: print(fam); print(fmt(fam))
