#!/usr/bin/env python3
"""Two-parameter families by extension: k = 2m+1+s.  Solve the ansatz at (m0, s0) with given piece
lengths, extend to (m0, s0+ds) and to (m0+dm, s0) (every parameter = old value + alpha*step), fit
value = A*m + B*s + C, and check the family from the definition on a grid.
Usage: extend2.py NP G m0 s0 dm ds "lens(m,s)" [time] [seed]"""
import sys
sys.dont_write_bytecode = True
from extend import solve, legs_from
from check import is_block


def fit2(s0, s_s, s_m, m0, S0, dm, ds):
    def f(v0, vs, vm):
        if (vs - v0) % ds or (vm - v0) % dm: return None
        B = (vs - v0) // ds; A = (vm - v0) // dm
        return (A, B, v0 - A * m0 - B * S0)
    fam = dict(pieces=[], gadgets=[])
    for p0, ps, pm in zip(s0["pieces"], s_s["pieces"], s_m["pieces"]):
        fam["pieces"].append(dict(l=f(p0["l"], ps["l"], pm["l"]), B=f(p0["B"], ps["B"], pm["B"]),
                                  E=f(p0["E"], ps["E"], pm["E"]), F=f(p0["F"], ps["F"], pm["F"]), sp=p0["sp"], sq=p0["sq"], sb=p0.get("sb", 1), u2=p0.get("u2", 1), u3=p0.get("u3", 1)))
    for g0, gs, gm in zip(s0["gadgets"], s_s["gadgets"], s_m["gadgets"]):
        fam["gadgets"].append(tuple(f(a, b, c) for a, b, c in zip(g0, gs, gm)))
    return fam


def inst2(fam, m, s):
    ev = lambda t: t[0] * m + t[1] * s + t[2]
    return dict(pieces=[dict(l=ev(p["l"]), B=ev(p["B"]), E=ev(p["E"]), F=ev(p["F"]), sp=p["sp"], sq=p["sq"], sb=p.get("sb", 1), u2=p.get("u2", 1), u3=p.get("u3", 1)) for p in fam["pieces"]],
                gadgets=[tuple(ev(t) for t in g) for g in fam["gadgets"]])


def fmt2(t):
    A, B, C = t
    out = ""
    for coef, sym in ((A, "m"), (B, "s")):
        if coef == 0: continue
        term = sym if abs(coef) == 1 else f"{abs(coef)}{sym}"
        out += ("-" if coef < 0 else ("+" if out else "")) + term
    if C or not out: out += (f"{C:+d}" if out else f"{C}")
    return out


def describe2(fam):
    out = []
    for p in fam["pieces"]:
        out.append(f"  piece i=1..{fmt2(p['l'])}: b={fmt2(p['B'])}{p.get('sb',1):+d}i, L3={fmt2(p['E'])}{p['sp']:+d}i, L2={fmt2(p['F'])}{p['sq']:+d}i, x1=b{'+' if p.get('u2',1) else '-'}L2, x3=b{'+' if p.get('u3',1) else '-'}L3")
    for g in fam["gadgets"]:
        out.append("  leg (" + ", ".join(fmt2(t) for t in g) + ")")
    return "\n".join(out)


def grid(fam, mmax=40):
    good, bad = [], []
    for m in range(0, mmax + 1):
        for s in range(0, 16 * m + 8):
            sol = inst2(fam, m, s)
            if any(p["l"] < 0 for p in sol["pieces"]): continue
            (good if is_block(m, 2 * m + 1 + s, legs_from(sol)) else bad).append((m, s))
    return good, bad


if __name__ == "__main__":
    NP, G, m0, s0, dm, ds = map(int, sys.argv[1:7])
    lens = None if sys.argv[7] == "free" else [eval(t, {"m": m0, "s": s0}) for t in sys.argv[7].split(",")]
    tl = float(sys.argv[8]) if len(sys.argv) > 8 else 150
    seed = int(sys.argv[9]) if len(sys.argv) > 9 else 0
    k = lambda m, s: 2 * m + 1 + s
    st, a = solve(m0, k(m0, s0), NP, G, tl, seed, lens=lens); print("base", st, flush=True)
    if not a: sys.exit()
    st, b = solve(m0, k(m0, s0 + ds), NP, G, tl, seed, hint=a, dm=ds); print("s-ext", st, flush=True)
    if not b: sys.exit()
    st, c = solve(m0 + dm, k(m0 + dm, s0), NP, G, tl, seed, hint=a, dm=dm); print("m-ext", st, flush=True)
    if not c: sys.exit()
    fam = fit2(a, b, c, m0, s0, dm, ds)
    if any(t is None for p in fam["pieces"] for t in (p["l"], p["B"], p["E"], p["F"])) or any(t is None for g in fam["gadgets"] for t in g):
        print("not affine"); sys.exit()
    print(describe2(fam)); print(repr(fam))
    good, bad = grid(fam, 30)
    ms = {}
    for m, s in good: ms.setdefault(m, []).append(s)
    for m in sorted(ms):
        print(m, "s in", ms[m][0], "..", ms[m][-1], "count", len(ms[m]))
