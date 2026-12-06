# cps.py -- CP-SAT for P(k) with fixed pairs, maximising reflection adjacency (h,f),(h+1,f-1)
# and optionally step-2 adjacency (h,f),(h+2,f-2). Prints blocks with endpoints relative to k.
import sys
from ortools.sat.python import cp_model
sys.path.insert(0, '../a4even'); import resP
def run(k, fix=(), secs=30, seed=0, step2=True, forbid=(), extra=None):
    hubs, need, leaves, Ls = resP.data(k)
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in hubs for f in leaves if abs(h-f) in Ls}
    for h in hubs: md.Add(sum(x[h, f] for f in leaves if (h, f) in x) == need[h])
    for f in leaves: md.AddExactlyOne(x[h, f] for h in hubs if (h, f) in x)
    for l in Ls: md.AddExactlyOne(x[e] for e in x if abs(e[0]-e[1]) == l)
    for e in fix:
        if e not in x: return 'badfix', e
        md.Add(x[e] == 1)
    for e in forbid:
        if e in x: md.Add(x[e] == 0)
    if extra: extra(md, x, k)
    reg = []
    for (h, f) in x:
        for s, w in ((1, 2),) + (((2, 1),) if step2 else ()):
            if (h+s, f-s) in x:
                b = md.NewBoolVar(""); md.AddImplication(b, x[h, f]); md.AddImplication(b, x[h+s, f-s]); reg.append(w*b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 8; s.parameters.random_seed = seed
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return s.StatusName(st), None
    return s.StatusName(st), sorted((h, f) for (h, f) in x if s.Value(x[h, f]))
def rel(x, k):
    a, b = divmod(x, k)
    return '%dk%+d' % (a, b) if b <= k//2 else '%dk%+d' % (a+1, b-k)
def blocks(P, k):
    # group by c = h+f into maximal runs with hub step 1 or 2
    byc = {}
    for h, f in P: byc.setdefault(h+f, []).append(h)
    out = []
    for c, hs in byc.items():
        hs.sort(); i = 0
        while i < len(hs):
            j = i
            st = None
            while j+1 < len(hs) and (hs[j+1]-hs[j] in (1, 2)) and (st is None or hs[j+1]-hs[j] == st):
                st = hs[j+1]-hs[j]; j += 1
            out.append((hs[i], hs[j], st or 1, c)); i = j+1
    return sorted(out)
def show(k, P, tag=''):
    print('k=%d %s' % (k, tag))
    for lo, hi, st, c in blocks(P, k):
        print('   hubs [%s..%s]/%d (%d) c=%s  len %d..%d' % (rel(lo,k), rel(hi,k), st, (hi-lo)//st+1, rel(c,k), abs(2*lo-c), abs(2*hi-c)), flush=True)
