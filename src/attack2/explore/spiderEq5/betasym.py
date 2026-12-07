#!/usr/bin/env python3
"""Print the beta equations of the fat groups of a continuum solution symbolically.
Unknowns: c_g (width offsets), nN_x / nP_x (thin cells at boundary x), r (residue of item 1 in a shared slot)."""
import sys, json
import sympy as sp
from disc import slots_of

L = int(sys.argv[1]); src = sys.argv[2]
cont = json.loads(src) if src.startswith("[") else json.loads(open(src).readline())
G = len(cont)
c = sp.symbols("c0:%d" % G)
be, al = {}, {}
syms = {}
for line in "NP":
    sl = slots_of(cont, line)
    Cs = 0
    for i, (lo, d, its) in enumerate(sl):
        T = sum(sp.Symbol("%s%d" % (line.lower(), x)) for x in [s[0] for s in sl[:i + 1]])
        bs = 1 + Cs + T
        if d == 1:
            (g, j), = its
            be[line, g, j] = 2 * bs + c[g] - 1; al[line, g, j] = 2 * lo + 1
        else:
            (g1, j1), (g2, j2) = its
            r = sp.Symbol("r_%s%d" % (line, lo))
            for (g, j), rr in (((g1, j1), r), ((g2, j2), 1 - r)):
                be[line, g, j] = 2 * bs + 2 * rr + 2 * c[g] - 2; al[line, g, j] = 2 * lo + 2
        Cs += sum(c[g] for g, j in its)
eqs = []
for g in range(G):
    for j in range(1, L + 1):
        if j == 1:
            e = be["P", g, 1] - be["N", g, 1]
        else:
            A0, A1, A2 = al["P", g, j - 1], al["N", g, j], al["P", g, j]
            s = 1 if A2 == A0 + A1 else -1
            assert A2 == A0 + s * A1
            e = be["P", g, j] - be["P", g, j - 1] - s * be["N", g, j]
        e = sp.expand(e / 2) if all(cf % 2 == 0 for cf in sp.Poly(sp.expand(e), *sorted(sp.expand(e).free_symbols, key=str)).coeffs()) else sp.expand(e)
        eqs.append(e)
        print("g%d j%d: %s = 0" % (g, j, e))
