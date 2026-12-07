"""Search for an explicit linear family of blocks at offset n with j = 2n+c legs and split S = 2n+s.

Picture (the same as the offset-0 caps of src/rules/len2): lows X_v = n+v (v = 1..n+s),
high outers Y_i = 2n+c+i (i = 1..h, h = n+h3, h3 = (2c-s)/3), sums above them.
Backbone: Y_i is joined to X_{i+beta} and to X_{i+beta+g} for J0 < i <= h-J1.
The solver fills in the two ends at one value n = N; every non-backbone label t is then written as
alpha*n + r with alpha = round(t/N), which defines the family F(n).  The family is then checked
from the definition for a range of n.
"""
import sys, json
from ortools.sat.python import cp_model
from core import check, is_split

def solve_ends(c, s, beta, g, J0, J1, N, time=120, zigonly=False, y0=0):
    n = N; k = 2*n + c; lo, hi = n+1, n+2*k; S = 2*n + s
    h3, r = divmod(2*c - s, 3)
    if r: return None
    h = n + h3
    M = cp_model.CpModel(); e = {}
    for u in range(lo, hi+1):
        for v in range(lo, hi+1):
            if u == v: continue
            x = abs(u - v)
            if x < lo or x > hi or x >= u: continue
            eq = (v, x, u) if v < u else (u, x, v)
            if (eq[0] > S) + (eq[1] > S) != (eq[2] > S): continue
            e[u, v] = M.NewBoolVar("")
    X = lambda v: n + v; Y = lambda i: 2*n + c + y0 + i
    bb = []
    for i in range(J0+1, h-J1+1):
        for v in (i+beta, i+beta+g):
            if not (1 <= v <= n+s): return None
            a, b = Y(i), X(v); t = a + b
            vs = [e[(t, a)]] if (t, a) in e else []
            vs += [e[(t, b)]] if (t, b) in e else []
            if not vs: return None
            M.Add(sum(vs) == 1); bb.append((a, b))
    byx = {}
    for (u, v), var in e.items(): byx.setdefault(abs(u-v), []).append(var)
    for z in range(lo, hi+1):
        asin = [e[z, v] for v in range(lo, hi+1) if (z, v) in e]
        asout = [e[u, z] for u in range(lo, hi+1) if (u, z) in e]
        M.AddExactlyOne(asin + asout)
        M.Add(sum(byx.get(z, [])) == sum(asout))
    # Y vertices really are outers
    for i in range(J0+1, h-J1+1):
        if Y(i) <= hi:
            M.Add(sum(e[u, Y(i)] for u in range(lo, hi+1) if (u, Y(i)) in e) == 1)
    Sv = cp_model.CpSolver(); Sv.parameters.max_time_in_seconds = time; Sv.parameters.num_workers = 4
    res = Sv.Solve(M)
    if res == cp_model.UNKNOWN: return 'unknown'
    if res not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    legs = sorted((u, v) for (u, v), var in e.items() if Sv.Value(var))
    return legs, set(bb)

def legs_to_edges(legs):
    """sum leg (u,v), v<u  -> edge (v, x, '+');  difference leg (u,v), v>u -> edge (v, x, '-')"""
    return [(v, abs(u - v), '+' if v < u else '-') for u, v in legs]

def to_family(legs, bb, N, c, s, beta, g, J0, J1, y0=0):
    """non-backbone edges as linear forms alpha*n + r; the backbone is given by its parameters"""
    def form(t):
        a = round(t / N); return (a, t - a*N)
    table = []
    for a, b, kd in legs_to_edges(legs):
        if kd == '+' and (max(a, b), min(a, b)) in bb: continue
        table.append((form(a), form(b), kd))
    return dict(c=c, s=s, beta=beta, g=g, J0=J0, J1=J1, table=table, y0=y0)

def family_edges(F, n):
    c, s, beta, g, J0, J1 = F['c'], F['s'], F['beta'], F['g'], F['J0'], F['J1']
    h = n + (2*c - s)//3
    E = [(a1*n + r1, a2*n + r2, kd) for (a1, r1), (a2, r2), kd in F['table']]
    for i in range(J0+1, h-J1+1):
        for v in (i+beta, i+beta+g):
            E.append((2*n + c + F.get('y0', 0) + i, n + v, '+'))
    return E

def family(F, n):
    from caps import graph_to_legs
    try: return graph_to_legs(family_edges(F, n))
    except Exception: return None

def valid(F, n):
    L = family(F, n)
    return L is not None and check(n, L) and is_split(L, 2*n + F['s'])

if __name__ == "__main__":
    c, s, beta, g, J0, J1, N = map(int, sys.argv[1:8])
    r = solve_ends(c, s, beta, g, J0, J1, N, time=float(sys.argv[8]) if len(sys.argv) > 8 else 120)
    if r is None: print("none"); sys.exit()
    legs, bb = r
    assert check(N, legs) and is_split(legs, 2*N + s)
    F = to_family(legs, bb, N, c, s, beta, g, J0, J1)
    good = [n for n in range(1, 160) if valid(F, n)]
    n0 = min([x for x in good if all(y in good for y in range(x, 160))], default=None)
    print("table size", len(F['table']), "valid from n =", n0, "to 159; also", [x for x in good if n0 is None or x < n0])
    print(json.dumps(F))
