"""CP-SAT solver for a PIECE WITH DEBT.
legs: list of leg lengths (all hang from the centre, label 0).
frame: labels and lengths must lie in [lo, hi].
Debt of the piece = (L \\ D, D \\ L). Options: target L/D sets, max debt size s,
debt allowed only in a given set of values `where`. Returns legs as label lists."""
from ortools.sat.python import cp_model
def solve_piece(legs, lo, hi, s=None, L=None, D=None, where=None, minimize=False, time=60, extra=None):
    md = cp_model.CpModel(); V = range(lo, hi+1)
    lab = []; ln = []
    for li, l in enumerate(legs):
        row = [md.NewIntVar(lo, hi, f"x{li}_{i}") for i in range(l)]
        lens = []
        prev = None
        for i in range(l):
            d = md.NewIntVar(lo, hi, f"d{li}_{i}")
            if prev is None: md.Add(d == row[i])
            else: md.AddAbsEquality(d, row[i] - prev)
            lens.append(d); prev = row[i]
        for i in range(l-1): md.Add(lens[i+1] < lens[i])
        lab.append(row); ln.append(lens)
    allx = [x for r in lab for x in r]; alld = [d for r in ln for d in r]
    md.AddAllDifferent(allx); md.AddAllDifferent(alld)
    ul = {v: md.NewBoolVar(f"ul{v}") for v in V}; ud = {v: md.NewBoolVar(f"ud{v}") for v in V}
    for v in V:
        bx = []; bd = []
        for x in allx:
            b = md.NewBoolVar(""); md.Add(x == v).OnlyEnforceIf(b); md.Add(x != v).OnlyEnforceIf(b.Not()); bx.append(b)
        for x in alld:
            b = md.NewBoolVar(""); md.Add(x == v).OnlyEnforceIf(b); md.Add(x != v).OnlyEnforceIf(b.Not()); bd.append(b)
        md.Add(sum(bx) == ul[v]); md.Add(sum(bd) == ud[v])
        if L is not None: md.Add(ul[v] == (1 if v in L else 0))
        if D is not None: md.Add(ud[v] == (1 if v in D else 0))
    debt = {}
    for v in V:  # label used but length not produced
        b = md.NewBoolVar(f"debt{v}"); md.AddBoolAnd([ul[v], ud[v].Not()]).OnlyEnforceIf(b)
        md.AddBoolOr([ul[v].Not(), ud[v]]).OnlyEnforceIf(b.Not()); debt[v] = b
        if where is not None and v not in where:
            md.Add(ul[v] == ud[v])
    S = sum(debt.values())
    if s is not None: md.Add(S <= s)
    if extra: extra(md, lab, ln, ul, ud)
    if minimize: md.Minimize(S)
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = time; sol.parameters.num_workers = 4
    st = sol.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return ("INFEASIBLE" if st == cp_model.INFEASIBLE else "UNKNOWN"), None
    res = [[sol.Value(x) for x in r] for r in lab]
    return ("OPTIMAL" if st == cp_model.OPTIMAL else "FEASIBLE"), res
def debt_of(legs_labels):
    Ls = set(); Ds = set()
    for l in legs_labels:
        p = 0
        for v in l: Ls.add(v); Ds.add(abs(v-p)); p = v
    return sorted(Ls-Ds), sorted(Ds-Ls)
def grid(legs_labels, N, mark=None):
    """ASCII grid: column u (lower end, 0..N), row N-w (upper end from the top). Edge {u<w} -> (u, N-w).
    Leg i drawn with letter; anti-diagonals = depth = N - length."""
    pts = {}
    for i, l in enumerate(legs_labels):
        p = 0
        for v in l:
            u, w = min(p, v), max(p, v); pts[(u, N-w)] = chr(ord('A')+i) if i < 26 else '*'; p = v
    rows = []
    maxr = max(y for _, y in pts) if pts else 0; maxc = max(x for x, _ in pts) if pts else 0
    for y in range(0, maxr+1):
        rows.append(f"{y:3d} " + "".join(pts.get((x, y), '.') for x in range(0, maxc+1)))
    return "\n".join(rows)
if __name__ == "__main__":
    st, r = solve_piece([2, 2, 2], 2, 7, s=0)
    print(st, r, debt_of(r))
