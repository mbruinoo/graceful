"""Anchor triomino tilings.  Anchors A=[m+1,m+P] are all outer and sit at the
bottom.  Every other leg has its outer label y in U=[m+P+1, m+2k]; y has a
predecessor anchor p (p -> y, inner y+p) and successor anchor s=pi(p)
(y -> s, inner y+s, or y-s).  So each anchor p owns a triomino
  '+': {y, y+p, y+s}        '-': {y-s, y, y+p}
that may be translated freely; loops (pi(p)=p as a doubling leg) own the fixed cell {2p}.
TP(m,P,pi): tile [m+P+1, m+4P] (no loops) by these triominoes."""
import sys
from ortools.sat.python import cp_model

def tp(m, P, pi, types="+-", time=20, loops=()):
    k = 2*P - len(loops)
    lo, hi = m+P+1, m+2*k
    Mo = cp_model.CpModel(); cover = {v: [] for v in range(lo, hi+1)}; opts = {}
    for p in range(m+1, m+P+1):
        if p in loops:
            if not (lo <= 2*p <= hi): return None
            cover[2*p].append(1); continue
        s = pi[p]; L = []
        for t in types:
            if t == '+':
                if s == p: continue
                sh = [0, p, s]
            else:
                sh = [0, s, s+p]   # positions y-s, y, y+p  (outer = y = start+s)
            for y0 in range(lo - min(sh), hi - max(sh) + 1):
                if t == '-' and not (s < (y0+s) - s): continue
                v = Mo.NewBoolVar(""); L.append((t, y0, v))
                for c in sh: cover[y0+c].append(v)
        Mo.AddExactlyOne([v for _, _, v in L]); opts[p] = L
    for c, vs in cover.items():
        consts = sum(1 for v in vs if isinstance(v, int)); vv = [v for v in vs if not isinstance(v, int)]
        Mo.Add(sum(vv) == 1 - consts)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 8
    r = S.Solve(Mo)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {p: [(t, y0) for t, y0, v in L if S.Value(v)][0] for p, L in opts.items()}
    return None if r == cp_model.INFEASIBLE else "unknown"

def legs_from(m, P, pi, sol, loops=()):
    legs = []
    for p in range(m+1, m+P+1):
        if p in loops: legs.append((2*p, p)); continue
        s = pi[p]; t, y0 = sol[p]
        if t == '+': y = y0
        else: y = y0 + s
        legs.append((y + p, p))                 # p -> y
        legs.append((y + s if t == '+' else y - s, y))   # y -> s
    return legs

if __name__ == "__main__":
    from check import check
    mode = sys.argv[1]
    for m in range(1, int(sys.argv[2])+1):
        row = []
        for P in range(m+1, m+int(sys.argv[3])):
            A = list(range(m+1, m+P+1))
            if mode == "shift": pi = {A[i]: A[(i+1) % P] for i in range(P)}
            elif mode == "back": pi = {A[i]: A[(i-1) % P] for i in range(P)}
            elif mode == "id": pi = {a: a for a in A}
            r = tp(m, P, pi, "+-", 10)
            if r and r != "unknown":
                assert check(m, 2*P, legs_from(m, P, pi, r)) is True
            row.append("." if r is None else "?" if r == "unknown" else "Y")
        print(m, "".join(row))
