#!/usr/bin/env python3
"""Find an affine family by extension.  Solve the ansatz (ansatz.py: NP translation pieces + G general
gadget legs) at offset m1; then at m2 require every parameter to equal its m1 value plus
alpha*(m2-m1) with alpha in a small range (piece lengths: alpha in LA).  A solution at m2 fixes an affine
family; it is then checked from the definition for every m in a range.
Usage: extend.py K1 K0 NP G m1 m2 [time] [seed] [lens1 e.g. m,m (in terms of m)]"""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from check import is_block

AL = range(-3, 9)
import os
DIRS = os.environ.get("DIRS", "0") == "1"
SLOPES = [int(v) for v in os.environ.get("SLOPES", "-2,1").split(",")]


def model(m, k, NP, G, hint=None, dm=0, lens=None, LA=(0, 1, 2)):
    lo, hi = m + 1, m + 3 * k
    M = cp_model.CpModel()
    big = 10 * hi

    def var(nm, lb, ub, base=None):
        if base is None: return M.NewIntVar(lb, ub, nm)
        return M.NewIntVarFromDomain(cp_model.Domain.FromValues(sorted({base + a * dm for a in AL})), nm)

    L = {n: [] for n in "bcapq"}
    pieces = []
    for j in range(NP):
        h = hint["pieces"][j] if hint else None
        if hint:
            l = M.NewIntVarFromDomain(cp_model.Domain.FromValues(sorted({h["l"] + a * dm for a in LA if h["l"] + a * dm >= 0})), "")
        else:
            l = M.NewIntVar(0, k, "")
            if lens: M.Add(l == lens[j])
        B = var("B", lo - 1, hi, h["B"] if h else None)
        E = var("E", -3 * hi, 3 * hi, h["E"] if h else None)
        F = var("F", -3 * hi, 3 * hi, h["F"] if h else None)
        sb = M.NewIntVarFromDomain(cp_model.Domain.FromValues([1, 2]), "")
        sp = M.NewIntVarFromDomain(cp_model.Domain.FromValues(SLOPES), "")
        sq = M.NewIntVarFromDomain(cp_model.Domain.FromValues(SLOPES), "")
        M.Add(sp != -sb); M.Add(sq != -sb)
        u2 = M.NewBoolVar(""); u3 = M.NewBoolVar("")   # up moves for x1->x2 is "a below b"? : a = b + q if u2 else b - q
        if not DIRS: M.Add(u2 == 1); M.Add(u3 == 1)
        if hint:
            M.Add(sb == h.get("sb", 1)); M.Add(sp == h["sp"]); M.Add(sq == h["sq"])
            M.Add(u2 == h.get("u2", 1)); M.Add(u3 == h.get("u3", 1))
        slots = []
        for i in range(1, k + 1):
            act = M.NewBoolVar("")
            M.Add(l >= i).OnlyEnforceIf(act); M.Add(l < i).OnlyEnforceIf(act.Not())
            v = {n: M.NewIntVar(-4 * big, 4 * big, "") for n in "bcapq"}
            M.Add(v["b"] == B + i * sb).OnlyEnforceIf(act)
            M.Add(v["p"] == E + i * sp).OnlyEnforceIf(act)
            M.Add(v["q"] == F + i * sq).OnlyEnforceIf(act)
            M.Add(v["c"] == v["b"] + v["p"]).OnlyEnforceIf([act, u3]); M.Add(v["c"] == v["b"] - v["p"]).OnlyEnforceIf([act, u3.Not()])
            M.Add(v["a"] == v["b"] + v["q"]).OnlyEnforceIf([act, u2]); M.Add(v["a"] == v["b"] - v["q"]).OnlyEnforceIf([act, u2.Not()])
            M.Add(v["p"] < v["q"]).OnlyEnforceIf(act); M.Add(v["q"] < v["a"]).OnlyEnforceIf(act)
            for n in "bcapq":
                M.Add(v[n] >= lo).OnlyEnforceIf(act); M.Add(v[n] <= hi).OnlyEnforceIf(act)
            tag = big + 10 * (j * k + i)
            for t, n in enumerate("bcapq"):
                M.Add(v[n] == tag + t).OnlyEnforceIf(act.Not()); L[n].append(v[n])
        pieces.append((l, B, E, F, sb, sp, sq, u2, u3))
    gads = []
    for g in range(G):
        h = hint["gadgets"][g] if hint and g < len(hint["gadgets"]) else None
        x1 = var("", lo, hi, h[0] if h else None); x2 = var("", lo, hi, h[1] if h else None); x3 = var("", lo, hi, h[2] if h else None)
        for t in (x1, x2, x3): M.Add(t >= lo); M.Add(t <= hi)
        q = M.NewIntVar(lo, hi, ""); p = M.NewIntVar(lo, hi, "")
        M.AddAbsEquality(q, x1 - x2); M.AddAbsEquality(p, x2 - x3)
        M.Add(q < x1); M.Add(p < q)
        L["b"].append(x2); L["c"].append(x3); L["a"].append(x1); L["p"].append(p); L["q"].append(q)
        gads.append((x1, x2, x3))
    M.Add(sum(pc[0] for pc in pieces) + G == k)
    M.AddAllDifferent(L["b"] + L["c"] + L["a"])
    M.AddAllDifferent(L["a"] + L["p"] + L["q"])
    if not hint and not lens:
        for j in range(NP - 1): M.Add(pieces[j][1] < pieces[j + 1][1])
    return M, pieces, gads


def solve(m, k, NP, G, tl, seed, hint=None, dm=0, lens=None):
    M, pieces, gads = model(m, k, NP, G, hint, dm, lens)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl
    S.parameters.num_workers = 4; S.parameters.random_seed = seed
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(r), None
    sol = dict(pieces=[dict(l=S.Value(l), B=S.Value(B), E=S.Value(E), F=S.Value(F), sb=S.Value(sb),
                            sp=S.Value(u), sq=S.Value(w), u2=S.Value(d2), u3=S.Value(d3)) for (l, B, E, F, sb, u, w, d2, d3) in pieces],
               gadgets=[tuple(S.Value(t) for t in g) for g in gads])
    return "SAT", sol


def legs_from(sol):
    out = []
    for pc in sol["pieces"]:
        for i in range(1, pc["l"] + 1):
            b = pc["B"] + pc.get("sb", 1) * i; p = pc["E"] + pc["sp"] * i; q = pc["F"] + pc["sq"] * i
            out.append((b + q if pc.get("u2", 1) else b - q, b, b + p if pc.get("u3", 1) else b - p))
    return out + [tuple(g) for g in sol["gadgets"]]


def fit(s1, m1, s2, m2):
    """affine family from two solutions with the same shape; values as (alpha, beta): alpha*m + beta."""
    d = m2 - m1
    f = lambda v1, v2: ((v2 - v1) // d, v1 - (v2 - v1) // d * m1) if (v2 - v1) % d == 0 else None
    fam = dict(pieces=[], gadgets=[])
    for p1, p2 in zip(s1["pieces"], s2["pieces"]):
        fam["pieces"].append(dict(l=f(p1["l"], p2["l"]), B=f(p1["B"], p2["B"]), E=f(p1["E"], p2["E"]),
                                  F=f(p1["F"], p2["F"]), sp=p1["sp"], sq=p1["sq"], sb=p1.get("sb", 1), u2=p1.get("u2", 1), u3=p1.get("u3", 1)))
    for g1, g2 in zip(s1["gadgets"], s2["gadgets"]):
        fam["gadgets"].append(tuple(f(a, b) for a, b in zip(g1, g2)))
    return fam


def inst(fam, m):
    ev = lambda t: t[0] * m + t[1]
    return dict(pieces=[dict(l=ev(p["l"]), B=ev(p["B"]), E=ev(p["E"]), F=ev(p["F"]), sp=p["sp"], sq=p["sq"], sb=p.get("sb", 1), u2=p.get("u2", 1), u3=p.get("u3", 1)) for p in fam["pieces"]],
                gadgets=[tuple(ev(t) for t in g) for g in fam["gadgets"]])


def fmt(t):
    a, b = t
    s = "" if a == 0 else ("m" if a == 1 else f"{a}m")
    if b or not s: s += (f"{b:+d}" if s else f"{b}")
    return s


def describe(fam):
    out = []
    for p in fam["pieces"]:
        out.append(f"  piece i=1..{fmt(p['l'])}: b={fmt(p['B'])}{p.get('sb',1):+d}i, L3={fmt(p['E'])}{p['sp']:+d}i, L2={fmt(p['F'])}{p['sq']:+d}i, x1=b{'+' if p.get('u2',1) else '-'}L2, x3=b{'+' if p.get('u3',1) else '-'}L3")
    for g in fam["gadgets"]:
        out.append("  leg (" + ", ".join(fmt(t) for t in g) + ")")
    return "\n".join(out)


def valid_range(fam, K1, K0, mmax=300):
    good = []
    for m in range(0, mmax + 1):
        sol = inst(fam, m)
        if any(p["l"] < 0 for p in sol["pieces"]): continue
        if is_block(m, K1 * m + K0, legs_from(sol)): good.append(m)
    return good


if __name__ == "__main__":
    K1, K0, NP, G, m1, m2 = map(int, sys.argv[1:7])
    tl = float(sys.argv[7]) if len(sys.argv) > 7 else 120
    seed = int(sys.argv[8]) if len(sys.argv) > 8 else 0
    lens = None
    if len(sys.argv) > 9:
        lens = [eval(t, {"m": m1}) for t in sys.argv[9].split(",")]
    st, s1 = solve(m1, K1 * m1 + K0, NP, G, tl, seed, lens=lens)
    print("m1", m1, st)
    if not s1: sys.exit()
    st, s2 = solve(m2, K1 * m2 + K0, NP, G, tl, seed, hint=s1, dm=m2 - m1)
    print("m2", m2, st)
    if not s2: sys.exit()
    fam = fit(s1, m1, s2, m2)
    if any(t is None for p in fam["pieces"] for t in (p["l"], p["B"], p["E"], p["F"])) or any(t is None for g in fam["gadgets"] for t in g):
        print("not affine"); sys.exit()
    print(describe(fam)); print(repr(fam))
    g = valid_range(fam, K1, K0)
    print("valid for m in", (g[0], g[-1], len(g)) if g else None, "gaps" if g and len(g) != g[-1] - g[0] + 1 else "")
