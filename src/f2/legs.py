#!/usr/bin/env python3
"""legs.py J L1 L2 [SEC]: v with J spares and two bare legs. Looks for one graceful line, v on slot 0, on which both tips have a clean single, or a clean pair with a spare (so the rest is graceful). Needs ortools.
Any line found is re-checked in plain Python by taking the leaves out."""
import sys
from ortools.sat.python import cp_model
J, L1, L2 = map(int, sys.argv[1:4]); SEC = float(sys.argv[4]) if len(sys.argv) > 4 else 50
E = []; n = 1; tips = []
for l in [1]*J+[L1, L2]:
    p = 0
    for _ in range(l): E.append((p, n)); p = n; n += 1
    tips.append(p)
sp, tips = tips[:J], tips[J:]; N = n-1
def solve(kinds, w):
    m = cp_model.CpModel(); s = [m.NewIntVar(0, N, "") for _ in range(n)]; m.AddAllDifferent(s); m.Add(s[0] == 0); lo, hi, d = [], [], []
    for a, b in E:
        x, y, z = m.NewIntVar(0, N, ""), m.NewIntVar(0, N, ""), m.NewIntVar(1, N, ""); m.AddMinEquality(x, [s[a], s[b]]); m.AddMaxEquality(y, [s[a], s[b]]); m.Add(z == y-x); lo.append(x); hi.append(y); d.append(z)
    m.AddAllDifferent(d)
    for i in range(J-1): m.Add(s[sp[i]] < s[sp[i+1]])
    own = {b: i for i, (a, b) in enumerate(E)}
    def lt(a, b):
        t = m.NewBoolVar(""); m.Add(a < b).OnlyEnforceIf(t); m.Add(a >= b).OnlyEnforceIf(t.Not()); return t
    def rel(e, y):
        if y in E[e]: return 0, 0
        l, r = lt(lo[e], s[y]), lt(s[y], hi[e]); c = m.NewBoolVar(""); m.AddMultiplicationEquality(c, [l, r]); return c, lt(d[own[y]], d[e])
    for y, k in zip(tips, kinds):
        D = [y] if k == "s" else [y, sp[0]]
        for e in range(len(E)): R = [rel(e, q) for q in D]; m.Add(sum(c for c, _ in R) == sum(r for _, r in R))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = w; S.parameters.num_workers = 4; r = S.Solve(m)
    return S.StatusName(r), [S.Value(x) for x in s] if r in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
def graceful(p, F): return sorted(abs(p[a]-p[b]) for a, b in F) == list(range(1, len(F)+1))
def cut(p, D): K = sorted(p[x] for x in range(n) if x not in D); q = {x: K.index(p[x]) for x in range(n) if x not in D}; return graceful(q, [e for e in E if e[0] not in D and e[1] not in D])
for kinds in ("ss", "sc", "cs", "cc"):
    st, p = solve(kinds, SEC/2)
    if p:
        assert graceful(p, E) and p[0] == 0; ok = [cut(p, {y} if k == "s" else {y, sp[0]}) for y, k in zip(tips, kinds)]
        print("j=%d legs %d,%d (%d dots) %s: line %s | tips on %s, rest graceful %s" % (J, L1, L2, n, kinds, " ".join("%d-%d" % tuple(sorted((p[a], p[b]))) for a, b in E), [p[y] for y in tips], ok), flush=True); break
    print("j=%d legs %d,%d %s: %s" % (J, L1, L2, kinds, st), flush=True)
