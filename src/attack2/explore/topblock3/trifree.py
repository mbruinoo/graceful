"""Anchor triominoes (topblock2 C3) with free permutation pi, maximising regularity.
Anchors A=[m+1,m+P]; tile for anchor p with partner s=pi(p):
  '+': cells (y, y+p, y+s)       legs (y+p,p), (y+s,y)
  '-': cells (y, y-s, y+p)       legs (y+p,p), (y-s,y)   [s<y-s automatic]
  loop: s=p, single cell 2p      leg (2p,p)
Regular step p->p+1: same type, cells shift by (+1,+2,+2)."""
import sys
from ortools.sat.python import cp_model

def solve(m, P, nloops=0, time=60, workers=8, fix=None, hint=None):
    A = list(range(m+1, m+P+1))
    k = 2*P - nloops
    lo, hi = m+P+1, m+2*k
    M = cp_model.CpModel()
    cover = {c: [] for c in range(lo, hi+1)}
    T = {}   # (p, typ, y, s) -> var
    for p in A:
        for s in A:
            if s == p:
                if nloops and lo <= 2*p <= hi:
                    v = M.NewBoolVar(""); T[p, 'L', 0, s] = v; cover[2*p].append(v)
                continue
            for y in range(lo, hi+1):
                for typ in '+-':
                    cells = (y, y+p, y+s) if typ == '+' else (y, y-s, y+p)
                    if min(cells) < lo or max(cells) > hi: continue
                    v = M.NewBoolVar(""); T[p, typ, y, s] = v
                    for c in cells: cover[c].append(v)
    for c in cover: M.AddExactlyOne(cover[c])
    for p in A: M.AddExactlyOne([v for (q, *_), v in T.items() if q == p])
    for s in A: M.AddExactlyOne([v for (q, t, y, s2), v in T.items() if s2 == s])
    if nloops: M.Add(sum(v for (q, t, y, s), v in T.items() if t == 'L') == nloops)
    zs = []
    for (p, t, y, s), v in T.items():
        if t == 'L': continue
        s2 = s+1 if t == '+' else s-1
        w = T.get((p+1, t, y+1, s2))
        if w is not None:
            z = M.NewBoolVar(""); M.AddImplication(z, v); M.AddImplication(z, w); zs.append(z)
    M.Maximize(sum(zs))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    sol = {p: (t, y, s) for (p, t, y, s), v in T.items() if S.Value(v)}
    return sol, int(S.ObjectiveValue()), r == cp_model.OPTIMAL

def legs_of(sol):
    legs = []
    for p, (t, y, s) in sol.items():
        if t == 'L': legs.append((2*p, p)); continue
        legs.append((y+p, p)); legs.append((y+s if t == '+' else y-s, y))
    return legs

def describe(m, P, sol):
    """group anchors into regular runs"""
    out = []; A = sorted(sol)
    cur = None
    for p in A:
        t, y, s = sol[p]
        if cur and t == cur[1] and t != 'L' and y == cur[4]+1 and s == cur[6] + (1 if t == '+' else -1) and p == cur[2]+1:
            cur[2] = p; cur[4] = y; cur[6] = s
        else:
            if cur: out.append(cur)
            cur = [p, t, p, y, y, s, s]
    out.append(cur)
    return [f"{t}[p{a-m}..{b-m} y{y0}..{y1} s{s0-m}..{s1-m}]" for a, t, b, y0, y1, s0, s1 in out]

if __name__ == "__main__":
    sys.path.insert(0, "../topblock2")
    from check import check
    m = int(sys.argv[1]); P0, P1 = int(sys.argv[2]), int(sys.argv[3])
    nl = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    tm = int(sys.argv[5]) if len(sys.argv) > 5 else 60
    for P in range(P0, P1+1):
        r = solve(m, P, nl, tm)
        if r is None: print(m, P, "none"); continue
        sol, val, opt = r
        legs = legs_of(sol); k = len(legs)
        assert check(m, k, legs) is True
        d = describe(m, P, sol)
        print(f"m={m} P={P} k={k} runs={len(d)} {'opt' if opt else ''} ", " ".join(d), flush=True)
