"""3-cycle of width n (rotation pairing, sum legs Y->B->C->Y) placed anywhere,
residual labels solved by CP-SAT as a free partial block.
Which placements (a, b, c) = centres of Y, B, C leave a solvable residual?"""
import sys
sys.path.insert(0, '../window')
from ortools.sat.python import cp_model
from core import check
from r3 import phi

def tri_legs(n, a, b, c):
    h = (n-1)//2; f = phi(h); legs = []
    for i in range(-h, h+1):
        legs.append((a+b+i+f[i], a+i))
        legs.append((b+c+i+f[i], b+i))
        legs.append((c+a+i+f[i], c+i))
    return legs

def residual(m, k, R, T=10):
    """free partial block on label set R (outers = ds within R, inners in R)."""
    Rs = set(R); top = m+2*k
    M = cp_model.CpModel(); e = {}
    for v in R:
        for d in R:
            for s in (1, -1):
                u = v + s*d
                if u in Rs and u != v and u != d and d < u:
                    e[v, d, s] = M.NewBoolVar('')
    o = {x: M.NewBoolVar('') for x in R}
    byv = {x: [] for x in R}; byd = {x: [] for x in R}; byu = {x: [] for x in R}
    for (v, d, s), var in e.items():
        byv[v].append(var); byd[d].append(var); byu[v+s*d].append(var)
    for x in R:
        M.Add(sum(byv[x]) == o[x]); M.Add(sum(byd[x]) == o[x]); M.Add(sum(byu[x]) == 1-o[x])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T; S.parameters.num_workers = 1
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sorted((v+s*d, v) for (v, d, s), var in e.items() if S.Value(var))
    return None if r == cp_model.INFEASIBLE else '?'

def scan(m, k, n, T=5):
    h = (n-1)//2; top = m+2*k; L = set(range(m+1, top+1)); res = []
    for a in range(m+1+h, top):
        for b in range(a+n, top):
            for c in range(b+n, top):
                if b+c+h > top: break
                labs = []
                for x in (a, b, c, a+b, b+c, c+a):
                    labs += list(range(x-h, x+h+1))
                if len(set(labs)) != 6*n or not set(labs) <= L: continue
                R = sorted(L - set(labs))
                if R and min(R) != m+1 and m+1 not in labs: continue
                # m+1 must be an outer: if in labs it is in Y
                if m+1 in labs and a-h != m+1: continue
                r = residual(m, k, R, T)
                if isinstance(r, list):
                    legs = tri_legs(n, a, b, c) + r
                    assert check(m, k, legs)
                    res.append((a, b, c))
                    print('  ok', m, k, n, (a, b, c), flush=True)
    return res

if __name__ == '__main__':
    m, k, n = map(int, sys.argv[1:4])
    print(m, k, n, scan(m, k, n))
