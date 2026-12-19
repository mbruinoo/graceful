"""Peelable bracket lengths d of the new leaf in D(a,b)+leaf (CP-SAT).
D(a,b): centres c1 (a leaves), c2 (b leaves), both joined to w; new leaf l on w. n=a+b+4.
Usage: python3 peeld.py A B   -> prints peelable d and one line per d
Line printed as slot string: slot -> label (c1,c2,w,L=new leaf, x=leaf of c1, y=leaf of c2).
Rule (FINDINGS row 26): leaf with bracket d at slot x peels iff every other bracket longer than d
passes strictly over x and none shorter than d does. Every found line is re-checked by direct peeling."""
import sys
from ortools.sat.python import cp_model

def tree(a, b):
    # vertices: 0=c1 1=c2 2=w 3=l, then a leaves of c1, b leaves of c2
    E = [(0,2),(1,2),(2,3)]
    n = 4
    for _ in range(a): E.append((0,n)); n += 1
    for _ in range(b): E.append((1,n)); n += 1
    return n, E

def solve(a, b, d, tl=60):
    n, E = tree(a, b)
    m = cp_model.CpModel()
    p = [m.NewIntVar(0, n-1, f"p{v}") for v in range(n)]
    m.AddAllDifferent(p)
    L = []
    for (u, v) in E:
        l = m.NewIntVar(1, n-1, "")
        m.AddAbsEquality(l, p[u]-p[v]); L.append(l)
    m.AddAllDifferent(L)
    m.Add(L[2] == d)                       # edge w-l is index 2
    x = p[3]
    for i, (u, v) in enumerate(E):
        if i == 2: continue
        lo = m.NewIntVar(0, n-1, ""); hi = m.NewIntVar(0, n-1, "")
        m.AddMinEquality(lo, [p[u], p[v]]); m.AddMaxEquality(hi, [p[u], p[v]])
        over = m.NewBoolVar("")
        m.Add(lo < x).OnlyEnforceIf(over); m.Add(hi > x).OnlyEnforceIf(over)
        # over <-> (lo<x and hi>x)
        b1 = m.NewBoolVar(""); b2 = m.NewBoolVar("")
        m.Add(lo < x).OnlyEnforceIf(b1); m.Add(lo >= x).OnlyEnforceIf(b1.Not())
        m.Add(hi > x).OnlyEnforceIf(b2); m.Add(hi <= x).OnlyEnforceIf(b2.Not())
        m.AddBoolAnd([b1, b2]).OnlyEnforceIf(over)
        m.AddBoolOr([b1.Not(), b2.Not()]).OnlyEnforceIf(over.Not())
        longer = m.NewBoolVar("")
        m.Add(L[i] > d).OnlyEnforceIf(longer); m.Add(L[i] < d).OnlyEnforceIf(longer.Not())
        m.Add(over == longer)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = 4
    r = s.Solve(m)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [s.Value(v) for v in p], n, E
    return (None if r == cp_model.INFEASIBLE else "timeout"), n, E

def check_peel(pos, n, E):
    """direct: remove vertex 3, close gap, test graceful."""
    x = pos[3]
    q = {v: (pos[v] - (pos[v] > x)) for v in range(n) if v != 3}
    ls = sorted(abs(q[u]-q[v]) for (u, v) in E if 3 not in (u, v))
    return ls == list(range(1, n-1))

def show(pos, n, a):
    row = ['.']*n
    for v in range(n):
        row[pos[v]] = 'A' if v == 0 else 'B' if v == 1 else 'w' if v == 2 else 'L' if v == 3 else ('x' if v < 4+a else 'y')
    return ''.join(row)

def peelable(a, b, tl=60):
    out = {}
    for d in range(1, a+b+4):
        r, n, E = solve(a, b, d, tl)
        if r == "timeout": out[d] = "?"
        elif r is not None:
            assert check_peel(r, n, E)
            out[d] = show(r, n, a)
    return out

if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    o = peelable(a, b)
    print(f"D({a},{b}) n={a+b+4} peelable d:", [d for d in o if o[d] != "?"], "timeouts:", [d for d in o if o[d] == "?"])
    for d, s in o.items():
        if s != "?": print(d, s)
