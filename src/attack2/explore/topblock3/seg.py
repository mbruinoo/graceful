"""Cyclic-shift anchor tilings (pi(p)=p+1, pi(m+P)=m+1) written as segments.
Anchor index j in [1,P-1] (p=m+j) in a segment [a,b] with offset c: y=c+j,
cells Y=[c+a,c+b] and S=[c+m+2a, c+m+2b+1].  Last anchor m+P: '+' {y,y+m+P,y+m+1}
or '-' {y-m-1,y,y+m+P}.  Minimise number of segments."""
import sys
from ortools.sat.python import cp_model

def solve(m, P, time=60, maxseg=None):
    lo, hi = m+P+1, m+4*P
    M = cp_model.CpModel(); cover = {c: [] for c in range(lo, hi+1)}
    segs = {}
    owns = {j: [] for j in range(1, P)}
    for a in range(1, P):
        for b in range(a, P):
            for c in range(lo - a, hi):
                if c + b > hi or c + m + 2*b + 1 > hi: break
                if c + a < lo: continue
                v = M.NewBoolVar(""); segs[a, b, c] = v
                for z in range(c+a, c+b+1): cover[z].append(v)
                for z in range(c+m+2*a, c+m+2*b+2): cover[z].append(v)
                for j in range(a, b+1): owns[j].append(v)
    last = {}
    q, s = m+P, m+1
    for y in range(lo, hi+1):
        for t, cells in (('+', (y, y+q, y+s)), ('-', (y-s, y, y+q))):
            if min(cells) < lo or max(cells) > hi: continue
            v = M.NewBoolVar(""); last[t, y] = v
            for z in cells: cover[z].append(v)
    for z in cover: M.AddExactlyOne(cover[z])
    for j in owns: M.AddExactlyOne(owns[j])
    M.AddExactlyOne(list(last.values()))
    M.Minimize(sum(segs.values()))
    if maxseg: M.Add(sum(segs.values()) <= maxseg)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 8
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None if r == cp_model.INFEASIBLE else "unknown"
    sg = sorted(k for k, v in segs.items() if S.Value(v))
    ls = [k for k, v in last.items() if S.Value(v)][0]
    return sg, ls, r == cp_model.OPTIMAL

if __name__ == "__main__":
    m = int(sys.argv[1])
    for P in range(int(sys.argv[2]), int(sys.argv[3])+1):
        r = solve(m, P, int(sys.argv[4]) if len(sys.argv) > 4 else 60)
        if not r or r == "unknown": print(m, P, r); continue
        sg, ls, opt = r
        lo = m+P+1
        print(f"m={m} P={P} nseg={len(sg)} {'opt' if opt else ''} last={ls[0]}y{ls[1]-lo}", " ".join(f"[{a},{b}]Y{c+a-lo}S{c+m+2*a-lo}" for a, b, c in sg), flush=True)
