"""Tail family: D(a,b) (centres A,B joined to w) plus a path of Lp edges hanging from w,
plus the new leaf (vertex 3) attached to path vertex k (k=Lp default = far end; k=0 is w).
n = a+b+Lp+4.  Peelable d of the new leaf by CP-SAT with the bracket rule; found lines re-checked by real peeling.
Usage: python3 peelt.py A B LP [K]"""
import sys
from ortools.sat.python import cp_model
def tree(a, b, Lp, k=None):
    if k is None: k = Lp
    path = [2] + [4+i for i in range(Lp)]            # path vertices p0=w,p1..pLp
    E = [(path[k], 3), (0,2), (1,2)]                 # edge 0 = new leaf's edge
    for i in range(Lp): E.append((path[i], path[i+1]))
    n = 4+Lp
    for _ in range(a): E.append((0,n)); n += 1
    for _ in range(b): E.append((1,n)); n += 1
    return n, E
def solve(a, b, Lp, k, d, tl=60):
    n, E = tree(a, b, Lp, k); m = cp_model.CpModel()
    p = [m.NewIntVar(0, n-1, "") for _ in range(n)]; m.AddAllDifferent(p)
    L = []
    for u, v in E:
        l = m.NewIntVar(1, n-1, ""); m.AddAbsEquality(l, p[u]-p[v]); L.append(l)
    m.AddAllDifferent(L); m.Add(L[0] == d); x = p[3]
    for i, (u, v) in enumerate(E):
        if i == 0: continue
        lo = m.NewIntVar(0, n-1, ""); hi = m.NewIntVar(0, n-1, "")
        m.AddMinEquality(lo, [p[u], p[v]]); m.AddMaxEquality(hi, [p[u], p[v]])
        b1 = m.NewBoolVar(""); b2 = m.NewBoolVar(""); lg = m.NewBoolVar("")
        m.Add(lo < x).OnlyEnforceIf(b1); m.Add(lo >= x).OnlyEnforceIf(b1.Not())
        m.Add(hi > x).OnlyEnforceIf(b2); m.Add(hi <= x).OnlyEnforceIf(b2.Not())
        m.Add(L[i] > d).OnlyEnforceIf(lg); m.Add(L[i] < d).OnlyEnforceIf(lg.Not())
        # over == b1 and b2 ; over == lg
        m.AddBoolAnd([b1, b2]).OnlyEnforceIf(lg); m.AddBoolOr([b1.Not(), b2.Not()]).OnlyEnforceIf(lg.Not())
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE): return [s.Value(v) for v in p], n, E
    return (None if r == cp_model.INFEASIBLE else "timeout"), n, E
def check_peel(pos, n, E):
    x = pos[3]; q = {v: pos[v]-(pos[v] > x) for v in range(n) if v != 3}
    return sorted(abs(q[u]-q[v]) for u, v in E if 3 not in (u, v)) == list(range(1, n-1))
def show(pos, n, a, Lp):
    row = ['.']*n
    for v in range(n):
        row[pos[v]] = 'A' if v == 0 else 'B' if v == 1 else 'w' if v == 2 else 'L' if v == 3 else (str((v-3)%10) if v < 4+Lp else 'x' if v < 4+Lp+a else 'y')
    return ''.join(row)
def peelable(a, b, Lp, k=None, tl=30):
    out = {}
    for d in range(1, a+b+Lp+4):
        r, n, E = solve(a, b, Lp, k, d, tl)
        if r == "timeout": out[d] = "?"
        elif r is not None:
            assert check_peel(r, n, E); out[d] = show(r, n, a, Lp)
    return out
if __name__ == "__main__":
    a, b, Lp = map(int, sys.argv[1:4]); k = int(sys.argv[4]) if len(sys.argv) > 4 else None
    o = peelable(a, b, Lp, k); print([d for d in o if o[d] != "?"])
    for d, s in o.items(): print(d, s)
