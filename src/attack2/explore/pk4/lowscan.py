# lowscan.py -- enumerate "one lower hub up, two upper hubs down" lower halves for even k, check sum identity,
# then CP-SAT feasibility of the remainder.
import sys
sys.path.insert(0, '../a4even'); import resP
from ortools.sat.python import cp_model
from collections import Counter

def forced(k):
    hubs, need, leaves, Ls = resP.data(k)
    H = sum(h*need[h] for h in hubs)
    Fu = sum(f for f in leaves if f > 3*k); Fl = sum(f for f in leaves if f < k)
    return (Fu - Fl + H - sum(Ls)) // 2

def remainder_solve(k, fixed, secs=10):
    hubs, need, leaves, Ls = resP.data(k)
    need = dict(need); leaves = set(leaves); Ls = set(Ls)
    for h, f in fixed:
        need[h] -= 1; leaves.remove(f); Ls.remove(abs(h-f))
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in need if need[h] > 0 for f in leaves if abs(h-f) in Ls}
    for h in need:
        if need[h] > 0: md.Add(sum(b for (hh, f), b in x.items() if hh == h) == need[h])
    for f in leaves: md.AddExactlyOne([b for (h, ff), b in x.items() if ff == f])
    for l in Ls: md.AddExactlyOne([b for (h, f), b in x.items() if abs(h-f) == l])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): return 'F', sorted(e for e in x if s.Value(x[e]))
    return s.StatusName(st), None

def lower_design(k, al, e1, e2, be):
    A = k//2 + al; ap = k//2 + be
    P = []; used = set()
    for a in range(1, k-1):
        if a == ap: continue
        b = a + (e1 if a <= A else e2)
        if not (1 <= b <= k-1) or b in used: return None
        used.add(b); P.append((k+a, k-b))
    left = [b for b in range(1, k) if b not in used]
    if len(left) != 2: return None
    # down hubs: i1+i2 forced
    F = forced(k)
    upper_all = sum(range(2*k+3, 3*k+1)) + 2*(2*k+1)
    # sum_up = upper_all - h1 - h2 + (k+ap)  == F
    hsum = upper_all + k + ap - F
    cands = list(range(2*k+3, 3*k+1)) + [2*k+1]
    sols = []
    for h1 in cands:
        h2 = hsum - h1
        if h2 < h1 or h2 not in cands: continue
        if h1 == h2 and h1 != 2*k+1: continue
        for b1, b2 in ((left[0], left[1]), (left[1], left[0])):
            Q = P + [(h1, k-b1), (h2, k-b2)]
            Lens = [abs(h-f) for h, f in Q]
            if len(set(Lens)) != len(Lens) or 3 in Lens or 2*k-1 in Lens or max(Lens) > 2*k: continue
            sols.append((Q, ap))
    return sols

if __name__ == "__main__":
    ks = [46, 58, 70]
    found = []
    for al in range(-4, 5):
        for be in range(-4, 8):
            for e1 in range(-3, 4):
                for e2 in range(-3, 4):
                    ok = True; info = None
                    for k in ks:
                        r = lower_design(k, al, e1, e2, be)
                        if not r: ok = False; break
                        info = [(q[-2:], ap) for q, ap in r]
                    if ok:
                        print(al, be, e1, e2, info, flush=True); found.append((al, be, e1, e2))
