#!/usr/bin/env python3
"""Parametric ansatz search.  Look for one zigzag piece structure valid at several offsets m at once,
with every parameter an affine function of m:
  k = K1*m + K0 legs;  NP translation pieces (piece j, i = 1..l_j:  b = B_j + i,
  p = E_j + sp_j*i, q = F_j + sq_j*i, sp_j, sq_j in {+1, -2});  G gadget legs (b, p, q affine in m).
Usage: param.py K1 K0 NP G m1,m2,... [time] [seed] [coefrange]"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from zz import is_block


def run(K1, K0, NP, G, ms, tl=120, seed=0, CR=9, AR=40, workers=4, fix=None):
    M = cp_model.CpModel()
    aff = lambda nm: (M.NewIntVar(-CR, CR, nm + "1"), M.NewIntVar(-AR, AR, nm + "0"))
    P = []
    for j in range(NP):
        P.append(dict(l=aff(f"l{j}"), B=aff(f"B{j}"), E=aff(f"E{j}"), F=aff(f"F{j}"),
                      upp=M.NewBoolVar(""), upq=M.NewBoolVar("")))
    Gd = [dict(b=aff(f"gb{g}"), p=aff(f"gp{g}"), q=aff(f"gq{g}")) for g in range(G)]
    for pc in P:
        M.Add(pc["l"][0] >= 0); M.Add(pc["l"][0] <= 2)
    for g in Gd:
        for n in "bpq": M.Add(g[n][0] >= 0); M.Add(g[n][0] <= 8)
    if fix: fix(M, P, Gd)
    ev = lambda t, m: t[0] * m + t[1]
    store = {}
    for m in ms:
        k = K1 * m + K0
        lo, hi = m + 1, m + 3 * k
        big = 10 * hi
        M.Add(sum(ev(pc["l"], m) for pc in P) + G == k)
        L = {n: [] for n in "bcapq"}
        slots_m = []
        for j, pc in enumerate(P):
            M.Add(ev(pc["l"], m) >= 1)
            slots = []
            for i in range(1, k + 1):
                act = M.NewBoolVar("")
                M.Add(ev(pc["l"], m) >= i).OnlyEnforceIf(act); M.Add(ev(pc["l"], m) < i).OnlyEnforceIf(act.Not())
                v = {n: M.NewIntVar(-4 * big, 4 * big, "") for n in "bcapq"}
                M.Add(v["b"] == ev(pc["B"], m) + i).OnlyEnforceIf(act)
                M.Add(v["p"] == ev(pc["E"], m) + i).OnlyEnforceIf([act, pc["upp"]])
                M.Add(v["p"] == ev(pc["E"], m) - 2 * i).OnlyEnforceIf([act, pc["upp"].Not()])
                M.Add(v["q"] == ev(pc["F"], m) + i).OnlyEnforceIf([act, pc["upq"]])
                M.Add(v["q"] == ev(pc["F"], m) - 2 * i).OnlyEnforceIf([act, pc["upq"].Not()])
                M.Add(v["c"] == v["b"] + v["p"]).OnlyEnforceIf(act)
                M.Add(v["a"] == v["b"] + v["q"]).OnlyEnforceIf(act)
                M.Add(v["p"] < v["q"]).OnlyEnforceIf(act)
                for n in "bcapq":
                    M.Add(v[n] >= lo).OnlyEnforceIf(act); M.Add(v[n] <= hi).OnlyEnforceIf(act)
                tag = big + 10 * (j * k + i)
                for t, n in enumerate("bcapq"):
                    M.Add(v[n] == tag + t).OnlyEnforceIf(act.Not())
                    L[n].append(v[n])
                slots.append((act, v))
            slots_m.append(slots)
        gl = []
        for g in Gd:
            b, p, q = ev(g["b"], m), ev(g["p"], m), ev(g["q"], m)
            for e in (b, p, q, b + p, b + q):
                M.Add(e >= lo); M.Add(e <= hi)
            M.Add(p < q)
            for n, e in zip("bpq", (b, p, q)):
                x = M.NewIntVar(lo, hi, ""); M.Add(x == e); L[n].append(x)
            x = M.NewIntVar(lo, hi, ""); M.Add(x == b + p); L["c"].append(x)
            x = M.NewIntVar(lo, hi, ""); M.Add(x == b + q); L["a"].append(x)
        M.AddAllDifferent(L["b"] + L["c"] + L["a"])
        M.AddAllDifferent(L["a"] + L["p"] + L["q"])
        store[m] = (slots_m, L)
    for j in range(NP - 1):  # symmetry: order pieces by B at first m
        M.Add(ev(P[j]["B"], ms[0]) < ev(P[j + 1]["B"], ms[0]))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(r), None
    val = lambda t: (S.Value(t[0]), S.Value(t[1]))
    sol = dict(pieces=[dict(l=val(pc["l"]), B=val(pc["B"]), E=val(pc["E"]), F=val(pc["F"]),
                            sp=1 if S.Value(pc["upp"]) else -2, sq=1 if S.Value(pc["upq"]) else -2) for pc in P],
               gadgets=[dict(b=val(g["b"]), p=val(g["p"]), q=val(g["q"])) for g in Gd], K=(K1, K0))
    return "SAT", sol


def legs_of(sol, m):
    ev = lambda t: t[0] * m + t[1]
    legs = []
    for pc in sol["pieces"]:
        for i in range(1, ev(pc["l"]) + 1):
            b = ev(pc["B"]) + i; p = ev(pc["E"]) + pc["sp"] * i; q = ev(pc["F"]) + pc["sq"] * i
            legs.append((b + q, b, b + p))
    for g in sol["gadgets"]:
        b, p, q = ev(g["b"]), ev(g["p"]), ev(g["q"])
        legs.append((b + q, b, b + p))
    return legs


def fmt(t):
    a, b = t
    s = (f"{a}m" if a not in (0, 1, -1) else ("m" if a == 1 else ("-m" if a == -1 else "")))
    if b or not s: s += (f"{b:+d}" if s else f"{b}")
    return s


def describe(sol):
    out = []
    for pc in sol["pieces"]:
        out.append(f"piece i=1..{fmt(pc['l'])}: b={fmt(pc['B'])}+i  p={fmt(pc['E'])}{'+' if pc['sp']==1 else '-2'}i  q={fmt(pc['F'])}{'+' if pc['sq']==1 else '-2'}i")
    for g in sol["gadgets"]:
        out.append(f"gadget b={fmt(g['b'])} p={fmt(g['p'])} q={fmt(g['q'])}")
    return "\n".join(out)


if __name__ == "__main__":
    K1, K0, NP, G = map(int, sys.argv[1:5])
    ms = [int(x) for x in sys.argv[5].split(",")]
    tl = float(sys.argv[6]) if len(sys.argv) > 6 else 120
    seed = int(sys.argv[7]) if len(sys.argv) > 7 else 0
    CR = int(sys.argv[8]) if len(sys.argv) > 8 else 9
    st, sol = run(K1, K0, NP, G, ms, tl, seed, CR)
    print(K1, K0, NP, G, ms, st)
    if sol:
        print(describe(sol)); print(repr(sol))
        good = [m for m in range(1, 60) if all(v > 0 for l in legs_of(sol, m) for v in l) and is_block(m, K1 * m + K0, legs_of(sol, m))]
        print("valid for m in", good)
